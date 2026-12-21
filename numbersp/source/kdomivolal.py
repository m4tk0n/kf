"""kdomivolal.cz – zdroj vypnutý do získání výslovného oprávnění/API.

Podmínky provozovatele zakazují automatizované procházení a sběr dat.
Veřejně dostupné detailní stránky proto nejsou automaticky načítány.
Po získání oprávnění lze doplnit oficiální API klienta a parser povolených polí.
"""
from net import Blocked


class Source:
    name = "kdomivolal"

    def __init__(self, cfg, http, state):
        self.cfg, self.http, self.state = cfg, http, state

    def run(self, max_items=None):
        if not self.cfg.get("api_authorized", False):
            raise Blocked(
                "KdoMiVolal: automatický sběr je vypnutý do získání "
                "výslovného oprávnění nebo oficiálního API přístupu."
            )
        raise Blocked(
            "KdoMiVolal: autorizovaný API klient zatím není nakonfigurován."
        )
        yield  # zachová generátorový kontrakt Source.run()
