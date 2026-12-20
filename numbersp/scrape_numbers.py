
#!/usr/bin/env python3
"""Sequential multi-source phone scraper for Termux."""

import argparse
import json
import os
import random
import re
import time
from datetime import datetime, timezone
from collections import deque
from pathlib import Path
from urllib import robotparser
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup

if __package__:
    from .parsers import get as get_parser
    from .parsers.presentation import build_presentation, update_unknown_streak, UNKNOWN_STREAK_LIMIT
else:
    from parsers import get as get_parser
    from parsers.presentation import build_presentation, update_unknown_streak, UNKNOWN_STREAK_LIMIT

try:
    import phonenumbers
except ImportError:
    phonenumbers = None

try:
    from curl_cffi import requests as cffi_requests
except ImportError:
    cffi_requests = None


UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36"
)

# Jednotne HTTP hlavicky pro vsechny zdroje a oba scrapery.
HEADERS = {
    "User-Agent": UA,
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "cs-CZ,cs;q=0.9,en;q=0.7",
    "Upgrade-Insecure-Requests": "1",
    "Cache-Control": "no-cache",
}

SITES = {
    "vyhledatcislo": {
        "base": "https://www.vyhledatcislo.cz",
        "seeds": ["/"],
        "num_re": r"^/cislo/(\+?\d{6,})$",
    },
    "kdovolal": {
        "base": "https://kdo-volal.eu",
        # Sitemap tohoto webu vyjmenovává miliony čísel (22,9 mil. URL ve frontě
        # za 2 hodiny). Fronta se plní jen z odkazů na stránkách a z "nejnovějších".
        "sitemap": False,
        "seeds": [
            "/",
            "/numbers/last",
            "/numbers/",
            "/numbers/comments",
        ],
        "num_re": r"^/numbers/detail/(\+?\d{6,})$",
    },
    "cisloinfo": {
        "base": "https://cislo.info",
        "seeds": ["/"],
        "num_re": r"^/(\d{9})/?$",
    },
    "kdovolal_hledam": {
        "base": "https://kdovolal.hledam.info",
        "seeds": ["/"],
        "num_re": r"^/(\d{9})(?:-[\w-]+)?/?$",
    },
    "kdomivolal": {
        "base": "https://www.kdomivolal.eu",
        "seeds": ["/"],
        "num_re": r"^/(\d{6,16})$",
    },
    "muzutozvednout": {
        "base": "https://www.muzutozvednout.cz",
        "seeds": ["/"],
        "num_re": r"^/telefonni-cislo/(\d{6,})/?$",
        "lookup": "https://www.muzutozvednout.cz/telefonni-cislo/{national}",
        "lookup_country": "CZ",
    },
    "najdicislo": {
        "base": "https://najdicislo.cz",
        "seeds": ["/", "/nejnebezpecnejsi-telefonni-cisla/"],
        "num_re": r"^/telefon/(\+?\d{6,16})/?$",
        # WordPress REST API: seznam všech detailů (typ příspěvku "telefon").
        "wp_api": "/wp-json/wp/v2/telefon",
    },
    "tellows": {
        "base": "https://www.tellows.cz",
        "seeds": [],
        "num_re": r"^/num/(\+?\d{6,16})/?$",
        "lookup": "https://www.tellows.cz/num/{national}",
        "lookup_country": "CZ",
        "lookup_only": True,
    },
}

# Candidate sources are deliberately excluded from unattended defaults until
# robots.txt, terms, and a small live test have been verified. Tellows is
# lookup-only and can be run explicitly with --sites tellows.
DEFAULT_SITES = (
    "vyhledatcislo", "kdovolal", "cisloinfo",
    "kdovolal_hledam", "muzutozvednout",
)

PREFIX_COUNTRY = {
    "420": "CZ", "421": "SK", "48": "PL",
    "49": "DE", "43": "AT", "44": "GB",
    "39": "IT", "33": "FR", "34": "ES",
    "36": "HU", "380": "UA", "389": "MK",
    "30": "GR", "1": "US", "7": "RU",
    "31": "NL", "32": "BE", "41": "CH",
    "40": "RO", "359": "BG",
}


def progress(message):
    print(message, flush=True)


def live_line(message):
    print("\r" + message + " " * 10, end="", flush=True)


def finish_line():
    print(flush=True)


def normalize(raw):
    """Normalize a phone number to E.164 and reject impossible numbers.

    In particular, Czech numbers must have country code 420 followed by
    exactly nine national digits. A malformed source URL such as
    +420420734267331 must never enter the database as a phone number.
    """
    raw = str(raw or "").strip()
    plus = raw.startswith("+")
    digits = re.sub(r"\D", "", raw)

    if digits.startswith("00"):
        digits = digits[2:]
    elif not plus and len(digits) == 9:
        digits = "420" + digits

    # E.164 allows at most 15 digits. Czech and Slovak national
    # numbers are exactly nine digits after their country calling code.
    # Enforce this independently of libphonenumber's possible-number result.
    if not 6 <= len(digits) <= 15:
        return None, None
    if digits.startswith(("420", "421")) and len(digits) != 12:
        return None, None

    number = "+" + digits
    country = None

    if phonenumbers:
        try:
            parsed = phonenumbers.parse(number, None)
            if not phonenumbers.is_possible_number(parsed):
                return None, None
            country = phonenumbers.region_code_for_number(parsed)
        except (phonenumbers.NumberParseException, ValueError):
            return None, None
    else:
        # Fallback for environments where the optional library is absent.
        # Czech and Slovak national numbers have nine digits.
        if digits.startswith(("420", "421")) and len(digits) != 12:
            return None, None

    if not country:
        for n in (3, 2, 1):
            if digits[:n] in PREFIX_COUNTRY:
                country = PREFIX_COUNTRY[digits[:n]]
                break

    return number, country


class Fetcher:

    def __init__(self, base, delay):
        self.delay = delay
        self.base = base

        if cffi_requests:
            self.session = cffi_requests.Session(
                impersonate="chrome131"
            )
            self.session.headers.update(HEADERS)
            self.engine = "curl_cffi"
        else:
            self.session = requests.Session()
            self.session.headers.update(HEADERS)
            self.engine = "requests"

        progress(f"Připojuji se na {base}")
        progress(f"Použitý engine: {self.engine}")

        self.rp = robotparser.RobotFileParser()
        self.robots_status = "not_checked"

        try:
            time.sleep(self.delay + random.random())
            response = self.session.get(
                base + "/robots.txt",
                timeout=10,
            )

            if response.status_code == 200:
                self.rp.set_url(base + "/robots.txt")
                self.rp.parse(response.text.splitlines())
                self.robots_status = "loaded"
            else:
                self.rp = None
                self.robots_status = f"http_{response.status_code}"

        except Exception:
            self.rp = None
            self.robots_status = "request_error"

        self.blocked = 0

    def get(self, url):

        if self.rp is not None:
            if not self.rp.can_fetch(UA, url):
                progress(f"Robots zakazuje přístup: {url}")
                return None

        for attempt in range(2):

            time.sleep(self.delay + random.random())

            try:
                response = self.session.get(
                    url,
                    timeout=20,
                )
            except Exception as exc:
                progress(
                    f"Chyba připojení: {type(exc).__name__}"
                )
                if attempt == 0:
                    time.sleep(3)
                    continue
                return None

            if response.status_code == 200:
                self.blocked = 0
                return response.text

            if response.status_code == 403:
                self.blocked += 1
                progress(f"HTTP 403: {url}")
                return None

            if response.status_code == 429:
                self.blocked = 3
                retry = response.headers.get("Retry-After")
                progress(
                    f"HTTP 429 – zdroj pozastaven"
                    + (f", Retry-After={retry}" if retry else "")
                )
                return None

            if response.status_code == 503 and attempt == 0:
                retry = response.headers.get("Retry-After")
                try:
                    wait = min(30, max(0, int(retry))) if retry else 5
                except ValueError:
                    wait = 5
                time.sleep(wait)
                continue

            progress(f"HTTP {response.status_code}: {url}")
            return None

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

    with path.open(
        "r",
        encoding="utf-8",
        errors="replace",
    ) as fh:

        for line_no, line in enumerate(fh, 1):
            if line.strip():
                try:
                    yield json.loads(line)
                except json.JSONDecodeError:
                    progress(
                        f"[WARN] {path}:{line_no}: neplatný JSON"
                    )


def source_files(out_dir, name):

    legacy = out_dir / f"{name}.jsonl"
    files = [legacy] if legacy.is_file() else []

    files.extend(
        sorted(
            (
                out_dir / "source-data" / name
            ).glob("*/*/*/observations-*.jsonl")
        )
    )

    return files


def load_done(path):

    repair_jsonl_tail(path)

    return {
        r["number"]
        for r in iter_jsonl(path)
        if isinstance(r, dict) and r.get("number")
    }


def append_observation(out_dir, name, record):

    from build_database import partition

    iso, first, second = partition(
        record["number"],
        record.get("country"),
    )

    directory = (
        out_dir / "source-data" / name
        / iso / first / second
    )

    directory.mkdir(parents=True, exist_ok=True)

    shards = sorted(
        directory.glob("observations-*.jsonl")
    )

    line = (
        json.dumps(
            record,
            ensure_ascii=False,
            separators=(",", ":"),
        ) + "\n"
    ).encode("utf-8")

    target = (
        shards[-1]
        if shards and shards[-1].stat().st_size + len(line) <= 1_000_000
        else None
    )

    if target is None:

        index = 1

        if shards:
            match = re.search(
                r"-(\d+)\.jsonl$",
                shards[-1].name,
            )
            index = (
                int(match.group(1)) + 1
                if match
                else len(shards) + 1
            )

        target = directory / f"observations-{index:05d}.jsonl"

    with target.open("ab") as fh:
        fh.write(line)
        fh.flush()
        os.fsync(fh.fileno())

    return target


def commit_checkpoint(paths):
    return


def scrape_site(name, cfg, out_dir, max_n, delay):

    progress("")
    progress("================================")
    progress(f"ZDROJ: {name}")
    progress("================================")

    fetcher = Fetcher(cfg["base"], delay)
    parser = get_parser(name)

    paths = source_files(out_dir, name)

    for path in paths:
        repair_jsonl_tail(path)

    latest = {}
    done = set()

    for path in paths:
        for row in iter_jsonl(path):

            if isinstance(row, dict) and row.get("number"):

                done.add(row["number"])

                if row.get("url"):
                    latest[row["url"]] = row

    refresh_items = sorted(
        latest.items(),
        key=lambda item: (
            item[1].get("fetched_at") or "",
            item[0],
        ),
    )

    refreshed = 0
    saved = 0
    pending = 0
    pending_paths = set()
    unknown_streak = 0
    last_presentation = None

    found_numbers = set()

    def show_found():
        count = f"{len(found_numbers):,}".replace(",", " ")
        live_line(f"Nalezeno celkem: {count}")

    def register_links(links):

        for found_url in links:

            match = re.match(
                cfg["num_re"],
                urlparse(found_url).path,
            )

            if not match:
                continue

            number, _ = normalize(match.group(1))

            if number:
                found_numbers.add(number)

        show_found()

    show_found()

    def fetch_and_append(
        url,
        hint=None,
        expected_number=None,
    ):

        nonlocal pending, last_presentation

        html = fetcher.get(url)

        if not html:
            return None

        match = re.match(
            cfg["num_re"],
            urlparse(url).path,
        )

        raw = (
            match.group(1)
            if match
            else expected_number
        )

        number, country = normalize(raw or "")

        if not number:
            return None

        parsed = parser.parse_detail(html, hint)
        source_data = parsed.get("source_data") or {}
        presentation = build_presentation(
            parsed.get("category"), parsed.get("company"), parsed.get("source_label"),
            parsed.get("category_source"), source_data,
        )
        last_presentation = presentation

        record = {
            "number": number,
            "country": country,
            "category": parsed["category"],
            "source_label": parsed.get("source_label") or "",
            "category_source": parsed["category_source"],
            "company": parsed["company"],
            "source": name,
            "url": url,
            "title": parsed["title"],
            "sample": parsed["text"][:400],
            "source_data": source_data,
            "presentation": presentation,
            "fetched_at": datetime.now(
                timezone.utc
            ).isoformat(timespec="seconds"),
        }

        pending_paths.add(
            append_observation(
                out_dir,
                name,
                record,
            )
        )

        pending += 1

        if pending >= 25:
            commit_checkpoint(pending_paths)
            pending_paths.clear()
            pending = 0

        return html

    # Obnova již známých záznamů

    for url, old in refresh_items:

        if refreshed >= max_n or fetcher.blocked >= 3:
            break

        if fetch_and_append(
            url,
            expected_number=old.get("number"),
        ):
            refreshed += 1

    # Vyhledávání nových čísel

    queue = deque()
    seen = set()
    hints = {}

    for seed in cfg["seeds"]:

        if fetcher.blocked >= 3:
            break

        url = cfg["base"] + seed

        progress(f"Vyhledávám: {url}")

        html = fetcher.get(url)

        if not html:
            progress(f"Stránka nedostupná: {url}")
            continue

        links = parser.extract_links(
            html,
            url,
            cfg["num_re"],
        )

        register_links(links)

        for found_url, (_, hint) in links.items():

            if found_url not in seen:
                seen.add(found_url)
                queue.append(found_url)
                hints[found_url] = hint

    while (
        queue
        and saved < max_n
        and fetcher.blocked < 3
    ):

        url = queue.popleft()

        match = re.match(
            cfg["num_re"],
            urlparse(url).path,
        )

        number, _ = normalize(
            match.group(1) if match else ""
        )

        if not number or number in done:
            continue

        html = fetch_and_append(
            url,
            hints.get(url),
        )

        if not html:
            continue

        done.add(number)
        saved += 1
        unknown_streak = update_unknown_streak(unknown_streak, last_presentation)
        if unknown_streak >= UNKNOWN_STREAK_LIMIT:
            progress(f"[{name}] STOP: {UNKNOWN_STREAK_LIMIT} po sobě jdoucích čísel bez použitelných údajů; pokračuji dalším zdrojem.")
            break

        links = parser.extract_links(
            html,
            url,
            cfg["num_re"],
        )

        register_links(links)

        for found_url, (_, hint) in links.items():

            if found_url not in seen:
                seen.add(found_url)
                queue.append(found_url)
                hints[found_url] = hint

    if pending:
        commit_checkpoint(pending_paths)

    finish_line()

    if fetcher.blocked >= 3:
        progress(
            f"[{name}] Zdroj přerušil požadavky "
            "kvůli blokování."
        )

    progress(f"[{name}] Vyhledávání dokončeno.")
    progress(f"Nalezeno celkem: {len(found_numbers)}")
    progress(f"Nových záznamů: {saved}")
    progress(f"Aktualizováno: {refreshed}")


def lookup_site(name, cfg, out_dir, max_n, delay):

    fetcher = Fetcher(cfg["base"], delay)
    parser = get_parser(name)

    done = set()

    for path in source_files(out_dir, name):
        done |= load_done(path)

    known = set()

    for other in SITES:

        if other != name:

            for path in source_files(out_dir, other):
                known |= load_done(path)

    saved = 0
    attempted = 0
    pending_paths = set()
    unknown_streak = 0

    for number in sorted(known - done):

        if attempted >= max_n or fetcher.blocked >= 3:
            break

        attempted += 1

        if (
            cfg.get("lookup_country") == "CZ"
            and not number.startswith("+420")
        ):
            continue

        national = (
            number[4:]
            if number.startswith("+420")
            else number.lstrip("+")
        )

        url = cfg["lookup"].format(
            national=national
        )

        html = fetcher.get(url)

        if not html:
            continue

        parsed = parser.parse_detail(html)
        _, country = normalize(number)
        source_data = parsed.get("source_data") or {}
        presentation = build_presentation(
            parsed.get("category"), parsed.get("company"), parsed.get("source_label"),
            parsed.get("category_source"), source_data,
        )

        record = {
            "number": number,
            "country": country,
            "category": parsed["category"],
            "category_source": parsed["category_source"],
            "company": parsed["company"],
            "source": name,
            "url": url,
            "title": parsed["title"],
            "sample": parsed["text"][:400],
            "source_data": source_data,
            "presentation": presentation,
            "fetched_at": datetime.now(
                timezone.utc
            ).isoformat(timespec="seconds"),
        }

        pending_paths.add(
            append_observation(
                out_dir,
                name,
                record,
            )
        )

        saved += 1
        unknown_streak = update_unknown_streak(unknown_streak, presentation)
        if unknown_streak >= UNKNOWN_STREAK_LIMIT:
            progress(f"[{name}] STOP: {UNKNOWN_STREAK_LIMIT} po sobě jdoucích čísel bez použitelných údajů.")
            break

        if saved % 25 == 0:
            commit_checkpoint(pending_paths)
            pending_paths.clear()

    if pending_paths:
        commit_checkpoint(pending_paths)

    progress(
        f"[{name}] Lookup dokončen. "
        f"Požadavků: {attempted}, uloženo: {saved}"
    )


def merge(out_dir, ctu_path=None):

    from build_database import build

    progress("")
    progress("Převádím do DB...")

    build(out_dir, 1_000_000)

    progress("Převod do DB dokončen: 100 %")


def main():

    ap = argparse.ArgumentParser()

    ap.add_argument(
        "--sites",
        nargs="*",
        default=list(DEFAULT_SITES),
    )

    ap.add_argument(
        "--max",
        type=int,
        default=200,
        help="Maximální počet nových čísel na web",
    )

    ap.add_argument(
        "--delay",
        type=float,
        default=3.0,
    )

    ap.add_argument(
        "--out",
        default="numbersp",
    )

    ap.add_argument(
        "--lookup",
        action="store_true",
    )

    ap.add_argument(
        "--ctu",
        default="numbersp/ctu_ranges.csv",
    )

    ap.add_argument(
        "--merge-only",
        action="store_true",
    )

    args = ap.parse_args()

    unknown = sorted(
        set(args.sites) - set(SITES)
    )

    if unknown:
        ap.error(
            "Neznámé zdroje: " + ", ".join(unknown)
        )

    out_dir = Path(args.out)
    out_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    if args.merge_only:
        merge(out_dir, args.ctu)
        return

    progress("================================")
    progress("       NUMBERSP DOWNLOADER")
    progress("================================")

    for index, name in enumerate(args.sites, 1):

        progress("")
        progress(
            f"ZDROJ {index}/{len(args.sites)}: {name}"
        )

        scrape_site(
            name,
            SITES[name],
            out_dir,
            args.max,
            args.delay,
        )

        if args.lookup and "lookup" in SITES[name]:

            lookup_site(
                name,
                SITES[name],
                out_dir,
                args.max,
                args.delay,
            )

        merge(
            out_dir,
            args.ctu,
        )

        progress(
            f"Databáze aktualizována po zdroji {name}"
        )

    progress("")
    progress("================================")
    progress("VŠECHNY ZDROJE DOKONČENY")
    progress("================================")


if __name__ == "__main__":
    main()
