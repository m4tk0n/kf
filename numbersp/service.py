#!/usr/bin/env python3
"""Servisní nástroje NUMBERSP pro SQLite databázi."""
from __future__ import annotations

import argparse
import os
import sqlite3
import sys
import tomllib
from pathlib import Path

DEFAULT_DB = Path.home() / "numbersp" / "data" / "numbers.db"


def db_files(path: Path) -> list[Path]:
    return [path, Path(str(path) + "-wal"), Path(str(path) + "-shm")]


def size_bytes(path: Path) -> int:
    return sum(p.stat().st_size for p in db_files(path) if p.exists())


def format_size(value: int) -> str:
    return f"{value / (1024 * 1024):.2f} MB"


def open_db(path: Path) -> sqlite3.Connection:
    if not path.is_file():
        raise FileNotFoundError(f"Databáze neexistuje: {path}")
    con = sqlite3.connect(str(path), timeout=30)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA busy_timeout=30000")
    con.execute("PRAGMA foreign_keys=ON")
    return con


def table_counts(con: sqlite3.Connection) -> list[tuple[str, int]]:
    tables = con.execute(
        """SELECT name FROM sqlite_master
           WHERE type='table' AND name NOT LIKE 'sqlite_%'
           ORDER BY name"""
    ).fetchall()
    result = []
    for row in tables:
        name = row["name"]
        quoted = '"' + name.replace('"', '""') + '"'
        result.append((name, con.execute(f"SELECT COUNT(*) FROM {quoted}").fetchone()[0]))
    return result


def print_table(con: sqlite3.Connection, table: str) -> None:
    """Vypíše obsah jedné existující tabulky ve formátu podobném sqlite .mode line."""
    row = con.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
        (table,),
    ).fetchone()
    if row is None:
        available = [
            r["name"] for r in con.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
            )
        ]
        raise ValueError(
            f"Tabulka '{table}' neexistuje. Dostupné tabulky: {', '.join(available)}"
        )

    quoted = '"' + table.replace('"', '""') + '"'
    cursor = con.execute(f"SELECT * FROM {quoted}")
    columns = [item[0] for item in cursor.description]
    print("=" * 60)
    print(f"NUMBERSP – TABULKA: {table}")
    print("=" * 60)
    count = 0
    for count, row in enumerate(cursor, 1):
        print(f"\n--- ZÁZNAM {count} ---")
        for column, value in zip(columns, row):
            print(f"{column:<22} = {value if value is not None else 'NULL'}")
    if count == 0:
        print("Tabulka neobsahuje žádné záznamy.")
    print("\n" + "=" * 60)
    print(f"Celkem záznamů: {count}")


def print_info(path: Path, con: sqlite3.Connection) -> None:
    print("=" * 52)
    print("NUMBERSP – INFORMACE O DATABÁZI")
    print("=" * 52)
    print(f"Databáze: {path}")
    print(f"Velikost (DB + WAL/SHM): {format_size(size_bytes(path))}")
    print(f"Velikost hlavního souboru: {format_size(path.stat().st_size)}")
    counts = table_counts(con)
    print("\nPočty záznamů:")
    total = 0
    for name, count in counts:
        print(f"  {name:<24} {count:>12,}".replace(",", " "))
        total += count
    print("-" * 52)
    print(f"Celkem záznamů ve všech tabulkách: {total:,}".replace(",", " "))
    print("=" * 52)


def confirm(action: str) -> bool:
    try:
        answer = input(f"\nOpravdu {action}? [a/y = ano, cokoliv jiného = ne]: ").strip().lower()
    except (EOFError, KeyboardInterrupt):
        print("\nOperace zrušena.")
        return False
    return answer in {"a", "y"}


def clear_db(path: Path) -> int:
    con = open_db(path)
    try:
        print_info(path, con)
        if not confirm("vyčistit všechna data a zachovat strukturu databáze"):
            print("Databáze nebyla změněna.")
            return 1

        # Odstraníme obsah všech aplikačních tabulek. Tabulka verdicts
        # obsahuje pevný číselník vložený schématem a zůstává zachována.
        counts = dict(table_counts(con))
        con.execute("PRAGMA foreign_keys=OFF")
        tables = [
            row["name"] for row in con.execute(
                """SELECT name FROM sqlite_master
                   WHERE type='table' AND name NOT LIKE 'sqlite_%'
                     AND name <> 'verdicts'
                   ORDER BY name"""
            )
        ]
        for name in tables:
            quoted = '"' + name.replace('"', '""') + '"'
            con.execute(f"DELETE FROM {quoted}")
        if con.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='sqlite_sequence'"
        ).fetchone():
            con.execute("DELETE FROM sqlite_sequence")
        con.commit()
        con.execute("PRAGMA foreign_keys=ON")
        deleted = sum(counts.get(name, 0) for name in tables)
        con.execute("VACUUM")
        con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        print(f"\nSmazáno záznamů: {deleted:,}".replace(",", " "))
    finally:
        con.close()

    con = open_db(path)
    try:
        print("\nNOVÝ STAV DATABÁZE")
        print_info(path, con)
    finally:
        con.close()
    return 0


def create_db(path: Path) -> int:
    """Vytvoří novou databázi provedením lokálního schema.sql."""
    schema = Path(__file__).resolve().parent / "db" / "schema.sql"
    if not schema.is_file():
        raise FileNotFoundError(f"Soubor se schématem neexistuje: {schema}")
    if path.exists() or Path(str(path) + "-wal").exists() or Path(str(path) + "-shm").exists():
        print(f"Databáze už existuje nebo má pomocné soubory: {path}")
        print("Nová databáze nebyla vytvořena; stávající soubory nebyly změněny.")
        return 1

    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        sql = schema.read_text(encoding="utf-8")
        con = sqlite3.connect(str(path), timeout=30)
        try:
            # Nastavení režimu souboru a synchronizace musí proběhnout
            # před prvním zápisem; SQLite je uvnitř transakce zakazuje měnit.
            con.execute("PRAGMA journal_mode=WAL")
            con.execute("PRAGMA synchronous=FULL")
            con.execute("PRAGMA foreign_keys=ON")
            con.executescript(sql)

            # Předvyplníme registr všech zdrojů z konfigurace, nejen zapnutých.
            config_path = Path(__file__).resolve().parent / "config" / "sources.toml"
            with config_path.open("rb") as config_file:
                config = tomllib.load(config_file)
            for key, settings in config.items():
                if key == "global" or not isinstance(settings, dict):
                    continue
                source_name = str(settings.get("name", key)).strip() or key
                con.execute(
                    "INSERT OR IGNORE INTO sources(name) VALUES(?)",
                    (source_name,),
                )
            con.commit()
            result = con.execute("PRAGMA integrity_check").fetchone()[0]
            if result != "ok":
                raise sqlite3.DatabaseError(f"Kontrola integrity_check selhala: {result}")
        finally:
            con.close()
    except Exception:
        # Při chybě schématu nezanecháme neúplnou databázi.
        for item in db_files(path):
            try:
                item.unlink()
            except FileNotFoundError:
                pass
        raise

    print("\nDatabáze NUMBERSP byla vytvořena ze schema.sql.")
    print(f"Schéma: {schema}")
    print(f"Databáze: {path}")
    con = open_db(path)
    try:
        print_info(path, con)
    finally:
        con.close()
    return 0


def delete_db(path: Path) -> int:
    if not path.is_file():
        print(f"Databáze neexistuje: {path}")
        return 1
    con = open_db(path)
    try:
        print_info(path, con)
        if not confirm("úplně odstranit databázi včetně WAL/SHM souborů"):
            print("Databáze nebyla změněna.")
            return 1
    finally:
        # Spojení musí být uzavřené před odstraněním souborů kvůli WAL.
        con.close()

    removed = []
    for item in db_files(path):
        try:
            item.unlink()
            removed.append(item.name)
        except FileNotFoundError:
            pass
    print("\nDatabáze byla odstraněna.")
    for name in removed:
        print(f"  odstraněno: {name}")

    if confirm("vytvořit novou prázdnou databázi podle schema.sql"):
        return create_db(path)
    print("Nová databáze nebyla vytvořena.")
    return 0



def interactive_menu(path: Path) -> int:
    """Interaktivní nabídka správy databáze NUMBERSP."""
    while True:
        print("\n" + "=" * 52)
        print("NUMBERSP – SPRÁVA DATABÁZE")
        print("=" * 52)
        print(f"Databáze: {path}")
        print()
        print("  1  Vytvořit databázi podle db/schema.sql")
        print("  2  Informace o databázi")
        print("  3  Vypsat obsah tabulky")
        print("  4  Vyčistit databázi (zachovat strukturu)")
        print("  5  Smazat databázi")
        print("  0  Konec")
        try:
            choice = input("\nVyber akci: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nUkončeno.")
            return 0

        try:
            if choice == "0":
                print("Ukončeno.")
                return 0
            if choice == "1":
                create_db(path)
            elif choice == "2":
                con = open_db(path)
                try:
                    print_info(path, con)
                finally:
                    con.close()
            elif choice == "3":
                con = open_db(path)
                try:
                    tables = [
                        row["name"] for row in con.execute(
                            """SELECT name FROM sqlite_master
                               WHERE type='table' AND name NOT LIKE 'sqlite_%'
                               ORDER BY name"""
                        )
                    ]
                    print("\nDostupné tabulky:")
                    for name in tables:
                        print("  " + name)
                    table = input("\nNázev tabulky (Enter = zpět): ").strip()
                    if table:
                        print_table(con, table)
                finally:
                    con.close()
            elif choice == "4":
                clear_db(path)
            elif choice == "5":
                delete_db(path)
            else:
                print("Neplatná volba.")
        except (OSError, sqlite3.Error, ValueError) as exc:
            print(f"CHYBA: {exc}", file=sys.stderr)

        try:
            input("\nPokračuj Enterem...")
        except (EOFError, KeyboardInterrupt):
            print()
            return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Servisní nástroje NUMBERSP – správa SQLite databáze."
    )
    actions = parser.add_mutually_exclusive_group(required=False)
    actions.add_argument("--createdb", action="store_true", help="vytvořit databázi podle schema.sql")
    actions.add_argument("--cleardb", action="store_true", help="smazat data, zachovat strukturu a provést VACUUM")
    actions.add_argument("--deletedb", action="store_true", help="odstranit databázi a nabídnout vytvoření nové")
    actions.add_argument("--infodb", action="store_true", help="zobrazit informace o databázi")
    parser.add_argument("--tab", metavar="TABULKA", help="s --infodb vypíše obsah zvolené tabulky")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    path = args.db.expanduser().resolve()

    if not any((args.createdb, args.cleardb, args.deletedb, args.infodb)) and not args.tab:
        return interactive_menu(path)
    if args.tab and not args.infodb:
        parser.error("--tab lze použít pouze společně s --infodb")

    try:
        if args.createdb:
            if args.tab:
                parser.error("--tab lze použít pouze společně s --infodb")
            return create_db(path)
        if args.cleardb:
            if args.tab:
                parser.error("--tab lze použít pouze společně s --infodb")
            return clear_db(path)
        if args.deletedb:
            if args.tab:
                parser.error("--tab lze použít pouze společně s --infodb")
            return delete_db(path)
        con = open_db(path)
        try:
            if args.tab:
                print_table(con, args.tab)
            else:
                print_info(path, con)
        finally:
            con.close()
        return 0
    except (OSError, sqlite3.Error) as exc:
        print(f"CHYBA: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
