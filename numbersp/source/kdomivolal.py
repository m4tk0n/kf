"""Parserový adaptér KdoMiVolal.

Zdroj nemá zvláštní autorizační přepínač. Přístup řídí pouze společná
konfigurace zdroje (enabled). Konkrétní extrakce dat se doplní v parseru.
"""
from base import Source as BaseSource


class Source(BaseSource):
    name = "kdomivolal"

    def run(self, max_items=None):
        # Ověříme dostupnost stránky bez umělé autorizační blokace.
        # Dokud není dokončen parser struktury webu, nevydáváme žádné záznamy.
        self.http.get(self.cfg["page_url"])
        if False:
            yield
