"""Offline regression tests for the six source-specific phone parsers."""
import unittest

from numbersp.parsers import get


class ParserTests(unittest.TestCase):
    def test_kdomivolal_explicit_rating(self):
        html = """
        <html><title>702219536</title><body>
        <h2>Hodnocení:</h2><p>3 - Užitečné</p>
        <p>Počet komentářů: 1</p><p>Všechny komentáře</p>
        </body></html>"""
        result = get("kdomivolal").parse_detail(html)
        self.assertEqual(result["category"], "safe")
        self.assertEqual(result["category_source"], "site_rating_votes")

    def test_kdovolal_overall_verdict(self):
        html = """
        <html><title>Kdo volal</title><body>
        <h2>Celkové hodnocení</h2><p>Pozitivní</p>
        <p>U čísla komunita sdílí své zkušenosti.</p></body></html>"""
        result = get("kdovolal").parse_detail(html)
        self.assertEqual(result["category"], "safe")
        self.assertEqual(result["category_source"], "overall_community_verdict")

    def test_muzutozvednout_vote_totals(self):
        html = """
        <html><title>Telefonní číslo</title><body>
        <h2>Hodnocení 608892357</h2>
        <p>2x pozitivní</p><p>1x neutrální</p><p>0x negativní</p>
        <h2>Kategorie</h2><p>2x Telemarketing</p></body></html>"""
        result = get("muzutozvednout").parse_detail(html)
        self.assertEqual(result["category"], "safe")
        self.assertEqual(result["category_source"], "site_rating_vote_totals")

    def test_muzutozvednout_tie_is_unknown(self):
        html = """
        <html><body><h2>Hodnocení 601204805</h2>
        <p>1x pozitivní</p><p>0x neutrální</p><p>1x negativní</p>
        <h2>Kategorie</h2></body></html>"""
        result = get("muzutozvednout").parse_detail(html)
        self.assertEqual(result["category"], "unknown")
        self.assertEqual(result["category_source"], "site_rating_vote_tie")

    def test_no_rating_is_unknown_for_every_source(self):
        html = "<html><title>Neznámé číslo</title><body>Zatím bez hodnocení.</body></html>"
        for name in ("kdomivolal", "vyhledatcislo", "kdovolal",
                     "cisloinfo", "kdovolal_hledam", "muzutozvednout"):
            with self.subTest(source=name):
                self.assertEqual(get(name).parse_detail(html)["category"], "unknown")

    def test_unknown_text_hint_is_not_a_verdict(self):
        html = "<html><body>Stránka obsahuje slovo podvod, ale není zde hlasování.</body></html>"
        result = get("kdomivolal").parse_detail(html, "podvod")
        self.assertEqual(result["category"], "unknown")


if __name__ == "__main__":
    unittest.main()
