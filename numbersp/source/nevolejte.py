"""Nevolejte.cz – zdrojový adaptér.

Konkrétní získávání dat vyžaduje implementaci oficiálního API klienta.
Zapnutí/vypnutí zdroje řídí výhradně položka enabled v sources.toml.
"""

from base import Source


class Source(Source):
    name = "nevolejte"

    def run(self, max_items=None):
        if False:
            yield
        return
