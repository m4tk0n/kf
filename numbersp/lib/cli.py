"""Příkazová řádka NUMBERSP; výběr zdrojů a administrativní příkazy."""
import argparse
import os
import sys
import time
import tomllib

import db
from runner import dump_source, log, one_pass, run_source_forever
from vocabulary import BANK_ALIASES


def _bank_info(con, cfg, banks):
    print("\nNUMBERSP — informace o bankách")
    print("-" * 78)
    print("%-28s %14s  %s" % ("Banka", "Záznamů", "Poslední aktualizace"))
    print("-" * 78)
    for key in banks:
        name = cfg[key].get("name", key)
        row = con.execute(
            """SELECT COUNT(DISTINCT n.id) FROM observations o
               JOIN numbers n ON n.id=o.number_id
               JOIN sources s ON s.id=o.source_id WHERE s.name=?""", (name,)
        ).fetchone()
        state = db.institution_state(con, name)
        stamp = state.get("last_success") if state else None
        shown = time.strftime("%d.%m.%Y %H:%M:%S", time.localtime(stamp)) if stamp else "zatím neověřeno"
        print("%-28s %14d  %s" % (name[:28], row[0], shown))
    print("-" * 78)


def _choose_bank(cfg, con):
    banks = [key for key in cfg.get("banky", {}).get("banks", [])
             if key in cfg and cfg[key].get("enabled", True)]
    if not banks:
        print("Nejsou nastavené žádné aktivní banky.")
        return None
    print("\nNUMBERSP — výběr banky")
    print("  0. Zpět / ukončit\n  A. Všechny banky\n  I. Informace o bankách")
    for index, key in enumerate(banks, 1):
        print("  %d. %s" % (index, cfg[key].get("name", key)))
    while True:
        try:
            choice = input("\nVyber banku (číslo, A = všechny): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            return None
        if choice in {"0", "q", "konec"}:
            return None
        if choice in {"i", "info", "informace"}:
            _bank_info(con, cfg, banks)
        elif choice in {"a", "vse", "vše", "all"}:
            return "all"
        elif choice.isdigit() and 1 <= int(choice) <= len(banks):
            return banks[int(choice) - 1]
        else:
            print("Neplatná volba.")


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    parser = argparse.ArgumentParser(description="Samostatné nástroje pro sběr NUMBERSP.")
    parser.add_argument("source", nargs="?", help="zpětně kompatibilní název zdroje")
    parser.add_argument("--delay", type=float, default=None)
    phase_group = parser.add_mutually_exclusive_group()
    phase_group.add_argument("--url", action="store_true", help="pouze kontrola nejnovějších URL")
    phase_group.add_argument("--stare", action="store_true", help="pouze kontrola záznamů starších 7 dnů")
    phase_group.add_argument("--sber", action="store_true", help="pouze sběr nových dat")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--institutions", action="store_true")
    group.add_argument("--policie", action="store_true")
    group.add_argument("--banky", nargs="?", const="menu", metavar="BANKA")
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--detail", action="store_true",
                        help="podrobný výpis nových a aktualizovaných záznamů")
    parser.add_argument("--dump", action="store_true")
    parser.add_argument("--init", action="store_true")
    parser.add_argument("--stats", action="store_true")
    parser.add_argument("--recompute", action="store_true")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--loop", action="store_true",
                        help="kompatibilní přepínač; běžné spuštění již běží opakovaně")
    parser.add_argument("--max", type=int, default=None)
    parser.add_argument("--db", default=None)
    parser.add_argument("--config", default=os.path.join(root, "config", "sources.toml"))
    args, unknown = parser.parse_known_args()

    with open(args.config, "rb") as stream:
        cfg = tomllib.load(stream)

    # Přepínač se generuje pro každý nakonfigurovaný zdroj; jiné zdroje se nenačtou.
    source_names = [key for key, value in cfg.items()
                    if key not in {"global", "banky"} and isinstance(value, dict)
                    and ("page_url" in value or key in {"tellows", "nevolejte", "nukib"})]
    switch_map = {"--" + key.replace("_", "-"): key for key in source_names}
    bad = [item for item in unknown if item not in switch_map]
    if bad:
        parser.error("Neznámé argumenty: %s" % ", ".join(bad))
    selected = [switch_map[item] for item in unknown]
    if args.source:
        if selected:
            parser.error("Použij buď poziční zdroj, nebo přepínače --zdroj.")
        selected = [args.source]
    if len(set(selected)) != len(selected):
        parser.error("Zdroj byl vybrán vícekrát.")
    for name in selected:
        if name not in cfg or not cfg[name].get("enabled", True):
            parser.error("Zdroj '%s' není v sources.toml nebo je vypnutý." % name)
        if cfg[name].get("consent_required") and not cfg[name].get("api_authorized", False):
            parser.error(
                "Zdroj '%s' vyžaduje předchozí písemný souhlas provozovatele nebo autorizované API."
                % name
            )
    if args.delay is not None and args.delay < 0:
        parser.error("--delay nesmí být záporný.")
    phases = (("url",) if args.url else ("stare",) if args.stare else
              ("sber",) if args.sber else ("url", "stare", "sber"))

    institutions = (["policie", "banky", "ostatni"] if args.institutions else
                    ["policie"] if args.policie else ["banky"] if args.banky is not None else [])
    if institutions and selected:
        parser.error("Instituce nelze kombinovat s běžnými zdroji.")
    if args.full and not institutions:
        parser.error("--full lze použít pouze s přepínačem institucí.")
    if args.list:
        print(" ".join(key for key in source_names if cfg[key].get("enabled", True)))
        return
    if not selected and not institutions and not (args.init or args.stats or args.recompute):
        parser.print_help()
        print("\nBez výslovného přepínače zdroje se žádný sběr nespustí.")
        return

    db_path = args.db or os.environ.get("NUMBERSP_DB") or cfg["global"]["db"]
    if args.init or args.stats or args.recompute or institutions:
        con = db.connect(db_path)
        try:
            if institutions:
                from source.institutions import run_institutions
                bank_filter = None
                if args.banky is not None:
                    chosen = _choose_bank(cfg, con) if args.banky == "menu" else args.banky.lower()
                    if chosen is None:
                        return
                    if chosen != "all":
                        bank_filter = BANK_ALIASES.get(chosen, chosen)
                        if bank_filter not in cfg.get("banky", {}).get("banks", []):
                            parser.error("Neznámá banka: %s" % chosen)
                run_institutions(con, cfg, institutions, full=args.full,
                                 max_items=args.max, bank_filter=bank_filter)
                return
            if args.init:
                count = db.load_whitelist(con, os.path.join(root, "config", "whitelist.txt"))
                print("DB připravena: %s (whitelist: %d)" % (os.path.expanduser(db_path), count))
            elif args.stats:
                print(db.stats(con))
            elif args.recompute:
                print("přepočteno čísel:", db.recompute_all(con, cfg))
        finally:
            con.close()
        return

    if args.dump:
        con = db.connect(db_path)
        try:
            for name in selected:
                dump_source(con, cfg, name, args.max)
        finally:
            con.close()
        return

    if not selected:
        return
    if len(selected) == 1:
        run_source_forever(db_path, cfg, selected[0], args.delay, args.max, args.detail, phases)
        return
    import threading
    threads = []
    for name in selected:
        thread = threading.Thread(target=run_source_forever,
                                  args=(db_path, cfg, name, args.delay, args.max, args.detail, phases),
                                  name="NUMBERSP-" + name)
        thread.start()
        threads.append(thread)
    try:
        for thread in threads:
            thread.join()
    except KeyboardInterrupt:
        log(cfg, "run", "ukončení vyžádáno")
