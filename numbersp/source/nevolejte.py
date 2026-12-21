"""Nevolejte.cz – zdrojový adaptér.

Konkrétní získávání dat zatím vyžaduje doplnění parseru/API klienta.
Zdroj nemá vlastní autorizační ani přístupovou blokaci.
"""

from base import Source


class Source(Source):
    name = "nevolejte"

    def run(self, max_items=None):
        if False:
            yield
        return
