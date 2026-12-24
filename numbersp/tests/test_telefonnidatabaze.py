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
<h2>Nejnovější hodnocení telefonních čísel</h2>
<a href="/cislo/595694310">595 694 310</a>
<a href="/cislo/790401145">790 401 145</a>
<h3>Naposledy přidaná</h3>
<a href="/cislo/605080064">605 080 064</a>
<h3>Nenašli jste odpověď?</h3>
<a href="/cislo/999999999">unrelated</a>
"""

DETAIL = """
<h1>Telefonní číslo: 595694310</h1>
<p>Hodnocení: 2×</p>
<h2>Komentáře k číslu 595694310</h2>
<div>Velmi nekvalitní služba.</div>
<div>Nebezpečné 22. 11. 2026</div>
<div>Absolutně nejhorší služba.</div>
<div>Nebezpečné 17. 11. 2026</div>
<h3>Další komentáře k číslu 595694310</h3>
<div>Neutrální 22. 11. 2026</div>
<h3>Naposledy hodnocená čísla</h3>
<a href="/cislo/790401145">790 401 145</a>
<a href="/cislo/605080064">605 080 064</a>
<h3>Tipy na články</h3>
<div>19. 11. 2022</div>
"""

SAFE_DETAIL = """
<h2>Komentáře k číslu 777123456</h2>
<div>Bezpečné 5. 10. 2026</div>
"""


class TelefonniDatabazeTests(unittest.TestCase):
    def test_homepage_profile_links_are_collected(self):
        self.assertEqual(
            parse_latest(HOME),
            ["+420595694310", "+420790401145", "+420605080064"],
        )

    def test_detail_extracts_label_counts_and_real_comment_dates(self):
        rec = parse_detail(DETAIL, "+420595694310")
        self.assertIsNotNone(rec)
        self.assertEqual(rec.verdict, "scam")
        self.assertEqual(rec.category, "Nebezpečné:2")
        expected_first = int(datetime(2026, 11, 17, tzinfo=ZoneInfo("Europe/Prague")).timestamp())
        expected_last = int(datetime(2026, 11, 22, tzinfo=ZoneInfo("Europe/Prague")).timestamp())
        self.assertEqual(rec.first_comment_at, expected_first)
        self.assertEqual(rec.last_comment_at, expected_last)
        self.assertEqual(rec.reported_at, expected_last)

    def test_safe_label_is_classified_by_central_vocabulary(self):
        rec = parse_detail(SAFE_DETAIL, "+420777123456")
        self.assertIsNotNone(rec)
        self.assertEqual(rec.verdict, "safe")

    def test_neutral_or_unrated_profiles_are_not_created(self):
        neutral = "<h2>Komentáře k číslu 777123456</h2><div>Neutrální 5. 10. 2026</div>"
        self.assertIsNone(parse_detail(neutral, "+420777123456"))
        self.assertIsNone(parse_detail("<h1>Hodnocení: 0×</h1>", "+420777123456"))

    def test_related_links_cover_both_internal_sections_and_skip_partner_sites(self):
        page = """
        <h3>Další čísla v naší databázi</h3>
        <a href="https://www.vyhledatcislo.cz/cislo/111111111">partner</a>
        <a href="/cislo/222222222">internal related</a>
        <h3>Naposledy hodnocená čísla</h3>
        <a href="/cislo/333333333">recently rated</a>
        """
        self.assertEqual(
            parse_related(page),
            ["+420222222222", "+420333333333"],
        )

    def test_related_profiles_and_detail_url(self):
        source = Source(
            {"page_url": "https://www.telefonnidatabaze.cz/"},
            FakeHttp({}), None,
        )
        self.assertEqual(
            source.detail_url("+420595694310"),
            "https://www.telefonnidatabaze.cz/cislo/595694310",
        )
        self.assertEqual(
            parse_related(DETAIL),
            ["+420790401145", "+420605080064"],
        )

    def test_homepage_is_cached_and_collect_follows_related_profiles(self):
        base = "https://www.telefonnidatabaze.cz/"
        first = base + "cislo/595694310"
        second = base + "cislo/790401145"
        third = base + "cislo/605080064"
        second_page = SAFE_DETAIL + '<h3>Naposledy hodnocená čísla</h3><a href="/cislo/605080064">další</a>'
        third_page = SAFE_DETAIL.replace("777123456", "605080064")
        http = FakeHttp({base: HOME, first: DETAIL, second: second_page, third: third_page})
        source = Source({"page_url": base}, http, None)
        self.assertEqual(len(source.seed_numbers()), 3)
        self.assertEqual(len(source.seed_numbers()), 3)
        self.assertEqual(http.requested, [base])
        records = list(source.collect())
        self.assertEqual(
            [record.number for record in records],
            ["+420595694310", "+420790401145", "+420605080064"],
        )
        self.assertEqual(http.requested, [base, first, second, third])


if __name__ == "__main__":
    unittest.main()
