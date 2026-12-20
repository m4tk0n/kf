#!/usr/bin/env python3
"""Suchý test zdrojů: stáhne seed + pár detailů z každého webu, spustí parser
a vypíše, co by se uložilo. NIC nezapisuje do databáze.

  python3 check_sources.py                 # všech 5 zdrojů, 2 detaily na zdroj
  python3 check_sources.py --sites cisloinfo --details 3 --delay 2
"""
import argparse
import re
import sys
import tempfile
from pathlib import Path
from collections import Counter
from urllib.parse import urlparse, urljoin, unquote

from bs4 import BeautifulSoup

from scrape_numbers import SITES, DEFAULT_SITES
from scrape_sqlite import SiteFetcher, extract_number, listing_links, open_db
from parsers import get as get_parser

HINT_RE = re.compile(r"hodnocen|komunit|zkušenost|nebezpe|obtěž|bezpeč|užite|neutr|pozitiv|negativ|verdikt", re.I)
SAMPLE_NATIONALS = ["606836371", "774198821"]
MOJIBAKE = ("Ã", "Å¡", "Ä\x8d", "Å¾", "Ä›")


def show_hints(text):
    """Okolí nadpisu o hodnocení včetně číselných řádků (ty filtr dřív zahazoval)."""
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    anchors = [i for i, l in enumerate(lines) if re.match(r"(jak hodnotí|hodnocení)", l, re.I)]
    for i in anchors[:2]:
        for l in lines[i:i + 16]:
            print(f"       | {l[:110]}")
        print("       |  ...")
    if not anchors:
        for l in [l for l in lines if HINT_RE.search(l) and len(l) < 120][:12]:
            print(f"       | {l}")


LABEL_WORDS = {"obtěžující", "nebezpečné", "nebezpečná", "pozitivní", "neutrální", "bezpečné", "užitečné"}


def show_label_elements(html):
    """Kde na stránce leží štítek verdiktu (tag.třída < rodič ...)."""
    soup = BeautifulSoup(html, "html.parser")
    shown = 0
    print("     elementy se štítkem verdiktu:")
    for tag in soup.find_all(True):
        if " ".join(tag.get_text(" ", strip=True).lower().split()) not in LABEL_WORDS:
            continue
        if tag.find(True) and len(tag.find_all(True)) > 1:
            continue
        chain = []
        for node in [tag, *tag.parents][:6]:
            if node.name == "[document]":
                break
            cls = ".".join(node.get("class") or [])
            chain.append(node.name + ("." + cls if cls else ""))
        print("       | " + " < ".join(chain)[:150])
        shown += 1
        if shown >= 5:
            break
    if not shown:
        print("       | (žádný)")


def show_structure(html, seed, base):
    host = urlparse(base).netloc
    soup = BeautifulSoup(html, "html.parser")
    paths = Counter()
    for a in soup.find_all("a", href=True):
        u = urlparse(urljoin(seed, a["href"]))
        if u.netloc == host:
            paths[re.sub(r"\d+", "N", unquote(u.path)) or "/"] += 1
    print("  typy interních odkazů na seed stránce:")
    for pat, n in paths.most_common(8):
        print(f"       {n:3d}× {pat}")


def seed_urls(name):
    """Vrátí všechny nakonfigurované seed URL, bez duplicit."""
    cfg = SITES[name]
    base = cfg["base"].rstrip("/")
    paths = cfg.get("seeds") or ["/"]
    return list(dict.fromkeys(
        base + (path if path.startswith("/") else "/" + path)
        for path in paths
    ))


def inspect_seed_html(html, seed, name):
    """Vyhodnotí detailní a stránkovací odkazy jedné stránky."""
    parser = get_parser(name)
    details = parser.extract_links(html, seed, SITES[name]["num_re"])
    listings = listing_links(html, seed, name)
    return details, listings


def check(name, delay, details, dump, db, max_listing_pages=20):
    cfg = SITES[name]
    problems = []
    seed_reports = []
    print(f"\n=== {name} ({cfg['base']}) ===")

    fetcher = SiteFetcher(cfg["base"], delay, db, name)
    if fetcher.robots is False:
        return [{
            "source": name, "status": "error",
            "issues": [f"robots.txt nelze ověřit ({fetcher.robots_status})"],
            "seeds": [],
        }]

    parser = get_parser(name)
    all_detail_urls = {}
    fetched_listing_urls = set()
    queue = list(seed_urls(name))

    # Každý seed je samostatný vstupní bod. Z každého se projdou také
    # nalezené stránkovací/seznamové odkazy, s pevným limitem proti smyčkám.
    while queue and len(fetched_listing_urls) < max_listing_pages + len(seed_urls(name)):
        page_url = queue.pop(0)
        if page_url in fetched_listing_urls:
            continue
        fetched_listing_urls.add(page_url)
        html, status, _, error = fetcher.get(page_url)
        page_report = {
            "url": page_url, "http_status": status,
            "detail_links": 0, "listing_links": [],
        }
        if not html:
            issue = f"stránka {page_url}: {error or status}"
            problems.append(issue)
            page_report["error"] = issue
            seed_reports.append(page_report)
            print("  [CHYBA]", issue)
            continue

        try:
            page_details, page_listings = inspect_seed_html(html, page_url, name)
            # Tellows publishes its newest reports as cards; some templates
            # expose the phone number in report data but not as a crawlable
            # profile link. Turn those observations into canonical lookup URLs.
            if name == "tellows" and hasattr(parser, "extract_latest_reports"):
                for national in parser.extract_latest_reports(html, page_url):
                    template = cfg.get("lookup")
                    if template:
                        profile_url = template.format(national=national)
                        page_details.setdefault(profile_url, (None, profile_url))
        except Exception as exc:
            issue = f"extrakce odkazů spadla na {page_url}: {type(exc).__name__}: {exc}"
            problems.append(issue)
            page_report["error"] = issue
            seed_reports.append(page_report)
            continue

        page_report["detail_links"] = len(page_details)
        page_report["listing_links"] = page_listings
        for url, hint_data in page_details.items():
            all_detail_urls.setdefault(url, hint_data[1] if hint_data else None)

        # Nedovolíme opakované stahování ani cizí domény; listing_links už
        # filtruje host a scraperem podporované vzory stránkování.
        for listing_url in page_listings:
            if listing_url not in fetched_listing_urls and listing_url not in queue:
                queue.append(listing_url)

        seed_reports.append(page_report)
        print(f"  stránka: {page_url}")
        print(f"    odkazy na čísla: {len(page_details)}")
        print(f"    další seznamy/stránky: {len(page_listings)}")
        show_structure(html, page_url, cfg["base"])

        if dump:
            import os
            os.makedirs(dump, exist_ok=True)
            safe_name = re.sub(r"[^a-zA-Z0-9_-]+", "_", urlparse(page_url).path).strip("_") or "root"
            with open(os.path.join(dump, f"{name}-{safe_name}.html"), "w", encoding="utf-8") as fh:
                fh.write(html)

    print(f"  celkem unikátních odkazů na čísla ze všech seedů/seznamů: {len(all_detail_urls)}")
    if not all_detail_urls and not cfg.get("lookup"):
        problems.append("ze žádného seedu ani navázaného seznamu nebyl nalezen odkaz na číslo")

    targets = list(all_detail_urls.items())[:details]
    if not targets and cfg.get("lookup"):
        print("  seed neobsahuje odkazy; zkouším přímé vyhledání podle čísla (lookup)")
        targets = [(cfg["lookup"].format(national=n), None)
                   for n in SAMPLE_NATIONALS[:details]]

    detail_reports = []
    for url, hint in targets:
        html, status, _, error = fetcher.get(url)
        if not html:
            issue = f"detail {url}: {error or status}"
            problems.append(issue)
            detail_reports.append({"url": url, "status": status, "error": issue})
            continue
        number, country = extract_number(url, cfg["num_re"])
        try:
            parsed = parser.parse_detail(html, hint)
        except Exception as exc:
            issue = f"parse_detail spadl na {url}: {type(exc).__name__}: {exc}"
            problems.append(issue)
            detail_reports.append({"url": url, "error": issue})
            continue

        print(f"  {number} [{country}] -> {parsed['category']} "
              f"(zdroj: {parsed['category_source']}), firma: {parsed['company']}, "
              f"hint: {hint}")
        print(f"     title: {parsed['title'][:80]!r}")
        if parsed["category"] == "unknown":
            print("     řádky o hodnocení z textu stránky:")
            show_hints(parsed["text"])
            show_label_elements(html)
        if not parsed["text"].strip():
            problems.append(f"{url}: prázdný text stránky")
        if any(m in parsed["text"] or m in parsed["title"] for m in MOJIBAKE):
            problems.append(f"{url}: rozbité kódování (mojibake)")
        detail_reports.append({
            "url": url, "number": number, "country": country,
            "category": parsed["category"],
            "category_source": parsed["category_source"],
            "company": parsed["company"], "title": parsed["title"][:160],
        })

        if dump:
            import os
            os.makedirs(dump, exist_ok=True)
            with open(os.path.join(dump, f"{name}-{number or 'unknown'}.html"), "w", encoding="utf-8") as fh:
                fh.write(html)

    return [{
        "source": name,
        "status": "ok" if not problems else "error",
        "issues": problems,
        "seeds": seed_reports,
        "unique_detail_links": len(all_detail_urls),
        "details_tested": detail_reports,
    }]
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dump", help="složka, kam uložit HTML detailů (pro ladění parserů)")
    ap.add_argument("--sites", nargs="*", default=list(DEFAULT_SITES))
    ap.add_argument("--details", type=int, default=2)
    ap.add_argument("--delay", type=float, default=2.0)
    ap.add_argument("--max-listing-pages", type=int, default=20,
                    help="Max. počet navazujících seznamových stránek na zdroj")
    ap.add_argument("--report", default="source_check_report.json",
                    help="JSON soubor s úplným výsledkem testu; prázdný řetězec vypne zápis")
    args = ap.parse_args()

    unknown = sorted(set(args.sites) - set(SITES))
    if unknown:
        ap.error("Neznámé zdroje: " + ", ".join(unknown))
    if args.details < 0 or args.max_listing_pages < 0 or args.delay < 0:
        ap.error("--details, --max-listing-pages a --delay nesmí být záporné")

    reports = []
    with tempfile.TemporaryDirectory(prefix="numbersp-source-check-") as tmp:
        db = open_db(Path(tmp) / "check.sqlite")
        try:
            for name in args.sites:
                reports.extend(check(name, args.delay, args.details, args.dump, db,
                                     args.max_listing_pages))
        finally:
            db.close()

    bad = sum(1 for report in reports if report["status"] != "ok")
    summary = {
        "summary": {
            "sources": len(reports),
            "ok": len(reports) - bad,
            "failed": bad,
        },
        "results": reports,
    }
    if args.report:
        import json
        report_path = Path(args.report)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
                               encoding="utf-8")
        print(f"\nVýsledek uložen: {report_path.resolve()}")

    print(f"\nHotovo: {len(reports) - bad} OK, {bad} s problémem")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
