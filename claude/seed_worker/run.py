#!/usr/bin/env python3
"""Isolated K&F seed collector. Uses only /claude/api/seed and seed_* storage."""
# [seed-retry] one-time integration run against the latest queued Vision Days job
# [seed-retry] report active seed job state after the API diagnostic update
# Apache now routes /claude/api/seed/* to the isolated PHP API.
# [seed-retry] rerun after decoding Bing result URLs.
# [seed-retry] exclude search-engine self-links and keep real result anchors.
from __future__ import annotations
import os, sys, time, base64, traceback
from urllib.parse import parse_qs, unquote, urlsplit
import requests
from bs4 import BeautifulSoup
sys.path.insert(0, os.path.abspath("claude/seed_worker"))
import collectors
from collectors import extract_page, fetch_html, make_session, source_kind, clean_url, source_pages

BASE = os.environ["KF_BASE_URL"].rstrip("/") + "/api/seed/"
KEY = os.environ["AI_WRITE_KEY"]
TIMEOUT = 18
MAX_LINKS = 120
MAX_DETAIL_PAGES = 60
MAX_PAGES = MAX_LINKS + MAX_DETAIL_PAGES
SKIP_HOSTS = ("google.com", "bing.com", "duckduckgo.com", "facebook.com", "instagram.com", "youtube.com", "tiktok.com", "x.com", "twitter.com", "wikipedia.org")

class Reporter:
    def __init__(self, session, job_id):
        self.session, self.job_id, self.pending = session, job_id, []
    def log(self, message, level="info"):
        print(message, flush=True)
        self.pending.append({"level": level, "message": message[:3500]})
        if len(self.pending) >= 8: self.flush()
    def flush(self):
        if self.pending:
            batch, self.pending = self.pending, []
            api(self.session, "POST", "log", {"job_id": self.job_id, "logs": batch})
    def finish(self): self.flush()

def api(session, method, path, payload=None):
    response = session.request(method, BASE + path, headers={"X-AI-Key": KEY, "Accept": "application/json"}, json=payload, timeout=30)
    if response.status_code >= 400:
        request_id = response.headers.get("x-request-id") or response.headers.get("x-correlation-id") or "unavailable"
        raise RuntimeError(
            f"Seed API request failed: method={method}, path={path}, "
            f"HTTP {response.status_code}, request_id={request_id}, url={response.url}, "
            f"content_type={response.headers.get('Content-Type', '')!r}, response_body={response.text[:5000]}"
        )
    try:
        return response.json()
    except ValueError as exc:
        raise RuntimeError(
            f"seed API {path}: non-JSON HTTP {response.status_code}, "
            f"content-type={response.headers.get('Content-Type', '')!r}, "
            f"url={response.url}, body={response.text[:250]!r}"
        ) from exc

def api_retry(session, method, path, payload=None, attempts=12):
    for attempt in range(attempts):
        try:
            result = api(session, method, path, payload)
            # Old deployed API refused to reclaim abandoned running jobs. Wait until
            # the matching PHP fix reaches the server instead of treating that as success.
            if path == "retry-last" and result.get("reason") == "already_active":
                raise RuntimeError(f"server still reports abandoned job as active: {result}")
            return result
        except Exception as exc:
            if attempt + 1 >= attempts:
                raise
            print(
                f"SEED API RETRY {attempt + 1}/{attempts}: {type(exc).__name__}: {exc}\n"
                f"{traceback.format_exc()[-3000:]}",
                file=sys.stderr, flush=True
            )
            time.sleep(15)

def is_cancelled(session, job_id):
    state = api(session, "GET", "status?id=" + str(int(job_id)))
    return bool(state.get("cancelled")) or state.get("status") == "cancelled"

def search(query, session, reporter):
    engines = (
        ("Google", "https://www.google.com/search", {"q": query, "num": 10, "filter": "0"}),
        ("Bing", "https://www.bing.com/search", {"q": query, "count": 10}),
        ("DuckDuckGo", "https://html.duckduckgo.com/html/", {"q": query}),
    )
    found = []
    for name, endpoint, params in engines:
        try:
            r = session.get(endpoint, params=params, timeout=TIMEOUT, headers={"Accept-Language": "cs-CZ,cs;q=0.9,en;q=0.7"})
            html = r.text[:2_000_000]
            soup = BeautifulSoup(html, "html.parser")
            title = soup.title.get_text(" ", strip=True) if soup.title else ""
            blocked = r.status_code in (202, 403, 429) or any(
                word in (title + " " + html[:5000]).casefold()
                for word in ("captcha", "unusual traffic", "robot check", "verify you are human")
            )
            links = []
            if not blocked and r.status_code == 200:
                if name == "Google":
                    anchors = soup.select("div.MjjYud a[href], div.g a[href], a[jsname='UWckNb'][href]")
                elif name == "Bing":
                    anchors = soup.select("li.b_algo h2 a[href], #b_results a[href]")
                else:
                    anchors = soup.select("a.result__a[href], a[data-testid='result-title-a'][href]")
                if not anchors:
                    anchors = soup.select("a[href]")
                for a in anchors:
                    href = unquote(a.get("href", ""))
                    if "duckduckgo.com/l/?" in href:
                        href = parse_qs(urlsplit(href).query).get("uddg", [""])[0]
                    elif href.startswith("/url?"):
                        href = parse_qs(urlsplit(href).query).get("q", [""])[0]
                    url = clean_url(href, endpoint)
                    parsed = urlsplit(url)
                    host = (parsed.hostname or "").lower()
                    if host.endswith("bing.com") and parsed.path.endswith("/ck/a"):
                        token = parse_qs(parsed.query).get("u", [""])[0]
                        if token.startswith("a1"):
                            try:
                                raw = token[2:]
                                raw += "=" * (-len(raw) % 4)
                                token = base64.urlsafe_b64decode(raw).decode("utf-8", errors="ignore")
                            except Exception:
                                token = ""
                        if token.startswith(("http://", "https://")):
                            url = clean_url(token)
                            host = (urlsplit(url).hostname or "").lower()
                    if url and not any(host == x or host.endswith("." + x) for x in SKIP_HOSTS):
                        links.append(url)
            reporter.log(f"SEARCH {name}: HTTP {r.status_code}, {len(html)} bytes, title={title[:90]!r}, links={len(links)}, sample={[a.get("href", "")[:100] for a in soup.select("a[href]")[:3]]}, blocked={blocked}",
                         "warning" if blocked or not links else "info")
            found.extend(links)
            time.sleep(0.35)
        except requests.RequestException as exc:
            reporter.log(f"SEARCH {name}: network error: {str(exc)[:180]}", "warning")
    return list(dict.fromkeys(found))

def run_job(session, job):
    job_id = int(job["id"])
    band = {"name": job["band_name"], "country": job.get("country_code") or ""}
    year_from, year_to = int(job["year_from"]), int(job["year_to"])
    collectors.ALLOW_FUTURE_EVENTS = True
    report = Reporter(session, job_id)
    report.log(f"Python worker převzal úlohu #{job_id}: {band['name']} · {year_from}–{year_to}")
    queries = [f'"{band["name"]}" {phrase} {year}'
               for year in range(year_from, year_to + 1)
               for phrase in ("koncert", "koncerty", "festival", "turné", "tour", "gigs", "live", "concert")]
    urls, queried = [], 0
    cancelled = False
    for query in queries:
        if is_cancelled(session, job_id):
            cancelled = True
            report.log("Ukončení požadováno správcem; další vyhledávání se zastavuje.", "warning")
            break
        report.log("Hledám: " + query)
        for url in search(query, session, report):
            if url not in urls: urls.append(url)
        queried += 1
        if len(urls) >= MAX_LINKS: break
    report.log(f"Vyhledávání dokončeno: {queried} dotazů, {len(urls)} unikátních stránek.")
    # Expand discovered Bandzone profiles into year-specific archives.
    expanded = list(urls)
    for _, archive_url in source_pages(urls, year_from, year_to):
        if archive_url not in expanded: expanded.append(archive_url)
    urls = expanded
    report.log(f"Po rozšíření profilů a archivů: {len(urls)} URL.")
    candidates_by_key, pages, visited = {}, 0, set()
    queue = list(urls[:MAX_LINKS])
    detail_pages_added = 0
    while queue and pages < MAX_PAGES:
        if cancelled or is_cancelled(session, job_id):
            cancelled = True
            report.log("Ukončení požadováno správcem; procházení stránek se zastavuje.", "warning")
            break
        url = queue.pop(0)
        if url in visited:
            continue
        visited.add(url)
        html, status = fetch_html(session, url)
        pages += 1
        report.log(f"PAGE {pages}/{MAX_PAGES} status={status} bytes={len(html)} {url}",
                   "info" if html else "warning")
        if not html:
            continue
        kind = source_kind(url)
        try:
            items = extract_page(kind, html, url, band)
        except Exception as exc:
            report.log(f"EXTRACT ERROR {url}: {str(exc)[:200]}", "warning")
            continue
        report.log(f"EXTRACT {kind}: {len(items)} event(s) from {url}")
        for item in items:
            ev = item.get("event") or {}
            dt = str(ev.get("date_from", ""))
            if not dt or not (str(year_from) <= dt[:4] <= str(year_to)):
                continue
            key = (ev.get("name", "").casefold(), dt, ev.get("city", "").casefold())
            item["source_url"] = url
            current = candidates_by_key.get(key)
            if current is None:
                item["_source_urls"] = [url]
                candidates_by_key[key] = item
            else:
                if url not in current["_source_urls"]:
                    current["_source_urls"].append(url)
                if item.get("venue"):
                    if not current.get("venue"):
                        current["venue"] = item["venue"]
                    else:
                        for field, value in item["venue"].items():
                            if value not in (None, "") and current["venue"].get(field) in (None, ""):
                                current["venue"][field] = value
                known_bands = {str(b.get("name", "")).casefold() for b in current.get("bands", []) if isinstance(b, dict)}
                for performer in item.get("bands", []):
                    if isinstance(performer, dict) and performer.get("name", "").casefold() not in known_bands:
                        current.setdefault("bands", []).append(performer)
                        known_bands.add(performer.get("name", "").casefold())
                for field in ("description", "time_start", "price"):
                    if not current.get("event", {}).get(field) and ev.get(field):
                        current["event"][field] = ev[field]

            # Archive cards often identify the event URL but omit its venue and full lineup.
            # Fetch the detail page as well so its JSON-LD can complete the same seed record.
            detail_url = str(ev.get("www") or "").strip()
            if (detail_url.startswith(("http://", "https://")) and detail_url != url
                    and detail_url not in visited and detail_url not in queue
                    and detail_pages_added < MAX_DETAIL_PAGES):
                queue.insert(0, detail_url)
                detail_pages_added += 1

    candidates = list(candidates_by_key.values())
    report.log(f"Procházení dokončeno: {pages} stránek, {len(candidates)} unikátních akcí, "
               f"{detail_pages_added} detailních stránek zařazeno.")
    sent, errors = 0, 0
    for item in candidates:
        if cancelled or is_cancelled(session, job_id):
            cancelled = True
            report.log("Ukončení požadováno správcem; ukládání výsledků se zastavuje.", "warning")
            break
        source_urls = item.pop("_source_urls", [item.get("source_url", "")])
        saved = False
        for source_url in source_urls:
            payload_item = dict(item)
            payload_item["source_url"] = source_url
            try:
                result = api(session, "POST", "result", {"job_id": job_id, "item": payload_item})
                saved = saved or bool(result.get("ok"))
            except Exception as exc:
                errors += 1
                report.log(f"RESULT ERROR {item.get('event', {}).get('name', '')}: {str(exc)[:220]}", "error")
        if saved:
            sent += 1
    stats = {"queries": queried, "pages": pages, "events": sent, "verified": 0}
    report.log(f"SUMMARY: queries={queried}, pages={pages}, extracted={len(candidates)}, saved={sent}, errors={errors}")
    report.finish()
    api(session, "POST", "done", {"job_id": job_id, "status": "cancelled" if cancelled else ("completed" if errors == 0 else "error"),
                                  "stats": stats, "error": f"{errors} result errors" if errors else None})
    return stats

def main():
    import argparse

    parser = argparse.ArgumentParser(description="K&F seed collector")
    parser.add_argument(
        "--url",
        metavar="URL",
        help="načte přímo zadanou cílovou URL místo převzetí úlohy z fronty",
    )
    parser.add_argument(
        "--retry-last",
        action="store_true",
        help="znovu zařadí poslední seed úlohu před načtením fronty",
    )
    args = parser.parse_args()

    session = make_session()

    if args.url:
        target_url = clean_url(args.url)
        if not target_url or target_url != args.url.strip():
            parser.error("--url musí být úplná platná HTTP(S) adresa")
        started = time.monotonic()
        html, status = fetch_html(session, target_url)
        elapsed_ms = round((time.monotonic() - started) * 1000)
        soup = BeautifulSoup(html, "html.parser") if html else None
        title = soup.title.get_text(" ", strip=True) if soup and soup.title else ""
        print("URL:", target_url, flush=True)
        print("HTTP status:", status, flush=True)
        print("Downloaded bytes:", len(html.encode("utf-8")), flush=True)
        print("Elapsed ms:", elapsed_ms, flush=True)
        print("Title:", title or "(nenalezen)", flush=True)
        if not html:
            raise SystemExit(1)
        return

    if args.retry_last:
        print("RETRY LATEST SEED JOB:", api_retry(session, "POST", "retry-last", {}), flush=True)
        print("RETRY LATEST SEED JOB:", api_retry(session, "POST", "retry-last", {}), flush=True)
    result = api_retry(session, "GET", "next")
    job = (result or {}).get("job")
    if not job:
        print("SEED QUEUE EMPTY")
        return
    try:
        from agent import run_agent_job
        run_agent_job(session, job)
    except Exception as exc:
        diagnostic = (
            f"WORKER FATAL ERROR: {type(exc).__name__}: {exc}\n"
            f"Job: {job.get('id')} · band={job.get('band_name')}\n"
            f"Python: {sys.version}\n"
            f"Model: {os.environ.get('GEMINI_MODEL', 'gemini-3.8-flash')}\n"
            f"Traceback:\n{traceback.format_exc()}"
        )
        print(diagnostic, file=sys.stderr, flush=True)
        try:
            api(session, "POST", "log", {
                "job_id": int(job["id"]),
                "logs": [{"level": "error", "message": diagnostic[-12000:]}]
            })
            api(session, "POST", "done", {
                "job_id": int(job["id"]), "status": "error",
                "error": diagnostic[-12000:]
            })
        except Exception as report_exc:
            print(
                "FAILED TO SAVE FATAL ERROR TO SEED API: "
                f"{type(report_exc).__name__}: {report_exc}\n{traceback.format_exc()}",
                file=sys.stderr, flush=True
            )
        raise

if __name__ == "__main__": main()
