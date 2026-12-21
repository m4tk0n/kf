"""Společný běhový engine pro nezávislé zdroje NUMBERSP."""
import importlib
import os
import sys
import time
from collections import Counter

import db
from net import Blocked, Http



def log(cfg, name, message):
    line = "%s [%s] %s" % (time.strftime("%H:%M:%S"), name, message)
    print(line, flush=True)
    directory = cfg["global"].get("logs", "")
    if directory:
        try:
            directory = os.path.expanduser(directory)
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, name + ".log"), "a", encoding="utf-8") as stream:
                stream.write(line + "\n")
        except OSError:
            pass


def make_http(cfg, name, delay=None):
    section = cfg["global"]
    source = cfg[name]
    return Http(
        section.get("user_agent", "Mozilla/5.0"),
        delay=source.get("delay", 2.0) if delay is None else delay,
        jitter=source.get("jitter", 1.0) if delay is None else 0,
    )


def load_source(name, cfg, http, con=None):
    if name not in cfg or name == "global":
        raise ValueError("Zdroj '%s' není v sources.toml" % name)
    module = importlib.import_module("source." + name)
    return module.Source(cfg[name], http, db.State(con, name))


def phase(name):
    print("%s [%s]" % (time.strftime("%H:%M:%S"), name), flush=True)


def one_pass(con, cfg, name, max_items=None, http=None, detail=False, phases=("url", "stare", "sber")):
    source = load_source(name, cfg, http or make_http(cfg, name), con)
    counts, blocked = Counter(), False
    note = ""
    if ("url" in phases):
        try:
            # U profilových zdrojů nejprve načteme počet odkazů; seed_numbers()
            # si výsledek uloží do cache a source.run() jej znovu nestahuje.
            seed_loader = getattr(source, "seed_numbers", None)
            if callable(seed_loader):
                latest_count = len(seed_loader())
                phase("kontrola url posledních] %d záznamu" % latest_count)
            else:
                phase("kontrola url posledních")
            # Každé číslo vyhodnotíme a uložíme hned při kontrole seznamu.
            # Výpis -kontr tedy není jen informativní: následuje okamžitý zápis
            # nové nebo změněné evidence do DB.
            line_number = 0
            for rec in source.run(max_items):
                e164 = db.normalize(rec.number)
                if not e164:
                    continue
                counts["url_checked"] += 1
                line_number += 1
                raw_kind = (rec.verdict or "").lower()
                kind = db.ALIASES.get(raw_kind, raw_kind or "unknown")
                action_taken = False
                # Výpis se určí až podle skutečného výsledku zápisu.
                display_action = "-kontr"

                if getattr(rec, "spoofing_status", None):
                    key = db.report_spoofing(
                        con, cfg, name, rec.number,
                        status=rec.spoofing_status,
                        details=getattr(rec, "spoofing_details", None),
                        reported_at=rec.reported_at,
                    )
                    counts["spoofing_" + key] += 1
                    action_taken = key in {"added", "updated"}

                # Nejasný záznam nikdy nezakládá nové číslo. U již evidovaného
                # čísla ale uloží/obnoví doplňující důkaz tohoto zdroje.
                if kind == "unclear":
                    kind = "unknown"
                if kind == "unknown":
                    exists = con.execute(
                        "SELECT 1 FROM numbers WHERE e164=?", (e164,)
                    ).fetchone()
                    if exists is None:
                        counts["unclear_new_skipped"] += 1
                        print("%d. -kontr %s %s" %
                              (line_number, db.format_number(e164),
                               db.verdict_display_name(kind)), flush=True)
                        counts["checked"] += 1
                        con.commit()
                        continue
                    rec.verdict = "unknown"
                if kind in db.VALID_VERDICTS:
                    existed_before = con.execute(
                        "SELECT 1 FROM numbers WHERE e164=?", (e164,)
                    ).fetchone() is not None
                    result = db.add_logged(
                        con, cfg, name, rec, detail=detail,
                        show_new=False, show_output=False,
                    )
                    counts[result] += 1
                    action_taken = action_taken or result in {"added", "updated"}
                    if not existed_before and result in {"added", "updated"}:
                        display_action = "+nové"
                # Jeden profil = jeden řádek. +nové pouze po skutečném INSERTu.
                print("%d. %s %s %s" %
                      (line_number, display_action, db.format_number(e164),
                       db.verdict_display_name(kind)), flush=True)
                counts["checked"] += 1
                con.commit()

            run_stats = getattr(source, "last_run_stats", None)
            if run_stats:
                counts["url_checked"] = int(run_stats.get("checked", counts["url_checked"]))
            print("-zkontrolováno %d čísel" % counts["url_checked"], flush=True)
            print("-uloženo: %d nových, %d aktualizovaných; nejasných nových přeskočeno: %d" %
                  (counts["added"], counts["updated"],
                   counts["unclear_new_skipped"]), flush=True)
        except Blocked as exc:
            blocked = True
            print("-%s: kontrola posledních URL pozastavena: %s" %
                  (name, exc), flush=True)
        except Exception as exc:
            note = "CHYBA kontroly posledních URL: %s: %s" % (type(exc).__name__, exc)
            print("-%s: %s" % (name, note), flush=True)

    if ("stare" in phases):
        try:
            db.recompute_stale(con, cfg, name)
            source_name = str(cfg.get(name, {}).get("name", name)).strip() or name
            cutoff = int(time.time()) - 7 * 86400
            source_row = con.execute(
                "SELECT id FROM sources WHERE name=?", (source_name,)
            ).fetchone()
            stale_numbers = []
            if source_row:
                stale_numbers = [row["e164"] for row in con.execute(
                    """SELECT DISTINCT n.e164 FROM numbers n
                       JOIN observations o ON o.number_id=n.id
                       WHERE o.source_id=? AND o.last_reported<?
                       ORDER BY n.id""", (source_row["id"], cutoff)
                )]
            stale_target = len(stale_numbers)
            if max_items is not None:
                stale_target = min(stale_target, max(0, int(max_items)))
            phase("kontrola db > 7 dnů] %d záznamů" % stale_target)
            stale_checked = 0
            for rec in source.recheck_stale(stale_numbers, max_items):
                e164 = db.normalize(rec.number)
                if not e164:
                    continue
                kind = db.ALIASES.get((rec.verdict or "").lower(),
                                      (rec.verdict or "").lower() or "unknown")
                if kind == "unclear":
                    kind = "unknown"
                if kind == "unknown":
                    exists = con.execute(
                        "SELECT 1 FROM numbers WHERE e164=?", (e164,)
                    ).fetchone()
                    if exists is None:
                        counts["unclear_new_skipped"] += 1
                        continue
                    rec.verdict = "unknown"
                if kind in db.VALID_VERDICTS:
                    counts["stale_" + db.add_logged(
                        con, cfg, name, rec, detail=detail, show_output=False
                    )] += 1
                stale_checked += 1
                con.commit()
                print("%d. ~kontr %s %s" %
                      (stale_checked, db.format_number(e164),
                       db.verdict_display_name(kind)), flush=True)
            counts["stale"] = stale_checked
            print("= zkontrolováno %d čísel (DB > 7 dnů)" % stale_checked, flush=True)
        except NotImplementedError as exc:
            print("-kontrola starých čísel zatím nemá vlastní parser: %s" % exc, flush=True)
        except Exception as exc:
            note = "CHYBA kontroly starých záznamů: %s: %s" % (type(exc).__name__, exc)
            print("-%s: %s" % (name, note), flush=True)

    if ("sber" in phases):
        phase("sběr dat")
        try:
            collected = Counter()
            for rec in source.collect(max_items):
                e164 = db.normalize(rec.number)
                if not e164:
                    continue
                kind = db.ALIASES.get((rec.verdict or "").lower(),
                                      (rec.verdict or "").lower() or "unknown")
                if kind == "unclear":
                    kind = "unknown"
                if kind == "unknown":
                    exists = con.execute(
                        "SELECT 1 FROM numbers WHERE e164=?", (e164,)
                    ).fetchone()
                    if exists is None:
                        collected["unclear_new_skipped"] += 1
                        continue
                    rec.verdict = "unknown"
                if kind in db.VALID_VERDICTS:
                    result = db.add_logged(con, cfg, name, rec, detail=detail)
                    collected[result] += 1
                collected["checked"] += 1
                con.commit()
            print("-prohledáno a zkontrolováno %d záznamů" % collected["checked"], flush=True)
            print("-uloženo: %d nových, %d aktualizovaných; nejasných nových přeskočeno: %d" %
                  (collected["added"], collected["updated"],
                   collected["unclear_new_skipped"]), flush=True)
        except NotImplementedError as exc:
            print("-sběr dat zatím nemá vlastní parser: %s" % exc, flush=True)
        except Blocked as exc:
            blocked = True
            print("-sběr dat pozastaven: %s" % exc, flush=True)
        except Exception as exc:
            note = "CHYBA sběru: %s: %s" % (type(exc).__name__, exc)

    if note:
        log(cfg, name, note)
    return blocked


def dump_source(con, cfg, name, max_items=None):
    http = make_http(cfg, name)
    pages, original_get = [], http.get

    def capture(url):
        body = original_get(url)
        pages.append((url, body))
        return body

    http.get = capture
    source = load_source(name, cfg, http, con)
    count = 0
    try:
        for rec in source.run(max_items):
            count += 1
            print("%-16s %-8s skóre=%-5s %s" %
                  (rec.number, rec.verdict, rec.score, (rec.category or "")[:50]))
    except Blocked as exc:
        print("BLOKACE:", exc)
    for index, (url, body) in enumerate(pages[:2], 1):
        path = os.path.join(os.path.dirname(os.path.dirname(__file__)),
                            "data", "dumps", "%s_%d.html" % (name, index))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as stream:
            stream.write(body)
        print("uloženo:", path, "(%d znaků) <- %s" % (len(body), url))
    print("nalezeno záznamů: %d (do DB se nic nezapsalo)" % count)


def wait_after_block(cfg, name, http, probe_url):
    """Po HTTP 429/503 drží hodinovou pauzu; stav ověřuje každých 120 s."""
    started = time.monotonic()
    log(cfg, name, "HTTP 429/503: pozastavuji sběr na 3600 s; kontrola po 120 s")
    while True:
        remaining = 3600 - (time.monotonic() - started)
        if remaining <= 0:
            try:
                http.get(probe_url)
                log(cfg, name, "zdroj odpovídá; pokračuji v běžném sběru")
                return
            except Blocked as exc:
                log(cfg, name, "zdroj je stále blokovaný (%s)" % exc)
            except Exception as exc:
                log(cfg, name, "kontrola dostupnosti selhala (%s)" % exc)
        else:
            log(cfg, name, "další kontrola dostupnosti za 120 s; minimální pauza ještě %.0f s" % remaining)
        time.sleep(120)


def run_source_forever(db_path, cfg, name, delay=None, max_items=None, detail=False, phases=("url", "stare", "sber")):
    """Samostatný nepřetržitý běh jednoho zdroje; opakovaná kontrola po 12 h."""
    http = make_http(cfg, name, delay)
    section = cfg[name]
    probe_url = section.get("page_url")
    if not probe_url:
        urls = section.get("urls", [])
        probe_url = urls[0] if urls else None
    print("[%s]" % name, flush=True)
    while True:
        con = db.connect(db_path)
        try:
            blocked = one_pass(con, cfg, name, max_items, http=http, detail=detail, phases=phases)
        finally:
            con.close()
        if blocked:
            if probe_url:
                wait_after_block(cfg, name, http, probe_url)
            else:
                log(cfg, name, "zdroj nemá kontrolní URL; bezpečnostní pauza 3600 s")
                time.sleep(3600)
        else:
            time.sleep(max(60, int(section.get("interval_hours", 1)) * 3600))
