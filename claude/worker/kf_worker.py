#!/usr/bin/env python3
"""K&F concert-history pipeline. Source adapters live in collectors.py."""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import unicodedata
from collections import defaultdict
from datetime import date
from difflib import SequenceMatcher
from urllib.parse import urlsplit

import requests

from collectors import (
    extract_page, fetch_html, make_session, source_pages, discover_profile_urls,
)

def api_url(path: str) -> str:
    return os.environ["KF_BASE_URL"].rstrip("/") + "/api/ai/" + path.lstrip("/")


def api(session: requests.Session, method: str, path: str, payload=None):
    headers = {"X-AI-Key": os.environ["AI_WRITE_KEY"], "Accept": "application/json"}
    response = session.request(method, api_url(path), headers=headers, json=payload, timeout=25)
    if response.status_code >= 400:
        raise RuntimeError(f"API {path}: HTTP {response.status_code}: {response.text[:400]}")
    try:
        return response.json()
    except ValueError as exc:
        raise RuntimeError(f"API {path}: non-JSON HTTP {response.status_code}: {response.text[:200]}") from exc


def norm(value: str) -> str:
    value = unicodedata.normalize("NFKD", value or "")
    value = "".join(c for c in value if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", value.casefold()).strip()


def add_seeds(session: requests.Session, raw: str):
    for entry in re.split(r"[;\n]+", raw or ""):
        entry = entry.strip()
        if not entry:
            continue
        name, country = entry.rsplit("|", 1) if "|" in entry else (entry, "CZ")
        result = api(session, "POST", "queue/add", {"name": name.strip(), "country": country.strip().upper(), "force": True})
        print(f"SEED {name.strip()}: {result}")


def event_key(item: dict) -> tuple[str, str]:
    ev = item["event"]
    return ev["date_from"], norm(ev.get("city", ""))


def merge_events(items: list[dict]) -> list[dict]:
    """Merge reports for the same date and city; keep different event names separate."""
    groups = []
    for item in items:
        ev = item["event"]
        key = event_key(item)
        name = norm(ev.get("name", ""))
        match = None
        for group in groups:
            first = group[0]["event"]
            if event_key(group[0]) != key:
                continue
            other = norm(first.get("name", ""))
            if name == other or SequenceMatcher(None, name, other).ratio() >= 0.58:
                match = group
                break
        if match is None:
            groups.append([item])
        else:
            match.append(item)
    merged = []
    for group in groups:
        # Prefer records with a useful title and source-specific details.
        group.sort(key=lambda x: (
            bool(x["event"].get("name")),
            bool(x.get("venue")),
            len(x["event"].get("name", "")),
        ), reverse=True)
        first = dict(group[0])
        sources = list(dict.fromkeys(x.get("source_url", "") for x in group if x.get("source_url")))
        domains = {((urlsplit(x).hostname or "").lower().removeprefix("www.")) for x in sources}
        first["sources"] = sources[:10]
        first["verified"] = len(domains) >= 2
        # If any source supplied a venue, use the most complete one.
        venues = [x["venue"] for x in group if isinstance(x.get("venue"), dict)]
        if venues:
            venues.sort(key=lambda v: bool(v.get("address") or (v.get("lat") is not None and v.get("lng") is not None)), reverse=True)
            first["venue"] = venues[0]
        else:
            first["venue"] = None
        merged.append(first)
    return merged


def process_band(session: requests.Session, band: dict, cfg: dict, max_pages: int, deadline: float) -> dict:
    name = band["name"]
    print(f"\n=== BAND {name} ({band.get('country', '')}) ===")
    profiles, search_stats = discover_profile_urls(session, name)
    print(f"DISCOVERY: profiles={len(profiles)} stats={search_stats}")
    year_from = int(band.get("years_from") or cfg.get("years_from", 2007))
    year_to = min(int(band.get("years_to") or cfg.get("years_to", date.today().year)), date.today().year)
    pages = source_pages(profiles, year_from, year_to)
    # Generic search results are still inspected, but source-specific archives go first.
    pages.sort(key=lambda x: {"bandzone": 0, "darkzin": 1, "festivaly": 2, "generic": 3}.get(x[0], 4))
    pages = pages[:max_pages]
    print(f"SOURCE PAGES: {len(pages)} (years {year_from}-{year_to})")
    candidates = []
    fetched = 0
    failed = []
    for index, (kind, url) in enumerate(pages, 1):
        if time.monotonic() >= deadline:
            failed.append({"url": url, "error": "time_budget"})
            break
        html, status = fetch_html(session, url)
        print(f"FETCH {index}/{len(pages)} [{kind}] HTTP={status} bytes={len(html)} {url}")
        if not html:
            failed.append({"url": url, "error": status})
            continue
        fetched += 1
        found = extract_page(kind, html, url, band)
        print(f"EXTRACT [{kind}]: {len(found)} event(s)")
        candidates.extend(found)
        time.sleep(0.25)
    merged = merge_events(candidates)
    imported = pending = errors = 0
    for item in merged:
        if time.monotonic() >= deadline:
            break
        # Do not let an archive's venue name create an invalid venue without address/GPS.
        venue = item.get("venue")
        if venue and not (venue.get("address") or (venue.get("lat") is not None and venue.get("lng") is not None)):
            item["venue"] = None
        item["bands"] = [{"name": name, "country_iso2": band.get("country", "")}]
        item["source_url"] = (item.get("source_url") or item["sources"][0])[:255]
        try:
            result = api(session, "POST", "import", item)
            imported += 1
            if result.get("mode") == "pending" or result.get("status") == "pending":
                pending += 1
            print(f"IMPORT {item['event']['date_from']} {item['event']['name']}: {result}")
        except Exception as exc:
            errors += 1
            print(f"IMPORT ERROR {item['event'].get('name')}: {exc}", file=sys.stderr)
    progress = {
        "profiles_found": len(profiles), "search_queries": search_stats["queries"],
        "source_pages": len(pages), "fetched_pages": fetched,
        "events_extracted": len(candidates), "events_merged": len(merged),
        "events_verified": sum(1 for item in merged if item.get("verified")),
        "events_sent": imported, "pending": pending, "import_errors": errors,
        "failed_pages": failed[:20], "engine_blocked": search_stats["engine_blocked"],
        "years_from": year_from, "years_to": year_to,
    }
    # No discovered source or no successfully fetched page is not a successful crawl.
    status = "done" if fetched > 0 and not (not profiles) else "todo"
    if not profiles:
        progress["last_error"] = "No source profiles discovered; will retry next run."
    elif fetched == 0:
        status = "todo"
        progress["last_error"] = "No source page could be fetched; will retry next run."
    elif errors:
        progress["last_error"] = "Some event imports failed."
    api(session, "POST", "queue/done", {
        "name": name, "country": band.get("country", ""), "status": status, "progress": progress,
        "job_id": int(band.get("job_id") or 0),
    })
    print(f"SUMMARY {name}: {json.dumps(progress, ensure_ascii=False)}")
    return progress


class DatabaseLogStream:
    """Tee worker output to the Actions log and the private seed_logs table."""
    def __init__(self, original, session, level: str):
        self.original = original
        self.session = session
        self.level = level
        self.buffer = ""
        self.pending = []

    def write(self, value):
        self.original.write(value)
        self.buffer += value
        while "\n" in self.buffer:
            line, self.buffer = self.buffer.split("\n", 1)
            self._queue(line)
        return len(value)

    def flush(self):
        if self.buffer.strip():
            self._queue(self.buffer)
            self.buffer = ""
        self._flush_batch()
        self.original.flush()

    def _queue(self, line: str):
        line = line.strip()
        if not line:
            return
        self.pending.append({"level": self.level, "message": line[:4000]})
        if len(self.pending) >= 10:
            self._flush_batch()

    def _flush_batch(self):
        if not self.pending:
            return
        batch, self.pending = self.pending, []
        try:
            api(self.session, "POST", "log", {"logs": batch})
        except Exception as exc:
            self.original.write(f"[DB LOG ERROR] {str(exc)[:200]}\n")

    def isatty(self):
        return self.original.isatty()

    @property
    def encoding(self):
        return getattr(self.original, "encoding", "utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed-bands", default=os.environ.get("SEED_BANDS", ""))
    parser.add_argument("--max-minutes", type=int, default=30)
    parser.add_argument("--max-bands", type=int, default=100)
    parser.add_argument("--max-pages", type=int, default=100)
    args = parser.parse_args()
    if not os.environ.get("KF_BASE_URL") or not os.environ.get("AI_WRITE_KEY"):
        raise SystemExit("Missing KF_BASE_URL or AI_WRITE_KEY")
    session = make_session()
    sys.stdout = DatabaseLogStream(sys.stdout, session, "info")
    sys.stderr = DatabaseLogStream(sys.stderr, session, "error")
    cfg = api(session, "GET", "sources")
    refreshed = None
    for attempt in range(12):
        try:
            refreshed = api(session, "GET", "queue/refresh")
            break
        except Exception as exc:
            if "HTTP 403" in str(exc) or attempt == 11:
                raise
            print(f"Waiting for server deployment before queue refresh ({attempt + 1}/12): {exc}")
            time.sleep(15)
    print(f"QUEUE REFRESH: {refreshed}")
    add_seeds(session, args.seed_bands)
    try:
        with open("claude/worker/sources.json", encoding="utf-8") as handle:
            source_config = json.load(handle)
    except (OSError, ValueError):
        source_config = {"years_from": 2007, "years_to": date.today().year}
    deadline = time.monotonic() + max(1, args.max_minutes) * 60
    processed = 0
    summaries = []
    while processed < args.max_bands and time.monotonic() < deadline:
        band = api(session, "GET", "queue/next").get("band")
        if not band:
            break
        try:
            summaries.append(process_band(session, band, source_config, args.max_pages, deadline))
        except Exception as exc:
            print(f"WORKER ERROR {band.get('name')}: {exc}", file=sys.stderr)
            try:
                api(session, "POST", "queue/done", {
                    "name": band["name"], "country": band.get("country", ""),
                    "status": "todo", "progress": {"last_error": str(exc)[:300]},
                    "job_id": int(band.get("job_id") or 0),
                })
            except Exception as queue_exc:
                print(f"QUEUE UPDATE ERROR: {queue_exc}", file=sys.stderr)
        processed += 1
    with open("candidates.jsonl", "w", encoding="utf-8") as handle:
        for summary in summaries:
            handle.write(json.dumps(summary, ensure_ascii=False) + "\n")
    print(f"PIPELINE FINISHED: bands={processed}; summaries={len(summaries)}")


if __name__ == "__main__":
    main()
