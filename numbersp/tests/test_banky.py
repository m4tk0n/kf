import os
import sys
import unittest

BASE = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, os.path.join(BASE, "lib"))
sys.path.insert(0, BASE)

from source.banky import Source


class FakeHttp:
    def __init__(self, pages):
        self.pages = pages
        self.calls = []

    def get(self, url):
        self.calls.append(url)
        return self.pages[url]


class BankSourceTests(unittest.TestCase):
    def test_extracts_attacker_number_from_official_bank_warning(self):
        url = "https://bank.example/varovani"
        html = """
        <html><body>
        <h1>Varování před podvodníky</h1>
        <p>Podvodník volal z telefonního čísla +420 777 123 456
        a vydával se za bankéře.</p>
        </body></html>
        """
        source = Source(
            {"name": "Test banka", "urls": [url], "rss_urls": []},
            FakeHttp({url: html}),
            None,
        )
        records = list(source.run())
        self.assertEqual([r.number for r in records], ["+420777123456"])
        self.assertEqual(source.pages_scanned, 1)
        self.assertEqual(records[0].verdict, "scam")

    def test_does_not_extract_official_bank_hotline(self):
        url = "https://bank.example/varovani"
        html = """
        <html><body>
        <h1>Bezpečnostní upozornění</h1>
        <p>Podvodník vás kontaktuje. V případě potíží volejte naši
        klientskou linku +420 800 123 456.</p>
        </body></html>
        """
        source = Source({"name": "Test banka", "urls": [url]}, FakeHttp({url: html}), None)
        self.assertEqual(list(source.run()), [])

    def test_ignores_pages_without_security_context(self):
        url = "https://bank.example/novinky"
        source = Source({"name": "Test banka", "urls": [url]}, FakeHttp({
            url: "<html><body>Výroční výsledky +420 777 123 456</body></html>"
        }), None)
        self.assertEqual(list(source.run()), [])

    def test_respects_max_items(self):
        urls = ["https://bank.example/1", "https://bank.example/2"]
        html = "<p>Podvodník volal z čísla +420 777 123 456.</p>"
        source = Source({"name": "Test banka", "urls": urls}, FakeHttp({u: html for u in urls}), None)
        self.assertEqual(len(list(source.run(max_items=1))), 1)
        self.assertEqual(source.pages_scanned, 1)


if __name__ == "__main__":
    unittest.main()
