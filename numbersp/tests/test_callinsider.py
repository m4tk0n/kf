import os
import sys
import unittest
from datetime import datetime
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "lib"))
sys.path.insert(0, ROOT)

from source.callinsider import Source, parse_detail, parse_latest, parse_related


class FakeHttp:
    def __init__(self, pages):
        self.pages = pages
        self.requested = []

    def get(self, url):
        self.requested.append(url)
        return self.pages[url]


HOME = """
<h2>Nejnovější hodnocení telefonních čísel</h2>
<a href="/cz/547134122">547 134 122</a>
<a href="https://www.callinsider.cz/cz/800800773">800 800 773</a>
<h2>Často kladené otázky</h2>
<a href="/cz/999999999">unrelated</a>
<a href="https://www.partner.example/cz/111111111">external</a>
"""

DETAIL = """
<h1>+420 547 134 122</h1>
<p>Hodnocení (4×)</p>
<p>Pozitivní (1×) Negativní (3×)</p>
<h2>Komentáře (3)</h2>
<div>28. srpna 2026</div>
<div>Obtěžující hovor, opakovaně volají a nabízejí služby.</div>
<div>1. srpna 2026</div>
<div>Volající se vydával za banku a šlo o podvod.</div>
<div>5. září 2023</div>
<div>Vše bylo v pořádku, legitimní zákaznická podpora.</div>
<h3>Tipy na články</h3>
<div>1. listopadu 2024</div>
<h3>Naposledy hodnocená čísla</h3>
<a href="/cz/480084360">480 084 360</a>
<a href="/cz/480084372">480 084 372</a>
"""

UNKNOWN_DETAIL = """
<h2>Komentáře (1)</h2>
<div>12. května 2025</div>
<div>Nezvedl jsem telefon.</div>
<h3>Tipy na články</h3>
"""


class CallinsiderTests(unittest.TestCase):
    def test_homepage_collects_only_latest_internal_profiles(self):
        self.assertEqual(
            parse_latest(HOME),
            ["+420547134122", "+420800800773"],
        )

    def test_detail_classifies_comments_without_storing_comment_text(self):
        rec = parse_detail(DETAIL, "+420547134122")
        self.assertIsNotNone(rec)
        self.assertEqual(rec.verdict, "scam")
        self.assertEqual(rec.category, "safe:1, scam:1, spam:1")
        self.assertNotIn("Obtěžující hovor", rec.category)
        expected_first = int(datetime(2023, 9, 5, tzinfo=ZoneInfo("Europe/Prague")).timestamp())
        expected_last = int(datetime(2026, 8, 28, tzinfo=ZoneInfo("Europe/Prague")).timestamp())
        self.assertEqual(rec.first_comment_at, expected_first)
        self.assertEqual(rec.last_comment_at, expected_last)
        self.assertEqual(rec.reported_at, expected_last)

    def test_comments_without_classifiable_evidence_are_unknown_not_safe(self):
        rec = parse_detail(UNKNOWN_DETAIL, "+420777123456")
        self.assertIsNotNone(rec)
        self.assertEqual(rec.verdict, "unknown")
        self.assertIsNone(rec.category)
        self.assertIsNotNone(rec.first_comment_at)
        self.assertIsNotNone(rec.last_comment_at)
        self.assertIsNone(parse_detail("<h1>Profil bez komentářů</h1>", "+420777123456"))

    def test_related_profiles_and_detail_url_are_source_specific(self):
        source = Source(
            {"page_url": "https://www.callinsider.cz/"},
            FakeHttp({}), None,
        )
        self.assertEqual(
            source.detail_url("+420547134122"),
            "https://www.callinsider.cz/cz/547134122",
        )
        self.assertEqual(
            parse_related(DETAIL),
            ["+420480084360", "+420480084372"],
        )

    def test_collect_follows_related_profiles_without_touching_other_domains(self):
        base = "https://www.callinsider.cz/"
        first = base + "cz/547134122"
        second = base + "cz/480084360"
        second_seed = base + "cz/800800773"
        second = base + "cz/480084360"
        third = base + "cz/480084372"
        second_seed_page = """
        <h2>Komentáře (1)</h2>
        <div>12. května 2025</div><div>Obtěžující hovor.</div>
        """
        second_page = """
        <h2>Komentáře (1)</h2>
        <div>10. dubna 2025</div><div>Podvodný hovor.</div>
        """
        third_page = """
        <h2>Komentáře (1)</h2>
        <div>9. dubna 2025</div><div>Neustále obtěžují.</div>
        """
        http = FakeHttp({
            base: HOME, first: DETAIL, second_seed: second_seed_page,
            second: second_page, third: third_page,
        })
        source = Source({"page_url": base}, http, None)
        records = list(source.collect())
        self.assertEqual(
            [record.number for record in records],
            ["+420547134122", "+420800800773", "+420480084360", "+420480084372"],
        )
        self.assertEqual(http.requested[0], base)
        self.assertEqual(len(http.requested), 5)


if __name__ == "__main__":
    unittest.main()
