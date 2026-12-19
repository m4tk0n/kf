#!/usr/bin/env python3
"""Import phone JSONL sources and CTU ranges into a persistent SQLite database."""
import argparse
import csv
import hashlib
import json
import sqlite3
import time
from pathlib import Path

try:
    from numbersp.parsers.presentation import build_presentation
except ModuleNotFoundError:  # direct execution: python numbersp/build_sqlite.py
    from parsers.presentation import build_presentation

CATEGORIES = {"scam", "spam", "safe", "neutral", "unknown"}
BATCH_SIZE = 1000


SCHEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS phones (
    number TEXT PRIMARY KEY,
    country TEXT NOT NULL DEFAULT '',
    company TEXT NOT NULL DEFAULT '',
    updated_at TEXT NOT NULL DEFAULT ''
) WITHOUT ROWID;

CREATE TABLE IF NOT EXISTS votes (
    number TEXT NOT NULL REFERENCES phones(number) ON DELETE CASCADE,
    source TEXT NOT NULL,
    category TEXT NOT NULL CHECK(category IN ('scam','spam','safe','neutral','unknown')),
    fetched_at TEXT NOT NULL DEFAULT '',
    PRIMARY KEY(number, source)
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
    presentation_label TEXT NOT NULL DEFAULT 'Nelze spolehlivě určit',
    presentation_json TEXT NOT NULL DEFAULT '{}',
    raw_json TEXT NOT NULL,
    PRIMARY KEY(source, number)
) WITHOUT ROWID;

CREATE TABLE IF NOT EXISTS sources (
    source TEXT PRIMARY KEY,
    path TEXT NOT NULL,
    file_size INTEGER NOT NULL DEFAULT 0,
    sha256 TEXT NOT NULL DEFAULT '',
    records_seen INTEGER NOT NULL DEFAULT 0,
    records_imported INTEGER NOT NULL DEFAULT 0,
    imported_at TEXT NOT NULL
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
    UNIQUE(start, end, operator, valid_from, valid_to)
);

CREATE INDEX IF NOT EXISTS idx_votes_category ON votes(category, number);
CREATE INDEX IF NOT EXISTS idx_votes_source ON votes(source, number);
CREATE INDEX IF NOT EXISTS idx_ctu_prefix_start ON ctu_ranges(prefix2, start);
CREATE INDEX IF NOT EXISTS idx_ctu_start_end ON ctu_ranges(start, end);

CREATE VIEW IF NOT EXISTS phone_summary AS
SELECT
    p.number, p.country, p.company, p.updated_at,
    SUM(CASE WHEN v.category='scam' THEN 1 ELSE 0 END) AS scam_sources,
    SUM(CASE WHEN v.category='spam' THEN 1 ELSE 0 END) AS spam_sources,
    SUM(CASE WHEN v.category='safe' THEN 1 ELSE 0 END) AS safe_sources,
    SUM(CASE WHEN v.category='neutral' THEN 1 ELSE 0 END) AS neutral_sources,
    SUM(CASE WHEN v.category='unknown' THEN 1 ELSE 0 END) AS unknown_sources
FROM phones p
LEFT JOIN votes v ON v.number=p.number
GROUP BY p.number;
"""


def sha256_file(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def connect(db_path):
    db_path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(str(db_path), timeout=60)
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("PRAGMA synchronous=NORMAL")
    db.execute("PRAGMA temp_store=MEMORY")
    db.execute("PRAGMA cache_size=-64000")
    db.execute("PRAGMA busy_timeout=60000")
    db.executescript(SCHEMA)
    ensure_source_record_columns(db)
    db.commit()
    return db


def ensure_source_record_columns(db):
    """Migrate older databases while preserving existing source JSON."""
    existing = {row[1] for row in db.execute("PRAGMA table_info(source_records)")}
    additions = {
        "source_category": "TEXT NOT NULL DEFAULT 'unknown'",
        "source_label": "TEXT NOT NULL DEFAULT ''",
        "category_source": "TEXT NOT NULL DEFAULT ''",
        "company": "TEXT NOT NULL DEFAULT ''",
        "source_url": "TEXT NOT NULL DEFAULT ''",
        "source_data_json": "TEXT NOT NULL DEFAULT '{}'",
        "presentation_status": "TEXT NOT NULL DEFAULT 'uncertain'",
        "presentation_label": "TEXT NOT NULL DEFAULT 'Nelze spolehlivě určit'",
        "presentation_json": "TEXT NOT NULL DEFAULT '{}'",
    }
    added_columns = []
    for column, declaration in additions.items():
        if column not in existing:
            db.execute(f"ALTER TABLE source_records ADD COLUMN {column} {declaration}")
            added_columns.append(column)

    # Preserve and index metadata already present in legacy raw_json snapshots.
    if added_columns:
        for source, number, raw_json in db.execute(
            "SELECT source,number,raw_json FROM source_records"
        ).fetchall():
            try:
                record = json.loads(raw_json)
            except (TypeError, json.JSONDecodeError):
                continue
            if not isinstance(record, dict):
                continue
            source_data = record.get("source_data")
            if not isinstance(source_data, dict):
                source_data = {}
            presentation = record.get("presentation")
            if not isinstance(presentation, dict):
                presentation = build_presentation(
                    record.get("category"), record.get("company"),
                    record.get("source_label"), record.get("category_source"), source_data,
                )
            company = str(record.get("company") or "")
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
                company, company,
                record.get("url") or record.get("source_url") or "",
                json.dumps(source_data, ensure_ascii=False, separators=(",", ":")),
                presentation.get("status", "uncertain"),
                presentation.get("label", "Nelze spolehlivě určit"),
                json.dumps(presentation, ensure_ascii=False, separators=(",", ":")),
                source, number,
            ))

    db.execute("""
        CREATE INDEX IF NOT EXISTS idx_source_records_source_category
        ON source_records(source,source_category,number)
    """)


def import_jsonl(db, path, root):
    source_name = path.stem
    seen = imported = 0
    batch = 0
    print(f"\n[JSONL] {path.relative_to(root)}", flush=True)

    with path.open("r", encoding="utf-8", errors="replace") as f:
        for line_no, line in enumerate(f, 1):
            if not line.strip():
                continue
            seen += 1
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                print(f"[WARN] {path}:{line_no}: neplatný JSON", flush=True)
                continue
            if not isinstance(row, dict):
                continue

            number = row.get("number")
            if not isinstance(number, str) or not number.startswith("+"):
                continue

            source = str(row.get("source") or source_name)
            category = row.get("category", row.get("type", "unknown"))
            if category not in CATEGORIES:
                category = "unknown"
            fetched_at = str(row.get("fetched_at") or row.get("updated_at") or "")
            country = str(row.get("country") or "")
            company = str(row.get("company") or row.get("name") or "")
            raw = json.dumps(row, ensure_ascii=False, separators=(",", ":"))

            db.execute("""
                INSERT INTO phones(number,country,company,updated_at)
                VALUES(?,?,?,?)
                ON CONFLICT(number) DO UPDATE SET
                    country=CASE WHEN phones.country='' THEN excluded.country ELSE phones.country END,
                    company=CASE WHEN phones.company='' AND excluded.company<>'' THEN excluded.company ELSE phones.company END,
                    updated_at=MAX(phones.updated_at, excluded.updated_at)
            """, (number, country, company, fetched_at))

            db.execute("""
                INSERT INTO votes(number,source,category,fetched_at)
                VALUES(?,?,?,?)
                ON CONFLICT(number,source) DO UPDATE SET
                    category=excluded.category,
                    fetched_at=excluded.fetched_at
                WHERE excluded.fetched_at >= votes.fetched_at
            """, (number, source, category, fetched_at))

            source_data = row.get("source_data")
            if not isinstance(source_data, dict):
                source_data = {}
            presentation = row.get("presentation")
            if not isinstance(presentation, dict):
                presentation = build_presentation(
                    category, company, row.get("source_label"),
                    row.get("category_source"), source_data,
                )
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
                WHERE excluded.fetched_at >= source_records.fetched_at
            """, (
                source, number, fetched_at, category,
                str(row.get("source_label") or ""),
                str(row.get("category_source") or ""),
                company, str(row.get("url") or row.get("source_url") or ""),
                json.dumps(source_data, ensure_ascii=False, separators=(",", ":")),
                presentation.get("status", "uncertain"),
                presentation.get("label", "Nelze spolehlivě určit"),
                json.dumps(presentation, ensure_ascii=False, separators=(",", ":")),
                raw,
            ))

            imported += 1
            batch += 1
            if batch >= BATCH_SIZE:
                db.commit()
                print(f"  zpracováno {seen:,} řádků; platných {imported:,}", flush=True)
                batch = 0

    db.commit()
    rel = str(path.relative_to(root))
    db.execute("""
        INSERT INTO sources(source,path,file_size,sha256,records_seen,records_imported,imported_at)
        VALUES(?,?,?,?,?,?,?)
        ON CONFLICT(source) DO UPDATE SET
            path=excluded.path, file_size=excluded.file_size,
            sha256=excluded.sha256, records_seen=excluded.records_seen,
            records_imported=excluded.records_imported, imported_at=excluded.imported_at
    """, (source_name, rel, path.stat().st_size, sha256_file(path), seen, imported, time.strftime("%Y-%m-%dT%H:%M:%S%z")))
    db.commit()
    print(f"  hotovo: {seen:,} řádků, {imported:,} platných záznamů", flush=True)


def import_ctu(db, csv_path):
    if not csv_path.is_file():
        print(f"\n[ČTÚ] CSV nenalezeno: {csv_path}", flush=True)
        return
    print(f"\n[ČTÚ] {csv_path}", flush=True)
    inserted = 0
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        required = {"start", "end", "operator", "valid_from", "valid_to"}
        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            raise ValueError(f"Neplatné hlavičky ČTÚ CSV: {reader.fieldnames}")
        for row in reader:
            start = (row.get("start") or "").strip()
            end = (row.get("end") or "").strip()
            if len(start) != 9 or len(end) != 9 or not start.isdigit() or not end.isdigit() or start > end:
                continue
            operator = (row.get("operator") or "").strip()
            valid_from = (row.get("valid_from") or "").strip()
            valid_to = (row.get("valid_to") or "").strip()
            db.execute("""
                INSERT INTO ctu_ranges(start,end,operator,valid_from,valid_to,country,prefix2)
                VALUES(?,?,?,?,?,'CZ',?)
            """, (start, end, operator, valid_from, valid_to, start[:2]))
            inserted += 1
            if inserted % BATCH_SIZE == 0:
                db.commit()
                print(f"  importováno {inserted:,} rozsahů", flush=True)
    db.commit()
    db.execute("""
        INSERT INTO sources(source,path,file_size,sha256,records_seen,records_imported,imported_at)
        VALUES('ctu_ranges',?,?,?, ?,?,?)
        ON CONFLICT(source) DO UPDATE SET
            path=excluded.path,file_size=excluded.file_size,sha256=excluded.sha256,
            records_seen=excluded.records_seen,records_imported=excluded.records_imported,
            imported_at=excluded.imported_at
    """, (str(csv_path), csv_path.stat().st_size, sha256_file(csv_path), inserted, inserted, time.strftime("%Y-%m-%dT%H:%M:%S%z")))
    db.commit()
    print(f"  hotovo: {inserted:,} rozsahů ČTÚ", flush=True)


def main():
    parser = argparse.ArgumentParser(description="Naplní trvalou SQLite databázi z JSONL a ČTÚ CSV.")
    parser.add_argument("--input", default=".", help="Adresář projektu se zdrojovými JSONL a ctu_ranges.csv")
    parser.add_argument("--db", default=str(Path.home() / "numbersp" / "numbers.db"), help="Cesta k SQLite databázi")
    args = parser.parse_args()

    root = Path(args.input).expanduser().resolve()
    db_path = Path(args.db).expanduser().resolve()
    if not root.is_dir():
        raise SystemExit(f"Vstupní adresář neexistuje: {root}")

    files = sorted(
        [p for p in root.glob("*.jsonl") if p.is_file()] +
        [p for p in (root / "source-data").rglob("*.jsonl") if p.is_file()]
    )
    print(f"Vstup: {root}", flush=True)
    print(f"Databáze: {db_path}", flush=True)
    print(f"JSONL souborů: {len(files)}", flush=True)

    db = connect(db_path)
    try:
        for path in files:
            import_jsonl(db, path, root)
        import_ctu(db, root / "ctu_ranges.csv")
        db.execute("PRAGMA optimize")
        db.commit()

        phones = db.execute("SELECT COUNT(*) FROM phones").fetchone()[0]
        votes = db.execute("SELECT COUNT(*) FROM votes").fetchone()[0]
        ranges = db.execute("SELECT COUNT(*) FROM ctu_ranges").fetchone()[0]
        sources = db.execute("SELECT COUNT(*) FROM sources").fetchone()[0]
        print("\n========== SOUHRN ==========", flush=True)
        print(f"Telefonní čísla: {phones:,}", flush=True)
        print(f"Hodnocení zdrojů: {votes:,}", flush=True)
        print(f"Rozsahy ČTÚ: {ranges:,}", flush=True)
        print(f"Evidence zdrojů: {sources:,}", flush=True)
        print(f"Velikost DB: {db_path.stat().st_size:,} B", flush=True)
        print("Hotovo. Databáze zůstává uložena.", flush=True)
    finally:
        db.close()


if __name__ == "__main__":
    main()
