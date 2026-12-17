#!/usr/bin/env python3
"""Sequential multi-source phone scraper with a deduplicated database after each source."""
import argparse
import csv
import json
import os
import random
import re
import subprocess
import sqlite3
import time
from datetime import datetime, timezone
from collections import deque
from pathlib import Path
from urllib import robotparser
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup
if __package__:
    from .parsers import get as get_parser
else:
    from parsers import get as get_parser

try:
    import phonenumbers
except ImportError:
    phonenumbers = None

try:
    # Napodobuje TLS otisk prohlížeče; obyčejné requests dostává od webů za ochranou často 403.
    from curl_cffi import requests as cffi_requests
except ImportError:
    cffi_requests = None

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "cs-CZ,cs;q=0.9,en;q=0.7",
    "Upgrade-Insecure-Requests": "1",
}
SITES = {
    #     "kdomivolal": {
    #         "base": "https://www.kdomivolal.eu",
    #         "seeds": ["/", "/home/lastsearched", "/home/mostcommented", "/home/mostsearched"],
    #         "num_re": r"^/(\+?\d{6,}|00\d{6,})$",
    #     },
    "vyhledatcislo": {
        "base": "https://www.vyhledatcislo.cz", "seeds": ["/"],
        "num_re": r"^/cislo/(\+?\d{6,})$",
    },
    "kdovolal": {
        "base": "https://kdo-volal.eu",
        "seeds": ["/", "/numbers/last", "/numbers/", "/numbers/comments"],
        "num_re": r"^/numbers/detail/(\+?\d{6,})$",
    },
    "cisloinfo": {"base": "https://cislo.info", "seeds": ["/"], "num_re": r"^/(\d{9})/?$"},
    "kdovolal_hledam": {
        "base": "https://kdovolal.hledam.info", "seeds": ["/"],
        "num_re": r"^/(\d{9})(?:-\d+)?/?$",
    },
    "muzutozvednout": {
        "base": "https://www.muzutozvednout.cz", "seeds": ["/"],
        "num_re": r"^/telefonni-cislo/(\d{6,})/?$",
        "lookup": "https://www.muzutozvednout.cz/telefonni-cislo/{national}",
        "lookup_country": "CZ",
    },
}
PREFIX_COUNTRY = {
    "420": "CZ", "421": "SK", "48": "PL", "49": "DE", "43": "AT", "44": "GB", "39": "IT",
    "33": "FR", "34": "ES", "36": "HU", "380": "UA", "389": "MK", "30": "GR", "1": "US",
    "7": "RU", "31": "NL", "32": "BE", "41": "CH", "40": "RO", "359": "BG",
}


def normalize(raw):
    raw = raw.strip()
    plus = raw.startswith("+")
    digits = re.sub(r"\D", "", raw)
    if len(digits) < 6:
        return None, None
    if digits.startswith("00"):
        digits = digits[2:]
    elif not plus:
        if len(digits) == 9:
            digits = "420" + digits
    e164 = "+" + digits
    country = None
    if phonenumbers:
        try:
            country = phonenumbers.region_code_for_number(phonenumbers.parse(e164, None))
        except Exception:
            pass
    if not country:
        for n in (3, 2, 1):
            if digits[:n] in PREFIX_COUNTRY:
                country = PREFIX_COUNTRY[digits[:n]]
                break
    return e164, country


class Fetcher:
    def __init__(self, base, delay):
        self.delay = delay
        self.base = base
        if cffi_requests:
            # User-Agent a TLS otisk nastaví impersonate="chrome"
            self.session = cffi_requests.Session(impersonate="chrome")
            self.session.headers.update(HEADERS)
            self.engine = "curl_cffi"
        else:
            self.session = requests.Session()
            self.session.headers.update({"User-Agent": UA, **HEADERS})
            self.engine = "requests"
        print(f"[FETCH] engine={self.engine}: {base}", flush=True)
        self.rp = robotparser.RobotFileParser()
        self.robots_status = "not_checked"
        try:
            response = self.session.get(base + "/robots.txt", timeout=10)
            if response.status_code == 200:
                self.rp.set_url(base + "/robots.txt")
                self.rp.parse(response.text.splitlines())
                self.robots_status = "loaded"
            else:
                self.rp = None
                self.robots_status = f"http_{response.status_code}"
                print(f"[FETCH] robots.txt {self.robots_status}: {base}", flush=True)
        except Exception as exc:
            self.rp = None
            self.robots_status = "request_error"
            print(f"[FETCH] robots.txt request_error ({type(exc).__name__}): {base}", flush=True)
        # Počet URL v řadě, které selhaly kvůli blokaci (403/429/503) i po všech pokusech.
        self.blocked = 0

    def get(self, url):
        if self.rp is not None and not self.rp.can_fetch(UA, url):
            print(f"[FETCH] robots_disallowed: {url}", flush=True)
            return None
        last_error = None
        for attempt in range(2):
            time.sleep(self.delay + random.random())
            try:
                response = self.session.get(url, timeout=20)
            except Exception as exc:
                last_error = f"request_error:{type(exc).__name__}"
                if attempt == 0:
                    time.sleep(3)
                    continue
                break
            if response.status_code == 200:
                self.blocked = 0
                return response.text
            last_error = f"http_{response.status_code}"
            if response.status_code == 403:
                # Forbidden is an access decision, not a transient network error.
                self.blocked += 1
                print(f"[FETCH] {last_error}; URL skipped: {url}", flush=True)
                return None
            if response.status_code == 429:
                # Stop the source on rate limiting; do not keep sending requests.
                self.blocked = 3
                retry_after = response.headers.get("Retry-After")
                print(
                    f"[FETCH] {last_error}; source paused"
                    + (f", Retry-After={retry_after}" if retry_after else "")
                    + f": {url}",
                    flush=True,
                )
                return None
            if response.status_code == 503 and attempt == 0:
                retry_after = response.headers.get("Retry-After")
                try:
                    wait = min(30, max(0, int(retry_after))) if retry_after else 5
                except ValueError:
                    wait = 5
                time.sleep(wait)
                continue
            print(f"[FETCH] {last_error}: {url}", flush=True)
            return None
        print(f"[FETCH] {last_error or 'request_failed'} after retry: {url}", flush=True)
        return None

def open_database(path):
    path = Path(path).expanduser()
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(str(path), timeout=30)
    db.execute("PRAGMA foreign_keys=ON")
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("PRAGMA synchronous=NORMAL")
    db.execute("PRAGMA busy_timeout=30000")
    db.executescript("""
      CREATE TABLE IF NOT EXISTS phones(number TEXT PRIMARY KEY,country TEXT NOT NULL DEFAULT '',company TEXT NOT NULL DEFAULT '',updated_at TEXT NOT NULL DEFAULT '') WITHOUT ROWID;
      CREATE TABLE IF NOT EXISTS votes(number TEXT NOT NULL REFERENCES phones(number) ON DELETE CASCADE,source TEXT NOT NULL,category TEXT NOT NULL CHECK(category IN ('scam','spam','safe','neutral','unknown')),fetched_at TEXT NOT NULL DEFAULT '',PRIMARY KEY(number,source)) WITHOUT ROWID;
      CREATE TABLE IF NOT EXISTS source_records(source TEXT NOT NULL,number TEXT NOT NULL REFERENCES phones(number) ON DELETE CASCADE,fetched_at TEXT NOT NULL DEFAULT '',raw_json TEXT NOT NULL,PRIMARY KEY(source,number)) WITHOUT ROWID;
      CREATE TABLE IF NOT EXISTS sources(source TEXT PRIMARY KEY,path TEXT NOT NULL,file_size INTEGER NOT NULL DEFAULT 0,sha256 TEXT NOT NULL DEFAULT '',records_seen INTEGER NOT NULL DEFAULT 0,records_imported INTEGER NOT NULL DEFAULT 0,imported_at TEXT NOT NULL) WITHOUT ROWID;
      CREATE TABLE IF NOT EXISTS ctu_ranges(id INTEGER PRIMARY KEY,start TEXT NOT NULL,end TEXT NOT NULL,operator TEXT NOT NULL DEFAULT '',valid_from TEXT NOT NULL DEFAULT '',valid_to TEXT NOT NULL DEFAULT '',country TEXT NOT NULL DEFAULT 'CZ',prefix2 TEXT NOT NULL,UNIQUE(start,end,operator,valid_from,valid_to));
    """)
    db.commit()
    return db


def phone_count(db):
    return db.execute("SELECT COUNT(*) FROM phones").fetchone()[0]


def source_numbers(db, source):
    return {r[0] for r in db.execute("SELECT number FROM source_records WHERE source=?", (source,))}


def save_observation(db, row):
    number, source = row["number"], row["source"]
    is_new = db.execute("SELECT 1 FROM phones WHERE number=?", (number,)).fetchone() is None
    fetched = row.get("fetched_at") or ""
    db.execute("""INSERT INTO phones(number,country,company,updated_at) VALUES(?,?,?,?)
      ON CONFLICT(number) DO UPDATE SET
      country=CASE WHEN phones.country='' THEN excluded.country ELSE phones.country END,
      company=CASE WHEN phones.company='' THEN excluded.company ELSE phones.company END,
      updated_at=MAX(phones.updated_at,excluded.updated_at)""",
      (number,row.get("country") or "",row.get("company") or "",fetched))
    db.execute("""INSERT INTO votes(number,source,category,fetched_at) VALUES(?,?,?,?)
      ON CONFLICT(number,source) DO UPDATE SET category=excluded.category,fetched_at=excluded.fetched_at
      WHERE excluded.fetched_at>=votes.fetched_at""",
      (number,source,row.get("category") or "unknown",fetched))
    db.execute("""INSERT INTO source_records(source,number,fetched_at,raw_json) VALUES(?,?,?,?)
      ON CONFLICT(source,number) DO UPDATE SET fetched_at=excluded.fetched_at,raw_json=excluded.raw_json
      WHERE excluded.fetched_at>=source_records.fetched_at""",
      (source,number,fetched,json.dumps(row,ensure_ascii=False,separators=(",",":"))))
    return is_new


def update_source_stats(db, source, seen):
    imported=db.execute("SELECT COUNT(*) FROM source_records WHERE source=?",(source,)).fetchone()[0]
    db.execute("""INSERT INTO sources(source,path,file_size,sha256,records_seen,records_imported,imported_at)
      VALUES(?,?,0,'',?,?,?) ON CONFLICT(source) DO UPDATE SET
      path=excluded.path,records_seen=MAX(sources.records_seen,excluded.records_seen),
      records_imported=excluded.records_imported,imported_at=excluded.imported_at""",
      (source,"web:"+source,seen,imported,datetime.now(timezone.utc).isoformat(timespec="seconds")))


def commit_checkpoint(paths):
    """Persist the complete scraper state and safely synchronize it with main.

    Stage the whole worktree, not only the observation shards: the scraper may
    already have changed CTU files or the generated database. Leaving those
    changes unstaged makes any subsequent rebase fail with 'unstaged changes'.
    """
    if not paths:
        return
    subprocess.run(["git", "add", "-A"], check=True)
    if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode == 0:
        return
    subprocess.run(["git", "commit", "-m", "Checkpoint phone number scraper data"], check=True)

    # A concurrent workflow may update main between our checkout and push.
    # The worktree is clean after the commit, so fetch + rebase is safe. Retry
    # a rejected push after refreshing the remote; never force-push data.
    for attempt in range(3):
        subprocess.run(["git", "fetch", "origin", "main"], check=True)
        try:
            subprocess.run(["git", "rebase", "origin/main"], check=True)
        except subprocess.CalledProcessError:
            subprocess.run(["git", "rebase", "--abort"], check=False)
            raise
        try:
            subprocess.run(["git", "push", "origin", "HEAD:main"], check=True)
            return
        except subprocess.CalledProcessError:
            if attempt == 2:
                raise
            print(f"[GIT] push odmítnut; opakuji synchronizaci ({attempt + 2}/3)", flush=True)


def scrape_site(name, cfg, db, target, delay):
    fetcher, parser = Fetcher(cfg["base"], delay), get_parser(name)
    done = source_numbers(db, name)
    seen_count = len(done)
    saved_new = saved_source = 0
    queue, seen, hints = deque(), set(), {}

    def fetch_and_save(url, hint=None):
        nonlocal saved_new, saved_source, seen_count
        html = fetcher.get(url)
        if not html:
            return None
        match = re.match(cfg["num_re"], urlparse(url).path)
        raw = match.group(1) if match else None
        number, country = normalize(raw or "")
        if not number or number in done:
            return html
        parsed = parser.parse_detail(html, hint)
        row = {"number":number,"country":country,"category":parsed["category"],
               "category_source":parsed["category_source"],"company":parsed["company"],
               "source":name,"url":url,"title":parsed["title"],"sample":parsed["text"][:400],
               "fetched_at":datetime.now(timezone.utc).isoformat(timespec="seconds")}
        is_new = save_observation(db,row)
        db.commit()
        done.add(number)
        saved_source += 1
        seen_count += 1
        if is_new:
            saved_new += 1
            print(f"[POKROK] {phone_count(db)}/{target} | {number} | {name}",flush=True)
        return html

    for seed in cfg["seeds"]:
        if phone_count(db)>=target or fetcher.blocked>=3:
            break
        url=cfg["base"]+seed
        html=fetcher.get(url)
        if not html:
            print(f"[{name}] seed nedostupný: {url}",flush=True)
            continue
        for found_url,(_,hint) in parser.extract_links(html,url,cfg["num_re"]).items():
            if found_url not in seen:
                seen.add(found_url); queue.append(found_url); hints[found_url]=hint

    while queue and phone_count(db)<target and fetcher.blocked<3:
        url=queue.popleft()
        match=re.match(cfg["num_re"],urlparse(url).path)
        number,_=normalize(match.group(1) if match else "")
        if not number or number in done:
            continue
        html=fetch_and_save(url,hints.get(url))
        if not html:
            continue
        for found_url,(_,hint) in parser.extract_links(html,url,cfg["num_re"]).items():
            if found_url not in seen:
                seen.add(found_url); queue.append(found_url); hints[found_url]=hint

    update_source_stats(db,name,seen_count)
    db.commit()
    if fetcher.blocked>=3:
        print(f"[{name}] zastaveno kvůli blokování (403/429/503)",flush=True)
    print(f"[{name}] dokončeno: nových čísel {saved_new}, zdrojových záznamů {saved_source}, DB {phone_count(db)}/{target}",flush=True)


def lookup_site(name,cfg,db,target,delay):
    if not cfg.get("lookup"):
        return
    fetcher,parser=Fetcher(cfg["base"],delay),get_parser(name)
    done=source_numbers(db,name)
    known={r[0] for r in db.execute("SELECT number FROM phones")}
    saved=attempted=0
    for number in sorted(known-done):
        if phone_count(db)>=target or fetcher.blocked>=3:
            break
        if cfg.get("lookup_country")=="CZ" and not number.startswith("+420"):
            continue
        national=number[4:] if number.startswith("+420") else number.lstrip("+")
        url=cfg["lookup"].format(national=national)
        attempted+=1
        html=fetcher.get(url)
        if not html:
            continue
        parsed=parser.parse_detail(html)
        _,country=normalize(number)
        row={"number":number,"country":country,"category":parsed["category"],
             "category_source":parsed["category_source"],"company":parsed["company"],
             "source":name,"url":url,"title":parsed["title"],"sample":parsed["text"][:400],
             "fetched_at":datetime.now(timezone.utc).isoformat(timespec="seconds")}
        save_observation(db,row); saved+=1
        if saved%25==0: db.commit()
    update_source_stats(db,name,len(done)+saved)
    db.commit()
    print(f"[{name}] lookup: požadavků {attempted}, uloženo {saved}",flush=True)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--sites",nargs="*",default=list(SITES))
    ap.add_argument("--max",type=int,default=100000,help="cílový celkový počet unikátních čísel v SQLite")
    ap.add_argument("--delay",type=float,default=2.0)
    ap.add_argument("--db",default="numbers.db",help="cesta k SQLite databázi")
    ap.add_argument("--out",help="zastaralé; JSONL se již nepoužívá")
    ap.add_argument("--lookup",action="store_true")
    ap.add_argument("--ctu",help="zastaralé; rozsahy ČTÚ se nemění")
    ap.add_argument("--merge-only",action="store_true",help="zastaralé; SQLite se slučovat nemusí")
    args=ap.parse_args()
    if args.max<1: ap.error("--max musí být kladné číslo")
    unknown=sorted(set(args.sites)-set(SITES))
    if unknown: ap.error("Neznámé zdroje: "+", ".join(unknown))
    db=open_database(args.db)
    try:
        count=phone_count(db)
        print(f"[DB] {Path(args.db).expanduser()} | {count}/{args.max} čísel",flush=True)
        if args.merge_only:
            print("[DB] Přímý zápis do SQLite nevyžaduje slučování.",flush=True)
            return
        if count>=args.max:
            print("[HOTOVO] Cíl již dosažen.",flush=True); return
        for name in args.sites:
            if phone_count(db)>=args.max: break
            print(f"\n=== PARSER {name}: {phone_count(db)}/{args.max} ===",flush=True)
            scrape_site(name,SITES[name],db,args.max,args.delay)
            if args.lookup and "lookup" in SITES[name] and phone_count(db)<args.max:
                lookup_site(name,SITES[name],db,args.max,args.delay)
        print(f"[KONEC] {phone_count(db)}/{args.max} unikátních čísel v SQLite.",flush=True)
    finally:
        db.commit(); db.close()


if __name__ == "__main__":
    main()
