"""kdomivolal.cz – zdroj vypnutý do získání výslovného oprávnění/API.

Podmínky provozovatele zakazují automatizované procházení a sběr dat.
Veřejně dostupné detailní stránky proto nejsou automaticky načítány.
Po získání oprávnění lze doplnit oficiální API klienta a parser povolených polí.
"""
from base import Source as BaseSource
from net import Blocked


class Source(BaseSource):
    name = "kdomivolal"

    def __init__(self, cfg, http, state):
        super().__init__(cfg, http, state)

    def run(self, max_items=None):
        raise Blocked(
            "KdoMiVolal: automatický sběr je vypnutý do získání "
            "výslovného oprávnění nebo oficiálního API přístupu."
        )
        yield  # zachová generátorový kontrakt Source.run()

