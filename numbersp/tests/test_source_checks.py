import unittest
import sys
from pathlib import Path

# check_sources.py is a command-line module inside numbersp/ and intentionally
# uses sibling imports when executed directly. Add that directory for CI imports.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from check_sources import seed_urls
from scrape_numbers import SITES
from parsers import get as get_parser
from scrape_sqlite import LATEST


class NajdicisloSourceTests(unittest.TestCase):
    def test_all_configured_seeds_are_checked(self):
        urls = seed_urls("najdicislo")
        base = SITES["najdicislo"]["base"].rstrip("/")
        self.assertEqual(
            urls,
            [
                base + "/",
                base + "/nejnebezpecnejsi-telefonni-cisla/",
            ],
        )

    def test_seed_urls_are_deduplicated(self):
        self.assertEqual(len(seed_urls("najdicislo")),
                         len(set(seed_urls("najdicislo"))))


    def test_najdicislo_latest_page_is_configured(self):
        self.assertIn("najdicislo", LATEST)
        self.assertTrue(LATEST["najdicislo"])
        self.assertTrue(
            all(url.startswith(SITES["najdicislo"]["base"])
                for url in LATEST["najdicislo"])
        )

    def test_parser_keeps_explicit_community_verdict(self):
        parser = get_parser("najdicislo")
        html = """
        <html><head><title>Test čísla</title></head><body>
        Uživatelé toto číslo nejčastěji označují jako nebezpečné.
        Počet hodnocení: 12
        </body></html>
        """
        result = parser.parse_detail(html)
        self.assertEqual(result["category"], "scam")
        self.assertEqual(result["category_source"], "community_summary_verdict")


if __name__ == "__main__":
    unittest.main()
