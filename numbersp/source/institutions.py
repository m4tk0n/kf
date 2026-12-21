"""Koordinátor kontrol oficiálních institucí.

run.py je jediný spouštěč. Tento modul pouze předává práci parserům institucí.
RSS je součástí příslušné instituce, nikoli samostatná skupina.
"""
from __future__ import annotations

from collections import Counter

import db
from net import Http


def _run_police_rss(con, cfg, max_items=None):
    rss_cfg = cfg.get("rss_police", {})
    urls = [url for url in rss_cfg.get("urls", []) if url and "DOPLN" not in url]
    if not urls:
        print(
            "Policie ČR RSS: není nastaven ověřený RSS kanál; webový sběr pokračuje.",
            flush=True,
        )
        return

    from source.rss_police import Source

    global_cfg = cfg.get("global", {})
    http = Http(
        global_cfg.get("user_agent", "NUMBERSP/1.0 (+local research)"),
        delay=rss_cfg.get("delay", 5.0),
        jitter=rss_cfg.get("jitter", 2.0),
    )
    source = Source(rss_cfg, http, db.State())
    counts = Counter()
    try:
        for rec in source.run(max_items):
            counts["checked"] += 1
            verdict = (rec.verdict or "").lower()
            if verdict not in db.VALID_VERDICTS | set(db.ALIASES):
                counts["invalid"] += 1
                continue
            status = db.add_logged(con, cfg, "policie", rec)
            counts[status] += 1
            con.commit()
    except Exception as exc:  # RSS je doplněk; nesmí zrušit hotový webový sběr.
        counts["failed"] += 1
        print("Policie ČR RSS: CHYBA %s: %s" % (type(exc).__name__, exc), flush=True)

    con.commit()
    print(
        "Policie ČR RSS: záznamů %d | nových %d | aktualizovaných %d | známých %d | "
        "přeskočeno %d | whitelist %d | neplatných %d | chyby %d"
        % (counts["checked"], counts["added"], counts["updated"], counts["known"],
           counts["skipped"] + counts["locked"], counts["whitelist"], counts["invalid"],
           counts["failed"]),
        flush=True,
    )


def run_institutions(con, cfg, groups, full=False, max_items=None):
    selected = set(groups)

    if "policie" in selected:
        from source.policie import run_police
        try:
            run_police(con, cfg, full=full, max_items=max_items)
        except Exception as exc:
            # Selhání webového archivu nesmí zastavit RSS ani další instituce.
            print("Policie ČR web: CHYBA %s: %s" % (type(exc).__name__, exc), flush=True)
        _run_police_rss(con, cfg, max_items=max_items)

    if "banky" in selected:
        print(
            "Banky: parsery bank a jejich RSS se doplní v modulu banky; zatím se nic nestahuje.",
            flush=True,
        )

    if "ostatni" in selected:
        print(
            "Ostatní instituce: zatím nejsou připojené ověřené parsery.",
            flush=True,
        )
