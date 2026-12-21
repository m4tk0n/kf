"""Koordinátor kontrol oficiálních institucí.

run.py je jediný spouštěč. RSS je součástí příslušné instituce.
"""
from __future__ import annotations

from collections import Counter
import time

import db
from lib.normalize import format_number
from net import Http


def _run_police_web(con, cfg, full=False, max_items=None):
    """Koordinuje uložení výsledků parseru Policie ČR do společné DB vrstvy."""
    source_cfg = dict(cfg.get("policie", {}))
    source_cfg["full"] = bool(full)
    http = Http(
        cfg["global"].get("user_agent", "NUMBERSP/1.0 (+local research)"),
        delay=source_cfg.get("delay", 3.0),
        jitter=source_cfg.get("jitter", 2.0),
    )
    from source.policie import Source
    source = Source(source_cfg, http, db.State())
    counts = Counter()

    print("[1/5] Připojení k webu policie.gov.cz ...", flush=True)
    print("[2/5] Načítání archivních stránek ...", flush=True)
    print("[3/5] Kontrola jednotlivých oznámení ...", flush=True)
    try:
        for rec in source.run(max_items):
            counts["records"] += 1
            counts[db.add_logged(con, cfg, "policie", rec)] += 1
            con.commit()
    except Exception as exc:
        source.errors.append(("run", "%s: %s" % (type(exc).__name__, exc)))
        print("Policie ČR parser: CHYBA %s: %s" % (type(exc).__name__, exc), flush=True)

    print("[4/5] Kontrola detailních stránek ...", flush=True)
    print("[5/5] Ukládání výsledků ...", flush=True)
    con.commit()
    checked_at = int(time.time())
    failures = len(source.errors)
    if not failures:
        db.set_institution_state(
            con, "Policie ČR", checked_at=checked_at, success_at=checked_at,
            full_scan_at=checked_at if full else None,
            last_item_date=source.latest_item_date,
            pages_scanned=source.pages_scanned,
        )
        print("[5/5] Ukládání výsledků ... OK", flush=True)
    else:
        print("[5/5] Výsledky uloženy, ale kontrola zůstává neúspěšná (%d chyb)"
              % failures, flush=True)

    print(
        "Policie ČR: %s | stránky výpisů %d | nová čísla %d | aktualizovaná %d | "
        "známá %d | nerelevantní %d | chyby %d"
        % ("dokončeno" if not failures else "částečně",
           source.pages_scanned, counts["added"], counts["updated"],
           counts["known"], source.irrelevant, failures),
        flush=True,
    )


def _run_bank(con, cfg, key, max_items=None, force=False):
    bank = cfg[key]
    name = bank.get("name", key)
    interval = max(1, int(bank.get("interval_hours", 24))) * 3600
    state = db.institution_state(con, name)
    now = int(time.time())
    if not force and state and state.get("last_success") and now - state["last_success"] < interval:
        remaining = interval - (now - state["last_success"])
        print("%s: přeskočeno (další kontrola za %.1f h)." % (name, remaining / 3600), flush=True)
        return

    print("\n" + "=" * 58, flush=True)
    print("BANKA: %s" % name, flush=True)
    print("[1/5] Připojení ke zdrojům ...", flush=True)
    http = Http(
        cfg["global"].get("user_agent", "NUMBERSP/1.0 (+local research)"),
        delay=bank.get("delay", 4.0),
        jitter=bank.get("jitter", 2.0),
    )
    from source.banky import Source
    source = Source(bank, http, db.State())
    print("[1/5] Připojení ke zdrojům ... OK", flush=True)
    print("[2/5] Načítání stránek a RSS ...", flush=True)
    counts = Counter()
    print("[3/5] Kontrola bezpečnostních oznámení a hledání kontaktů ...", flush=True)
    try:
        for rec in source.run(max_items):
            counts["numbers"] += 1
            counts[db.add_logged(con, cfg, key, rec)] += 1
            con.commit()
        # Oficiální kontakty se zapisují až po dokončení parsování stránek.
        for number, page_url, context, contact_type in source.official_contacts:
            result = db.record_official_contact(
                con, number, name, page_url, context=context,
                contact_type=contact_type,
            )
            counts["official_" + result] += 1
            if result in {"added", "updated"}:
                print("+ KONTAKT %s | %s | %s" %
                      (format_number(number), name, contact_type), flush=True)
        pages = source.pages_scanned
        failures = len(source.errors)
        print("[4/5] Další stránky / kanály ... %d úspěšně, %d chyb" % (pages, failures), flush=True)
        print("[5/5] Ukládání výsledků ...", flush=True)
        con.commit()
        if failures == 0:
            db.set_institution_state(
                con, name, checked_at=int(time.time()), success_at=int(time.time()),
                pages_scanned=pages,
            )
        else:
            print("      Částečný sběr: úspěšný interval se neposouvá, neúspěšné stránky se zkusí znovu.", flush=True)
        print("[5/5] Ukládání výsledků ... OK", flush=True)
        print(
            "%s: %s | stránky %d | chyby %d | varovná čísla %d | nová %d | aktualizovaná %d | "
            "známá %d | přeskočená %d | kontakty evidovány %d / aktualizovány %d"
            % (name, "hotovo" if failures == 0 else "částečně", pages, failures,
               counts["numbers"], counts["added"], counts["updated"], counts["known"],
               counts["skipped"] + counts["locked"], counts["official_added"],
               counts["official_updated"]),
            flush=True,
        )
    except Exception as exc:
        con.commit()
        print("%s: CHYBA %s: %s" % (name, type(exc).__name__, exc), flush=True)


def _run_police_rss(con, cfg, max_items=None):
    rss_cfg = cfg.get("rss_police", {})
    urls = [url for url in rss_cfg.get("urls", []) if url and "DOPLN" not in url]
    print("[1/5] Připojení k RSS Policie ČR ...", flush=True)
    if not urls:
        print("[1/5] RSS Policie ČR: není nastaven ověřený RSS kanál; přeskočeno.", flush=True)
        return
    from source.rss_police import Source
    http = Http(cfg["global"].get("user_agent", "NUMBERSP/1.0 (+local research)"),
                delay=rss_cfg.get("delay", 5.0), jitter=rss_cfg.get("jitter", 2.0))
    source = Source(rss_cfg, http, db.State())
    counts = Counter()
    print("[1/5] Připojení k RSS Policie ČR ... OK", flush=True)
    print("[2/5] Načítání RSS kanálů ... %d" % len(urls), flush=True)
    print("[3/5] Kontrola jednotlivých oznámení ...", flush=True)
    try:
        for rec in source.run(max_items):
            counts["checked"] += 1
            verdict = (rec.verdict or "").lower()
            if verdict not in db.VALID_VERDICTS | set(db.ALIASES):
                counts["invalid"] += 1
                continue
            counts[db.add_logged(con, cfg, "policie", rec)] += 1
            con.commit()
    except Exception as exc:
        counts["failed"] += 1
        print("      RSS CHYBA %s: %s" % (type(exc).__name__, exc), flush=True)
    print("[4/5] Kontrola dalších RSS položek ...", flush=True)
    print("[5/5] Ukládání výsledků ...", flush=True)
    con.commit()
    print("[5/5] Ukládání výsledků ... OK", flush=True)
    print("Policie ČR RSS: dokončeno | záznamů %d | nových %d | aktualizovaných %d | známých %d"
          % (counts["checked"], counts["added"], counts["updated"], counts["known"]), flush=True)


def run_institutions(con, cfg, groups, full=False, max_items=None, bank_filter=None):
    selected = set(groups)
    if "policie" in selected:
        try:
            _run_police_web(con, cfg, full=full, max_items=max_items)
        except Exception as exc:
            print("Policie ČR web: CHYBA %s: %s" % (type(exc).__name__, exc), flush=True)
        _run_police_rss(con, cfg, max_items=max_items)

    if "banky" in selected:
        bank_keys = cfg.get("banky", {}).get("banks", [])
        for key in bank_keys:
            if bank_filter and key != bank_filter:
                continue
            if key not in cfg or not cfg[key].get("enabled", True):
                continue
            _run_bank(con, cfg, key, max_items=max_items, force=full)

    if "ostatni" in selected:
        print("Ostatní instituce: zatím nejsou připojené ověřené parsery.", flush=True)
