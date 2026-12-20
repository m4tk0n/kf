"""kdovolal.cz - komunitní seznam nejnovějších hlášení."""
from base import ListingSource


class Source(ListingSource):
    name = "kdovolal"
    # Výchozí je heuristický parser (base.heuristic_parse). Až přes `--dump` zjistíš
    # skutečné HTML, přepiš parse_page() přesným parserem (nebo vlož ten z repa):
    #
    # def parse_page(self, html):
    #     return [Rec("+420...", "scam", category="...", score=9, reported_at=None), ...]
