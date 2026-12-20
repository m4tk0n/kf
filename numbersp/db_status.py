
#!/usr/bin/env python3
"""Přehledný stav SQLite databáze numbersp."""

import sqlite3
from pathlib import Path

DB_PATH = Path.home() / "numbersp" / "numbers.db"


def human_bytes(size):
    """Převede velikost bajtů na čitelnou jednotku."""
    units = ("B", "KB", "MB", "GB", "TB")
    value = float(size)

    for unit in units:
        if value < 1024 or unit == units[-1]:
            return f"{value:.2f} {unit}"
        value /= 1024


def main():
    print("=" * 65)
    print("       NUMBERSP - STAV TELEFONNÍ DATABÁZE")
    print("=" * 65)

    print("""
VYSVĚTLENÍ:
Tento program kontroluje SQLite databázi.
Databázi pouze čte, nic v ní nemění ani nemaže.
""")

    if not DB_PATH.is_file():
        print("CHYBA: Databáze nebyla nalezena!")
        print("Očekávané umístění:", DB_PATH)
        return 1

    print("UMÍSTĚNÍ DATABÁZE")
    print("-" * 65)
    print("Soubor:", DB_PATH)
    print("Velikost:", human_bytes(DB_PATH.stat().st_size))

    db = sqlite3.connect(
        f"file:{DB_PATH}?mode=ro",
        uri=True
    )

    try:
        db.execute("PRAGMA query_only=ON")

        print("""
=============================================================
VYSVĚTLENÍ TABULEK
=============================================================

phones:
  Hlavní seznam telefonních čísel.
  Každé telefonní číslo je zde pouze jednou.

votes:
  Hodnocení telefonních čísel podle jednotlivých zdrojů.
  Například jeden zdroj označí číslo jako spam,
  jiný jako scam.

source_records:
  Uchovává původní získané záznamy ve formátu JSON.
  Díky tomu neztrácíme původní informace.

ctu_ranges:
  Obsahuje přidělené telefonní rozsahy ČTÚ.
  Ukládá začátek, konec, operátora a platnost rozsahu.

sources:
  Evidence zdrojů, ze kterých byla data importována.
""")

        print("\nPOČTY ZÁZNAMŮ")
        print("-" * 65)

        tables = [
            ("phones", "Unikátní telefonní čísla"),
            ("votes", "Hodnocení ze všech zdrojů"),
            ("source_records", "Původní uložené záznamy"),
            ("ctu_ranges", "Telefonní rozsahy ČTÚ"),
            ("sources", "Evidence zdrojů"),
        ]

        for table, description in tables:
            count = db.execute(
                f'SELECT COUNT(*) FROM "{table}"'
            ).fetchone()[0]

            print(f"\n{table}: {count:,}".replace(",", " "))
            print("  ->", description)

        has_overflow = db.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='scrape_discovery_overflow'"
        ).fetchone()
        if has_overflow:
            overflow_count = db.execute(
                "SELECT COUNT(*) FROM scrape_discovery_overflow"
            ).fetchone()[0]
            print(f"\nscrape_discovery_overflow: {overflow_count:,}".replace(",", " "))
            print("  -> Odložené odkazy čekající na zařazení do aktivní fronty")

        print("""

=============================================================
STATISTIKY ZDROJŮ
=============================================================

records_seen:
  Kolik záznamů skript ze zdroje přečetl.

records_imported:
  Kolik platných záznamů předal databázi.

file_size:
  Velikost původního vstupního souboru.

imported_at:
  Čas posledního importu.
""")

        rows = db.execute("""
            SELECT
                source,
                path,
                records_seen,
                records_imported,
                file_size,
                imported_at
            FROM sources
            ORDER BY source
        """).fetchall()

        for row in rows:
            source, path, seen, imported, size, imported_at = row

            print(f"\nZDROJ: {source}")
            print("  Soubor:", path)
            print(f"  Přečteno: {seen:,}".replace(",", " "))
            print(f"  Importováno: {imported:,}".replace(",", " "))
            print("  Velikost:", human_bytes(size))
            print("  Import:", imported_at or "neuveden")

        print("""

=============================================================
KLASIFIKACE TELEFONNÍCH ČÍSEL
=============================================================

Počty představují hodnocení od jednotlivých zdrojů.
Nejde o počet unikátních telefonních čísel.
Jedno číslo může mít několik různých hodnocení.
""")

        categories = db.execute("""
            SELECT category, COUNT(*)
            FROM votes
            GROUP BY category
            ORDER BY category
        """).fetchall()

        for category, count in categories:
            print(f"{category:12} {count:>12,}".replace(",", " "))

        print("""

=============================================================
KONTROLA INTEGRITY
=============================================================

SQLite provádí kontrolu vnitřní struktury databáze.

ok:
  Databáze prošla kontrolou.

Jiný výsledek:
  Databáze může obsahovat chybu.
""")

        integrity = db.execute(
            "PRAGMA integrity_check"
        ).fetchone()[0]

        print("Výsledek:", integrity)

        print("""

=============================================================
DOPLŇUJÍCÍ INFORMACE
=============================================================

SQLite používá režim WAL.

-wal:
  Pomocný soubor pro průběžné změny databáze.

-shm:
  Pomocný soubor pro koordinaci přístupu k WAL.

Tyto soubory mohou existovat během práce s databází.
""")

        for suffix in ("-wal", "-shm"):
            file = Path(str(DB_PATH) + suffix)

            if file.exists():
                print(
                    file.name,
                    human_bytes(file.stat().st_size)
                )
            else:
                print(file.name, "není aktuálně vytvořen")

        print("\n" + "=" * 65)
        print("             KONEC KONTROLY DATABÁZE")
        print("=" * 65)

        return 0 if integrity == "ok" else 2

    finally:
        db.close()


if __name__ == "__main__":
    raise SystemExit(main())

