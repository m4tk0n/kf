"""Nevolejte.cz – zdroj čekající na výslovné povolení oficiálního API.

Všeobecné podmínky webu zakazují automatizované roboty, vyhledávání,
shromažďování a ukládání dat třetí stranou. Proto tento modul web nescrapuje.
Po získání API přístupu od api@nevolejte.cz lze doplnit autorizovaný klient.
"""

from base import Source


class Source(Source):
    name = "nevolejte"

    def run(self, max_items=None):
        raise RuntimeError(
            "Nevolejte.cz: automatický sběr je vypnutý. Web zakazuje roboty a "
            "ukládání dat třetí stranou; nejprve je nutné získat oficiální API přístup "
            "na api@nevolejte.cz."
        )
        yield  # zachová generátorový interface Source.run()
