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


def check(name, delay, details, dump, db):
    cfg = SITES[name]
    problems = []
    print(f"\n=== {name} ({cfg['base']}) ===")

    fetcher = SiteFetcher(cfg["base"], delay, db, name)
    if fetcher.robots is False:
        return [f"robots.txt nelze ověřit ({fetcher.robots_status}) - scraper tento zdroj přeskočí"]

    parser = get_parser(name)
    seed = cfg["base"].rstrip("/") + cfg["seeds"][0]
    html, status, _, error = fetcher.get(seed)
    if not html:
        return [f"seed {seed}: {error or status}"]

    try:
        links = parser.extract_links(html, seed, cfg["num_re"])
    except Exception as exc:
        return [f"extract_links spadl: {type(exc).__name__}: {exc}"]
    print(f"seed OK, odkazů na čísla: {len(links)}")
    lst = listing_links(html, seed, name)
    print(f"  odkazy na další stránky/seznamy: {len(lst)}" + (f" (např. {lst[0]})" if lst else ""))
    show_structure(html, seed, cfg["base"])
    targets = [(u, h[1]) for u, h in list(links.items())[:details]]
    if not links and cfg.get("lookup"):
        print("  seed neobsahuje odkazy; zkouším přímé vyhledání podle čísla (lookup)")
        targets = [(cfg["lookup"].format(national=n), None) for n in SAMPLE_NATIONALS[:details]]
    elif not links:
        problems.append("na seed stránce nejsou žádné odkazy na čísla (změnila se struktura / num_re?)")
        return problems

    for url, hint in targets:
        html, status, _, error = fetcher.get(url)
        if not html:
            problems.append(f"detail {url}: {error or status}")
            continue
        number, country = extract_number(url, cfg["num_re"])
        try:
            parsed = parser.parse_detail(html, hint)
        except Exception as exc:
            problems.append(f"parse_detail spadl na {url}: {type(exc).__name__}: {exc}")
            continue
        print(f"  {number} [{country}] -> {parsed['category']} "
              f"(zdroj: {parsed['category_source']}), firma: {parsed['company']}, "
              f"hint: {hint}")
        print(f"     title: {parsed['title'][:80]!r}")
        if dump:
            import os
            os.makedirs(dump, exist_ok=True)
            with open(os.path.join(dump, f"{name}-{number}.html"), "w", encoding="utf-8") as fh:
                fh.write(html)
        if parsed["category"] == "unknown":
            print("     řádky o hodnocení z textu stránky:")
            show_hints(parsed["text"])
            show_label_elements(html)
        if not parsed["text"].strip():
            problems.append(f"{url}: prázdný text stránky")
        if any(m in parsed["text"] or m in parsed["title"] for m in MOJIBAKE):
            problems.append(f"{url}: rozbité kódování (mojibake)")
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dump", help="složka, kam uložit HTML detailů (pro ladění parserů)")
    ap.add_argument("--sites", nargs="*", default=list(DEFAULT_SITES))
    ap.add_argument("--details", type=int, default=2)
    ap.add_argument("--delay", type=float, default=2.0)
    args = ap.parse_args()

    bad = 0
    with tempfile.TemporaryDirectory(prefix="numbersp-source-check-") as tmp:
        db = open_db(Path(tmp) / "check.sqlite")
        try:
            for name in args.sites:
                issues = check(name, args.delay, args.details, args.dump, db)
                if issues:
                    bad += 1
                    for issue in issues:
                        print("  [PROBLÉM]", issue)
                else:
                    print("  [OK] bez chyb")
        finally:
            db.close()
    print(f"\nHotovo: {len(args.sites) - bad} OK, {bad} s problémem")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
