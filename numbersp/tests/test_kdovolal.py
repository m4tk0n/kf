import os
import sys
import unittest
from datetime import datetime
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "lib"))
sys.path.insert(0, ROOT)

from net import Blocked
from source.kdovolal import Source, parse_detail, aggregate


DETAIL = """
<h1>Telefonní číslo</h1>
<p>Počet hledání | 20 x</p>
<p>Rizikovost | nebezpečné</p>
<h2>Názory ostatních</h2>
<p>nebezpečné | nebezpečné | 2026-12-20 10:30:00</p>
<p>tento text komentáře se nesmí uložit</p>
<p>Přidat zkušenost</p>
"""


class FakeHttp:
    def __init__(self, pages):
        self.pages = pages
        self.requested = []

    def get(self, url):
        self.requested.append(url)
        return self.pages[url]


class MemoryState:
    def __init__(self):
        self.data = {}

    def get(self, key, default=None):
        return self.data.get(key, default)

    def set(self, key, value):
        self.data[key] = value


class KdovolalTests(unittest.TestCase):
    def test_detail_extracts_only_structured_category_and_date(self):
        detail = parse_detail(DETAIL)
        verdict, reported_at = aggregate(detail)
        self.assertEqual(verdict, "scam")
        expected = int(datetime(2026, 12, 20, 10, 30, tzinfo=ZoneInfo("Europe/Prague")).timestamp())
        self.assertEqual(reported_at, expected)
        self.assertEqual(detail["comments"][0]["type"], "nebezpečné")
        self.assertNotIn("tento text", str(detail["comments"]))

    def test_live_crawl_requires_written_consent(self):
        class NoNetwork:
            def get(self, url):
                raise AssertionError("network must not be used without consent")

        source = Source(
            {"page_url": "https://www.kdovolal.cz/", "consent_required": True,
             "api_authorized": False},
            NoNetwork(),
            None,
        )
        with self.assertRaises(Blocked):
            list(source.collect())

    def test_authorized_profile_collection_uses_shared_unlimited_queue(self):
        base = "https://www.kdovolal.cz/"
        numbers = ["420777%06d" % index for index in range(120)]
        listing = "<h2>Vaše zkušenosti</h2>" + "".join(
            '<a href="/%s">profil</a>' % number for number in numbers
        )
        pages = {base: listing}
        for number in numbers:
            pages[base + number] = DETAIL
        source = Source(
            {"page_url": base, "fetch_top": False, "fetch_blog": False,
             "consent_required": True, "api_authorized": True},
            FakeHttp(pages),
            MemoryState(),
        )
        records = list(source.collect())
        self.assertEqual(len(records), 120)
        self.assertEqual(records[-1].number, "+420777000119")


if __name__ == "__main__":
    unittest.main()
