import os
import sys
import unittest
from datetime import datetime
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "lib"))
sys.path.insert(0, ROOT)

from source.vyhledatcislo import Source, parse_detail
from net import Blocked


DETAIL = """
<h1>Telefonní číslo: +420729758818</h1>
<table>
<tr><td>Míra nebezpečnosti:</td><td>88 %</td></tr>
<tr><td>Počet hodnocení:</td><td>2×</td></tr>
<tr><td>Poslední hodnocení:</td><td>25. 6. 2026</td></tr>
</table>
<h2>Komentáře k číslu +420729758818</h2>
<p>Nebezpečné 2 Obtěžující 1</p>
<div><strong>Nebezpečné</strong><p>tento text komentáře se nesmí uložit</p></div>
"""


class FakeHttp:
    def __init__(self, pages):
        self.pages = pages
        self.requested = []

    def get(self, url):
        self.requested.append(url)
        return self.pages[url]


class VyhledatCisloTests(unittest.TestCase):
    def test_aggregated_categories_and_latest_date_are_parsed(self):
        rec = parse_detail(DETAIL, "+420729758818")
        self.assertIsNotNone(rec)
        self.assertEqual(rec.verdict, "scam")
        self.assertEqual(rec.score, 88.0)
        self.assertIn("Nebezpečné:2", rec.category)
        self.assertNotIn("tento text", rec.category)
        expected = int(datetime(2026, 6, 25, tzinfo=ZoneInfo("Europe/Prague")).timestamp())
        self.assertEqual(rec.reported_at, expected)

    def test_unrated_profile_is_skipped(self):
        page = DETAIL.replace("Počet hodnocení:</td><td>2×", "Počet hodnocení:</td><td>0×")
        self.assertIsNone(parse_detail(page, "+420729758818"))

    def test_missing_source_date_stays_unknown(self):
        page = DETAIL.replace("Poslední hodnocení:</td><td>25. 6. 2026", "Poslední hodnocení:</td><td>Nehodnoceno")
        self.assertIsNone(parse_detail(page, "+420729758818").reported_at)

    def test_live_crawl_requires_written_consent(self):
        class NoNetwork:
            def get(self, url):
                raise AssertionError("network must not be used without consent")

        source = Source(
            {"page_url": "https://www.vyhledatcislo.cz/", "consent_required": True,
             "api_authorized": False},
            NoNetwork(),
            None,
        )
        with self.assertRaises(Blocked):
            list(source.collect())

    def test_related_profiles_use_shared_crawler(self):
        base = "https://www.vyhledatcislo.cz/"
        first = base + "cislo/420729758818"
        second = base + "cislo/420777123456"
        home = '<a href="/cislo/420729758818">profil</a>'
        first_page = DETAIL + '<a href="/cislo/420777123456">další číslo</a>'
        second_page = DETAIL.replace("729758818", "777123456")
        http = FakeHttp({base: home, first: first_page, second: second_page})
        source = Source({"page_url": base}, http, None)
        records = list(source.collect())
        self.assertEqual([r.number for r in records], ["+420729758818", "+420777123456"])
        self.assertEqual(http.requested, [base, first, second])


if __name__ == "__main__":
    unittest.main()
