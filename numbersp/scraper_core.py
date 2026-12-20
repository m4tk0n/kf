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

try:
    from .source_config import (SITES, DEFAULT_SITES, normalize, UA, HEADERS,
                                DEFAULT_DELAY, HTTP_TIMEOUT, ROBOTS_TIMEOUT,
                                RETRYABLE_HTTP_STATUSES)
    from .http_client import retry_timestamp, retry_delay
    from .parsers import get as get_parser
    from .parsers.presentation import build_presentation, normalize_category, update_unknown_streak
except ImportError:
    from source_config import (SITES, DEFAULT_SITES, normalize, UA, HEADERS,
                               DEFAULT_DELAY, HTTP_TIMEOUT, ROBOTS_TIMEOUT,
                               RETRYABLE_HTTP_STATUSES)
    from http_client import retry_timestamp, retry_delay
    from parsers import get as get_parser
    from parsers.presentation import build_presentation, normalize_category, update_unknown_streak

DEFAULT_DB = "~/numbersp/numbers.db"
BUSY_TIMEOUT = 60
CATEGORIES = ("scam", "spam", "safe", "neutral", "unknown")


# ---------------------------------------------------------------- pomocné

def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def timestamp():
    return datetime.now(timezone.utc).timestamp()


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

CREATE TABLE IF NOT EXISTS scrape_discovery_overflow (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source TEXT NOT NULL,
    url TEXT NOT NULL,
    hint TEXT,
    created_at TEXT NOT NULL,
    UNIQUE(source,url)
);

CREATE INDEX IF NOT EXISTS idx_discovery_overflow_source_id
ON scrape_discovery_overflow(source,id);

CREATE TABLE IF NOT EXISTS source_cursor (
    source TEXT PRIMARY KEY,
    value TEXT NOT NULL DEFAULT ''
) WITHOUT ROWID;

CREATE TABLE IF NOT EXISTS queue_validation (
    source TEXT PRIMARY KEY,
    version TEXT NOT NULL DEFAULT '',
    last_id INTEGER NOT NULL DEFAULT 0,
    updated_at TEXT NOT NULL DEFAULT ''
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


def save_record(db, record, selected_categories=None):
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
        # Apply the category filter inside the write transaction so concurrent
        # scraper sessions cannot create a new phone from an unknown result.
        if selected_categories is not None:
            if category not in selected_categories:
                return None
            if category == "unknown" and not db.execute(
                "SELECT 1 FROM phones WHERE number=?", (number,)
            ).fetchone():
                return None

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


MAX_PENDING_URLS_PER_SOURCE = 500
MAX_QUEUE_ROWS_PER_SOURCE = 1000


def add_urls(db, source, items):
    """Persist every discovered URL while keeping only 500 active per source.

    Overflow is stored in SQLite, not discarded. The runner promotes it to the
    active queue as soon as there is room, so a busy source cannot lose links
    from a large listing or a multi-page WordPress response.
    """
    if not items:
        return 0
    pattern = SITES.get(source, {}).get("num_re")
    valid_items = []
    seen = set()
    for url, hint in items:
        if url in seen:
            continue
        seen.add(url)
        if pattern:
            match = re.match(pattern, unquote(urlparse(url).path))
            if match and not normalize(match.group(1))[0]:
                continue
        valid_items.append((url, hint))
    if not valid_items:
        return 0

    with write_tx(db):
        pending = db.execute(
            "SELECT COUNT(*) FROM scrape_queue WHERE source=? AND status='pending'",
            (source,),
        ).fetchone()[0]
        room = max(0, MAX_PENDING_URLS_PER_SOURCE - pending)
        stamp = now()
        before = db.total_changes

        active_items = valid_items[:room]
        overflow_items = valid_items[room:]

        if active_items:
            db.executemany("""
                INSERT OR IGNORE INTO scrape_queue(source,url,hint,created_at)
                SELECT ?,?,?,?
                WHERE NOT EXISTS (
                    SELECT 1 FROM scrape_discovery_overflow
                    WHERE source=? AND url=?
                )
            """, [
                (source, url, hint, stamp, source, url)
                for url, hint in active_items
            ])

        if overflow_items:
            db.executemany("""
                INSERT OR IGNORE INTO scrape_discovery_overflow(source,url,hint,created_at)
                SELECT ?,?,?,?
                WHERE NOT EXISTS (
                    SELECT 1 FROM scrape_queue WHERE source=? AND url=?
                )
            """, [
                (source, url, hint, stamp, source, url)
                for url, hint in overflow_items
            ])

        added = db.total_changes - before

        # Keep a small amount of completed history for refresh/deduplication.
        excess = db.execute(
            "SELECT MAX(0, COUNT(*) - ?) FROM scrape_queue WHERE source=?",
            (MAX_QUEUE_ROWS_PER_SOURCE, source),
        ).fetchone()[0]
        if excess:
            db.execute("""
                DELETE FROM scrape_queue WHERE id IN (
                    SELECT id FROM scrape_queue
                    WHERE source=? AND status<>'pending'
                    ORDER BY id LIMIT ?
                )
            """, (source, excess))
    return added


def complete_discovered_url(db, source, url, status="done", error=""):
    """Finish a URL fetched by the latest-pass path and remove any deferred copy."""
    if status not in {"done", "skipped", "notfound"}:
        raise ValueError("Invalid completed URL status")
    with write_tx(db):
        db.execute("""
            UPDATE scrape_queue
            SET status=?,attempts=0,last_error=?,finished_at=?
            WHERE source=? AND url=? AND status='pending'
        """, (status, error[:300], now(), source, url))
        db.execute(
            "DELETE FROM scrape_discovery_overflow WHERE source=? AND url=?",
            (source, url),
        )


def promote_discovery_overflow(db, source, limit=MAX_PENDING_URLS_PER_SOURCE):
    """Move deferred discoveries into the active queue without dropping URLs."""
    pending = db.execute(
        "SELECT COUNT(*) FROM scrape_queue WHERE source=? AND status='pending'",
        (source,),
    ).fetchone()[0]
    room = max(0, min(limit, MAX_PENDING_URLS_PER_SOURCE - pending))
    if not room:
        return 0

    rows = db.execute("""
        SELECT id,url,hint,created_at
        FROM scrape_discovery_overflow
        WHERE source=?
        ORDER BY id
        LIMIT ?
    """, (source, room)).fetchall()
    if not rows:
        return 0

    with write_tx(db):
        before = db.total_changes
        db.executemany("""
            INSERT OR IGNORE INTO scrape_queue(source,url,hint,created_at)
            VALUES(?,?,?,?)
        """, [(source, row["url"], row["hint"], row["created_at"]) for row in rows])
        db.executemany(
            "DELETE FROM scrape_discovery_overflow WHERE id=?",
            [(row["id"],) for row in rows],
        )
        excess = db.execute(
            "SELECT MAX(0, COUNT(*) - ?) FROM scrape_queue WHERE source=?",
            (MAX_QUEUE_ROWS_PER_SOURCE, source),
        ).fetchone()[0]
        if excess:
            db.execute("""
                DELETE FROM scrape_queue WHERE id IN (
                    SELECT id FROM scrape_queue
                    WHERE source=? AND status<>'pending'
                    ORDER BY id LIMIT ?
                )
            """, (source, excess))
    return len(rows)


# Bump when the URL/number validation rules change; every source's pending
# queue is then re-validated exactly once.
QUEUE_VALIDATION_VERSION = "1"


def _save_validation_marker(db, source, last_id):
    with write_tx(db):
        db.execute("""
            INSERT INTO queue_validation(source,version,last_id,updated_at)
            VALUES(?,?,?,?)
            ON CONFLICT(source) DO UPDATE SET
                version=excluded.version,
                last_id=excluded.last_id,
                updated_at=excluded.updated_at
        """, (source, QUEUE_VALIDATION_VERSION, last_id, now()))


def skip_invalid_detail_queue(db, source, progress_seconds=30, checkpoint_every=1000):
    """Validate pending detail URLs ONCE, strictly one row at a time.

    New URLs are already validated in add_urls(), so only rows that predate
    that check need inspection. The highest queue id already validated is kept
    in queue_validation, which makes every later run O(1) instead of a rescan of
    millions of historical rows. The scan is resumable: an interrupted run
    re-checks at most `checkpoint_every` rows.

    Invalid detail URLs are marked skipped (last_error='invalid_phone_number');
    nothing is deleted. Seed/listing URLs never match num_re and stay pending.
    Only one queue row is held in memory at a time.
    """
    pattern = SITES.get(source, {}).get("num_re")
    if not pattern:
        return 0

    state = db.execute(
        "SELECT version,last_id FROM queue_validation WHERE source=?", (source,)
    ).fetchone()
    start = state["last_id"] if state and state["version"] == QUEUE_VALIDATION_VERSION else 0
    upper = db.execute(
        "SELECT COALESCE(MAX(id),0) FROM scrape_queue WHERE source=?", (source,)
    ).fetchone()[0]

    if start >= upper:
        print(f"[{source}] Kontrola fronty: už ověřeno (do položky {start}), přeskakuji.",
              flush=True)
        return 0

    print(f"[{source}] Kontrola fronty (jednorázová): ověřuji položky {start + 1}-{upper}, "
          "po jedné.", flush=True)
    last_id, checked, skipped = start, 0, 0
    samples = []
    last_report = time.time()
    while last_id < upper:
        row = db.execute(
            """SELECT id,url FROM scrape_queue
               WHERE source=? AND status='pending' AND id>? AND id<=?
               ORDER BY id LIMIT 1""",
            (source, last_id, upper),
        ).fetchone()
        if row is None:
            last_id = upper
            break
        last_id = row["id"]
        checked += 1

        match = re.match(pattern, unquote(urlparse(row["url"]).path))
        if match and not normalize(match.group(1))[0]:
            def mark(item_id=row["id"]):
                with write_tx(db):
                    return db.execute(
                        """UPDATE scrape_queue
                           SET status='skipped',last_error='invalid_phone_number',finished_at=?
                           WHERE id=? AND source=? AND status='pending'""",
                        (now(), item_id, source),
                    ).rowcount
            skipped += retry_locked(mark)
            if len(samples) < 5:
                samples.append(row["url"])

        if checked % checkpoint_every == 0:
            retry_locked(_save_validation_marker, db, source, last_id)
        if time.time() - last_report >= progress_seconds:
            print(f"[{source}] Kontrola fronty: ověřeno {checked}, "
                  f"neplatných vyřazeno {skipped} (položka {last_id}/{upper}).", flush=True)
            last_report = time.time()

    retry_locked(_save_validation_marker, db, source, last_id)
    print(f"[{source}] Kontrola fronty hotova: ověřeno {checked} čekajících URL, "
          f"neplatných vyřazeno {skipped}.", flush=True)
    for url in samples:
        print(f"[{source}]   příklad neplatné URL: {url}", flush=True)
    return skipped


def refresh_known_urls(db, source, pattern, max_age_days=7, window=20000):
    """Re-queue list pages on every run and details at most once per max_age_days
    (0 = every completed/skipped/failed detail). Works in SQL on id windows, so
    neither URLs nor ids are loaded into memory and each write stays short.
    URLs rejected as invalid phone numbers are never re-queued."""
    cutoff = datetime.fromtimestamp(
        timestamp() - max_age_days * 86400 + (5 if max_age_days <= 0 else 0), timezone.utc
    ).isoformat(timespec="seconds")

    if max_age_days <= 0:
        # --recheck is an explicit full refresh (important for Tellows, where
        # older parsers may have skipped pages before metadata was saved).
        cond = ("status IN ('done','skipped','failed') "
                "AND last_error<>'invalid_phone_number'")
        params = []
    else:
        cond = "(status='done' AND finished_at<=?"
        params = [cutoff]          # '' (never finished) sorts below any timestamp
        if source == "tellows":
            cond += " OR (status='skipped' AND last_error='tellows_no_reviews')"
        cond += ")"

    bounds = db.execute(
        "SELECT MIN(id),MAX(id) FROM scrape_queue WHERE source=?", (source,)
    ).fetchone()
    if bounds[0] is None:
        return 0

    refreshed = 0
    for low in range(bounds[0], bounds[1] + 1, window):
        with write_tx(db):
            cur = db.execute(
                f"""UPDATE scrape_queue
                    SET status='pending', attempts=0, last_error='', finished_at=''
                    WHERE source=? AND id>=? AND id<? AND {cond}""",
                [source, low, low + window] + params,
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


# Source cooldown state and recovery
def pause_source(db, name, until, status, error):
    retry_locked(set_state, db, name, paused_until=until,
                 last_status=status, last_error=error)
    when = datetime.fromtimestamp(until, timezone.utc).isoformat(timespec="seconds")
    print(f"{name}: {error}, zdroj pozastaven do {when}", flush=True)


def wait_for_source_resume(db, name, fetcher=None, probe_url=None):
    """Cooldown nejvýše 3600 s; každých 120 s aktivně ověří dostupnost webu."""
    probe_session = fetcher.session if fetcher else requests.Session()
    if fetcher is None:
        probe_session.headers.update({"User-Agent": UA, **HEADERS})
    probe_base = probe_url or (fetcher.base if fetcher else SITES[name]["base"].rstrip("/"))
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
            probe_target = probe_url or (probe_base + "/")
            response = probe_session.get(probe_target, timeout=HTTP_TIMEOUT)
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


