#!/usr/bin/env python3
import argparse
import sqlite3
import sys
from pathlib import Path

DB = Path.home() / "numbersp" / "numbers.db"
SCRIPT_DIR = Path(__file__).resolve().parent

def human(n):
    n = float(n or 0)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if n < 1024:
            return f"{n:.2f} {unit}"
        n /= 1024
    return f"{n:.2f} PB"

def q(name):
    return '"' + name.replace('"', '""') + '"'

def connect(db):
    if not db.exists():
        raise FileNotFoundError(f"Databáze neexistuje: {db}")
    return sqlite3.connect(str(db))

def tables(con):
    return [r[0] for r in con.execute("""
        SELECT name FROM sqlite_master
        WHERE type='table' AND name NOT LIKE 'sqlite_%'
        ORDER BY name
    """)]

def columns(con, table):
    return [r[1] for r in con.execute(
        f"PRAGMA table_info({q(table)})"
    )]

def count(con, table):
    return con.execute(
        f"SELECT COUNT(*) FROM {q(table)}"
    ).fetchone()[0]

def section(title):
    print("\n" + "=" * 65)
    print(title)
    print("-" * 65)

def distribution(con, table, column, limit=50):
    if table not in tables(con) or column not in columns(con, table):
        return

    rows = con.execute(f"""
        SELECT COALESCE(CAST({q(column)} AS TEXT), '[NULL]'),
               COUNT(*)
        FROM {q(table)}
        GROUP BY {q(column)}
        ORDER BY COUNT(*) DESC
        LIMIT ?
    """, (limit,)).fetchall()

    if not rows:
        print("  (bez záznamů)")
        return

    for value, total in rows:
        print(f"  {value[:42]:42} {total:>15,}")

def backups(db):
    result = set()
    for directory in {db.parent, SCRIPT_DIR}:
        if not directory.exists():
            continue
        for p in directory.iterdir():
            if not p.is_file() or p == db:
                continue
            name = p.name.lower()
            if "numbers" in name and (
                "backup" in name or name.endswith((".bak", ".old"))
            ):
                result.add(p)
    return sorted(result)

def info(db):
    print("=" * 65)
    print("NUMBERSP – KOMPLETNÍ PŘEHLED DATABÁZE")
    print("=" * 65)
    print("Databáze:", db)

    if not db.exists():
        print("Databáze neexistuje!")
        return

    print("Velikost:", human(db.stat().st_size))

    con = connect(db)
    names = tables(con)

    page_size = con.execute("PRAGMA page_size").fetchone()[0]
    page_count = con.execute("PRAGMA page_count").fetchone()[0]
    free_pages = con.execute("PRAGMA freelist_count").fetchone()[0]

    section("CELKOVÉ INFORMACE")
    print(f"SQLite page size:       {human(page_size)}")
    print(f"Počet stránek:          {page_count:,}")
    print(f"Volné stránky:          {free_pages:,}")
    print(f"Velikost databáze:      {human(page_size * page_count)}")
    print(f"Volné místo uvnitř DB:  {human(page_size * free_pages)}")

    section("HLAVNÍ DATA – TELEFONNÍ ČÍSLA A JEJICH HODNOCENÍ")
    for table in ("phones", "votes", "source_records", "ctu_ranges"):
        if table in names:
            print(f"{table:30} {count(con, table):>15,}")
    print("\nPomocné tabulky parserů nejsou součástí počtu telefonních čísel.")

    section("TELEFONNÍ ČÍSLA – PHONES")
    if "phones" in names:
        print(f"Celkem čísel: {count(con, 'phones'):,}")
        print("\nPodle země:")
        distribution(con, "phones", "country")
        print("\nPodle firmy:")
        distribution(con, "phones", "company")
        print("\nPoslední aktualizace:")
        row = con.execute(
            "SELECT MAX(updated_at) FROM phones"
        ).fetchone()
        print(" ", row[0] or "Žádná")

    section("HLASOVÁNÍ – VOTES")
    if "votes" in names:
        print(f"Celkem hlasů: {count(con, 'votes'):,}")
        print("Unikátní čísla:", con.execute(
            "SELECT COUNT(DISTINCT number) FROM votes"
        ).fetchone()[0])
        print("\nPodle kategorií:")
        distribution(con, "votes", "category")
        print("\nPodle zdrojů:")
        distribution(con, "votes", "source")

    section("ZÁZNAMY ZDROJŮ – SOURCE_RECORDS")
    if "source_records" in names:
        print(f"Celkem záznamů: {count(con, 'source_records'):,}")
        print("Unikátní čísla:", con.execute(
            "SELECT COUNT(DISTINCT number) FROM source_records"
        ).fetchone()[0])

        for column, title in [
            ("source", "Podle zdrojů"),
            ("source_category", "Podle kategorií zdroje"),
            ("category_source", "Podle původu kategorie"),
            ("presentation_status", "Podle prezentačního stavu"),
            ("presentation_label", "Podle prezentačních štítků"),
        ]:
            print(f"\n{title}:")
            distribution(con, "source_records", column)

    section("REGISTROVANÉ ZDROJE – SOURCES")
    if "sources" in names:
        print(f"Počet zdrojů: {count(con, 'sources'):,}")
        if count(con, "sources"):
            print(f"{'ZDROJ':25} {'VIDĚNO':>12} {'IMPORT':>12} {'VELIKOST':>12}")
            for row in con.execute("""
                SELECT source, records_seen, records_imported, file_size
                FROM sources ORDER BY source
            """):
                print(
                    f"{str(row[0])[:25]:25} "
                    f"{(row[1] or 0):>12,} "
                    f"{(row[2] or 0):>12,} "
                    f"{human(row[3]):>12}"
                )

    section("SCRAPE STATE – STAV PARSERŮ")
    if "scrape_state" in names:
        for row in con.execute("""
            SELECT source, last_status, records_seen,
                   records_imported, paused_until, updated_at, last_error
            FROM scrape_state ORDER BY source
        """):
            print(f"\nZdroj: {row[0]}")
            print(f"  HTTP stav:       {row[1]}")
            print(f"  Viděno:          {row[2] or 0:,}")
            print(f"  Importováno:     {row[3] or 0:,}")
            print(f"  Pozastaveno do:  {row[4]}")
            print(f"  Aktualizace:     {row[5]}")
            if row[6]:
                print(f"  Poslední chyba:  {row[6]}")

    section("POMOCNÁ FRONTA PARSERŮ – NEJDE O TELEFONNÍ DATA")
    if "scrape_queue" in names:
        print(f"Počet aktivních URL úloh: {count(con, 'scrape_queue'):,}")
        if "scrape_discovery_overflow" in names:
            print(f"Odložené URL k zařazení: {count(con, 'scrape_discovery_overflow'):,}")
        print("Frontu lze vymazat příkazem: python3 db_tools.py clean-queue")

    section("CTU RANGES – OPERÁTOŘI A ROZSAHY")
    if "ctu_ranges" in names:
        print(f"Celkem rozsahů: {count(con, 'ctu_ranges'):,}")
        print("\nPodle zemí:")
        distribution(con, "ctu_ranges", "country")
        print("\nPodle operátorů:")
        distribution(con, "ctu_ranges", "operator")
        print("\nPodle prefixů:")
        distribution(con, "ctu_ranges", "prefix2")

    section("OSTATNÍ POMOCNÉ TABULKY")
    for table, column in [
        ("source_cursor", "source"),
        ("queue_validation", "source"),
    ]:
        if table in names:
            print(f"{table}: {count(con, table):,}")
            distribution(con, table, column)

    section("VELIKOST TABULEK A INDEXŮ")
    try:
        rows = con.execute("""
            SELECT name, SUM(pgsize)
            FROM dbstat
            GROUP BY name
            ORDER BY SUM(pgsize) DESC
        """).fetchall()

        for name, size in rows:
            print(f"{name:40} {human(size):>15}")
    except sqlite3.Error:
        print("dbstat není v této instalaci SQLite dostupný.")

    section("SQLITE INDEXY")
    for name, table, sql in con.execute("""
        SELECT name, tbl_name, sql FROM sqlite_master
        WHERE type='index' ORDER BY tbl_name, name
    """):
        print(f"{name} ({table})")

    con.close()

    section("POMOCNÉ SOUBORY")
    for suffix in ("-wal", "-shm"):
        p = Path(str(db) + suffix)
        print(f"{p.name:25} {human(p.stat().st_size if p.exists() else 0)}")

    section("ZÁLOHY")
    found = backups(db)
    if found:
        for p in found:
            print(f"{p} – {human(p.stat().st_size)}")
    else:
        print("Žádné nalezené zálohy.")

    print("\n" + "=" * 65)

def clear(db):
    con = connect(db)
    names = tables(con)

    # Před smazáním zobrazíme skutečné počty záznamů v hlavních tabulkách.
    deleted = {
        "phones": count(con, "phones") if "phones" in names else 0,
        "votes": count(con, "votes") if "votes" in names else 0,
        "source_records": count(con, "source_records") if "source_records" in names else 0,
        "sources": count(con, "sources") if "sources" in names else 0,
        "queue_total": count(con, "scrape_queue") if "scrape_queue" in names else 0,
        "queue_overflow": count(con, "scrape_discovery_overflow") if "scrape_discovery_overflow" in names else 0,
        "queue_pending": 0,
    }
    if "scrape_queue" in names and "status" in columns(con, "scrape_queue"):
        deleted["queue_pending"] = con.execute(
            "SELECT COUNT(*) FROM scrape_queue WHERE status='pending'"
        ).fetchone()[0]
    deleted["queue_pending"] += deleted["queue_overflow"]

    print("NUMBERSP – KOMPLETNÍ VYČIŠTĚNÍ")
    print("Databáze:", db)
    print("\nPŘEHLED ZÁZNAMŮ URČENÝCH KE SMAZÁNÍ")
    print(f"  Původní telefonní čísla (phones): {deleted['phones']:,}")
    print(f"  Čekající úlohy (pending):         {deleted['queue_pending']:,}")
    print(f"  Všechny URL úlohy ve frontě:      {deleted['queue_total'] + deleted['queue_overflow']:,}")
    print(f"    Aktivní / čekající fronta:       {deleted['queue_total']:,}")
    print(f"    Odložené odkazy (overflow):      {deleted['queue_overflow']:,}")
    print(f"  Záznamy zdrojů (source_records):  {deleted['source_records']:,}")
    print(f"  Registrované zdroje (sources):    {deleted['sources']:,}")
    print(f"  Hlasy (votes):                    {deleted['votes']:,}")
    print("\nBudou odstraněny také záznamy pomocných tabulek.")
    print("Tabulky, sloupce a indexy zůstanou zachovány.")
    print("Záloha nebude vytvořena.")
    print("Nalezené zálohy budou odstraněny.")

    answer = input("\nPotvrdit vyčištění databáze? [a/y = ano]: ").strip().lower()
    if answer not in ("a", "y", "ano", "yes"):
        print("Zrušeno.")
        con.close()
        return

    con.execute("PRAGMA foreign_keys=OFF")

    try:
        con.execute("BEGIN")
        for table in names:
            con.execute(f"DELETE FROM {q(table)}")

        if con.execute("""
            SELECT 1 FROM sqlite_master
            WHERE type='table' AND name='sqlite_sequence'
        """).fetchone():
            con.execute("DELETE FROM sqlite_sequence")

        con.commit()
    except Exception:
        con.rollback()
        con.close()
        raise

    con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    con.close()

    for p in backups(db):
        p.unlink()
        print("Smazána záloha:", p)

    print("\nVšechny záznamy byly odstraněny.")
    print("Automaticky zmenšuji fyzický soubor databáze...")
    vacuum(db)

def vacuum(db):
    con = connect(db)
    before = db.stat().st_size

    print("Původní velikost:", human(before))
    print("Provádím VACUUM...")

    con.execute("VACUUM")
    con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    result = con.execute("PRAGMA integrity_check").fetchone()[0]
    con.close()

    after = db.stat().st_size
    print("\nVACUUM dokončeno.")
    print("Původní velikost:", human(before))
    print("Nová velikost:   ", human(after))
    print("Uvolněno:         ", human(max(0, before - after)))
    print("Integrita:        ", result)

def clean_queue(db):
    """Remove scraper URL backlog and physically reclaim its SQLite pages."""
    con = connect(db)
    if "scrape_queue" not in tables(con):
        print("Fronta parserů v databázi není.")
        con.close()
        return
    before = count(con, "scrape_queue")
    overflow = count(con, "scrape_discovery_overflow") if "scrape_discovery_overflow" in tables(con) else 0
    print("Databáze:", db)
    print("URL úlohy určené ke smazání:", f"{before + overflow:,}")
    print("  aktivní fronta:", f"{before:,}")
    print("  odložené odkazy:", f"{overflow:,}")
    print("Telefonní čísla, hlasy a záznamy zdrojů zůstanou zachovány.")
    answer = input("\nPotvrdit vymazání fronty? [a/y = ano]: ").strip().lower()
    if answer not in ("a", "y", "ano", "yes"):
        print("Zrušeno.")
        con.close()
        return
    con.execute("DELETE FROM scrape_queue")
    if "scrape_discovery_overflow" in tables(con):
        con.execute("DELETE FROM scrape_discovery_overflow")
    con.commit()
    con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    con.close()
    print("Fronta vymazána. Zmenšuji fyzický soubor databáze...")
    vacuum(db)

def check(db):
    con = connect(db)
    print("Databáze:", db)
    print("Integrita:")
    for row in con.execute("PRAGMA integrity_check"):
        print(row[0])
    print("\nForeign key kontroly:")
    rows = con.execute("PRAGMA foreign_key_check").fetchall()
    print("Bez chyb." if not rows else rows)
    con.close()

def main():
    parser = argparse.ArgumentParser(
        description="NUMBERSP – správa SQLite databáze"
    )
    parser.add_argument(
        "command",
        choices=["info", "clear", "clean-queue", "vacuum", "check"]
    )
    parser.add_argument("--db", default=str(DB))
    args = parser.parse_args()
    db = Path(args.db).expanduser()

    try:
        if args.command == "info":
            info(db)
        elif args.command == "clear":
            clear(db)
        elif args.command == "clean-queue":
            clean_queue(db)
        elif args.command == "vacuum":
            vacuum(db)
        elif args.command == "check":
            check(db)
    except Exception as e:
        print(f"CHYBA: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
