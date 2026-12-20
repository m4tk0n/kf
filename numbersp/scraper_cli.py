"""Command-line interface and process lifecycle for NUMBERSP."""

try:
    from .scraper_core import *
    from .scraper_http import *
    from .scraper_discovery import *
    from .scraper_latest import *
    from .scraper_runner import *
except ImportError:
    from scraper_core import *
    from scraper_http import *
    from scraper_discovery import *
    from scraper_latest import *
    from scraper_runner import *

def show_status(db):
    print("\n========== NUMBERSP STATUS ==========")
    print("Telefonních čísel:", count_numbers(db))
    for table in ("votes", "source_records", "ctu_ranges",
                  "sources", "scrape_queue", "scrape_discovery_overflow", "scrape_state"):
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
                WHERE q.source=s.source AND q.status='failed') AS failed,
               (SELECT COUNT(*) FROM scrape_discovery_overflow o
                WHERE o.source=s.source) AS deferred
        FROM scrape_state s ORDER BY s.source
    """):
        remaining = max(0, int(row["paused_until"] - timestamp()))
        print(f"\n{row['source']}: pending={row['pending']}, "
              f"deferred={row['deferred']}, done={row['done']}, failed={row['failed']}")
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
    ap.add_argument("--odezva", action="store_true",
                    help="Zobrazovat dobu HTTP odezvy u každého požadavku")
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
    SiteFetcher.show_latency = args.odezva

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

        source_failures = []

        if args.latest_only:
            for name in args.sites:
                print("\nNEJNOVĚJŠÍ:", name, flush=True)
                try:
                    fetcher = SiteFetcher(SITES[name]["base"], args.delay, db, name)
                    if fetcher.robots is False:
                        msg = f"robots.txt nelze ověřit ({fetcher.robots_status})"
                        print(f"{name}: {msg} - zdroj přeskočen", flush=True)
                        source_failures.append(name)
                        retry_locked(set_state, db, name, last_error=msg)
                        continue
                    latest_pass(db, name, fetcher, get_parser(name), args.latest_limit,
                                selected_categories=selected_categories)
                    retry_locked(update_source, db, name)
                except KeyboardInterrupt:
                    raise
                except Exception as exc:
                    print(f"CHYBA ZDROJE {name}: {type(exc).__name__}: {exc}", flush=True)
                    source_failures.append(name)
                    try:
                        retry_locked(set_state, db, name, last_error=str(exc)[:300])
                    except Exception:
                        pass
            print("\nCelkem v DB:", count_numbers(db))
            if source_failures:
                print("NEÚSPĚŠNÉ ZDROJE:", ", ".join(source_failures), flush=True)
                return 1
            return 0

        for name in args.sites:
            print("\nZPRACOVÁVÁM:", name, flush=True)
            try:
                result = scrape_site(name, db, args.delay, args.max or float("inf"),
                                     0 if args.recheck else args.max_age,
                                     not args.no_auto_recheck,
                                     args.latest_every, watch, args.latest_limit,
                                     selected_categories)
                if result < 0:
                    source_failures.append(name)
            except KeyboardInterrupt:
                raise
            except Exception as exc:
                print(f"CHYBA ZDROJE {name}: {type(exc).__name__}: {exc}", flush=True)
                source_failures.append(name)
                try:
                    retry_locked(set_state, db, name, last_error=str(exc)[:300])
                except Exception:
                    pass

        print("\n========== KONEČNÝ STAV ==========")
        print("Celkem v DB:", count_numbers(db))
        print("Databáze:", db_path)
        if source_failures:
            print("NEÚSPĚŠNÉ ZDROJE:", ", ".join(source_failures), flush=True)
            return 1
        return 0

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
