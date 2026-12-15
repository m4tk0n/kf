#!/usr/bin/env python3
"""Build a compact, deduplicated JSONL database from per-source observations."""
import argparse
import json
import os
import sqlite3
import shutil
from pathlib import Path

MAX_BYTES = 1_000_000
CATEGORIES = ("scam", "spam", "safe", "neutral", "unknown")


def build(root: Path, limit: int):
    db_path = root / ".build.sqlite"
    if db_path.exists():
        db_path.unlink()
    db = sqlite3.connect(db_path)
    db.execute("""CREATE TABLE phones (
        number TEXT PRIMARY KEY, country TEXT, company TEXT,
        scam INTEGER DEFAULT 0, spam INTEGER DEFAULT 0,
        safe INTEGER DEFAULT 0, neutral INTEGER DEFAULT 0,
        unknown INTEGER DEFAULT 0, sources TEXT DEFAULT ''
    )""")
    files = sorted(p for p in root.glob("*.jsonl") if p.is_file())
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
                source = str(row.get("source") or path.stem)
                db.execute("""INSERT INTO phones(number,country,company,sources)
                    VALUES(?,?,?,?) ON CONFLICT(number) DO UPDATE SET
                    country=COALESCE(NULLIF(phones.country,''), excluded.country),
                    company=COALESCE(NULLIF(phones.company,''), excluded.company),
                    sources=CASE WHEN instr(','||phones.sources||',', ','||?||',')=0
                      THEN CASE WHEN phones.sources='' THEN ? ELSE phones.sources||','||? END
                      ELSE phones.sources END""",
                    (number, row.get("country") or "", row.get("company") or "",
                     source, source, source, source))
                db.execute(f"UPDATE phones SET {category}={category}+1 WHERE number=?", (number,))
        db.commit()

    out = root / "db"
    staging = root / ".db-next"
    if staging.exists():
        shutil.rmtree(staging)
    staging.mkdir(parents=True)
    part = 1
    size = 0
    count = 0
    total_bytes = 0
    fh = None
    try:
        cursor = db.execute("""SELECT number,country,company,scam,spam,safe,neutral,unknown,sources
                               FROM phones ORDER BY number""")
        for number, country, company, scam, spam, safe, neutral, unknown, sources in cursor:
            risk = scam + spam
            if risk > safe:
                kind = "scam" if scam > spam else "spam"
            elif safe > risk:
                kind = "safe"
            elif risk == safe and risk:
                kind = "mixed"
            elif neutral:
                kind = "neutral"
            else:
                kind = "unknown"
            record = {"number": number, "type": kind}
            if country:
                record["country"] = country
            if company:
                record["company"] = company
            line = (json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")
            if fh is None or (size and size + len(line) > limit):
                if fh:
                    fh.flush()
                    os.fsync(fh.fileno())
                    fh.close()
                path = staging / f"phones-{part:05d}.jsonl"
                fh = path.open("wb")
                part += 1
                size = 0
            fh.write(line)
            size += len(line)
            total_bytes += len(line)
            count += 1
    finally:
        if fh:
            fh.flush()
            os.fsync(fh.fileno())
            fh.close()
        db.close()
        db_path.unlink(missing_ok=True)

    shards = sorted(staging.glob("phones-*.jsonl"))
    manifest = {"format": "jsonl", "encoding": "utf-8", "max_shard_bytes": limit,
                "records": count, "shards": [{"file": p.name, "bytes": p.stat().st_size}
                                             for p in shards]}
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
