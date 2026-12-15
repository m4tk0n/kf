#!/usr/bin/env python3
"""Build a compact, deduplicated JSONL database partitioned by country and phone prefix."""
import argparse
import csv
import json
import os
import re
import sqlite3
import shutil
from pathlib import Path

MAX_BYTES = 1_000_000
CATEGORIES = ("scam", "spam", "safe", "neutral", "unknown")
try:
    import phonenumbers
except ImportError:
    phonenumbers = None

# Fallback for environments where the optional phonenumbers package is absent.
CALLING_CODES = {
    "420": "CZ", "421": "SK", "48": "PL", "49": "DE", "43": "AT",
    "44": "GB", "39": "IT", "33": "FR", "34": "ES", "36": "HU",
    "380": "UA", "389": "MK", "30": "GR", "1": "US", "7": "RU",
    "31": "NL", "32": "BE", "41": "CH", "40": "RO", "359": "BG",
}


def partition(number, country):
    """Return ISO2 / first national digit / second national digit."""
    iso = str(country or "").upper()
    national = ""
    if phonenumbers:
        try:
            parsed = phonenumbers.parse(number, None)
            region = phonenumbers.region_code_for_number(parsed)
            if region and re.fullmatch(r"[A-Z]{2}", region):
                iso = region
            national = str(parsed.national_number)
        except Exception:
            pass
    if not national:
        digits = number.lstrip("+")
        calling = None
        for code in sorted(CALLING_CODES, key=len, reverse=True):
            if digits.startswith(code) and (not iso or CALLING_CODES[code] == iso):
                calling = code
                break
        if calling:
            national = digits[len(calling):]
        else:
            national = digits
    if not re.fullmatch(r"[A-Z]{2}", iso):
        iso = "UNKNOWN"
    first = national[0] if national and national[0].isdigit() else "0"
    second = national[1] if len(national) > 1 and national[1].isdigit() else "0"
    return iso, first, second


def build(root: Path, limit: int):
    if limit < 1:
        raise ValueError("Shard limit must be positive")
    db_path = root / ".build.sqlite"
    if db_path.exists():
        db_path.unlink()
    db = sqlite3.connect(db_path)
    db.execute("""CREATE TABLE phones (
        number TEXT PRIMARY KEY, country TEXT, company TEXT, updated_at TEXT,
        scam INTEGER DEFAULT 0, spam INTEGER DEFAULT 0,
        safe INTEGER DEFAULT 0, neutral INTEGER DEFAULT 0,
        unknown INTEGER DEFAULT 0
    )""")
    db.execute("""
        CREATE TABLE votes (
            number TEXT, source TEXT, category TEXT,
            PRIMARY KEY(number, source)
        )
    """)
    # Legacy root-level JSONL files remain readable; new observations are sharded
    # by source and phone prefix to avoid unbounded monolithic files.
    files = sorted(
        [p for p in root.glob("*.jsonl") if p.is_file()]
        + [p for p in (root / "source-data").glob("**/*.jsonl") if p.is_file()]
    )
    for path in files:
        with path.open("r", encoding="utf-8", errors="replace") as fh:
            for line_no, line in enumerate(fh, 1):
                try:
                    row = json.loads(line)
                except json.JSONDecodeError:
                    print(f"[WARN] {path}:{line_no}: invalid JSON, skipped")
                    continue
                if not isinstance(row, dict):
                    continue
                number = row.get("number")
                if not isinstance(number, str) or not number.startswith("+"):
                    continue
                category = row.get("category", "unknown")
                if category not in CATEGORIES:
                    category = "unknown"
                db.execute("""INSERT INTO phones(number,country,company,updated_at)
                    VALUES(?,?,?,?) ON CONFLICT(number) DO UPDATE SET
                    country=COALESCE(NULLIF(phones.country,''), excluded.country),
                    company=COALESCE(NULLIF(phones.company,''), excluded.company),
                    updated_at=CASE
                        WHEN excluded.updated_at IS NULL OR excluded.updated_at=''
                            THEN phones.updated_at
                        WHEN phones.updated_at IS NULL OR phones.updated_at=''
                            THEN excluded.updated_at
                        WHEN excluded.updated_at > phones.updated_at
                            THEN excluded.updated_at
                        ELSE phones.updated_at END""",
                    (number, row.get("country") or "", row.get("company") or "",
                     row.get("fetched_at") or ""))
                # Jeden zdroj má pro číslo pouze jeden aktuální hlas.
                # Novější snapshot přepíše starou kategorii, aby historický scam
                # z téhož zdroje nezůstával navždy započítaný.
                source = str(row.get("source") or path.stem)
                db.execute("""INSERT INTO votes VALUES(?,?,?)
                    ON CONFLICT(number, source) DO UPDATE SET
                    category=excluded.category""", (number, source, category))
        db.commit()

    for category in CATEGORIES:
        db.execute(f"""UPDATE phones SET {category} = (
            SELECT COUNT(*) FROM votes
            WHERE votes.number=phones.number AND votes.category=?
        )""", (category,))
    db.commit()

    out = root / "db"
    staging = root / ".db-next"
    if staging.exists():
        shutil.rmtree(staging)
    staging.mkdir(parents=True)
    handles, sizes, parts = {}, {}, {}
    count = total_bytes = 0
    try:
        cursor = db.execute("""SELECT number,country,company,updated_at,scam,spam,safe,neutral,unknown
                               FROM phones ORDER BY number""")
        for number, country, company, updated_at, scam, spam, safe, neutral, unknown in cursor:
            risk = scam + spam
            if risk > safe:
                kind = "scam" if scam > spam else "spam"
            elif safe > risk:
                kind = "safe"
            elif risk == safe and risk:
                kind = "unknown"
            elif neutral:
                kind = "neutral"
            else:
                kind = "unknown"
            record = {"number": number, "type": kind}
            if country:
                record["country"] = country
            if company:
                record["company"] = company
            if updated_at:
                record["updated_at"] = updated_at
            line = (json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")
            iso, first, second = partition(number, country)
            key = (iso, first, second)
            if key not in handles or (sizes[key] and sizes[key] + len(line) > limit):
                if key in handles:
                    handles[key].flush()
                    os.fsync(handles[key].fileno())
                    handles[key].close()
                parts[key] = parts.get(key, 0) + 1
                directory = staging / iso / first / second
                directory.mkdir(parents=True, exist_ok=True)
                shard = directory / f"phones-{parts[key]:05d}.jsonl"
                handles[key] = shard.open("wb")
                sizes[key] = 0
            handles[key].write(line)
            sizes[key] += len(line)
            total_bytes += len(line)
            count += 1
    finally:
        for handle in handles.values():
            handle.flush()
            os.fsync(handle.fileno())
            handle.close()
        db.close()
        db_path.unlink(missing_ok=True)

    # Keep CTU allocation ranges beside phone records in separate files.
    # Split ranges at every two-digit national-prefix boundary for correct lookup.
    ctu_count = 0
    ctu_files = set()
    ctu_path = root / "ctu_ranges.csv"
    if ctu_path.is_file():
        with ctu_path.open("r", encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            required = {"start", "end", "operator", "valid_from", "valid_to"}
            if not reader.fieldnames or not required.issubset(reader.fieldnames):
                raise ValueError(f"Invalid CTU range CSV headers: {reader.fieldnames}")
            for row in reader:
                start = (row.get("start") or "").strip()
                end = (row.get("end") or "").strip()
                if not (re.fullmatch(r"\d{9}", start) and re.fullmatch(r"\d{9}", end) and start <= end):
                    continue
                for prefix_num in range(int(start[:2]), int(end[:2]) + 1):
                    prefix = f"{prefix_num:02d}"
                    seg_start = max(start, prefix + "0000000")
                    seg_end = min(end, prefix + "9999999")
                    if seg_start > seg_end:
                        continue
                    directory = staging / "CZ" / prefix[0] / prefix[1]
                    directory.mkdir(parents=True, exist_ok=True)
                    target = directory / "ctu-ranges.jsonl"
                    record = {
                        "start": seg_start, "end": seg_end,
                        "operator": (row.get("operator") or "").strip(),
                        "valid_from": (row.get("valid_from") or "").strip(),
                        "valid_to": (row.get("valid_to") or "").strip(),
                        "country": "CZ"
                    }
                    with target.open("a", encoding="utf-8") as out_fh:
                        out_fh.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")
                    ctu_count += 1
                    ctu_files.add(target.relative_to(staging).as_posix())

    shards = sorted(staging.glob("[A-Z]*/[0-9]/[0-9]/phones-*.jsonl"))
    manifest = {
        "format": "jsonl", "encoding": "utf-8",
        "partition": "ISO 3166-1 alpha-2 / first national digit / second national digit",
        "max_shard_bytes": limit, "records": count,
        "ctu_range_segments": ctu_count,
        "ctu_files": sorted(ctu_files),
        "shards": [{"file": p.relative_to(staging).as_posix(), "bytes": p.stat().st_size}
                   for p in shards],
    }
    tmp = staging / "manifest.json.tmp"
    with tmp.open("w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, staging / "manifest.json")
    previous = root / ".db-previous"
    if previous.exists():
        shutil.rmtree(previous)
    if out.exists():
        os.replace(out, previous)
    os.replace(staging, out)
    if previous.exists():
        shutil.rmtree(previous)
    print(f"Database: {count} unique numbers, {len(shards)} shards, {total_bytes} bytes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="numbersp")
    parser.add_argument("--max-bytes", type=int, default=MAX_BYTES)
    args = parser.parse_args()
    build(Path(args.out), args.max_bytes)
