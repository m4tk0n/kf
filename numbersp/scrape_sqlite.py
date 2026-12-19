#!/usr/bin/env python3
"""NUMBERSP - resumable SQLite phone scraper.

Bezpečné pro více souběžných session (každá jiný zdroj) do jedné databáze:
  * WAL + synchronous=FULL, každý záznam = jedna krátká transakce BEGIN IMMEDIATE
  * opakování při "database is locked"
  * zámek na zdroj (stejný zdroj nejde spustit dvakrát)
  * atomické počítadlo stavu
  * při HTTP 429/503 automaticky čeká podle Retry-After a pokračuje
  * fronta a již uložená data zůstávají zachována
"""

import argparse
import email.utils
import fcntl
import html as html_lib
import json
import random
import re
import signal
import sqlite3
import time
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse, unquote, urljoin
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup

try:
    from curl_cffi import requests as cffi_requests
except ImportError:
    cffi_requests = None

from scrape_numbers import SITES, DEFAULT_SITES, normalize, UA, HEADERS
from parsers import get as get_parser
from parsers.presentation import build_presentation, normalize_category, update_unknown_streak

DEFAULT_DB = "~/numbersp/numbers.db"
DEFAULT_DELAY = 3.0  # společná prodleva pro každý HTTP požadavek všech zdrojů
BUSY_TIMEOUT = 60
CATEGORIES = ("scam", "spam", "safe", "neutral", "unknown")


# ---------------------------------------------------------------- pomocné

def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def timestamp():
    return datetime.now(timezone.utc).timestamp()


def retry_timestamp(value):
    """Převede Retry-After (sekundy nebo HTTP datum) na Unix timestamp."""
    if not value:
        return timestamp() + 60
    try:
        return timestamp() + max(0, int(value))
    except (ValueError, TypeError):
        pass
    try:
        dt = email.utils.parsedate_to_datetime(value)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return max(timestamp(), dt.timestamp())
    except Exception:
        return timestamp() + 60


def retry_delay(value, failures):
    """Retry-After má přednost, ale jedna pauza nikdy nepřesáhne 3600 s."""
    if value:
        return min(3600, max(1, int(retry_timestamp(value) - timestamp())))
    return min(3600, 60 * (2 ** min(max(failures - 1, 0), 6)))


def retry_locked(fn, *args, tries=8, **kwargs):
    """Zopakuje operaci, když je databáze zrovna zamčená jiným procesem."""
    for i in range(tries):
        try:
            return fn(*args, **kwargs)
        except sqlite3.OperationalError as exc:
            text = str(exc).lower()
            if "locked" not in text and "busy" not in text:
                raise
            if i == tries - 1:
                raise
            time.sleep(min(30, 0.5 * 2 ** i) + random.random())


@contextmanager
def write_tx(db):
    """Krátká zapisovací transakce (celá, nebo žádná)."""
    db.execute("BEGIN IMMEDIATE")
    try:
        yield
        db.execute("COMMIT")
    except BaseException:
        if db.in_transaction:
            db.execute("ROLLBACK")
        raise


# ---------------------------------------------------------------- databáze

SCHEMA = """
CREATE TABLE IF NOT EXISTS phones (
    number TEXT PRIMARY KEY,
    country TEXT NOT NULL DEFAULT '',
    company TEXT NOT NULL DEFAULT '',
    updated_at TEXT NOT NULL DEFAULT ''
) WITHOUT ROWID;

CREATE TABLE IF NOT EXISTS votes (
    number TEXT NOT NULL REFERENCES phones(number) ON DELETE CASCADE,
    source TEXT NOT NULL,
    category TEXT NOT NULL CHECK(
        category IN ('scam','spam','safe','neutral','unknown')
    ),
    fetched_at TEXT NOT NULL DEFAULT '',
    PRIMARY KEY(number,source)
) WITHOUT ROWID;

CREATE TABLE IF NOT EXISTS source_records (
    source TEXT NOT NULL,
    number TEXT NOT NULL REFERENCES phones(number) ON DELETE CASCADE,
    fetched_at TEXT NOT NULL DEFAULT '',
    source_category TEXT NOT NULL DEFAULT 'unknown',
    source_label TEXT NOT NULL DEFAULT '',
    category_source TEXT NOT NULL DEFAULT '',
    company TEXT NOT NULL DEFAULT '',
    source_url TEXT NOT NULL DEFAULT '',
    source_data_json TEXT NOT NULL DEFAULT '{}',
    presentation_status TEXT NOT NULL DEFAULT 'uncertain',
    presentation_label TEXT NOT NULL DEFAULT 'Nelze určit',
    presentation_json TEXT NOT NULL DEFAULT '{}',
    raw_json TEXT NOT NULL,
    PRIMARY KEY(source,number)
) WITHOUT ROWID;

CREATE TABLE IF NOT EXISTS sources (
    source TEXT PRIMARY KEY,
    path TEXT NOT NULL DEFAULT '',
    file_size INTEGER NOT NULL DEFAULT 0,
    sha256 TEXT NOT NULL DEFAULT '',
    records_seen INTEGER NOT NULL DEFAULT 0,
    records_imported INTEGER NOT NULL DEFAULT 0,
    imported_at TEXT NOT NULL DEFAULT ''
) WITHOUT ROWID;

CREATE TABLE IF NOT EXISTS ctu_ranges (
    id INTEGER PRIMARY KEY,
    start TEXT NOT NULL,
    end TEXT NOT NULL,
    operator TEXT NOT NULL DEFAULT '',
    valid_from TEXT NOT NULL DEFAULT '',
    valid_to TEXT NOT NULL DEFAULT '',
    country TEXT NOT NULL DEFAULT 'CZ',
    prefix2 TEXT NOT NULL,
    UNIQUE(start,end,operator,valid_from,valid_to)
);

CREATE TABLE IF NOT EXISTS scrape_queue (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source TEXT NOT NULL,
    url TEXT NOT NULL,
    hint TEXT,
    status TEXT NOT NULL DEFAULT 'pending',
    attempts INTEGER NOT NULL DEFAULT 0,
    last_error TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL,
    finished_at TEXT NOT NULL DEFAULT '',
    UNIQUE(source,url)
);

CREATE INDEX IF NOT EXISTS idx_queue_work
ON scrape_queue(source,status,id);

CREATE INDEX IF NOT EXISTS idx_queue_pick
ON scrape_queue(source,status,attempts,id);

CREATE TABLE IF NOT EXISTS source_cursor (
    source TEXT PRIMARY KEY,
    value TEXT NOT NULL DEFAULT ''
) WITHOUT ROWID;

CREATE TABLE IF NOT EXISTS scrape_state (
    source TEXT PRIMARY KEY,
    paused_until REAL NOT NULL DEFAULT 0,
    last_status INTEGER NOT NULL DEFAULT 0,
    last_error TEXT NOT NULL DEFAULT '',
    records_seen INTEGER NOT NULL DEFAULT 0,
    records_imported INTEGER NOT NULL DEFAULT 0,
    updated_at TEXT NOT NULL DEFAULT ''
) WITHOUT ROWID;
"""


def open_db(path):
    path = Path(path).expanduser().resolve()
    text = str(path)
    if "/storage/shared" in text or text.startswith(("/sdcard", "/storage/emulated")):
        raise SystemExit(
            "DB nesmí ležet na sdíleném úložišti (sdcard) - SQLite WAL tam "
            "nefunguje spolehlivě. Použij např. ~/numbersp/numbers.db"
        )
    path.parent.mkdir(parents=True, exist_ok=True)

    db = sqlite3.connect(str(path), timeout=BUSY_TIMEOUT, isolation_level=None)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA busy_timeout=60000")
    db.execute("PRAGMA foreign_keys=ON")
    mode = retry_locked(lambda: db.execute("PRAGMA journal_mode=WAL").fetchone()[0])
    if str(mode).lower() != "wal":
        raise SystemExit(f"SQLite nepřepnul do WAL (režim: {mode}). Přesuň DB do ~/numbersp/")
    db.execute("PRAGMA synchronous=FULL")
    db.execute("PRAGMA wal_autocheckpoint=1000")
    retry_locked(db.executescript, SCHEMA)
    ensure_source_record_columns(db)
    migrate_neutral_records(db)
    return db


def ensure_source_record_columns(db):
    """Add queryable source fields to existing databases without losing raw JSON."""
    existing = {row["name"] for row in db.execute("PRAGMA table_info(source_records)")}
    additions = {
        "source_category": "TEXT NOT NULL DEFAULT 'unknown'",
        "source_label": "TEXT NOT NULL DEFAULT ''",
        "category_source": "TEXT NOT NULL DEFAULT ''",
        "company": "TEXT NOT NULL DEFAULT ''",
        "source_url": "TEXT NOT NULL DEFAULT ''",
        "source_data_json": "TEXT NOT NULL DEFAULT '{}'",
        "presentation_status": "TEXT NOT NULL DEFAULT 'uncertain'",
        "presentation_label": "TEXT NOT NULL DEFAULT 'Nelze určit'",
        "presentation_json": "TEXT NOT NULL DEFAULT '{}'",
    }
    added_columns = []
    for column, declaration in additions.items():
        if column not in existing:
            db.execute(f"ALTER TABLE source_records ADD COLUMN {column} {declaration}")
            added_columns.append(column)

    # Backfill structured fields once when upgrading an existing database.
    # raw_json remains untouched and is still the authoritative full snapshot.
    if added_columns:
        with write_tx(db):
            rows = db.execute(
                "SELECT source,number,raw_json FROM source_records"
            ).fetchall()
            for row in rows:
                try:
                    record = json.loads(row["raw_json"])
                except (TypeError, json.JSONDecodeError):
                    continue
                if not isinstance(record, dict):
                    continue
                source_data = record.get("source_data")
                if not isinstance(source_data, dict):
                    source_data = {}
                presentation = build_presentation(
                    record.get("category"), record.get("company"),
                    record.get("source_label"), record.get("category_source"), source_data,
                )
                db.execute("""
                    UPDATE source_records SET
                        source_category=?,
                        source_label=?,
                        category_source=?,
                        company=CASE WHEN ?<>'' THEN ? ELSE company END,
                        source_url=?,
                        source_data_json=?,
                        presentation_status=?, presentation_label=?, presentation_json=?
                    WHERE source=? AND number=?
                """, (
                    record.get("category") or "unknown",
                    record.get("source_label") or "",
                    record.get("category_source") or "",
                    record.get("company") or "",
                    record.get("company") or "",
                    record.get("url") or record.get("source_url") or "",
                    json.dumps(source_data, ensure_ascii=False, separators=(",", ":")),
                    presentation.get("status", "uncertain"), presentation.get("label", "Nelze určit"),
                    json.dumps(presentation, ensure_ascii=False, separators=(",", ":")),
                    row["source"], row["number"],
                ))

    db.execute("""
        CREATE INDEX IF NOT EXISTS idx_source_records_source_category
        ON source_records(source,source_category,number)
    """)



def migrate_neutral_records(db):
    """Convert legacy neutral votes and labels without changing raw source snapshots."""
    with write_tx(db):
        db.execute("UPDATE votes SET category='unknown' WHERE category='neutral'")
        rows = db.execute("""
            SELECT source,number,source_category,source_label,category_source,
                   company,source_data_json
            FROM source_records
            WHERE source_category='neutral'
               OR (presentation_status<>'classified' AND presentation_label<>'Nelze určit')
        """).fetchall()
        for row in rows:
            try:
                source_data = json.loads(row["source_data_json"] or "{}")
            except (TypeError, json.JSONDecodeError):
                source_data = {}
            presentation = build_presentation(
                "unknown" if row["source_category"] == "neutral" else row["source_category"],
                row["company"], row["source_label"], row["category_source"], source_data,
            )
            db.execute("""
                UPDATE source_records
                SET source_category=CASE WHEN source_category='neutral' THEN 'unknown'
                                         ELSE source_category END,
                    presentation_status=?, presentation_label=?, presentation_json=?
                WHERE source=? AND number=?
            """, (
                presentation["status"], presentation["label"],
                json.dumps(presentation, ensure_ascii=False, separators=(",", ":")),
                row["source"], row["number"],
            ))

def lock_source(db_path, name):
    """Jeden běh na zdroj. Vrací otevřený soubor - držet po celou dobu běhu."""
    lock_path = Path(db_path).expanduser().resolve().with_name(f".lock-{name}")
    handle = open(lock_path, "w")
    try:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        raise SystemExit(f"Zdroj {name} už běží v jiné session.")
    return handle


def count_numbers(db):
    return db.execute("SELECT COUNT(*) FROM phones").fetchone()[0]


def should_store_record(db, record, selected_categories=None):
    """Apply optional category filters only to database writes.

    Unknown observations may enrich an existing phone, but must never create
    a new phone row. With no category flags, preserve the legacy behavior.
    """
    if selected_categories is None:
        return True
    category = normalize_category(record.get("category") or "unknown")
    if category not in selected_categories:
        return False
    if category == "unknown":
        exists = db.execute(
            "SELECT 1 FROM phones WHERE number=?", (record["number"],)
        ).fetchone()
        return exists is not None
    return True


def save_record(db, record):
    """Atomicky uloží jedno pozorování. Vrací True, pokud je (source,number) nové."""
    number = record["number"]
    source = record["source"]
    fetched = record["fetched_at"]

    source_category = record.get("source_category") or record.get("category") or "unknown"
    category = normalize_category(record.get("category") or source_category)
    record["source_category"] = source_category
    record["category"] = category
    source_data = record.get("source_data")
    if not isinstance(source_data, dict):
        source_data = {}
    presentation = build_presentation(
        category, record.get("company"), record.get("source_label"),
        record.get("category_source"), source_data,
    )
    record["presentation"] = presentation

    with write_tx(db):
        known = db.execute(
            "SELECT 1 FROM source_records WHERE source=? AND number=?",
            (source, number),
        ).fetchone()
        old_row = db.execute(
            "SELECT category FROM votes WHERE number=? AND source=?",
            (number, source),
        ).fetchone()
        record["_old_category"] = old_row[0] if old_row else None

        db.execute("""
            INSERT INTO phones(number,country,company,updated_at)
            VALUES(?,?,?,?)
            ON CONFLICT(number) DO UPDATE SET
                country=CASE WHEN excluded.country<>'' THEN excluded.country ELSE phones.country END,
                company=CASE WHEN phones.company='' AND excluded.company<>'' THEN excluded.company ELSE phones.company END,
                updated_at=MAX(phones.updated_at, excluded.updated_at)
        """, (number, record.get("country") or "", record.get("company") or "", fetched))

        # A source's latest snapshot replaces that source's previous vote,
        # including an explicit "unknown". Otherwise stale old classifications
        # would remain active indefinitely after a source removes its verdict.
        db.execute("""
            INSERT INTO votes(number,source,category,fetched_at)
            VALUES(?,?,?,?)
            ON CONFLICT(number,source) DO UPDATE SET
                category=excluded.category,
                fetched_at=excluded.fetched_at
        """, (number, source, category, fetched))

        source_data = record.get("source_data")
        if not isinstance(source_data, dict):
            source_data = {}
        stored_record = {key: value for key, value in record.items()
                         if not key.startswith("_")}
        db.execute("""
            INSERT INTO source_records(
                source,number,fetched_at,source_category,source_label,category_source,
                company,source_url,source_data_json,presentation_status,
                presentation_label,presentation_json,raw_json
            )
            VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)
            ON CONFLICT(source,number) DO UPDATE SET
                fetched_at=excluded.fetched_at,
                source_category=excluded.source_category,
                source_label=excluded.source_label,
                category_source=excluded.category_source,
                company=CASE WHEN excluded.company<>'' THEN excluded.company
                             ELSE source_records.company END,
                source_url=excluded.source_url,
                source_data_json=excluded.source_data_json,
                presentation_status=excluded.presentation_status,
                presentation_label=excluded.presentation_label,
                presentation_json=excluded.presentation_json,
                raw_json=excluded.raw_json
        """, (
            source, number, fetched, category,
            record.get("source_label") or "",
            record.get("category_source") or "",
            record.get("company") or "", record.get("url") or "",
            json.dumps(source_data, ensure_ascii=False, separators=(",", ":")),
            presentation.get("status", "uncertain"),
            presentation.get("label", "Nelze určit"),
            json.dumps(presentation, ensure_ascii=False, separators=(",", ":")),
            json.dumps(stored_record, ensure_ascii=False, separators=(",", ":")),
        ))

    return known is None


def add_urls(db, source, items):
    """Insert queue URLs, excluding detail links with impossible phone numbers."""
    if not items:
        return 0
    pattern = SITES.get(source, {}).get("num_re")
    valid_items = []
    for url, hint in items:
        if pattern:
            match = re.match(pattern, unquote(urlparse(url).path))
            if match and not normalize(match.group(1))[0]:
                continue
        valid_items.append((url, hint))
    if not valid_items:
        return 0

    stamp = now()
    added = 0
    for start in range(0, len(valid_items), 500):
        chunk = valid_items[start:start + 500]
        with write_tx(db):
            before = db.total_changes
            db.executemany(
                "INSERT OR IGNORE INTO scrape_queue(source,url,hint,created_at) VALUES(?,?,?,?)",
                [(source, url, hint, stamp) for url, hint in chunk],
            )
            added += db.total_changes - before
    return added


def skip_invalid_detail_queue(db, source):
    """Quarantine malformed detail URLs already present in the persistent queue.

    Seed and listing URLs are retained. Invalid detail URLs are marked skipped
    with an explicit reason; their history is not deleted.
    """
    pattern = SITES.get(source, {}).get("num_re")
    if not pattern:
        return 0
    rows = db.execute(
        "SELECT id,url FROM scrape_queue WHERE source=? AND status='pending'",
        (source,),
    ).fetchall()
    invalid_ids = []
    for row in rows:
        match = re.match(pattern, unquote(urlparse(row["url"]).path))
        if match and not normalize(match.group(1))[0]:
            invalid_ids.append(row["id"])
    if not invalid_ids:
        return 0
    stamp = now()
    changed = 0
    for start in range(0, len(invalid_ids), 500):
        chunk = invalid_ids[start:start + 500]
        marks = ",".join("?" * len(chunk))
        with write_tx(db):
            cur = db.execute(
                f"UPDATE scrape_queue SET status='skipped',last_error='invalid_phone_number',"
                f"finished_at=? WHERE source=? AND status='pending' AND id IN ({marks})",
                [stamp, source] + chunk,
            )
            changed += cur.rowcount
    return changed


def refresh_known_urls(db, source, pattern, max_age_days=7):
    """Obnoví seznamové stránky při každém běhu a detaily nejvýše jednou za max_age_days dní
    (0 = znovu zkontrolovat všechny detaily)."""
    cutoff = datetime.fromtimestamp(
        timestamp() - max_age_days * 86400 + (5 if max_age_days <= 0 else 0), timezone.utc
    ).isoformat(timespec="seconds")

    rows = db.execute(
        """SELECT id, url, finished_at, status, last_error
           FROM scrape_queue
           WHERE source=? AND status IN ('done','skipped','failed')
           ORDER BY id""",
        (source,),
    ).fetchall()

    ids = []
    force_all = max_age_days <= 0
    for row in rows:
        finished = row["finished_at"] or ""
        old_enough = not finished or finished <= cutoff
        # --recheck is an explicit full refresh: retry every previously
        # completed/skipped/failed detail, not just rows marked "done".
        # This is important for Tellows, where older parser versions may have
        # marked pages skipped before their available metadata was saved.
        if force_all and row["status"] in ("done", "skipped", "failed"):
            ids.append(row["id"])
            continue
        retry_empty_tellows = (
            source == "tellows"
            and row["status"] == "skipped"
            and row["last_error"] == "tellows_no_reviews"
        )
        if retry_empty_tellows or (old_enough and row["status"] == "done"):
            ids.append(row["id"])

    refreshed = 0
    for start_idx in range(0, len(ids), 500):
        chunk = ids[start_idx:start_idx + 500]
        marks = ",".join("?" * len(chunk))
        with write_tx(db):
            cur = db.execute(
                f"""UPDATE scrape_queue
                    SET status='pending', attempts=0, last_error='', finished_at=''
                    WHERE source=? AND status IN ('done','skipped','failed') AND id IN ({marks})""",
                [source] + chunk,
            )
            refreshed += cur.rowcount
    return refreshed


def set_state(db, source, **values):
    """Atomický UPSERT jen zadaných sloupců."""
    allowed = {"paused_until", "last_status", "last_error",
               "records_seen", "records_imported"}
    cols = [c for c in values if c in allowed]
    if len(cols) != len(values):
        raise ValueError("Neznámý sloupec stavu")
    names = ",".join(["source"] + cols + ["updated_at"])
    marks = ",".join("?" * (len(cols) + 2))
    update = ",".join(f"{c}=excluded.{c}" for c in cols + ["updated_at"])
    db.execute(
        f"INSERT INTO scrape_state({names}) VALUES({marks}) "
        f"ON CONFLICT(source) DO UPDATE SET {update}",
        [source] + [values[c] for c in cols] + [now()],
    )


def bump_state(db, source):
    db.execute("""
        INSERT INTO scrape_state(source,records_seen,records_imported,last_status,last_error,updated_at)
        VALUES(?,1,1,200,'',?)
        ON CONFLICT(source) DO UPDATE SET
            records_seen=records_seen+1,
            records_imported=records_imported+1,
            last_status=200,
            last_error='',
            updated_at=excluded.updated_at
    """, (source, now()))


def update_source(db, source):
    total = db.execute(
        "SELECT COUNT(*) FROM source_records WHERE source=?", (source,)
    ).fetchone()[0]
    db.execute("""
        INSERT INTO sources(source,path,records_seen,records_imported,imported_at)
        VALUES(?,?,?,?,?)
        ON CONFLICT(source) DO UPDATE SET
            records_seen=excluded.records_seen,
            records_imported=excluded.records_imported,
            imported_at=excluded.imported_at
    """, (source, "web:" + source, total, total, now()))


def fail_item(db, item, error):
    attempts = item["attempts"] + 1
    status = "failed" if attempts >= 3 else "pending"
    db.execute(
        "UPDATE scrape_queue SET attempts=?,status=?,last_error=? WHERE id=?",
        (attempts, status, error[:300], item["id"]),
    )
    return status


# ---------------------------------------------------------------- HTTP

def decode_body(response):
    """Dekóduje text přednostně jako UTF-8, potom CP1250."""
    content_type = response.headers.get("content-type", "").lower()
    if "charset" in content_type and response.encoding:
        return response.text
    raw = response.content
    for enc in ("utf-8", "cp1250"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


class SiteFetcher:
    def __init__(self, base, delay, db, name):
        self.base = base.rstrip("/")
        self.delay = delay
        self.db = db
        self.name = name
        if cffi_requests:
            self.session = cffi_requests.Session(impersonate="chrome131")
            self.session.headers.update(HEADERS)
            self.engine = "curl_cffi (Chrome)"
        else:
            self.session = requests.Session()
            self.session.headers.update({"User-Agent": UA, **HEADERS})
            self.engine = "requests (bez curl_cffi: pip install curl_cffi)"
        print(f"Engine: {self.engine}", flush=True)

        self.robots = None
        self.robots_status = "?"
        url = self.base + "/robots.txt"

        # 429/503 při načítání robots.txt se nesmí změnit na obyčejné
        # "robots nedostupné"; zdroj se pozastaví a po Retry-After se zkusí znovu.
        failures = 0
        transient_failures = 0
        while True:
            try:
                time.sleep(self.delay + random.random())
                response = self.session.get(url, timeout=25)
                self.robots_status = f"HTTP {response.status_code}"
                if response.status_code in (500, 502, 504):
                    transient_failures += 1
                    if transient_failures <= 3:
                        wait = min(2 ** transient_failures, 8)
                        print(
                            f"{self.name}: robots.txt HTTP {response.status_code}; "
                            f"opakování {transient_failures}/3 za {wait} s.",
                            flush=True,
                        )
                        time.sleep(wait)
                        continue
                    self.robots = False
                    break
                if response.status_code in (429, 503):
                    failures += 1
                    retry = response.headers.get("Retry-After")
                    wait = retry_delay(retry, failures)
                    pause_source(self.db, self.name, timestamp() + wait,
                                 response.status_code, f"robots.txt HTTP {response.status_code}")
                    print(f"{self.name}: robots.txt omezen serverem; pokračování po {wait} s.",
                          flush=True)
                    wait_for_source_resume(self.db, self.name, self)
                    continue
                if response.status_code == 200:
                    rp = RobotFileParser()
                    rp.set_url(url)
                    rp.parse(decode_body(response).splitlines())
                    self.robots = rp
                elif response.status_code == 404:
                    self.robots = None
                else:
                    self.robots = False
                break
            except Exception as exc:
                transient_failures += 1
                self.robots_status = type(exc).__name__
                if transient_failures <= 3:
                    wait = min(2 ** transient_failures, 8)
                    print(
                        f"{self.name}: robots.txt dočasná síťová chyba "
                        f"({self.robots_status}); opakování "
                        f"{transient_failures}/3 za {wait} s.",
                        flush=True,
                    )
                    time.sleep(wait)
                    continue
                self.robots = False
                break

        state = "načteno" if self.robots else (
            "bez omezení" if self.robots is None else "nedostupné / zakázáno")
        print(f"Robots: {self.base}: {state} ({self.robots_status})", flush=True)

    def get(self, url):
        """Vrací (html, status, retry_after, error)."""
        if self.robots is False:
            return None, 0, None, "robots_unavailable"
        if self.robots is not None and not self.robots.can_fetch(UA, url):
            print("Robots zakazuje přístup:", url, flush=True)
            return None, 0, None, "robots_disallowed"

        time.sleep(self.delay + random.random())
        try:
            response = self.session.get(url, timeout=25)
        except Exception as exc:
            return None, 0, None, f"net:{type(exc).__name__}"

        status = response.status_code
        if status == 200:
            return decode_body(response), status, None, ""
        if status in (429, 503):
            return None, status, response.headers.get("Retry-After"), f"HTTP {status}"
        if status in (401, 403):
            return None, status, None, f"HTTP {status} přístup zakázán"
        return None, status, None, f"HTTP {status}"


# Stránkování a seznamy
LIST_PATH_RE = re.compile(r"/(?:page|strana|stranka)/\d+/?$", re.I)
LIST_QUERY_RE = re.compile(r"(?:^|&)(?:page|paged|strana|stranka|pg)=\d+(?:&|$)", re.I)
EXTRA = {
    "kdovolal_hledam": {"list_re": r"^/(?:category|kategorie)/[^/]+(?:/page/\d+)?/?$"},
}


def parse_document(html):
    """Použije XML parser pro RSS/feed/sitemap, HTML parser pro běžné stránky."""
    source = html or ""
    if re.search(r"<\?xml|<(?:rss|feed|rdf:RDF|urlset|sitemapindex)\b",
                 source[:2000], re.I):
        try:
            return BeautifulSoup(source, "xml")
        except Exception:
            # Záložní režim pro instalace bez lxml.
            return BeautifulSoup(source, "html.parser")
    return BeautifulSoup(source, "html.parser")


def listing_links(html, page_url, name, limit=60):
    host = urlparse(SITES[name]["base"]).netloc
    extra = EXTRA.get(name, {}).get("list_re")
    num_re = SITES[name]["num_re"]
    found = []
    soup = parse_document(html)
    for tag in soup.find_all(["a", "link"], href=True):
        url = urljoin(page_url, tag["href"]).split("#")[0]
        parsed = urlparse(url)
        if parsed.netloc != host or parsed.scheme not in ("http", "https"):
            continue
        path = unquote(parsed.path)
        if re.match(num_re, path):
            continue
        rel = tag.get("rel") or []
        if ("next" in rel or LIST_PATH_RE.search(path) or LIST_QUERY_RE.search(parsed.query)
                or (extra and re.match(extra, path))):
            if url not in found:
                found.append(url)
        if len(found) >= limit:
            break
    return found


def extract_number(url, pattern):
    match = re.match(pattern, unquote(urlparse(url).path))
    if not match:
        return None, None
    number, country = normalize(match.group(1))
    return number, country


# ---------------------------------------------------------------- fronta

LOOKUP_BATCH = 2000


def enqueue_lookup(db, name):
    """U zdrojů bez seznamu čísel postaví detailní URL z čísel již v DB."""
    template = SITES[name].get("lookup")
    if not template or "{national}" not in template:
        return 0
    before, after = template.split("{national}", 1)
    czech = SITES[name].get("lookup_country") == "CZ"
    prefix, cut = ("+420", 5) if czech else ("+", 2)
    # Tellows lookup_country=CZ must receive only canonical Czech numbers:
    # +420 followed by exactly nine national digits. Keep the original number
    # as the queue hint because the URL contains only the national part.
    number_glob = "+420" + "[0-9]" * 9 if czech else prefix + "*"
    rows = db.execute("""
        SELECT p.number FROM phones p
        WHERE p.number GLOB ?
          AND NOT EXISTS (SELECT 1 FROM source_records r
                          WHERE r.source=? AND r.number=p.number)
          AND NOT EXISTS (SELECT 1 FROM scrape_queue q
                          WHERE q.source=? AND q.url=?||substr(p.number,?)||?)
        ORDER BY p.number LIMIT ?
    """, (number_glob, name, name, before, cut, after, LOOKUP_BATCH)).fetchall()
    items = [(before + r[0][cut - 1:] + after, r[0]) for r in rows]
    return add_urls(db, name, items)


def pause_source(db, name, until, status, error):
    retry_locked(set_state, db, name, paused_until=until,
                 last_status=status, last_error=error)
    when = datetime.fromtimestamp(until, timezone.utc).isoformat(timespec="seconds")
    print(f"{name}: {error}, zdroj pozastaven do {when}", flush=True)


def wait_for_source_resume(db, name, fetcher=None):
    """Cooldown nejvýše 3600 s; každých 120 s aktivně ověří dostupnost webu."""
    probe_session = fetcher.session if fetcher else requests.Session()
    if fetcher is None:
        probe_session.headers.update({"User-Agent": UA, **HEADERS})
    probe_base = fetcher.base if fetcher else SITES[name]["base"].rstrip("/")
    while True:
        state = retry_locked(
            lambda: db.execute(
                "SELECT paused_until FROM scrape_state WHERE source=?", (name,)
            ).fetchone()
        )
        if not state or state["paused_until"] <= timestamp():
            if state and state["paused_until"]:
                retry_locked(set_state, db, name, paused_until=0)
            print(f"{name}: cooldown skončil, pokračuji.", flush=True)
            return

        remaining = max(1, int(state["paused_until"] - timestamp()))
        interval = min(120, remaining)
        print(f"{name}: cooldown; zbývá přibližně {remaining} s "
              f"(ověření dostupnosti za {interval} s).", flush=True)
        time.sleep(interval)

        if timestamp() >= state["paused_until"]:
            continue

        # Test dostupnosti jde přímo přes stejnou HTTP session. Nezapisuje
        # stránku do fronty ani nemění data; při 429/503 respektuje další pauzu.
        try:
            probe_delay = fetcher.delay if fetcher else DEFAULT_DELAY
            time.sleep(probe_delay + random.random())
            response = probe_session.get(probe_base + "/", timeout=20)
            code = response.status_code
            if 200 <= code < 400:
                retry_locked(set_state, db, name, paused_until=0,
                             last_status=code, last_error="")
                print(f"{name}: web je znovu dostupný (HTTP {code}), pokračuji.",
                      flush=True)
                return
            if code in (429, 503):
                retry = response.headers.get("Retry-After")
                wait = retry_delay(retry, 1)
                pause_source(db, name, timestamp() + wait, code,
                             f"kontrolní požadavek HTTP {code}")
            else:
                print(f"{name}: kontrola dostupnosti HTTP {code}; cooldown pokračuje.",
                      flush=True)
        except Exception as exc:
            print(f"{name}: kontrola dostupnosti selhala ({type(exc).__name__}); "
                  "cooldown pokračuje.", flush=True)


WP_API_PAGES_PER_CALL = 60      # 60 stran x 100 = až 6000 URL na jedno volání


def wp_api_enqueue(db, name, fetcher, cfg, max_pages=WP_API_PAGES_PER_CALL):
    """Postupně doplňuje frontu z WordPress REST API (řazeno podle ID vzestupně,
    takže čísla stránek zůstávají stabilní i když web přidává nové příspěvky).
    Kurzor (příští stránka) je uložen v tabulce source_cursor. Vrací True, pokud
    do fronty přibyly URL nebo ještě nejsou projité všechny stránky."""
    api = cfg.get("wp_api")
    if not api:
        return False
    base = cfg["base"].rstrip("/")
    pattern = cfg["num_re"]
    row = retry_locked(lambda: db.execute(
        "SELECT value FROM source_cursor WHERE source=?", (name,)).fetchone())
    page = int(row[0]) if row and str(row[0]).isdigit() and int(row[0]) > 0 else 1

    def save_cursor(value):
        with write_tx(db):
            db.execute("INSERT INTO source_cursor(source,value) VALUES(?,?) "
                       "ON CONFLICT(source) DO UPDATE SET value=excluded.value",
                       (name, str(value)))

    added_total, scanned, at_end, rate_hits = 0, 0, False, 0
    while scanned < max_pages:
        url = (f"{base}{api}?per_page=100&orderby=id&order=asc&_fields=link&page={page}")
        text, status, retry, error = fetcher.get(url)
        if status in (429, 503):
            rate_hits += 1
            wait = retry_delay(retry, rate_hits)
            pause_source(db, name, timestamp() + wait, status, error)
            wait_for_source_resume(db, name, fetcher)
            continue
        if not text:
            # 400 = stránka za posledním výsledkem (rest_post_invalid_page_number)
            at_end = status == 400
            if not at_end:
                print(f"[{name}] API seznam: stránka {page} nedostupná ({error or status}).",
                      flush=True)
            break
        try:
            items = json.loads(text)
        except ValueError:
            print(f"[{name}] API seznam: stránka {page} není JSON.", flush=True)
            break
        if not isinstance(items, list) or not items:
            at_end = True
            break
        found = []
        for item in items:
            link = item.get("link") if isinstance(item, dict) else None
            if link and link.startswith(base + "/") and re.match(
                    pattern, unquote(urlparse(link).path)):
                found.append((link, None))
        added_total += retry_locked(add_urls, db, name, found)
        scanned += 1
        if len(items) < 100:
            # Poslední (neúplná) strana: příště ji načti znovu, přibudou na ni nové.
            retry_locked(save_cursor, page)
            at_end = True
            break
        page += 1
        retry_locked(save_cursor, page)
    print(f"[{name}] API seznam: projito stran {scanned}, nově do fronty {added_total}, "
          f"další strana {page}{' (konec seznamu)' if at_end else ''}.", flush=True)
    return added_total > 0 or (not at_end and scanned > 0)



def prepare_queue(db, name, fetcher, max_age_days=7):
    """Připraví seed, obnoví staré URL a doplní URL ze sitemap."""
    cfg = SITES[name]
    base = cfg["base"].rstrip("/")
    pattern = cfg["num_re"]

    if cfg.get("lookup_only"):
        # Preserve lookup queue history. In particular, a Tellows number with
        # no reviews remains marked skipped and is not re-enqueued on every run.
        # Old no-review entries are selectively requeued by refresh_known_urls().
        template = cfg.get("lookup")
        if template and "{national}" in template:
            before, after = template.split("{national}", 1)
            stale = []
            for row in db.execute(
                "SELECT id,url FROM scrape_queue WHERE source=?", (name,)
            ):
                url = row["url"]
                middle = url[len(before):-len(after) if after else None] if url.startswith(before) and (not after or url.endswith(after)) else ""
                if not re.fullmatch(r"\d{9}" if cfg.get("lookup_country") == "CZ" else r"\d+", middle):
                    stale.append(row["id"])
            if stale:
                with write_tx(db):
                    db.executemany("DELETE FROM scrape_queue WHERE id=?",
                                   [(item_id,) for item_id in stale])
        with write_tx(db):
            db.execute("DELETE FROM votes WHERE source=? AND number NOT GLOB ?",
                       (name, "+420" + "[0-9]" * 9))
            db.execute("DELETE FROM source_records WHERE source=? AND number NOT GLOB ?",
                       (name, "+420" + "[0-9]" * 9))
            # Keep phone master rows intact; other imports may legitimately own them.

    quarantined = skip_invalid_detail_queue(db, name)
    if quarantined:
        print(f"[{name}] Vyřazeno neplatných URL detailů z fronty: {quarantined}",
              flush=True)

    seeds = [base + (p if p.startswith("/") else "/" + p) for p in cfg.get("seeds", ["/"])]
    retry_locked(add_urls, db, name, [(u, None) for u in seeds])
    with write_tx(db):
        db.executemany(
            "UPDATE scrape_queue SET status='pending',attempts=0,last_error='' "
            "WHERE source=? AND url=?",
            [(name, u) for u in seeds],
        )

    # During an explicit full Tellows refresh, rebuild missing queue entries
    # from the source URLs already stored in source_records. This guarantees
    # that every known Tellows profile is refreshed even if an older run left
    # its queue row missing.
    if name == "tellows" and max_age_days <= 0:
        known_urls = []
        for row in db.execute(
            "SELECT number,source_url FROM source_records "
            "WHERE source='tellows' AND source_url<>''"
        ):
            number, country = extract_number(row["source_url"], pattern)
            if number and country == cfg.get("lookup_country"):
                known_urls.append((row["source_url"], row["number"]))
        if known_urls:
            retry_locked(add_urls, db, name, known_urls)
            print(f"[{name}] ÚPLNÁ OBNOVA: do fronty doplněno "
                  f"{len(known_urls)} uložených profilů.", flush=True)

    refreshed = retry_locked(refresh_known_urls, db, name, pattern, max_age_days)
    maps = [] if cfg.get("lookup_only") else [
        (base + p, 0) for p in ("/sitemap.xml", "/sitemap_index.xml",
                                "/sitemap-index.xml", "/wp-sitemap.xml")
    ]
    # Sitemap nemá pevný limit počtu detailů. URL ukládáme průběžně
    # v dávkách, aby nonstop běh zvládl i velmi rozsáhlé sitemap soubory
    # bez hromadění všech nalezených adres v paměti.
    seen_maps, batch = set(), []
    found_count = 0
    added = 0
    rate_limit_hits = 0

    while maps:
        sitemap, depth = maps.pop(0)
        if sitemap in seen_maps:
            continue
        seen_maps.add(sitemap)

        while True:
            text, status, retry, error = fetcher.get(sitemap)
            if status not in (429, 503):
                break

            rate_limit_hits += 1
            wait = retry_delay(retry, rate_limit_hits)
            pause_source(db, name, timestamp() + wait, status, error)
            print(f"{name}: HTTP {status}, automatické pokračování po cooldownu.",
                  flush=True)
            wait_for_source_resume(db, name, fetcher)

        if text:
            rate_limit_hits = 0
        if not text:
            continue

        for raw in re.findall(r"<loc[^>]*>(.*?)</loc>", text, re.I | re.S):
            url = html_lib.unescape(raw.strip()).split("#")[0]
            if not url.startswith(base + "/"):
                continue
            path = unquote(urlparse(url).path)
            if path.endswith(".xml"):
                # Projdi i vnořené sitemap indexy bez pevného limitu hloubky.
                # seen_maps zabrání opakovanému načítání a cyklům.
                maps.append((url, depth + 1))
                continue
            if re.match(pattern, path):
                batch.append((url, None))
                found_count += 1
                if len(batch) >= 500:
                    added += retry_locked(add_urls, db, name, batch)
                    batch.clear()

    if batch:
        added += retry_locked(add_urls, db, name, batch)
    if cfg.get("wp_api"):
        wp_api_enqueue(db, name, fetcher, cfg)
    looked = retry_locked(enqueue_lookup, db, name)
    print(f"[{name}] Fronta připravena: seed {len(seeds)}, znovu zařazeno URL {refreshed} "
          f"(seznamy + detaily starší než {max_age_days} dní), sitemap nalezla {found_count} "
          f"detailů (nově {added}), z čísel v DB nově {looked}", flush=True)
    return True



# ---------------------------------------------------------------- nejnovější čísla

# Stránky, kde web ukazuje čísla s nejnovějším příspěvkem/komentářem (nejnovější první).
# Chybějící stránka (404) nevadí, přeskočí se. Neověřené položky jsou označeny "?".
LATEST = {
    # WordPress REST API: naposledy upravené/nové detaily (JSON, nejnovější první).
    "najdicislo": ["/wp-json/wp/v2/telefon?per_page=60&orderby=modified&order=desc&_fields=link"],
    "tellows": ["/"],  # homepage exposes latest Czech user reports/comments
    "kdovolal_hledam": ["/", "/comments/feed/"],   # úvodní strana + komentáře (? feed)
    "kdomivolal": ["/", "/rss"],                   # "Naposledy komentovaná čísla" + RSS (? obsah)
    "kdovolal": ["/numbers/last", "/numbers/comments"],
}
URL_RE = re.compile(r"https?://[^\s<>\"'\)\]]+")


def latest_urls(name, html, page_url):
    """Detailní URL čísel ze stránky/feedu v pořadí, v jakém je web uvádí."""
    cfg = SITES[name]
    host = urlparse(cfg["base"]).netloc
    cands = []
    soup = parse_document(html)
    for a in soup.find_all("a", href=True):
        cands.append(urljoin(page_url, a["href"]))
    # JSON (WordPress REST API) escapuje lomítka jako \/ .
    flat = (html or "").replace("\\/", "/")
    cands += [html_lib.unescape(u).rstrip(".,;") for u in URL_RE.findall(flat)]
    out = {}
    for url in cands:
        url = url.split("#")[0]
        parsed = urlparse(url)
        if parsed.netloc == host and re.match(cfg["num_re"], unquote(parsed.path)):
            out.setdefault(url, None)
    return list(out)


def preserve_tellows_history(db, record, parser):
    """Keep Tellows comments already captured from the homepage when a profile refresh has none."""
    if record.get("source") != "tellows":
        return
    row = db.execute(
        "SELECT source_data_json FROM source_records WHERE source=? AND number=?",
        ("tellows", record["number"]),
    ).fetchone()
    if not row:
        return
    try:
        previous = json.loads(row["source_data_json"] or "{}")
    except (TypeError, ValueError):
        previous = {}
    previous_comments = previous.get("tellows_comments") or []
    if not previous_comments:
        return

    source_data = record.setdefault("source_data", {})
    current_comments = source_data.get("tellows_comments") or []
    if hasattr(parser, "merge_comments"):
        source_data["tellows_comments"] = parser.merge_comments(
            current_comments, previous_comments
        )
    else:
        source_data["tellows_comments"] = current_comments or previous_comments

    # A profile refresh must not erase the review count or extraction status
    # already obtained from a verified homepage review card.
    previous_count = previous.get("tellows_review_count")
    current_count = source_data.get("tellows_review_count")
    counts = [value for value in (previous_count, current_count)
              if isinstance(value, int) and value >= 0]
    if counts:
        source_data["tellows_review_count"] = max(counts)

    if not current_comments:
        previous_status = previous.get("tellows_comments_status")
        if previous_status and str(previous_status).startswith("extracted"):
            source_data["tellows_comments_status"] = previous_status
        else:
            source_data["tellows_comments_status"] = "extracted_previous_snapshot"


def build_record(name, cfg, parser, url, html, hint=None):
    number, country = extract_number(url, cfg["num_re"])
    if not number:
        return None
    # Tellows parser needs the exact profile URL to identify the current number
    # even when the page title/canonical metadata is absent or changed.
    parse_hint = url if name == "tellows" else hint
    parsed = parser.parse_detail(html, parse_hint)
    source_data = parsed.get("source_data") or {}
    presentation = build_presentation(
        parsed.get("category"), parsed.get("company"), parsed.get("source_label"),
        parsed.get("category_source"), source_data,
    )
    return {
        "number": number, "country": country or "",
        "company": parsed.get("company") or "",
        "category": normalize_category(parsed.get("category")),
        "source_category": parsed.get("category") or "unknown",
        "source_label": parsed.get("source_label") or "",
        "category_source": parsed.get("category_source") or "",
        "source": name, "url": url, "title": parsed.get("title") or "",
        "sample": (parsed.get("text") or "")[:400],
        "source_data": source_data,
        "presentation": presentation,
        "fetched_at": now(),
    }


def latest_pass(db, name, fetcher, parser, limit=80, unknown_streak=0, selected_categories=None):
    """Znovu zkontroluje čísla s nejnovějším příspěvkem/komentářem a opraví kategorii."""
    latest_pages = LATEST.get(name, [])
    if not latest_pages:
        print(f"[{name}] NEJNOVĚJŠÍ: přeskočeno (zdroj nemá nakonfigurovanou stránku nejnovějších čísel)",
              flush=True)
        return {"checked": 0, "new": 0, "same": 0, "changed": 0, "failed": 0, "seen": 0,
                "unknown_streak": unknown_streak}
    cfg = SITES[name]
    base = cfg["base"].rstrip("/")
    stats = {"checked": 0, "new": 0, "same": 0, "changed": 0, "failed": 0, "seen": 0,
             "unknown_streak": unknown_streak}
    urls = {}
    homepage_reports = {}
    for path in latest_pages:
        page = base + path
        html, status, retry, error = fetcher.get(page)
        if status in (429, 503):
            wait = retry_delay(retry, 1)
            pause_source(db, name, timestamp() + wait, status,
                         f"nejnovější stránka HTTP {status}")
            print(f"[{name}] NEJNOVĚJŠÍ: {page} HTTP {status}, cooldown {wait} s",
                  flush=True)
            wait_for_source_resume(db, name, fetcher)
            continue
        if not html:
            print(f"[{name}] NEJNOVĚJŠÍ: {page} nedostupné ({error or status})", flush=True)
            continue
        found = latest_urls(name, html, page)
        if name == "tellows" and hasattr(parser, "extract_latest_reports"):
            for national, reports in parser.extract_latest_reports(html, page).items():
                bucket = homepage_reports.setdefault(national, [])
                for report in reports:
                    if not any(
                        old.get("date") == report.get("date")
                        and old.get("text") == report.get("text")
                        for old in bucket
                    ):
                        bucket.append(report)
        print(f"[{name}] NEJNOVĚJŠÍ: {page} -> {len(found)} čísel", flush=True)
        for u in found:
            urls.setdefault(u, None)
    lookup_hints = {}
    if cfg.get("lookup_only"):
        # The Tellows homepage lists both Czech and foreign numbers. This
        # Czech source imports only Czech numbers; retain a canonical +420 hint
        # so the regular lookup queue can validate and refresh these URLs.
        for url in list(urls):
            number, country = extract_number(url, cfg["num_re"])
            if number and country == cfg.get("lookup_country"):
                lookup_hints[url] = number
            else:
                urls.pop(url, None)
    urls = list(urls)[:limit]
    stats["seen"] = len(urls)
    if not urls:
        print(f"[{name}] NEJNOVĚJŠÍ: na stránkách nebyla žádná čísla "
              f"(změnil se web nebo regex num_re?)", flush=True)
        return stats
    retry_locked(add_urls, db, name, [
        (u, lookup_hints.get(u)) for u in urls
    ])
    for url in urls:
        html, status, retry, error = fetcher.get(url)
        if status in (429, 503):
            print(f"[{name}] NEJNOVĚJŠÍ: HTTP {status}, zbytek průchodu odložen", flush=True)
            break
        if not html:
            stats["failed"] += 1
            continue
        try:
            record = build_record(name, cfg, parser, url, html)
            if not record:
                continue
            if name == "tellows":
                national = record["number"].lstrip("+")
                if national.startswith("420"):
                    national = national[3:]
                reports = homepage_reports.get(national, [])
                source_data = record.setdefault("source_data", {})
                profile_comments = source_data.get("tellows_comments") or []
                if hasattr(parser, "merge_comments"):
                    merged_comments = parser.merge_comments(profile_comments, reports)
                else:
                    merged_comments = profile_comments or reports
                source_data["tellows_comments"] = merged_comments
                if profile_comments and reports:
                    source_data["tellows_comments_status"] = "extracted_profile_and_homepage"
                elif profile_comments:
                    source_data["tellows_comments_status"] = "extracted_profile_history"
                elif reports:
                    source_data["tellows_comments_status"] = "extracted_homepage_latest"
                else:
                    source_data["tellows_comments_status"] = (
                        source_data.get("tellows_comments_status") or "no_comments_found"
                    )
                counts = [item.get("review_count") for item in reports
                          if item.get("review_count") is not None]
                if counts:
                    source_data["tellows_review_count"] = max(
                        [source_data.get("tellows_review_count") or 0] + counts
                    )
            should_save = should_store_record(db, record, selected_categories)
            is_new = retry_locked(save_record, db, record) if should_save else False
            if not should_save:
                stats.setdefault("filtered", 0)
                stats["filtered"] += 1
        except sqlite3.Error:
            raise
        except Exception as exc:
            stats["failed"] += 1
            print(f"[{name}] NEJNOVĚJŠÍ: parser {type(exc).__name__}: {exc} ({url})", flush=True)
            continue
        stats["checked"] += 1
        old_cat, new_cat, number = record.pop("_old_category", None), record["category"], record["number"]
        if is_new:
            stats["new"] += 1
            shown = (record.get("presentation") or {}).get("label") if new_cat == "unknown" else new_cat
            print(f"[{name}]   + nové {number} {shown or new_cat}", flush=True)
        elif old_cat and new_cat != "unknown" and old_cat != new_cat:
            stats["changed"] += 1
            print(f"[{name}]   ~ ZMĚNA {number}: {old_cat} -> {new_cat}", flush=True)
        else:
            stats["same"] += 1
        retry_locked(db.execute,
                     "UPDATE scrape_queue SET status='done',finished_at=?,last_error='' "
                     "WHERE source=? AND url=?", (now(), name, url))
        retry_locked(bump_state, db, name)
        unknown_streak = update_unknown_streak(unknown_streak, record.get("presentation"))
        stats["unknown_streak"] = unknown_streak
        try:
            more = parser.extract_links(html, url, cfg["num_re"])
            retry_locked(add_urls, db, name, [(l, (d[1] if d else None)) for l, d in more.items()])
        except sqlite3.Error:
            raise
        except Exception:
            pass
    print(f"[{name}] NEJNOVĚJŠÍ HOTOVO: zkontrolováno {stats['checked']} z {stats['seen']} "
          f"(nových {stats['new']}, beze změny {stats['same']}, změněná kategorie "
          f"{stats['changed']}, chyb {stats['failed']})", flush=True)
    return stats


# ---------------------------------------------------------------- hlavní smyčka

def scrape_site(name, db, delay, target, max_age_days=7, auto_recheck=True,
                latest_every=60, watch=False, latest_limit=80, selected_categories=None):
    cfg = SITES[name]
    parser = get_parser(name)

    # Při obnovení běhu respektujeme uložený cooldown ještě před novým
    # načtením robots.txt; čekání přesto každých 120 s aktivně testuje web.
    state = db.execute("SELECT * FROM scrape_state WHERE source=?", (name,)).fetchone()
    if state and state["paused_until"] > timestamp():
        wait_for_source_resume(db, name)

    fetcher = SiteFetcher(cfg["base"], delay, db, name)
    if fetcher.robots is False:
        msg = f"Robots.txt nelze bezpečně ověřit ({fetcher.robots_status})"
        retry_locked(set_state, db, name, last_error=msg)
        print(f"{name}: {msg} - zdroj přeskočen", flush=True)
        return 0

    # Nejdřív se musí zkontrolovat nejnovější čísla. Starší frontu/sitemap
    # připravíme až po prvním průchodu nejnovějších.
    queue_prepared = False

    unknown_streak = 0
    new_here = 0
    updated_here = 0
    pages = 0
    forbidden = 0
    net_errors = 0
    rate_limit_hits = 0
    reason = "dosažen limit detailů (--max)"
    list_pages = 0          # staženo seznamových stránek (bez čísla v URL)
    details = 0             # staženo detailů čísel = SKUTEČNĚ zkontrolováno
    changed = []            # (číslo, stará, nová kategorie)
    seen_urls = {}          # detailní URL viděné v odkazech během tohoto běhu (v pořadí)
    fetched_urls = set()
    rechecked = False
    next_latest = 0.0           # první průchod nejnovějších hned na začátku
    latest_total = {"checked": 0, "new": 0, "changed": 0, "runs": 0}

    # --max je bezpečnostní limit stažených detailů pro všechny zdroje,
    # včetně lookup-only zdrojů. Známé záznamy se do limitu počítají také.
    # Díky tomu je i testovací běh předvídatelně krátký, když zdroj vrací známá čísla.
    while details < target:
        if latest_every and time.time() >= next_latest:
            latest_cap = latest_limit
            if target != float("inf"):
                latest_cap = min(latest_cap, max(0, int(target - details)))
            res = latest_pass(db, name, fetcher, parser, latest_cap, unknown_streak,
                              selected_categories)
            unknown_streak = res.get("unknown_streak", unknown_streak)
            new_here += res["new"]
            updated_here += res["same"] + res["changed"]
            details += res["checked"]
            # Nejnovější průchod stahuje přímo detailní stránky mimo frontu.
            pages += res["checked"]
            latest_total["runs"] += 1
            for k in ("checked", "new", "changed"):
                latest_total[k] += res[k]
            next_latest = time.time() + latest_every * 60
        if not queue_prepared:
            prepare_queue(db, name, fetcher, max_age_days)
            queue_prepared = True
        # Po průchodu nejnovějších znovu ověř limit, než stáhneme další detail.
        if details >= target:
            reason = "dosažen limit zkontrolovaných detailů (--max)"
            break

        item = db.execute("""
            SELECT id,url,hint,attempts FROM scrape_queue
            WHERE source=? AND status='pending'
            ORDER BY CASE WHEN finished_at='' THEN 0 ELSE 1 END,
                     finished_at,attempts,id LIMIT 1
        """, (name,)).fetchone()

        if item is None:
            if cfg.get("wp_api") and wp_api_enqueue(db, name, fetcher, cfg):
                continue
            if retry_locked(enqueue_lookup, db, name):
                continue
            if auto_recheck and not rechecked and details == 0 and seen_urls:
                # Nic nebylo třeba stahovat (vše "čerstvé") -> projdi znovu čísla
                # z odkazů, které web ukázal, od první stránky seznamu.
                rechecked = True
                urls = list(seen_urls)
                n = 0
                for i in range(0, len(urls), 500):
                    chunk = urls[i:i + 500]
                    with write_tx(db):
                        cur = db.execute(
                            "UPDATE scrape_queue SET status='pending',attempts=0,"
                            "last_error='',finished_at='' WHERE source=? AND status='done' "
                            f"AND url IN ({','.join('?' * len(chunk))})", [name] + chunk)
                        n += cur.rowcount
                print(f"[{name}] Nic nového ke stažení - kontroluji znovu {n} čísel "
                      f"z odkazů na webu (od začátku).", flush=True)
                if n:
                    continue
            if watch and latest_every:
                remaining = int(next_latest - time.time())
                if remaining > 0:
                    print(f"[{name}] Fronta je prázdná; další kontrola nejnovějších za "
                          f"{remaining // 60} min {remaining % 60} s (Ctrl+C ukončí).", flush=True)
                    while time.time() < next_latest:
                        time.sleep(min(30, max(1, next_latest - time.time())))
                continue
            reason = "fronta je prázdná (web už neodkazuje na další stránky)"
            break

        url, hint = item["url"], item["hint"]
        html, status, retry, error = fetcher.get(url)

        if status in (429, 503):
            rate_limit_hits += 1
            wait = retry_delay(retry, rate_limit_hits)
            pause_source(db, name, timestamp() + wait, status, error)
            print(f"{name}: HTTP {status}, automatické pokračování po cooldownu.",
                  flush=True)
            wait_for_source_resume(db, name, fetcher)
            # Položka zůstala pending; po cooldownu se zkusí znovu tatáž URL.
            continue

        if html:
            rate_limit_hits = 0

        if error == "robots_disallowed":
            retry_locked(db.execute, """
                UPDATE scrape_queue SET status='skipped',last_error=?,finished_at=?
                WHERE id=?""", (error, now(), item["id"]))
            continue

        if error.startswith("net:"):
            net_errors += 1
            retry_locked(set_state, db, name, last_error=error)
            print(f"{name}: síť nedostupná ({error}); čekám 120 s a ověřuji "
                  "dostupnost. Položka zůstává ve frontě.", flush=True)
            pause_source(db, name, timestamp() + 120, 0, error)
            wait_for_source_resume(db, name, fetcher)
            # Žádný počet síťových chyb běh neukončí; zkusí se stejná URL znovu.
            continue
        net_errors = 0

        if status in (404, 410):
            retry_locked(db.execute, """
                UPDATE scrape_queue SET status='notfound',last_error=?,finished_at=?
                WHERE id=?""", (error, now(), item["id"]))
            forbidden = 0
            continue

        if error:
            if status in (401, 403):
                # 401/403 se nesmí po třech pokusech definitivně přesunout do
                # failed: po hodinové pauze musí být možné zkusit tutéž URL znovu.
                retry_locked(db.execute, """
                    UPDATE scrape_queue SET status='pending',last_error=?
                    WHERE id=?""", (error[:300], item["id"]))
                forbidden += 1
                retry_locked(set_state, db, name, last_status=status, last_error=error)
                if forbidden >= 3:
                    pause_source(db, name, timestamp() + 3600, status,
                                 "opakované 401/403; automatický nový pokus za 1 hodinu")
                    print(f"{name}: opakované {status}; čekám 1 hodinu a potom pokračuji.",
                          flush=True)
                    wait_for_source_resume(db, name, fetcher)
                    forbidden = 0
                continue

            retry_locked(fail_item, db, item, error)
            retry_locked(set_state, db, name, last_status=status, last_error=error)
            continue

        forbidden = 0
        pages += 1
        fetched_urls.add(url)

        try:
            number, country = extract_number(url, cfg["num_re"])
            if cfg.get("lookup_only"):
                hinted_number = item["hint"] or ""
                national = hinted_number[4:] if hinted_number.startswith("+420") else ""
                url_number = re.match(cfg["num_re"], unquote(urlparse(url).path))
                if (len(national) != 9 or not national.isdigit()
                        or not url_number or url_number.group(1).lstrip("+") != national):
                    retry_locked(db.execute, """
                        UPDATE scrape_queue SET status='skipped',
                            last_error='invalid_lookup_number',finished_at=?
                        WHERE id=?""", (now(), item["id"]))
                    continue
                number, country = hinted_number, "CZ"
            if not number:
                list_pages += 1
                if list_pages % 25 == 0:
                    print(f"[{name}] seznamů {list_pages}, zkontrolováno čísel {details}, "
                          f"nových {new_here}, změn kategorie {len(changed)}, "
                          f"unikátních čísel v odkazech {len(seen_urls)}", flush=True)
            if number:
                details += 1
                # Tellows profiles must receive their URL: their title format
                # varies and the URL is the authoritative number identity.
                parse_hint = url if name == "tellows" else hint
                parsed = parser.parse_detail(html, parse_hint)
                # Even pages without reviews contain useful source metadata
                # (score defaults, searches, company/location and explicit no-review state).
                # Persist them as a current source snapshot with category=unknown.
                record = {
                    "number": number,
                    "country": country or "",
                    "company": parsed.get("company") or "",
                    "category": parsed.get("category") or "unknown",
                    "source_label": parsed.get("source_label") or "",
                    "category_source": parsed.get("category_source") or "",
                    "source": name,
                    "url": url,
                    "title": parsed.get("title") or "",
                    "sample": (parsed.get("text") or "")[:400],
                    "source_data": parsed.get("source_data") or {},
                    "fetched_at": now(),
                }
                if name == "tellows":
                    preserve_tellows_history(db, record, parser)
                record["presentation"] = build_presentation(
                    record.get("category"), record.get("company"),
                    record.get("source_label"), record.get("category_source"),
                    record.get("source_data"),
                )
                should_save = should_store_record(db, record, selected_categories)
                is_new = retry_locked(save_record, db, record) if should_save else False
                unknown_streak = update_unknown_streak(unknown_streak, record.get("presentation"))
                old_cat, new_cat = record.pop("_old_category", None), record["category"]
                if not should_save:
                    print(f"[{name}] přeskočeno ukládání {number} ({new_cat}) podle filtru kategorií",
                          flush=True)
                if old_cat and new_cat != "unknown" and old_cat != new_cat:
                    changed.append((number, old_cat, new_cat))
                    print(f"[{name}] ZMĚNA KATEGORIE {number}: {old_cat} -> {new_cat}", flush=True)
                if is_new:
                    new_here += 1
                    shown = ((record.get("presentation") or {}).get("label")
                             if record["category"] == "unknown" else record["category"])
                    print(f"[{name} nové {new_here}" + (f"/{target}" if target != float("inf") else "")
                          + f"] {number} {shown or record['category']}",
                          flush=True)
                    if new_here % 200 == 0:
                        print(f"Celkem v DB: {count_numbers(db)}", flush=True)
                elif should_save:
                    updated_here += 1
                if details % 100 == 0:
                    print(f"[{name}] zkontrolováno detailů {details} (nových {new_here}, "
                          f"známých {updated_here}, změn kategorie {len(changed)})", flush=True)

                retry_locked(bump_state, db, name)
        except sqlite3.Error:
            raise
        except Exception as exc:
            msg = f"parser: {type(exc).__name__}: {exc}"
            print(f"{name}: {msg} ({url})", flush=True)
            retry_locked(fail_item, db, item, msg)
            continue

        try:
            links = parser.extract_links(html, url, cfg["num_re"])
            items = [(link, (data[1] if data else None)) for link, data in links.items()]
            for link in links:
                seen_urls.setdefault(link, None)
            items += [(lurl, None) for lurl in listing_links(html, url, name)]
            retry_locked(add_urls, db, name, items)
        except sqlite3.Error:
            raise
        except Exception as exc:
            print("Chyba extrakce odkazů:", exc, flush=True)

        retry_locked(db.execute, """
            UPDATE scrape_queue SET status='done',finished_at=?,last_error=''
            WHERE id=?""", (now(), item["id"]))

    retry_locked(update_source, db, name)
    pending = db.execute(
        "SELECT COUNT(*) FROM scrape_queue WHERE source=? AND status='pending'", (name,)
    ).fetchone()[0]
    fresh = 0
    skipped = [u for u in seen_urls if u not in fetched_urls]
    for i in range(0, len(skipped), 500):
        chunk = skipped[i:i + 500]
        fresh += db.execute(
            "SELECT COUNT(*) FROM scrape_queue WHERE source=? AND status='done' "
            f"AND url IN ({','.join('?' * len(chunk))})", [name] + chunk).fetchone()[0]
    print(f"[{name}] KONEC: {reason}.", flush=True)
    print(f"[{name}] SOUHRN: stažených stránek {pages} = seznamů {list_pages} + detailů čísel {details}.\n"
          f"    Skutečně zkontrolováno čísel: {details} "
          f"(nových {new_here}, už známých {updated_here}, změněná kategorie {len(changed)}).\n"
          f"    Čísel viděných v odkazech na webu: {len(seen_urls)}, z toho nestaženo "
          f"(zkontrolováno před méně než {max_age_days} dny): {fresh}.\n"
          f"    Ve frontě zbývá {pending}.", flush=True)
    if latest_every:
        print(f"    Kontroly nejnovějších (každých {latest_every:g} min): průchodů "
              f"{latest_total['runs']}, čísel {latest_total['checked']}, "
              f"nových {latest_total['new']}, změněná kategorie {latest_total['changed']}.",
              flush=True)
    for number, old, new in changed[:50]:
        print(f"    {number}: {old} -> {new}", flush=True)
    return new_here


def show_status(db):
    print("\n========== NUMBERSP STATUS ==========")
    print("Telefonních čísel:", count_numbers(db))
    for table in ("votes", "source_records", "ctu_ranges",
                  "sources", "scrape_queue", "scrape_state"):
        try:
            count = db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            print(f"{table}: {count}")
        except sqlite3.Error:
            pass

    print("\n========== STAV ZDROJŮ ==========")
    for row in db.execute("""
        SELECT s.source,s.paused_until,s.last_status,s.last_error,
               (SELECT COUNT(*) FROM scrape_queue q
                WHERE q.source=s.source AND q.status='pending') AS pending,
               (SELECT COUNT(*) FROM scrape_queue q
                WHERE q.source=s.source AND q.status='done') AS done,
               (SELECT COUNT(*) FROM scrape_queue q
                WHERE q.source=s.source AND q.status='failed') AS failed
        FROM scrape_state s ORDER BY s.source
    """):
        remaining = max(0, int(row["paused_until"] - timestamp()))
        print(f"\n{row['source']}: pending={row['pending']}, "
              f"done={row['done']}, failed={row['failed']}")
        if remaining:
            print("Pozastaveno ještě:", remaining, "sekund")
        if row["last_error"]:
            print("Poslední chyba:", row["last_error"])
    print("\n====================================")


def main():
    ap = argparse.ArgumentParser(description="NUMBERSP SQLite scraper")
    ap.add_argument("--db", default=DEFAULT_DB)
    ap.add_argument("--max", type=int, default=0,
                    help="Max. počet stažených detailů čísel na zdroj (0 = bez omezení)")
    ap.add_argument("--delay", type=float, default=DEFAULT_DELAY,
                    help="Minimální prodleva před každým HTTP požadavkem každého zdroje (výchozí 3 s)")
    ap.add_argument("--sites", nargs="*", default=list(DEFAULT_SITES))
    ap.add_argument("--spam", action="store_true", help="Ukládat záznamy kategorie spam")
    ap.add_argument("--scam", action="store_true", help="Ukládat záznamy kategorie scam")
    ap.add_argument("--safe", action="store_true", help="Ukládat záznamy kategorie safe")
    ap.add_argument("--unknown", action="store_true",
                    help="Přidat unknown jako informaci jen k již existujícím číslům")
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--latest-every", type=float, default=60,
                    help="Každých N minut znovu zkontrolovat čísla s nejnovějším komentářem "
                         "a pak pokračovat ve frontě (výchozí 60, 0 = vypnuto)")
    ap.add_argument("--latest-only", action="store_true",
                    help="Jen jednou zkontrolovat nejnovější čísla a skončit")
    ap.add_argument("--latest-limit", type=int, default=80,
                    help="Max. čísel na jeden průchod nejnovějších (výchozí 80)")
    ap.add_argument("--no-watch", action="store_true",
                    help="Jednorázový běh; u jednoho zdroje vypne výchozí nonstop režim")
    ap.add_argument("--watch", action="store_true",
                    help="Výslovně zapne nonstop režim (automaticky zapnutý pro jeden zdroj)")
    ap.add_argument("--max-age", type=float, default=7,
                    help="Detail čísla se znovu stahuje, až je starší než N dní (výchozí 7)")
    ap.add_argument("--recheck", action="store_true",
                    help="Znovu stáhne všechny uložené detailní URL zdroje včetně dříve přeskočených a neúspěšných (= --max-age 0)")
    ap.add_argument("--no-auto-recheck", action="store_true",
                    help="Nekontrolovat znovu, když nebylo co stáhnout")
    ap.add_argument("--reset-queue", action="store_true",
                    help="Znovu zařadí neúspěšné URL")
    args = ap.parse_args()

    if args.max < 0 or args.delay < 0:
        ap.error("Neplatná hodnota --max nebo --delay")
    # Jeden zdroj běží standardně průběžně. --no-watch je výslovný
    # způsob, jak udělat jednorázový běh; více zdrojů se zpracuje postupně.
    watch = args.watch or (len(args.sites) == 1 and not args.no_watch)
    if watch and (len(args.sites) != 1 or args.latest_every <= 0):
        ap.error("Nonstop režim vyžaduje právě jeden zdroj v --sites a --latest-every > 0")
    selected_categories = {
        category for category, enabled in (
            ("spam", args.spam), ("scam", args.scam),
            ("safe", args.safe), ("unknown", args.unknown),
        ) if enabled
    } or None
    unknown = set(args.sites) - set(SITES)
    if unknown:
        ap.error("Neznámé zdroje: " + ", ".join(sorted(unknown)))

    def on_sigterm(*_):
        raise KeyboardInterrupt()

    signal.signal(signal.SIGTERM, on_sigterm)

    db_path = Path(args.db).expanduser().resolve()
    db = open_db(db_path)
    locks = []

    try:
        if args.status:
            show_status(db)
            return

        for name in args.sites:
            locks.append(lock_source(db_path, name))

        if args.reset_queue and args.sites:
            with write_tx(db):
                db.execute("""
                    UPDATE scrape_queue SET status='pending',attempts=0,last_error=''
                    WHERE status='failed' AND source IN (%s)
                """ % ",".join("?" * len(args.sites)), args.sites)
            print("Neúspěšné URL znovu zařazeny.")

        print("=" * 45)
        print("NUMBERSP SQLITE SCRAPER")
        print("Databáze:", db_path)
        print("Výchozí počet:", count_numbers(db))
        print(
            "Max. počet detailů na zdroj:",
            args.max or "bez omezení",
        )
        print("Nonstop režim:", "ano" if watch else "ne",
              "| nejnovější každých", args.latest_every, "min",
              "| starší detaily po 7 dnech",
              "| kontrola cooldownu každých 120 s")
        print("Zdroje:", ", ".join(args.sites))
        print("Ukládané kategorie:", ", ".join(sorted(selected_categories))
              if selected_categories is not None else "všechny (bez filtru)")
        if selected_categories is not None and "unknown" in selected_categories:
            print("Unknown: pouze doplnění k již existujícím číslům")
        print("=" * 45)

        if args.latest_only:
            for name in args.sites:
                print("\nNEJNOVĚJŠÍ:", name, flush=True)
                fetcher = SiteFetcher(SITES[name]["base"], args.delay, db, name)
                if fetcher.robots is False:
                    print(f"{name}: robots.txt nelze ověřit - přeskočeno", flush=True)
                    continue
                latest_pass(db, name, fetcher, get_parser(name), args.latest_limit)
                retry_locked(update_source, db, name)
            print("\nCelkem v DB:", count_numbers(db))
            return

        for name in args.sites:
            print("\nZPRACOVÁVÁM:", name, flush=True)
            try:
                scrape_site(name, db, args.delay, args.max or float("inf"),
                            0 if args.recheck else args.max_age,
                            not args.no_auto_recheck,
                            args.latest_every, watch, args.latest_limit,
                            selected_categories)
            except KeyboardInterrupt:
                raise
            except Exception as exc:
                print(f"CHYBA ZDROJE {name}: {type(exc).__name__}: {exc}", flush=True)
                try:
                    retry_locked(set_state, db, name, last_error=str(exc)[:300])
                except Exception:
                    pass

        print("\n========== KONEČNÝ STAV ==========")
        print("Celkem v DB:", count_numbers(db))
        print("Databáze:", db_path)

    except KeyboardInterrupt:
        print("\nBĚH PŘERUŠEN. Uložená data zůstávají.")
    finally:
        try:
            db.execute("PRAGMA wal_checkpoint(PASSIVE)")
        except sqlite3.Error:
            pass
        db.close()


if __name__ == "__main__":
    main()
