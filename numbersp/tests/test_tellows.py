import io
import os
import sys
import unittest
from datetime import datetime, timezone
from contextlib import redirect_stdout
from unittest.mock import patch
from zoneinfo import ZoneInfoNotFoundError

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "lib"))
sys.path.insert(0, ROOT)

from base import classify_text
from source.tellows import Source, parse_detail


DETAIL = """
<h1>SMS spam 774902464</h1>
<p>Skóre telefonního čísla: 8</p>
<p>Hodnocení: 13</p>
<p>Nejnovější komentář (21.12.26 13:15)</p>
<h4>Typy hovorů:</h4>
<div>SMS spam 8 Zpráv | Neznámé 3 Zpráv | Bezpečné číslo 2 Zpráv |</div>
<h4>Jméno volajícího:</h4>
<div>Pavel 13 Zpráv</div>
<p>Komentář: tento text se nesmí ukládat</p>
"""


class FakeHttp:
    def __init__(self, pages):
        self.pages = pages
        self.requested = []

    def get(self, url):
        self.requested.append(url)
        return self.pages[url]


class TellowsParserTests(unittest.TestCase):
    def test_latest_profile_links_are_extracted_from_real_href_attributes(self):
        source = Source({"page_url": "https://www.tellows.cz/"}, FakeHttp({}), None)
        page = """
        <section>
          <a class="recent" href="/num/774902464">13 Hodnocení pro 774902464</a>
          <a href="https://www.tellows.cz/num/604321113?source=latest&amp;x=1">profil</a>
          <a href="/num/%2B420777123456/">profil s předvolbou</a>
          <a href="/num/+420777123457#reviews">profil s plus</a>
          <a href="/num/+420246">neúplný prefix</a>
          <a href="/other/774902465">jiný odkaz</a>
        </section>
        """
        self.assertEqual(
            source._listing_numbers(page),
            ["+420774902464", "+420604321113",
             "+420777123456", "+420777123457"],
        )

    def test_seed_numbers_reads_homepage_and_stats_profile_urls(self):
        home = "https://www.tellows.cz/"
        stats = "https://www.tellows.cz/stats"
        http = FakeHttp({
            home: '<a href="/num/774902464">nejnovější</a>',
            stats: '<a href="/num/604321113">statistika</a>'
        })
        source = Source({"page_url": home, "stats_url": stats}, http, None)
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(source.seed_numbers(), ["+420774902464", "+420604321113"])
        self.assertEqual(http.requested, [home, stats])
        self.assertEqual(source.last_homepage_count, 1)
        self.assertEqual(source.last_stats_count, 1)
        self.assertEqual(source.last_seed_count, 2)
        self.assertIn("hlavní stránka 1, statistiky 1, celkem 2 jedinečných", output.getvalue())
        self.assertNotIn("poslední výpis: nalezeno", output.getvalue())

    def test_stats_failure_does_not_discard_latest_homepage_numbers(self):
        home = "https://www.tellows.cz/"
        stats = "https://www.tellows.cz/stats"

        class StatsUnavailable(FakeHttp):
            def get(self, url):
                self.requested.append(url)
                if url == stats:
                    raise TimeoutError("stats timeout")
                return self.pages[url]

        http = StatsUnavailable({
            home: '<a href="/num/774902464">nejnovější</a>'
        })
        source = Source({"page_url": home, "stats_url": stats}, http, None)
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(source.seed_numbers(), ["+420774902464"])
        self.assertEqual(source.last_seed_count, 1)
        self.assertEqual(source.last_homepage_count, 1)
        self.assertIsNone(source.last_stats_count)
        self.assertIn("hlavní stránka 1, statistiky nedostupná, celkem 1 jedinečných",
                      output.getvalue())
        self.assertEqual(http.requested, [home, stats])

    def test_tellows_uses_distinct_shared_verdicts(self):
        labels = {
            "Firma vymáhající dluhy": "debt_collection",
            "Výzkum veřejného mínění": "survey",
            "Horká linka prodejce": "telemarketing",
            "Agresivní reklama": "telemarketing",
            "Automatizovaný hovor": "robocall",
        }
        for label, expected in labels.items():
            page = """
            <p>Hodnocení: 3</p>
            <p>Typy hovorů:</p><div>%s 3 Zpráv</div>
            <p>Jméno volajícího:</p>
            """ % label
            with self.subTest(label=label):
                self.assertEqual(parse_detail(page, "+420774902464").verdict, expected)

    def test_shared_text_classifier_preserves_specific_categories(self):
        cfg = {"score_bad_min": 8, "score_higher_is_worse": True}
        cases = {
            "vymáhání dluhů": "debt_collection",
            "výzkum veřejného mínění": "survey",
            "automatizovaný hovor": "robocall",
            "telemarketing": "telemarketing",
            "phishing": "scam",
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(classify_text(text, None, cfg), expected)

    def test_detail_classifies_from_aggregated_type_counts(self):
        rec = parse_detail(DETAIL, "+420774902464")
        self.assertIsNotNone(rec)
        self.assertEqual(rec.number, "+420774902464")
        self.assertEqual(rec.verdict, "spam")
        self.assertEqual(rec.score, 8.0)
        self.assertIn("SMS spam:8", rec.category)
        self.assertNotIn("tento text", rec.category)

    def test_latest_source_post_date_is_preserved_without_comment_text(self):
        rec = parse_detail(DETAIL, "+420774902464")
        expected = int(datetime(2026, 12, 21, 12, 15, tzinfo=timezone.utc).timestamp())
        with patch("source.tellows.ZoneInfo",
                   side_effect=ZoneInfoNotFoundError("tzdata missing")):
            rec = parse_detail(DETAIL, "+420774902464")
        self.assertEqual(rec.reported_at, expected)
        self.assertNotIn("Martina", rec.category)
        self.assertNotIn("Otrava", rec.category)

    def test_missing_source_date_stays_unknown(self):
        page = DETAIL.replace("<p>Nejnovější komentář (21.12.26 13:15)</p>", "")
        self.assertIsNone(parse_detail(page, "+420774902464").reported_at)

    def test_comment_text_without_structured_type_section_is_ignored(self):
        page = """<p>Hodnocení: 2</p><p>Komentář: SMS spam 2 Zpráv</p>"""
        self.assertIsNone(parse_detail(page, "+420732487286"))

    def test_unrated_profile_is_skipped(self):
        page = """
        <p>Skóre telefonního čísla: 5</p>
        <p>Dosud nebyly přidány žádné hodnocení.</p>
        <p>Typy hovorů:</p><p>Neznámé 0 Zpráv</p>
        <p>Jméno volajícího:</p>
        """
        self.assertIsNone(parse_detail(page, "+420732487286"))

    def test_collect_resumes_from_saved_queue_without_reopening_old_profiles(self):
        base = "https://www.tellows.cz/"
        first, second, third = (base + "num/" + value for value in
                                ("774902464", "777123456", "778123456"))
        homepage = '<a href="/num/774902464">první</a>'
        first_detail = DETAIL + '<a href="/num/777123456">druhý</a><a href="/num/778123456">třetí</a>'
        second_detail = DETAIL.replace("774902464", "777123456")
        third_detail = DETAIL.replace("774902464", "778123456")

        class MemoryState:
            def __init__(self):
                self.data = {}
            def get(self, key, default=None):
                return self.data.get(key, default)
            def set(self, key, value):
                self.data[key] = value

        state = MemoryState()
        http1 = FakeHttp({base: homepage, first: first_detail, second: second_detail})
        source1 = Source({"page_url": base}, http1, state)
        self.assertEqual(len(list(source1.collect(max_items=1))), 1)
        http2 = FakeHttp({base: homepage, second: second_detail, third: third_detail})
        source2 = Source({"page_url": base}, http2, state)
        self.assertEqual(len(list(source2.collect(max_items=1))), 1)
        self.assertEqual(http2.requested, [base, second])

    def test_collect_follows_related_profile_links_and_checks_details(self):
        base = "https://www.tellows.cz/"
        first, second = base + "num/774902464", base + "num/777123456"
        homepage = '<a href="/num/774902464">profil</a>'
        first_detail = DETAIL + '<a href="/num/777123456">další profil</a>'
        second_detail = """<p>Hodnocení: 0</p><p>Typy hovorů: Neznámé 0 Zpráv</p><p>Jméno volajícího:</p>"""
        http = FakeHttp({base: homepage, first: first_detail, second: second_detail})
        source = Source({"page_url": base}, http, None)
        records = list(source.collect(max_items=2))
        self.assertEqual([rec.number for rec in records], ["+420774902464"])
        self.assertEqual(http.requested, [base, first, second])

    def test_run_has_no_implicit_latest_profile_limit(self):
        base = "https://www.tellows.cz/"
        numbers = [f"77{i:07d}" for i in range(120)]
        listing = "".join(f'<a href="/num/{number}">profil</a>' for number in numbers)
        pages = {base: listing}
        for number in numbers:
            pages[base + "num/" + number] = DETAIL.replace("774902464", number)
        source = Source({"page_url": base}, FakeHttp(pages), None)
        self.assertEqual(len(list(source.run())), len(numbers))

    def test_collect_has_no_implicit_crawl_limit(self):
        base = "https://www.tellows.cz/"
        numbers = [f"77{i:07d}" for i in range(120)]
        listing = "".join(f'<a href="/num/{number}">profil</a>' for number in numbers)
        pages = {base: listing}
        for number in numbers:
            pages[base + "num/" + number] = DETAIL.replace("774902464", number)
        source = Source({"page_url": base}, FakeHttp(pages), None)
        self.assertEqual(len(list(source.collect())), len(numbers))


if __name__ == "__main__":
    unittest.main()
