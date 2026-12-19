
#!/usr/bin/env python3
"""Build a deduplicated JSONL phone database."""

import argparse
import csv
import json
import os
import re
import sqlite3
import shutil
import hashlib
from pathlib import Path

try:
    from numbersp.parsers.presentation import build_presentation
except ModuleNotFoundError:
    from parsers.presentation import build_presentation

MAX_BYTES = 1_000_000

CATEGORIES = (
    "scam",
    "spam",
    "safe",
    "neutral",
    "unknown",
)

CALLING_CODES = {
    "420": "CZ", "421": "SK", "48": "PL",
    "49": "DE", "43": "AT", "44": "GB",
    "39": "IT", "33": "FR", "34": "ES",
    "36": "HU", "380": "UA", "389": "MK",
    "30": "GR", "1": "US", "7": "RU",
    "31": "NL", "32": "BE", "41": "CH",
    "40": "RO", "359": "BG",
}

try:
    import phonenumbers
except ImportError:
    phonenumbers = None


def partition(number, country):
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

        calling = next(
            (
                code
                for code in sorted(
                    CALLING_CODES,
                    key=len,
                    reverse=True,
                )
                if digits.startswith(code)
                and (
                    not iso
                    or CALLING_CODES[code] == iso
                )
            ),
            None,
        )

        national = (
            digits[len(calling):]
            if calling
            else digits
        )

    if not re.fullmatch(r"[A-Z]{2}", iso):
        iso = "UNKNOWN"

    return (
        iso,
        national[0] if national and national[0].isdigit() else "0",
        national[1] if len(national) > 1 and national[1].isdigit() else "0",
    )


def file_hash(path):
    digest = hashlib.sha256()

    with path.open("rb") as fh:
        while True:
            chunk = fh.read(65536)

            if not chunk:
                break

            digest.update(chunk)

    return digest.digest()


def sync_database(staging, out):
    """Replace only changed files."""

    out.mkdir(parents=True, exist_ok=True)

    staged_files = {
        p.relative_to(staging)
        for p in staging.rglob("*")
        if p.is_file()
    }

    existing_files = {
        p.relative_to(out)
        for p in out.rglob("*")
        if p.is_file()
    }

    changed = 0
    unchanged = 0
    removed = 0

    for relative in sorted(staged_files):

        source = staging / relative
        target = out / relative

        same = (
            target.is_file()
            and target.stat().st_size == source.stat().st_size
            and file_hash(source) == file_hash(target)
        )

        if same:
            unchanged += 1
            continue

        target.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        os.replace(source, target)
        changed += 1

    for relative in sorted(existing_files - staged_files):

        target = out / relative
        target.unlink()
        removed += 1

    for directory in sorted(
        (
            p for p in out.rglob("*")
            if p.is_dir()
        ),
        key=lambda p: len(p.parts),
        reverse=True,
    ):
        try:
            directory.rmdir()
        except OSError:
            pass

    shutil.rmtree(
        staging,
        ignore_errors=True,
    )

    print(
        f"DB: změněno {changed}, "
        f"beze změny {unchanged}, "
        f"odstraněno {removed}",
        flush=True,
    )


def build(root: Path, limit: int):

    if limit < 1:
        raise ValueError(
            "Shard limit must be positive"
        )

    root.mkdir(
        parents=True,
        exist_ok=True,
    )

    db_path = root / ".build.sqlite"
    db_path.unlink(missing_ok=True)

    db = sqlite3.connect(db_path)

    db.execute("""
        CREATE TABLE phones (
            number TEXT PRIMARY KEY,
            country TEXT,
            company TEXT,
            updated_at TEXT,
            scam INTEGER DEFAULT 0,
            spam INTEGER DEFAULT 0,
            safe INTEGER DEFAULT 0,
            neutral INTEGER DEFAULT 0,
            unknown INTEGER DEFAULT 0
        )
    """)

    db.execute("""
        CREATE TABLE votes (
            number TEXT,
            source TEXT,
            category TEXT,
            fetched_at TEXT,
            PRIMARY KEY(number, source)
        )
    """)

    # Preserve the latest source-specific evidence for the exported app database.
    db.execute("""
        CREATE TABLE source_records (
            number TEXT NOT NULL,
            source TEXT NOT NULL,
            source_category TEXT NOT NULL DEFAULT 'unknown',
            source_label TEXT NOT NULL DEFAULT '',
            category_source TEXT NOT NULL DEFAULT '',
            company TEXT NOT NULL DEFAULT '',
            source_url TEXT NOT NULL DEFAULT '',
            source_data_json TEXT NOT NULL DEFAULT '{}',
            presentation_status TEXT NOT NULL DEFAULT 'uncertain',
            presentation_label TEXT NOT NULL DEFAULT 'Nelze spolehlivě určit',
            presentation_json TEXT NOT NULL DEFAULT '{}',
            fetched_at TEXT NOT NULL DEFAULT '',
            PRIMARY KEY(number, source)
        )
    """)

    files = sorted(
        [
            p for p in root.glob("*.jsonl")
            if p.is_file()
        ]
        +
        [
            p for p in (
                root / "source-data"
            ).glob("**/*.jsonl")
            if p.is_file()
        ]
    )

    total_input = sum(
        p.stat().st_size
        for p in files
    )

    processed_bytes = 0
    next_report = 5

    print(
        f"Připravuji databázi: {len(files)} zdrojových souborů",
        flush=True,
    )

    for path in files:

        with path.open(
            "r",
            encoding="utf-8",
            errors="replace",
        ) as fh:

            for line_no, line in enumerate(fh, 1):

                processed_bytes += len(
                    line.encode("utf-8")
                )

                if total_input:
                    percent = min(
                        100,
                        int(
                            processed_bytes
                            * 100
                            / total_input
                        ),
                    )

                    if percent >= next_report:
                        print(
                            f"\rPřevádím do DB: {percent} %",
                            end="",
                            flush=True,
                        )

                        next_report = percent + 5

                try:
                    row = json.loads(line)

                except json.JSONDecodeError:
                    print(
                        f"\n[WARN] {path}:{line_no}: "
                        "invalid JSON, skipped",
                        flush=True,
                    )
                    continue

                if not isinstance(row, dict):
                    continue

                number = row.get("number")

                if (
                    not isinstance(number, str)
                    or not number.startswith("+")
                ):
                    continue

                category = row.get(
                    "category",
                    "unknown",
                )

                if category not in CATEGORIES:
                    category = "unknown"

                source = str(
                    row.get("source") or path.stem
                )

                fetched_at = row.get(
                    "fetched_at"
                ) or ""
                company = str(row.get("company") or row.get("name") or "")

                db.execute("""
                    INSERT INTO phones(
                        number,
                        country,
                        company,
                        updated_at
                    )
                    VALUES(?,?,?,?)

                    ON CONFLICT(number)
                    DO UPDATE SET
                        country=COALESCE(
                            NULLIF(phones.country,''),
                            excluded.country
                        ),
                        company=COALESCE(
                            NULLIF(phones.company,''),
                            excluded.company
                        ),
                        updated_at=MAX(
                            phones.updated_at,
                            excluded.updated_at
                        )
                """, (
                    number,
                    row.get("country") or "",
                    company,
                    fetched_at,
                ))

                db.execute("""
                    INSERT INTO votes(
                        number,
                        source,
                        category,
                        fetched_at
                    )
                    VALUES(?,?,?,?)

                    ON CONFLICT(number,source)
                    DO UPDATE SET
                        category=excluded.category,
                        fetched_at=excluded.fetched_at

                    WHERE excluded.fetched_at >= votes.fetched_at
                """, (
                    number,
                    source,
                    category,
                    fetched_at,
                ))

                source_data = row.get("source_data")
                if not isinstance(source_data, dict):
                    source_data = {}
                presentation = build_presentation(
                    category, company, row.get("source_label"),
                    row.get("category_source"), source_data,
                )
                db.execute("""
                    INSERT INTO source_records(
                        number,source,source_category,source_label,category_source,
                        company,source_url,source_data_json,presentation_status,
                        presentation_label,presentation_json,fetched_at
                    )
                    VALUES(?,?,?,?,?,?,?,?,?,?,?,?)
                    ON CONFLICT(number,source)
                    DO UPDATE SET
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
                        fetched_at=excluded.fetched_at
                    WHERE excluded.fetched_at >= source_records.fetched_at
                """, (
                    number,
                    source,
                    category,
                    str(row.get("source_label") or ""),
                    str(row.get("category_source") or ""),
                    company,
                    str(row.get("url") or row.get("source_url") or ""),
                    json.dumps(source_data, ensure_ascii=False, separators=(",", ":")),
                    presentation.get("status", "uncertain"),
                    presentation.get("label", "Nelze spolehlivě určit"),
                    json.dumps(presentation, ensure_ascii=False, separators=(",", ":")),
                    str(fetched_at),
                ))

        db.commit()

    print(
        "\rPřevádím do DB: 100 %",
        flush=True,
    )

    for category in CATEGORIES:

        db.execute(
            f"""
            UPDATE phones
            SET {category} = (
                SELECT COUNT(*)
                FROM votes
                WHERE votes.number=phones.number
                AND votes.category=?
            )
            """,
            (category,),
        )

    db.commit()

    out = root / "db"
    staging = root / ".db-next"

    if staging.exists():
        shutil.rmtree(staging)

    staging.mkdir(
        parents=True,
        exist_ok=True,
    )

    handles = {}
    sizes = {}
    parts = {}

    count = 0
    total_bytes = 0

    phone_cursor = db.execute("""
        SELECT
            number,
            country,
            company,
            updated_at,
            scam,
            spam,
            safe,
            neutral,
            unknown
        FROM phones
        ORDER BY number
    """)

    vote_cursor = iter(
        db.execute("""
            SELECT number,source,category
            FROM votes
            ORDER BY number,source
        """)
    )

    vote = next(vote_cursor, None)

    source_cursor = iter(
        db.execute("""
            SELECT number,source,source_category,source_label,category_source,
                   company,source_url,source_data_json,presentation_status,
                   presentation_label,presentation_json,fetched_at
            FROM source_records
            ORDER BY number,source
        """)
    )
    source_record = next(source_cursor, None)

    try:

        for (
            number,
            country,
            company,
            updated_at,
            scam,
            spam,
            safe,
            neutral,
            unknown,
        ) in phone_cursor:

            while vote and vote[0] < number:
                vote = next(
                    vote_cursor,
                    None,
                )

            sources = {}

            while vote and vote[0] == number:
                sources[vote[1]] = vote[2]
                vote = next(vote_cursor, None)

            source_details = {}
            while source_record and source_record[0] < number:
                source_record = next(source_cursor, None)
            while source_record and source_record[0] == number:
                (
                    _number, source_name, source_category, source_label,
                    category_source, source_company, source_url,
                    source_data_json, presentation_status, presentation_label,
                    presentation_json, source_fetched_at,
                ) = source_record
                detail = {"category": source_category, "status": presentation_status}
                if presentation_label:
                    detail["presentation_label"] = presentation_label
                if presentation_json and presentation_json != "{}":
                    try:
                        detail["presentation"] = json.loads(presentation_json)
                    except json.JSONDecodeError:
                        detail["presentation"] = {}
                if source_label:
                    detail["label"] = source_label
                if category_source:
                    detail["category_source"] = category_source
                if source_company:
                    detail["company"] = source_company
                if source_url:
                    detail["url"] = source_url
                if source_data_json and source_data_json != "{}":
                    try:
                        detail["data"] = json.loads(source_data_json)
                    except json.JSONDecodeError:
                        detail["data"] = {}
                if source_fetched_at:
                    detail["fetched_at"] = source_fetched_at
                source_details[source_name] = detail
                source_record = next(source_cursor, None)

            risk = scam + spam

            if risk > safe:
                kind = (
                    "scam"
                    if scam > spam
                    else "spam"
                )

            elif safe > risk:
                kind = "safe"

            elif risk == safe and risk:
                kind = "unknown"

            elif neutral:
                kind = "neutral"

            else:
                kind = "unknown"

            record = {
                "number": number,
                "type": kind,
                "sources": sources,
            }
            if source_details:
                record["source_details"] = source_details

            if country:
                record["country"] = country

            if company:
                record["company"] = company

            if updated_at:
                record["updated_at"] = updated_at

            line = (
                json.dumps(
                    record,
                    ensure_ascii=False,
                    separators=(",", ":"),
                ) + "\n"
            ).encode("utf-8")

            key = partition(
                number,
                country,
            )

            if (
                key not in handles
                or (
                    sizes[key]
                    and sizes[key] + len(line) > limit
                )
            ):

                if key in handles:

                    handles[key].flush()

                    os.fsync(
                        handles[key].fileno()
                    )

                    handles[key].close()

                parts[key] = (
                    parts.get(key, 0) + 1
                )

                directory = staging.joinpath(
                    *key
                )

                directory.mkdir(
                    parents=True,
                    exist_ok=True,
                )

                handles[key] = (
                    directory
                    / f"phones-{parts[key]:05d}.jsonl"
                ).open("wb")

                sizes[key] = 0

            handles[key].write(line)

            sizes[key] += len(line)
            total_bytes += len(line)
            count += 1

    finally:

        for handle in handles.values():

            handle.flush()

            os.fsync(
                handle.fileno()
            )

            handle.close()

        db.close()

        db_path.unlink(
            missing_ok=True
        )

    # ČTÚ rozsahy

    ctu_count = 0
    ctu_files = set()

    ctu_path = root / "ctu_ranges.csv"

    if ctu_path.is_file():

        with ctu_path.open(
            "r",
            encoding="utf-8-sig",
            newline="",
        ) as fh:

            reader = csv.DictReader(fh)

            required = {
                "start",
                "end",
                "operator",
                "valid_from",
                "valid_to",
            }

            if (
                not reader.fieldnames
                or not required.issubset(
                    reader.fieldnames
                )
            ):
                raise ValueError(
                    "Invalid CTU range CSV headers: "
                    f"{reader.fieldnames}"
                )

            for row in reader:

                start = (
                    row.get("start") or ""
                ).strip()

                end = (
                    row.get("end") or ""
                ).strip()

                if not (
                    re.fullmatch(r"\d{9}", start)
                    and re.fullmatch(r"\d{9}", end)
                    and start <= end
                ):
                    continue

                for prefix_num in range(
                    int(start[:2]),
                    int(end[:2]) + 1,
                ):

                    prefix = f"{prefix_num:02d}"

                    seg_start = max(
                        start,
                        prefix + "0000000",
                    )

                    seg_end = min(
                        end,
                        prefix + "9999999",
                    )

                    if seg_start > seg_end:
                        continue

                    target = (
                        staging
                        / "CZ"
                        / prefix[0]
                        / prefix[1]
                        / "ctu-ranges.jsonl"
                    )

                    target.parent.mkdir(
                        parents=True,
                        exist_ok=True,
                    )

                    item = {
                        "start": seg_start,
                        "end": seg_end,
                        "operator": (
                            row.get("operator") or ""
                        ).strip(),
                        "valid_from": (
                            row.get("valid_from") or ""
                        ).strip(),
                        "valid_to": (
                            row.get("valid_to") or ""
                        ).strip(),
                        "country": "CZ",
                    }

                    with target.open(
                        "a",
                        encoding="utf-8",
                    ) as ctu_fh:

                        ctu_fh.write(
                            json.dumps(
                                item,
                                ensure_ascii=False,
                                separators=(",", ":"),
                            ) + "\n"
                        )

                    ctu_count += 1

                    ctu_files.add(
                        target.relative_to(
                            staging
                        ).as_posix()
                    )

    shards = sorted(
        staging.glob(
            "[A-Z]*/[0-9]/[0-9]/phones-*.jsonl"
        )
    )

    manifest = {
        "format": "jsonl",
        "encoding": "utf-8",
        "partition": (
            "ISO 3166-1 alpha-2 / "
            "first national digit / second national digit"
        ),
        "max_shard_bytes": limit,
        "records": count,
        "ctu_range_segments": ctu_count,
        "ctu_files": sorted(ctu_files),
        "shards": [
            {
                "file": p.relative_to(
                    staging
                ).as_posix(),
                "bytes": p.stat().st_size,
            }
            for p in shards
        ],
    }

    tmp = staging / "manifest.json.tmp"

    with tmp.open(
        "w",
        encoding="utf-8",
    ) as fh:

        json.dump(
            manifest,
            fh,
            ensure_ascii=False,
            indent=2,
        )

        fh.write("\n")
        fh.flush()

        os.fsync(
            fh.fileno()
        )

    os.replace(
        tmp,
        staging / "manifest.json",
    )

    # Aktualizace pouze změněných souborů.

    sync_database(
        staging,
        out,
    )

    print(
        f"Database: {count} unique numbers, "
        f"{len(shards)} shards, "
        f"{total_bytes} bytes",
        flush=True,
    )


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--out",
        default="numbersp",
    )

    parser.add_argument(
        "--max-bytes",
        type=int,
        default=MAX_BYTES,
    )

    args = parser.parse_args()

    build(
        Path(args.out),
        args.max_bytes,
    )
