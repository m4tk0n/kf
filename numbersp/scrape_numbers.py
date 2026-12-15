#!/usr/bin/env python3
"""
Sběr telefonních čísel z testovacích zdrojů do adresáře numbersp/.

Výstup:
  numbersp/source-data/<zdroj>/<ISO2>/<první>/<druhá>/observations-*.jsonl
  numbersp/db/<ISO2>/<první>/<druhá>/phones-*.jsonl  deduplikovaná databáze
  numbersp/db/manifest.json   index souborů a počtu záznamů

Použití:
  pip install requests beautifulsoup4 phonenumbers
  python scrape_numbers.py                       # všechny weby, max 200 čísel na web
  python scrape_numbers.py --sites kdomivolal vyhledatcislo --max 2000 --delay 2
  python scrape_numbers.py --merge-only          # jen znovu sestaví databázové soubory
  python scrape_numbers.py --lookup              # dohledá čísla z ostatních webů i na muzutozvednout
"""
import argparse
import csv
import json
import os
import random
import re
import subprocess
import time
from datetime import datetime, timezone
from collections import deque
from pathlib import Path
from urllib import robotparser
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup
from parsers import get as get_parser

try:
    import phonenumbers
except ImportError:  # volitelné, jinak se použije jednoduchá tabulka předvoleb
    phonenumbers = None

UA = "Mozilla/5.0 (compatible; number-test-scraper/1.0)"

SITES = {
    "kdomivolal": {
        "base": "https://www.kdomivolal.eu",
        "seeds": ["/", "/home/lastsearched", "/home/mostcommented", "/home/mostsearched"],
        # /704744200, /00421904110564, /+421...
        "num_re": r"^/(\+?\d{6,}|00\d{6,})$",
    },
    "vyhledatcislo": {
        "base": "https://www.vyhledatcislo.cz",
        "seeds": ["/"],
        # /cislo/608223690, /cislo/420603271463
        "num_re": r"^/cislo/(\+?\d{6,})$",
    },
    "kdovolal": {
        "base": "https://kdo-volal.eu",
        "seeds": ["/", "/numbers/last", "/numbers/", "/numbers/comments"],
        # /numbers/detail/+420738034458
        "num_re": r"^/numbers/detail/(\+?\d{6,})$",
    },
    "cisloinfo": {
        "base": "https://cislo.info",
        "seeds": ["/"],
        # Detail pages use the number as the root-level path: /352629697
        "num_re": r"^/(\d{9})/?$",
    },
    "kdovolal_hledam": {
        "base": "https://kdovolal.hledam.info",
        "seeds": ["/"],
        # Detail pages use /277207321-2/ (suffix is a page identifier).
        "num_re": r"^/(\d{9})(?:-\d+)?/?$",
    },
    "muzutozvednout": {
        "base": "https://www.muzutozvednout.cz",
        "seeds": ["/"],
        # Úvodní strana žádné odkazy na čísla nemá. Tvar URL je NEOVĚŘENÝ,
        # ověř ho v prohlížeči (vyhledej číslo a podívej se do adresního řádku).
        "num_re": r"^/telefonni-cislo/(\d{6,})/?$",
        "lookup": "https://www.muzutozvednout.cz/telefonni-cislo/{national}",
        "lookup_country": "CZ",
    },
}

LABELS = {
    "obtěžující": "spam",
    "nebezpečné": "scam",
    "bezpečné": "safe",
    "užitečné": "safe",
    "neutrální": "neutral",
}
KW_SCAM = ("podvod", "podvodn", "phishing", "šmejd", "vylákat", "falešn", "okrást", "investic")
KW_SPAM = ("nabídk", "telemarket", "obtěž", "reklam", "prozván", "robot", "automat",
           "nebrat", "nezved", "blokov", "spam", "nevyžád")
KW_SAFE = ("kamarád", "rodina", "doručov", "kurýr", "zásilk", "ordinace", "škola")

PREFIX_COUNTRY = {
    "420": "CZ", "421": "SK", "48": "PL", "49": "DE", "43": "AT", "44": "GB", "39": "IT",
    "33": "FR", "34": "ES", "36": "HU", "380": "UA", "389": "MK", "30": "GR", "1": "US",
    "7": "RU", "31": "NL", "32": "BE", "41": "CH", "40": "RO", "359": "BG",
}

COMPANY_RE = re.compile(
    r"(?:firma|společnost|spol\.|operátor|banka)\s*[:\-–]\s*([A-ZÁ-Ž0-9][^\n.,;|]{2,60})",
    re.I,
)


# ---------- normalizace a klasifikace ----------

def normalize(raw):
    """Vrátí (E.164 číslo, země) nebo (None, None)."""
    raw = raw.strip()
    plus = raw.startswith("+")
    d = re.sub(r"\D", "", raw)
    if len(d) < 6:
        return None, None
    if d.startswith("00"):
        d = d[2:]
    elif not plus:
        if len(d) == 9:                       # české národní číslo
            d = "420" + d
        elif len(d) == 12 and d[:3] in ("420", "421"):
            pass
    e164 = "+" + d
    country = None
    if phonenumbers:
        try:
            country = phonenumbers.region_code_for_number(phonenumbers.parse(e164, None))
        except Exception:
            pass
    if not country:
        for ln in (3, 2, 1):
            if d[:ln] in PREFIX_COUNTRY:
                country = PREFIX_COUNTRY[d[:ln]]
                break
    return e164, country


def classify(label, text):
    """Vrátí (kategorie, odkud). Kategorie: spam / scam / safe / neutral / unknown."""
    if label:
        key = label.strip().lower()
        for k, v in LABELS.items():
            if k in key:
                return v, "label"
    t = (text or "").lower()
    if any(k in t for k in KW_SCAM):
        return "scam", "keywords"
    if any(k in t for k in KW_SPAM):
        return "spam", "keywords"
    if any(k in t for k in KW_SAFE):
        return "safe", "keywords"
    return "unknown", "none"


# ---------- HTTP ----------

class Fetcher:
    def __init__(self, base, delay):
        self.base = base
        self.delay = delay
        self.s = requests.Session()
        self.s.headers.update({"User-Agent": UA, "Accept-Language": "cs,en;q=0.8"})
        self.rp = robotparser.RobotFileParser()
        try:
            self.rp.set_url(base + "/robots.txt")
            self.rp.read()
        except Exception:
            self.rp = None
        self.blocked = 0

    def allowed(self, url):
        return True if self.rp is None else self.rp.can_fetch(UA, url)

    def get(self, url):
        if not self.allowed(url):
            return None
        for attempt in range(3):
            time.sleep(self.delay + random.random())
            try:
                r = self.s.get(url, timeout=20)
            except requests.RequestException:
                time.sleep(3 * (attempt + 1))
                continue
            if r.status_code == 200:
                self.blocked = 0
                return r.text
            if r.status_code in (403, 429, 503):
                self.blocked += 1
                time.sleep(15 * (attempt + 1))
                continue
            return None
        return None


# ---------- parsování ----------

def extract_links(html, page_url, num_re):
    """Vrátí {url: (číslo, hint_kategorie)} pro odkazy na stránky čísel."""
    soup = BeautifulSoup(html, "html.parser")
    out = {}
    for a in soup.find_all("a", href=True):
        full = urljoin(page_url, a["href"])
        m = re.match(num_re, urlparse(full).path)
        if not m:
            continue
        hint = None
        txt = a.get_text("", strip=True)
        letters = re.sub(r"[\d+\s]", "", txt)
        for source in (letters, a.get("title", "")):
            if any(k in source.lower() for k in LABELS):
                hint = source
                break
        out[full.split("#")[0]] = (m.group(1), hint)
    return out


def parse_detail(html):
    soup = BeautifulSoup(html, "html.parser")
    for t in soup(["script", "style", "nav", "footer", "header"]):
        t.decompose()
    title = soup.title.get_text(strip=True) if soup.title else ""
    text = soup.get_text(" ", strip=True)
    m = COMPANY_RE.search(text)
    company = m.group(1).strip() if m else None
    return title, text, company


# ---------- zápis ----------

def repair_jsonl_tail(path):
    """Odstraní neúplný poslední řádek po přerušeném zápisu."""
    if not path.exists() or path.stat().st_size == 0:
        return
    with path.open("r+b") as fh:
        fh.seek(-1, os.SEEK_END)
        if fh.read(1) == b"\n":
            return
        pos = path.stat().st_size
        while pos > 0:
            step = min(65536, pos)
            pos -= step
            fh.seek(pos)
            idx = fh.read(step).rfind(b"\n")
            if idx >= 0:
                fh.truncate(pos + idx + 1)
                return
        fh.truncate(0)


def iter_jsonl(path):
    """Čte JSONL po řádcích; poškozený záznam přeskočí."""
    if not path.exists():
        return
    with path.open("r", encoding="utf-8", errors="replace") as fh:
        for lineno, line in enumerate(fh, 1):
            if not line.strip():
                continue
            try:
                yield json.loads(line)
            except (json.JSONDecodeError, TypeError):
                print(f"[WARN] {path}:{lineno}: neplatný JSONL řádek, přeskočeno")


def load_done(path):
    repair_jsonl_tail(path)
    return {r["number"] for r in iter_jsonl(path)
            if isinstance(r, dict) and r.get("number")}


SOURCE_SHARD_MAX_BYTES = 1_000_000


def source_files(out_dir, name):
    """Vrátí starý monolitický soubor (kvůli zpětné kompatibilitě) i nové shardy."""
    legacy = out_dir / f"{name}.jsonl"
    files = [legacy] if legacy.is_file() else []
    files.extend(sorted((out_dir / "source-data" / name).glob("*/*/*/observations-*.jsonl")))
    return files


def append_observation(out_dir, name, record):
    """Zapíše pozorování do zdrojového shardu <= 1 MB."""
    from build_database import partition

    iso, first, second = partition(record["number"], record.get("country"))
    directory = out_dir / "source-data" / name / iso / first / second
    directory.mkdir(parents=True, exist_ok=True)
    shards = sorted(directory.glob("observations-*.jsonl"))
    line = (json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")
    target = shards[-1] if shards else None
    if target is not None and target.stat().st_size + len(line) > SOURCE_SHARD_MAX_BYTES:
        target = None
    if target is None:
        index = 1
        if shards:
            match = re.search(r"-(\d+)\.jsonl$", shards[-1].name)
            index = int(match.group(1)) + 1 if match else len(shards) + 1
        target = directory / f"observations-{index:05d}.jsonl"
    with target.open("ab") as fh:
        fh.write(line)
        fh.flush()
        os.fsync(fh.fileno())
    return target


def commit_checkpoint(paths):
    """Publikuje všechny změněné shardy; chyba při add/commit/push ukončí běh."""
    paths = sorted({str(path) for path in paths})
    if not paths:
        return
    subprocess.run(["git", "add", "--", *paths], check=True)
    if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode == 0:
        return
    subprocess.run(["git", "commit", "-m", "Checkpoint sharded source observations"], check=True)
    subprocess.run(["git", "push"], check=True)


def scrape_site(name, cfg, out_dir, max_n, delay):
    """Refreshuje staré záznamy a současně objevuje nová čísla."""
    f = Fetcher(cfg["base"], delay)
    parser = get_parser(name)
    paths = source_files(out_dir, name)
    for source_path in paths:
        repair_jsonl_tail(source_path)

    # Načti historii ze starého souboru i ze všech nových shardů.
    latest = {}
    done = set()
    for source_path in paths:
        for row in iter_jsonl(source_path):
            if not isinstance(row, dict) or not row.get("number"):
                continue
            done.add(row["number"])
            url = row.get("url")
            if url:
                latest[url] = row

    def age_key(item):
        row = item[1]
        return (row.get("fetched_at") or "", item[0])

    refresh_items = sorted(latest.items(), key=age_key)
    refreshed = 0
    saved = 0
    pending = 0
    pending_paths = set()

    def fetch_and_append(url, hint, expected_number=None):
        nonlocal pending
        html = f.get(url)
        if not html:
            return None
        match = re.match(cfg["num_re"], urlparse(url).path)
        raw = match.group(1) if match else expected_number
        e164, country = normalize(raw or "")
        if not e164:
            return None
        parsed = parser.parse_detail(html, hint)
        text = parsed["text"]
        rec = {
            "number": e164, "country": country, "category": parsed["category"],
            "category_source": parsed["category_source"], "company": parsed["company"],
            "source": name, "url": url, "title": parsed["title"], "sample": text[:400],
            "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        }
        written_path = append_observation(out_dir, name, rec)
        pending_paths.add(written_path)
        pending += 1
        if pending >= 25:
            commit_checkpoint(pending_paths)
            pending_paths.clear()
            pending = 0
        return html, rec

    # Každé spuštění obnoví až max_n nejstarších známých detailů tohoto zdroje.
    # Historické řádky se nemažou; nová verze se připojí jako nový snapshot.
    for url, old in refresh_items:
        if refreshed >= max_n or f.blocked >= 3:
            break
        result = fetch_and_append(url, None, old.get("number"))
        if result:
            refreshed += 1
            if refreshed % 25 == 0:
                print(f"[{name}] aktualizováno {refreshed}/{max_n}")
    if f.blocked >= 3:
        print(f"[{name}] web nás blokuje (403/429/503), obnovování zastaveno.")

    # Objevování nových čísel z veřejných přehledů a odkazů.
    queue, seen, hints = deque(), set(), {}
    for seed in cfg["seeds"]:
        if f.blocked >= 3:
            break
        url = cfg["base"] + seed
        html = f.get(url)
        if not html:
            print(f"[{name}] seed nedostupný: {url}")
            continue
        for found_url, (num, hint) in parser.extract_links(html, url, cfg["num_re"]).items():
            if found_url not in seen:
                seen.add(found_url)
                queue.append(found_url)
                hints[found_url] = hint

    while queue and saved < max_n and f.blocked < 3:
        url = queue.popleft()
        match = re.match(cfg["num_re"], urlparse(url).path)
        e164, country = normalize(match.group(1) if match else "")
        if not e164 or e164 in done:
            continue
        result = fetch_and_append(url, hints.get(url))
        if not result:
            continue
        html, rec = result
        done.add(e164)
        saved += 1
        for found_url, (num, hint) in parser.extract_links(html, url, cfg["num_re"]).items():
            if found_url not in seen:
                seen.add(found_url)
                queue.append(found_url)
                hints[found_url] = hint
        if saved % 25 == 0:
            print(f"[{name}] nově uloženo {saved}, fronta {len(queue)}")

    if pending:
        commit_checkpoint(pending_paths)
        pending_paths.clear()
        pending = 0
    print(f"[{name}] hotovo: aktualizováno {refreshed}, nově nalezeno {saved}")

def lookup_site(name, cfg, out_dir, max_n, delay):
    """Dohledá čísla nasbíraná z jiných webů na webu s URL šablonou 'lookup'."""
    f = Fetcher(cfg["base"], delay)
    parser = get_parser(name)
    done = set()
    for source_path in source_files(out_dir, name):
        done |= load_done(source_path)
    known = set()
    for other in SITES:
        if other == name:
            continue
        for source_path in source_files(out_dir, other):
            known |= load_done(source_path)
    saved = 0
    pending_paths = set()
    for e164 in sorted(known - done):
        if saved >= max_n or f.blocked >= 3:
            break
        if cfg.get("lookup_country") == "CZ" and not e164.startswith("+420"):
            continue
        national = e164[4:] if e164.startswith("+420") else e164.lstrip("+")
        url = cfg["lookup"].format(national=national)
        html = f.get(url)
        if not html:
            continue
        parsed = parser.parse_detail(html)
        text = parsed["text"]
        _, country = normalize(e164)
        record = {
            "number": e164, "country": country, "category": parsed["category"],
            "category_source": parsed["category_source"], "company": parsed["company"], "source": name,
            "url": url, "title": parsed["title"], "sample": text[:400],
            "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        }
        pending_paths.add(append_observation(out_dir, name, record))
        saved += 1
        if saved % 25 == 0:
            commit_checkpoint(pending_paths)
            pending_paths.clear()
    if pending_paths:
        commit_checkpoint(pending_paths)
    print(f"[{name}] lookup hotovo, uloženo {saved}")


def merge(out_dir, ctu_path=None):
    """Build the compact deduplicated database in bounded JSONL shards."""
    from build_database import build
    build(out_dir, 1_000_000)



def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sites", nargs="*", default=list(SITES))
    ap.add_argument("--max", type=int, default=200, help="max nových čísel na web")
    ap.add_argument("--delay", type=float, default=2.0, help="prodleva mezi požadavky (s)")
    ap.add_argument("--out", default="numbersp")
    ap.add_argument("--lookup", action="store_true")
    ap.add_argument("--ctu", default="numbersp/ctu_ranges.csv",
                    help="tabulka z ctu_download.py (doplní sloupec operator)")
    ap.add_argument("--merge-only", action="store_true")
    a = ap.parse_args()

    out_dir = Path(a.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    if not a.merge_only:
        for name in a.sites:
            scrape_site(name, SITES[name], out_dir, a.max, a.delay)
        if a.lookup:
            for name, cfg in SITES.items():
                if "lookup" in cfg and name in a.sites:
                    lookup_site(name, cfg, out_dir, a.max, a.delay)
    merge(out_dir, a.ctu)


if __name__ == "__main__":
    main()
