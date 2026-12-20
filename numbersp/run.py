#!/usr/bin/env python3
"""Spouštěč zdrojů.  Příklady (spouštěj z tohoto adresáře):

  python run.py --init                 vytvoří DB (+ načte whitelist.txt)
  python run.py kdovolal               jeden průchod zdroje
  python run.py kdovolal --loop        opakuje podle interval_hours
  python run.py kdovolal --dump        nic nezapisuje, uloží HTML a ukáže, co našel
  python run.py --stats                přehled DB
  python run.py --recompute            přepočet verdiktů s útlumem podle stáří
  python run.py --list                 názvy zapnutých zdrojů
"""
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
sys.path.insert(0, BASE)

import db  # noqa: E402
from net import Blocked, Http  # noqa: E402


def log(cfg, name, msg):
    line = "%s [%s] %s" % (time.strftime("%Y-%m-%d %H:%M:%S"), name, msg)
    print(line, flush=True)
    d = cfg["global"].get("logs", "")
    if not d:
        return
    try:
        d = os.path.expanduser(d)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, name + ".log"), "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass


def load_source(name, cfg, con, http):
    if name not in cfg or name == "global":
        sys.exit("Zdroj '%s' není v sources.toml" % name)
    mod = importlib.import_module("source." + name)
    return mod.Source(cfg[name], http, db.State(con, name))


def make_http(cfg, name):
    g, s = cfg["global"], cfg[name]
    return Http(g.get("user_agent", "Mozilla/5.0"), delay=s.get("delay", 2.0), jitter=s.get("jitter", 1.0))


def one_pass(con, cfg, name, max_items):
    src = load_source(name, cfg, con, make_http(cfg, name))
    cnt, note, blocked = Counter(), "", False
    started = int(time.time())
    run_id = con.execute("INSERT INTO runs(source,started) VALUES(?,?)", (name, started)).lastrowid
    con.commit()
    try:
        for rec in src.run(max_items):
            cnt[db.add(con, cfg, name, rec)] += 1
            cnt["checked"] += 1
            con.commit()          # krátké transakce: ostatní zdroje se neblokují
    except Blocked as e:
        blocked, note = True, "BLOKACE: %s" % e
    except Exception as e:  # noqa: BLE001 - běh nemá spadnout kvůli jednomu zdroji
        note = "CHYBA: %s: %s" % (type(e).__name__, e)
    finally:
        con.commit()
        con.execute(
            "UPDATE runs SET finished=?, checked=?, added=?, updated=?, known=?, locked=?, skipped=?, "
            "invalid=?, note=? WHERE id=?",
            (int(time.time()), cnt["checked"], cnt["added"], cnt["updated"], cnt["known"], cnt["locked"],
             cnt["skipped"] + cnt["whitelist"], cnt["invalid"], note or None, run_id))
        con.commit()
    log(cfg, name, "zkontrolováno %d | nových %d | aktualizováno %d | beze změny %d | zámek %d | "
        "přeskočeno %d | neplatných %d %s" % (
            cnt["checked"], cnt["added"], cnt["updated"], cnt["known"], cnt["locked"],
            cnt["skipped"] + cnt["whitelist"], cnt["invalid"], note))
    return blocked


def dump(con, cfg, name, max_items):
    http = make_http(cfg, name)
    pages = []
    orig = http.get

    def rec_get(url):
        t = orig(url)
        pages.append((url, t))
        return t
    http.get = rec_get
    src = load_source(name, cfg, con, http)
    n = 0
    try:
        for rec in src.run(max_items or 15):
            n += 1
            print("%-16s %-8s skóre=%-5s %s" % (rec.number, rec.verdict, rec.score, (rec.category or "")[:50]))
    except Blocked as e:
        print("BLOKACE:", e)
    d = BASE
    for i, (url, text) in enumerate(pages[:2]):
        p = os.path.join(d, "dump_%s_%d.html" % (name, i + 1))
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
        print("uloženo:", p, "(%d znaků) <- %s" % (len(text), url))
    print("nalezeno záznamů: %d (do DB se nic nezapsalo)" % n)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source", nargs="?")
    ap.add_argument("--loop", action="store_true")
    ap.add_argument("--dump", action="store_true")
    ap.add_argument("--init", action="store_true")
    ap.add_argument("--stats", action="store_true")
    ap.add_argument("--recompute", action="store_true")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--max", type=int, default=None, help="max. počet záznamů za průchod")
    ap.add_argument("--db", default=None)
    ap.add_argument("--config", default=os.path.join(BASE, "sources.toml"))
    a = ap.parse_args()

    with open(a.config, "rb") as f:
        cfg = tomllib.load(f)
    if a.list:
        print(" ".join(k for k, v in cfg.items() if k != "global" and v.get("enabled", True)))
        return
    path = a.db or os.environ.get("NUMBERSP_DB") or cfg["global"]["db"]
    con = db.connect(path)

    if a.init:
        n = db.load_whitelist(con, os.path.join(BASE, "whitelist.txt"))
        print("DB připravena: %s (whitelist: %d)" % (os.path.expanduser(path), n))
        return
    if a.stats:
        print(db.stats(con))
        return
    if a.recompute:
        print("přepočteno čísel:", db.recompute_all(con, cfg))
        return
    if not a.source:
        ap.print_help()
        return
    name = a.source
    if a.dump:
        dump(con, cfg, name, a.max)
        return
    if not a.loop:
        one_pass(con, cfg, name, a.max)
        return

    base = float(cfg[name].get("interval_hours", 6)) * 3600
    wait = base
    log(cfg, name, "start smyčky, interval %.1f h (Ctrl-C ukončí)" % (base / 3600))
    try:
        while True:
            blocked = one_pass(con, cfg, name, a.max)
            wait = min(wait * 2, 86400) if blocked else base
            sleep = wait * random.uniform(0.85, 1.15)
            log(cfg, name, "další běh za %.0f min%s" % (sleep / 60, " (zpomaleno po blokaci)" if blocked else ""))
            time.sleep(sleep)
    except KeyboardInterrupt:
        log(cfg, name, "ukončeno")


if __name__ == "__main__":
    main()
