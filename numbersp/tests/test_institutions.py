import os
import sys
import unittest
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), "lib"))
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from source.policie import parse_date, parse_page, _page_url, extract_attacker_numbers, _crawl_police
from source.rss_police import parse_feed, _attacker_numbers, Source as PoliceRSSSource
from source.nukib import Source as NukibRSSSource


class InstitutionParserTests(unittest.TestCase):
    def test_extracts_article_title_text_date_and_links(self):
        html = """
        <html><head><meta property="article:published_time"
        content="2026-06-15T10:30:00+02:00"></head>
        <body><h1>Podvodné SMS</h1>
        <main><p>Policie varuje před falešnými zprávami.</p>
        <a href="/jihocesky-kraj/clanek/podvodne-sms">Další informace</a>
        </main></body></html>
        """
        title, text, published, links = parse_page(html, "https://policie.gov.cz/kyberkriminalita/")
        self.assertEqual(title, "Podvodné SMS")
        self.assertIn("Policie varuje", text)
        self.assertIsNotNone(published)
        self.assertIn(
            ("https://policie.gov.cz/jihocesky-kraj/clanek/podvodne-sms", "Další informace"),
            links,
        )

    def test_parses_czech_month_name(self):
        value = parse_date("Publikováno: 15. června 2026")
        self.assertEqual(value, int(datetime(2026, 6, 15).timestamp()))

    def test_extracts_phone_from_official_contact_page(self):
        from source.banky import _contact_numbers
        html = """
        <html><body><h1>Kontakt</h1>
        <p>Klientská linka: +420 221 210 031</p>
        <p>Provozní doba: Po-Pá 8:00–18:00</p></body></html>
        """
        self.assertEqual(
            _contact_numbers(html, "https://www.examplebank.cz/kontakt"),
            ["+420221210031"],
        )

    def test_extracts_phone_from_contact_context_on_other_page(self):
        from source.banky import _contact_numbers
        html = "<p>Zavolejte nám na telefon +420 221 210 031.</p>"
        self.assertEqual(
            _contact_numbers(html, "https://www.examplebank.cz/sluzby"),
            ["+420221210031"],
        )

    def test_does_not_save_number_mentioned_as_fraudster_number(self):
        from source.banky import _contact_numbers
        html = "<p>Podvodník volal z čísla +420 777 123 456.</p>"
        self.assertEqual(
            _contact_numbers(html, "https://www.examplebank.cz/kontakt"),
            [],
        )

    def test_extracts_only_explicit_attacker_number_context(self):
        text = "Podvodník volal z telefonního čísla +420 777 123 456 a vydával se za bankéře."
        self.assertEqual(
            [number for number, evidence in extract_attacker_numbers(text)],
            ["+420777123456"],
        )

    def test_does_not_extract_official_contact_number(self):
        text = "V případě potíží kontaktujte Policii ČR na čísle +420 974 123 456."
        self.assertEqual(extract_attacker_numbers(text), [])

    def test_parses_police_rss_item(self):
        xml = """<?xml version="1.0"?>
        <rss version="2.0"><channel><item>
          <title>Policie varuje před podvodníkem</title>
          <description>Podvodník volal z čísla +420 777 123 456.</description>
          <pubDate>Mon, 15 Jun 2026 10:30:00 +0200</pubDate>
        </item></channel></rss>"""
        items = parse_feed(xml)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0][0], "Policie varuje před podvodníkem")
        self.assertIsNotNone(items[0][2])
        self.assertEqual(
            _attacker_numbers(items[0][0] + " . " + items[0][1]),
            ["+420777123456"],
        )

    def test_nukib_uses_the_shared_rss_parser(self):
        xml = """<rss version="2.0"><channel><item>
          <title>NÚKIB varuje před podvodníkem</title>
          <description>Podvodník volal z čísla +420777000001.</description>
          <pubDate>Mon, 15 Jun 2026 10:30:00 +0200</pubDate>
        </item></channel></rss>"""

        class FakeHttp:
            def get(self, url):
                return xml

        source = NukibRSSSource(
            {"urls": ["https://portal.nukib.gov.cz/rss.xml"], "name": "NÚKIB"},
            FakeHttp(),
            None,
        )
        records = list(source.run())
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0].number, "+420777000001")
        self.assertEqual(records[0].verdict, "scam")
        self.assertIsNotNone(records[0].reported_at)

    def test_police_rss_has_no_implicit_item_limit(self):
        items = []
        for index in range(120):
            number = "777%06d" % index
            items.append(
                "<item><title>Policie varuje před podvodníkem</title>"
                "<description>Podvodník volal z čísla +420%s.</description>"
                "<pubDate>Mon, 15 Jun 2026 10:30:00 +0200</pubDate></item>" % number
            )
        xml = "<rss version='2.0'><channel>%s</channel></rss>" % "".join(items)

        class FakeHttp:
            def get(self, url):
                return xml

        source = PoliceRSSSource(
            {"urls": ["https://policie.gov.cz/rss"]}, FakeHttp(), None
        )
        records = list(source.run())
        self.assertEqual(len(records), 120)
        self.assertEqual(len({record.number for record in records}), 120)

    def test_rss_does_not_extract_police_contact(self):
        text = (
            "Policie varuje před podvodem. V případě potíží kontaktujte "
            "Policii ČR na telefon: +420 974 123 456."
        )
        self.assertEqual(_attacker_numbers(text), [])

    def test_police_crawl_has_no_200_page_cap(self):
        root = "https://policie.gov.cz/kyberkriminalita/clanky"

        class FakeHttp:
            def get(self, url):
                from urllib.parse import parse_qs, urlparse
                query = parse_qs(urlparse(url).query)
                page = int(query.get("page", ["0"])[0]) + 1
                if page > 205:
                    return "<html><body><h1>Archiv</h1></body></html>"
                article = (
                    '<a href="/kyberkriminalita/clanky/podvod-%03d">'
                    'Podvodné oznámení číslo %03d</a>' % (page, page)
                )
                return "<html><body><h1>Archiv</h1>%s</body></html>" % article

        from unittest.mock import patch
        with patch("source.policie.POLICE_ROOTS", (root,)):
            candidates, pages = _crawl_police(FakeHttp(), full=False)
        self.assertEqual(len(candidates), 205)
        self.assertEqual(pages, 207)

    def test_archive_pagination_starts_at_page_one_after_root(self):
        url = _page_url("https://policie.gov.cz/kyberkriminalita/clanky", 1)
        self.assertIn("page=1", url)
        self.assertIn("pageSize=24", url)


if __name__ == "__main__":
    unittest.main()
