#!/usr/bin/env python3
"""Sequential multi-source phone scraper with a deduplicated database after each source."""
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

def repair_jsonl_tail(path):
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
    if not path.exists():
        return
    with path.open("r", encoding="utf-8", errors="replace") as fh:
        for line_no, line in enumerate(fh, 1):
            if line.strip():
                try:
                    yield json.loads(line)
                except json.JSONDecodeError:
                    print(f"[WARN] {path}:{line_no}: invalid JSONL, skipped")


def source_files(out_dir, name):
    legacy = out_dir / f"{name}.jsonl"
    files = [legacy] if legacy.is_file() else []
    files.extend(sorted((out_dir / "source-data" / name).glob("*/*/*/observations-*.jsonl")))
    return files


def load_done(path):
    repair_jsonl_tail(path)
    return {r["number"] for r in iter_jsonl(path) if isinstance(r, dict) and r.get("number")}


def append_observation(out_dir, name, record):
    from build_database import partition
    iso, first, second = partition(record["number"], record.get("country"))
    directory = out_dir / "source-data" / name / iso / first / second
    directory.mkdir(parents=True, exist_ok=True)
    shards = sorted(directory.glob("observations-*.jsonl"))
    line = (json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")
    target = shards[-1] if shards and shards[-1].stat().st_size + len(line) <= 1_000_000 else None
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


def scrape_site(name, cfg, out_dir, max_n, delay):
    fetcher, parser = Fetcher(cfg["base"], delay), get_parser(name)
    paths = source_files(out_dir, name)
    for path in paths:
        repair_jsonl_tail(path)
    latest, done = {}, set()
    for path in paths:
        for row in iter_jsonl(path):
            if isinstance(row, dict) and row.get("number"):
                done.add(row["number"])
                if row.get("url"):
                    latest[row["url"]] = row
    refresh_items = sorted(latest.items(), key=lambda item: (item[1].get("fetched_at") or "", item[0]))
    refreshed = saved = pending = 0
    pending_paths = set()
    print(f"[{name}] nové záznamy: 0 z {max_n}", flush=True)

    def fetch_and_append(url, hint=None, expected_number=None):
        nonlocal pending
        html = fetcher.get(url)
        if not html:
            return None
        match = re.match(cfg["num_re"], urlparse(url).path)
        raw = match.group(1) if match else expected_number
        number, country = normalize(raw or "")
        if not number:
            return None
        parsed = parser.parse_detail(html, hint)
        record = {
            "number": number, "country": country, "category": parsed["category"],
            "category_source": parsed["category_source"], "company": parsed["company"],
            "source": name, "url": url, "title": parsed["title"], "sample": parsed["text"][:400],
            "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        }
        pending_paths.add(append_observation(out_dir, name, record))
        pending += 1
        if pending >= 25:
            commit_checkpoint(pending_paths)
            pending_paths.clear()
            pending = 0
        return html

    for url, old in refresh_items:
        if refreshed >= max_n or fetcher.blocked >= 3:
            break
        if fetch_and_append(url, expected_number=old.get("number")):
            refreshed += 1

    queue, seen, hints = deque(), set(), {}
    for seed in cfg["seeds"]:
        if fetcher.blocked >= 3:
            break
        url = cfg["base"] + seed
        html = fetcher.get(url)
        if not html:
            print(f"[{name}] seed nedostupný: {url}", flush=True)
            continue
        for found_url, (_, hint) in parser.extract_links(html, url, cfg["num_re"]).items():
            if found_url not in seen:
                seen.add(found_url)
                queue.append(found_url)
                hints[found_url] = hint

    while queue and saved < max_n and fetcher.blocked < 3:
        url = queue.popleft()
        match = re.match(cfg["num_re"], urlparse(url).path)
        number, _ = normalize(match.group(1) if match else "")
        if not number or number in done:
            continue
        html = fetch_and_append(url, hints.get(url))
        if not html:
            continue
        done.add(number)
        saved += 1
        print(f"[{saved}/{max_n}] {number}", flush=True)
        for found_url, (_, hint) in parser.extract_links(html, url, cfg["num_re"]).items():
            if found_url not in seen:
                seen.add(found_url)
                queue.append(found_url)
                hints[found_url] = hint

    if pending:
        commit_checkpoint(pending_paths)
    if fetcher.blocked >= 3:
        print(f"[{name}] přerušeno: web opakovaně blokuje požadavky (403/429/503)", flush=True)
    print(f"[{name}] hotovo: aktualizováno {refreshed}, nově nalezeno {saved}")


def lookup_site(name, cfg, out_dir, max_n, delay):
    fetcher, parser = Fetcher(cfg["base"], delay), get_parser(name)
    done = set()
    for path in source_files(out_dir, name):
        done |= load_done(path)
    known = set()
    for other in SITES:
        if other != name:
            for path in source_files(out_dir, other):
                known |= load_done(path)
    saved, attempted, pending_paths = 0, 0, set()
    print(f"[{name}] nové záznamy přes lookup: 0 z {max_n}", flush=True)
    for number in sorted(known - done):
        if attempted >= max_n or fetcher.blocked >= 3:
            break
        attempted += 1
        if cfg.get("lookup_country") == "CZ" and not number.startswith("+420"):
            continue
        national = number[4:] if number.startswith("+420") else number.lstrip("+")
        url = cfg["lookup"].format(national=national)
        html = fetcher.get(url)
        if not html:
            continue
        parsed = parser.parse_detail(html)
        _, country = normalize(number)
        record = {
            "number": number, "country": country, "category": parsed["category"],
            "category_source": parsed["category_source"], "company": parsed["company"],
            "source": name, "url": url, "title": parsed["title"], "sample": parsed["text"][:400],
            "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        }
        pending_paths.add(append_observation(out_dir, name, record))
        saved += 1
        print(f"[lookup {saved}/{max_n}] {number}", flush=True)
        if saved % 25 == 0:
            commit_checkpoint(pending_paths)
            pending_paths.clear()
    if pending_paths:
        commit_checkpoint(pending_paths)
    print(f"[{name}] lookup hotovo: požadavků {attempted}, uloženo {saved}")


def merge(out_dir, ctu_path=None):
    from build_database import build
    build(out_dir, 1_000_000)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sites", nargs="*", default=list(SITES))
    ap.add_argument("--max", type=int, default=200, help="max nových čísel na web")
    ap.add_argument("--delay", type=float, default=2.0)
    ap.add_argument("--out", default="numbersp")
    ap.add_argument("--lookup", action="store_true")
    ap.add_argument("--ctu", default="numbersp/ctu_ranges.csv")
    ap.add_argument("--merge-only", action="store_true")
    args = ap.parse_args()
    unknown = sorted(set(args.sites) - set(SITES))
    if unknown:
        ap.error("Neznámé zdroje: " + ", ".join(unknown))
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    if args.merge_only:
        merge(out_dir, args.ctu)
        return
    for name in args.sites:
        print(f"\n=== PARSER {name}: start ===", flush=True)
        scrape_site(name, SITES[name], out_dir, args.max, args.delay)
        if args.lookup and "lookup" in SITES[name]:
            lookup_site(name, SITES[name], out_dir, args.max, args.delay)
        merge(out_dir, args.ctu)
        print(f"=== PARSER {name}: databáze aktualizována ===\n", flush=True)


if __name__ == "__main__":
    main()
