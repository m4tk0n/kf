#!/usr/bin/env python3
"""Spouštěč zdrojů NUMBERSP."""

import argparse
import importlib
import os
import random
import sys
import time
import tomllib
from collections import Counter

sys.dont_write_bytecode = True
BASE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(BASE, "lib")
sys.path.insert(0, BASE)
sys.path.insert(0, LIB)

import db  # noqa: E402
from net import Blocked, Http  # noqa: E402


def log(cfg, name, msg):
    line = "%s [%s] %s" % (time.strftime("%Y-%m-%d %H:%M:%S"), name, msg)
    print(line, flush=True)
    directory = cfg["global"].get("logs", "")
    if directory:
        try:
            directory = os.path.expanduser(directory)
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, name + ".log"), "a", encoding="utf-8") as f:
                f.write(line + "\n")
        except OSError:
            pass


def load_source(name, cfg, con, http):
    if name not in cfg or name == "global":
        sys.exit("Zdroj '%s' není v sources.toml" % name)
    module = importlib.import_module("source." + name)
    return module.Source(cfg[name], http, db.State())


def make_http(cfg, name):
    global_cfg, source_cfg = cfg["global"], cfg[name]
    return Http(
        global_cfg.get("user_agent", "Mozilla/5.0"),
        delay=source_cfg.get("delay", 2.0),
        jitter=source_cfg.get("jitter", 1.0),
    )


def one_pass(con, cfg, name, max_items):
    source = load_source(name, cfg, con, make_http(cfg, name))
    counts, note, blocked = Counter(), "", False
    try:
        for rec in source.run(max_items):
            if getattr(rec, "spoofing_status", None):
                counts["spoofing_" + db.report_spoofing(
                    con, cfg, name, rec.number,
                    status=rec.spoofing_status,
                    details=getattr(rec, "spoofing_details", None),
                    reported_at=rec.reported_at,
                )] += 1
            if (rec.verdict or "").lower() in db.VALID_VERDICTS | set(db.ALIASES):
                counts[db.add_logged(con, cfg, name, rec)] += 1
            counts["checked"] += 1
            con.commit()
    except Blocked as exc:
        blocked, note = True, "BLOKACE: %s" % exc
    except Exception as exc:  # noqa: BLE001
        note = "CHYBA: %s: %s" % (type(exc).__name__, exc)
    finally:
        con.commit()

    log(cfg, name, "zkontrolováno %d | nových %d | aktualizováno %d | beze změny %d | "
        "spoofing nových %d / aktualizovaných %d | zámek %d | přeskočeno %d | neplatných %d %s" % (
            counts["checked"], counts["added"], counts["updated"], counts["known"],
            counts["spoofing_added"], counts["spoofing_updated"],
            counts["locked"], counts["skipped"] + counts["whitelist"], counts["invalid"], note))
    return blocked


def dump(con, cfg, name, max_items):
    http = make_http(cfg, name)
    pages = []
    original_get = http.get

    def capture(url):
        body = original_get(url)
        pages.append((url, body))
        return body

    http.get = capture
    source = load_source(name, cfg, con, http)
    count = 0
    try:
        for rec in source.run(max_items or 15):
            count += 1
            print("%-16s %-8s skóre=%-5s %s" %
                  (rec.number, rec.verdict, rec.score, (rec.category or "")[:50]))
    except Blocked as exc:
        print("BLOKACE:", exc)

    for i, (url, body) in enumerate(pages[:2]):
        path = os.path.join(BASE, "data", "dumps", "%s_%d.html" % (name, i + 1))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(body)
        print("uloženo:", path, "(%d znaků) <- %s" % (len(body), url))
    print("nalezeno záznamů: %d (do DB se nic nezapsalo)" % count)


def show_bank_info(con, cfg, banks):
    """Zobrazí počet unikátních čísel a poslední úspěšnou kontrolu každé banky."""
    print("\\nNUMBERSP — informace o bankách")
    print("-" * 78)
    print("%-28s %14s  %s" % ("Banka", "Záznamů", "Poslední aktualizace"))
    print("-" * 78)
    for key in banks:
        name = cfg[key].get("name", key)
        row = con.execute(
            """SELECT COUNT(DISTINCT n.id)
               FROM observations o
               JOIN numbers n ON n.id=o.number_id
               JOIN sources s ON s.id=o.source_id
               WHERE s.name=?""",
            (name,),
        ).fetchone()
        state = db.institution_state(con, name)
        last_success = state.get("last_success") if state else None
        updated = time.strftime("%d.%m.%Y %H:%M:%S", time.localtime(last_success)) if last_success else "zatím neověřeno"
        print("%-28s %14d  %s" % (name[:28], row[0], updated))
    print("-" * 78)


def choose_bank(cfg, con):
    """Interaktivní výběr banky; vrací klíč konfigurace, all nebo None."""
    banks = [
        key for key in cfg.get("banky", {}).get("banks", [])
        if key in cfg and cfg[key].get("enabled", True)
    ]
    if not banks:
        print("Nejsou nastavené žádné aktivní banky.")
        return None

    print("\nNUMBERSP — výběr banky")
    print("  0. Zpět / ukončit")
    print("  A. Všechny banky")
    print("  I. Informace o bankách")
    for index, key in enumerate(banks, 1):
        print("  %d. %s" % (index, cfg[key].get("name", key)))

    while True:
        try:
            choice = input("\nVyber banku (číslo, A = všechny): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nVýběr zrušen.")
            return None
        if choice in {"0", "q", "konec"}:
            return None
        if choice in {"i", "info", "informace"}:
            show_bank_info(con, cfg, banks)
            continue
        if choice in {"a", "vse", "vše", "all"}:
            return "all"
        if choice.isdigit() and 1 <= int(choice) <= len(banks):
            return banks[int(choice) - 1]
        print("Neplatná volba. Zadej číslo z nabídky, A nebo 0.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?")
    parser.add_argument("--loop", action="store_true")
    institution_group = parser.add_mutually_exclusive_group()
    institution_group.add_argument("--institutions", action="store_true", help="sběr všech institucí včetně jejich RSS")
    institution_group.add_argument("--policie", action="store_true", help="sběr Policie ČR včetně jejího RSS")
    institution_group.add_argument("--banky", nargs="?", const="menu", metavar="BANKA", help="zobrazí výběr bank, nebo spustí vybranou banku (např. --banky airbank)")
    parser.add_argument("--full", action="store_true", help="počáteční úplný průchod archivem institucí")
    parser.add_argument("--dump", action="store_true")
    parser.add_argument("--init", action="store_true")
    parser.add_argument("--stats", action="store_true")
    parser.add_argument("--recompute", action="store_true")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--max", type=int, default=None)
    parser.add_argument("--db", default=None)
    parser.add_argument("--config", default=os.path.join(BASE, "config", "sources.toml"))
    args = parser.parse_args()

    with open(args.config, "rb") as f:
        cfg = tomllib.load(f)
    selected_institutions = []
    if args.institutions:
        selected_institutions = ["policie", "banky", "ostatni"]
    elif args.policie:
        selected_institutions = ["policie"]
    elif args.banky is not None:
        selected_institutions = ["banky"]
    if selected_institutions and args.source:
        parser.error("Přepínače institucí nelze kombinovat s názvem běžného zdroje")
    if args.full and not selected_institutions:
        parser.error("--full lze použít pouze s přepínačem institucí")

    if args.list:
        print(" ".join(k for k, v in cfg.items() if k != "global" and v.get("enabled", True)))
        return

    path = args.db or os.environ.get("NUMBERSP_DB") or cfg["global"]["db"]
    con = db.connect(path)

    if selected_institutions:
        from source.institutions import run_institutions
        bank_filter = None
        if args.banky is not None:
            aliases = {
                "csas": "banka_csas", "csob": "banka_csob", "kb": "banka_kb",
                "airbank": "banka_airbank", "moneta": "banka_moneta",
                "fio": "banka_fio", "rb": "banka_rb", "mbank": "banka_mbank",
                "unicredit": "banka_unicredit",
            }
            selected_bank = choose_bank(cfg, con) if args.banky == "menu" else args.banky.lower()
            if selected_bank is None:
                return
            if selected_bank != "all":
                bank_filter = aliases.get(selected_bank, selected_bank)
                configured = cfg.get("banky", {}).get("banks", [])
                if bank_filter not in configured:
                    parser.error("Neznámá banka %r. Dostupné: %s" % (args.banky, ", ".join(aliases)))
        run_institutions(con, cfg, selected_institutions, full=args.full, max_items=args.max, bank_filter=bank_filter)
        return

    if args.init:
        count = db.load_whitelist(con, os.path.join(BASE, "config", "whitelist.txt"))
        print("DB připravena: %s (whitelist: %d)" % (os.path.expanduser(path), count))
        return
    if args.stats:
        print(db.stats(con))
        return
    if args.recompute:
        print("přepočteno čísel:", db.recompute_all(con, cfg))
        return
    if not args.source:
        parser.print_help()
        return

    name = args.source
    if args.dump:
        dump(con, cfg, name, args.max)
        return
    if not args.loop:
        one_pass(con, cfg, name, args.max)
        return

    interval = float(cfg[name].get("interval_hours", 6)) * 3600
    wait = interval
    log(cfg, name, "start smyčky, interval %.1f h (Ctrl-C ukončí)" % (interval / 3600))
    try:
        while True:
            blocked = one_pass(con, cfg, name, args.max)
            wait = min(wait * 2, 86400) if blocked else interval
            delay = wait * random.uniform(0.85, 1.15)
            log(cfg, name, "další běh za %.0f min%s" %
                (delay / 60, " (zpomaleno po blokaci)" if blocked else ""))
            time.sleep(delay)
    except KeyboardInterrupt:
        log(cfg, name, "ukončeno")


if __name__ == "__main__":
    main()
