import unittest
from datetime import datetime
from zoneinfo import ZoneInfo

from source.telefonnidatabaze import Source, parse_detail, parse_latest, parse_related


class FakeHttp:
    def __init__(self, pages):
        self.pages = pages
        self.requested = []

    def get(self, url):
        self.requested.append(url)
        return self.pages[url]


HOME = """
<a href="/cz/111111111">search example</a>
<h2>Nejnovější hodnocení telefonních čísel</h2>
<a href="/cz/270018145">270 018 145</a>
<a href="/cz/210012240">210 012 240</a>
<a href="/cz/371650804">371 650 804</a>
<h2>Nenašli jste odpověď?</h2>
<a href="/cz/999999999">unrelated</a>
"""

DETAIL = """
<h1>+420 270 018 145</h1>
<p>Hodnocení (2×)</p>
<p>Pozitivní (0×)</p>
<p>Negativní (2×)</p>
<h2>Komentáře</h2>
<div>18. května 2026</div>
<div>22. května 2026</div>
<h3>Tipy na články</h3>
<div>25. listopadu 2024</div>
<h3>Naposledy hodnocená čísla</h3>
<a href="/cz/210012240">210 012 240</a>
<a href="/cz/371650804">371 650 804</a>
"""


class TelefonnidatabazeTests(unittest.TestCase):
    def test_latest_numbers_are_taken_from_latest_section(self):
        self.assertEqual(
            parse_latest(HOME),
            ["+420270018145", "+420210012240", "+420371650804"],
        )

    def test_detail_keeps_actual_comment_dates_and_classifies_negative(self):
        rec = parse_detail(DETAIL, "+420270018145")
        self.assertIsNotNone(rec)
        self.assertEqual(rec.verdict, "spam")
        self.assertEqual(rec.category, "negative:2")
        self.assertEqual(
            datetime.fromtimestamp(rec.first_comment_at, ZoneInfo('Europe/Prague')).date().isoformat(),
            "2026-05-18",
        )
        self.assertEqual(
            datetime.fromtimestamp(rec.last_comment_at, ZoneInfo('Europe/Prague')).date().isoformat(),
            "2026-05-22",
        )
        self.assertEqual(rec.reported_at, rec.last_comment_at)

    def test_positive_only_is_safe_and_tie_is_unclear(self):
        positive = "<p>Hodnocení (2×)</p><p>Pozitivní (2×)</p><p>Negativní (0×)</p>"
        tie = "<p>Hodnocení (2×)</p><p>Pozitivní (1×)</p><p>Negativní (1×)</p>"
        self.assertEqual(parse_detail(positive, "+420777123456").verdict, "safe")
        self.assertIsNone(parse_detail(tie, "+420777123456"))

    def test_profile_links_are_followed_and_detail_url_is_current(self):
        source = Source({"page_url": "https://www.callinsider.cz/"}, FakeHttp({}), None)
        self.assertEqual(
            source.detail_url("+420270018145"),
            "https://www.callinsider.cz/cz/270018145",
        )
        self.assertEqual(
            parse_related(DETAIL),
            ["+420210012240", "+420371650804"],
        )

    def test_saved_403_samples_are_not_mistaken_for_phone_records(self):
        blocked = "<title>403</title><h1>Forbidden</h1>"
        self.assertEqual(parse_latest(blocked), [])
        self.assertIsNone(parse_detail(blocked, "+420270018145"))

    def test_homepage_seeds_are_cached_for_one_run(self):
        http = FakeHttp({"https://www.callinsider.cz/": HOME})
        source = Source({"page_url": "https://www.callinsider.cz/"}, http, None)
        self.assertEqual(len(source.seed_numbers()), 3)
        self.assertEqual(len(source.seed_numbers()), 3)
        self.assertEqual(http.requested, ["https://www.callinsider.cz/"])


if __name__ == "__main__":
    unittest.main()
