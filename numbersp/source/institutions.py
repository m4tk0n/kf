"""Koordinátor kontrol oficiálních institucí.

Jednotlivé instituce mají vlastní moduly (policie.py, banky.py, ...).
Tento soubor pouze vybírá a spouští požadované moduly.
"""
from __future__ import annotations


def run_institutions(con, cfg, groups, full=False, max_items=None):
    selected = set(groups)

    if "policie" in selected or "all" in selected:
        from source.policie import run_police
        run_police(con, cfg, full=full, max_items=max_items)

    # Další skupiny se připojí vlastním modulem, až budou jejich parsery připravené.
    for group in ("banky", "ostatni"):
        if group in selected:
            print(
                "Skupina %s zatím nemá nakonfigurované ověřené zdroje." % group,
                flush=True,
            )
