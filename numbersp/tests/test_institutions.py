import os
import sys
import unittest
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), "lib"))
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from source.institutions import parse_date, parse_page, _page_url, extract_attacker_numbers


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

    def test_extracts_only_explicit_attacker_number_context(self):
        text = "Podvodník volal z telefonního čísla +420 777 123 456 a vydával se za bankéře."
        self.assertEqual(
            [number for number, evidence in extract_attacker_numbers(text)],
            ["+420777123456"],
        )

    def test_does_not_extract_official_contact_number(self):
        text = "V případě potíží kontaktujte Policii ČR na čísle +420 974 123 456."
        self.assertEqual(extract_attacker_numbers(text), [])

    def test_archive_pagination_starts_at_page_one_after_root(self):
        url = _page_url("https://policie.gov.cz/kyberkriminalita/clanky", 1)
        self.assertIn("page=1", url)
        self.assertIn("pageSize=24", url)


if __name__ == "__main__":
    unittest.main()
