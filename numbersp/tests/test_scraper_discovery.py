"""Regression tests for resumable source discovery."""
import json
import sqlite3
import unittest
from unittest.mock import patch

from numbersp import scraper_discovery


class FakeFetcher:
    def __init__(self, responses):
        self.responses = list(responses)
        self.calls = []

    def get(self, url):
        self.calls.append(url)
        if not self.responses:
            raise AssertionError("Unexpected extra HTTP request")
        return self.responses.pop(0)


def wp_page():
    # 100 syntactically valid Czech detail URLs; add_urls is mocked to model
    # a page whose entries are already known to the persistent queue/database.
    return json.dumps([
        {"link": f"https://najdicislo.cz/telefon/+420{i:09d}"}
        for i in range(100)
    ])


class WordPressDiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.db.execute(
            "CREATE TABLE source_cursor (source TEXT PRIMARY KEY, value TEXT)"
        )
        self.cfg = {
            "base": "https://najdicislo.cz",
            "wp_api": "/wp-json/wp/v2/telefon",
            "num_re": r"^/telefon/(\+?\d{6,16})/?$",
        }

    def tearDown(self):
        self.db.close()

    def cursor(self):
        row = self.db.execute(
            "SELECT value FROM source_cursor WHERE source='najdicislo'"
        ).fetchone()
        return int(row[0]) if row else 1

    def test_advances_even_when_page_has_no_new_urls(self):
        fetcher = FakeFetcher([(wp_page(), 200, None, "")])
        discovered = []

        def capture_urls(_db, _source, items):
            discovered.extend(items)
            return 0  # all discovered URLs are already known

        with patch.object(scraper_discovery, "add_urls", side_effect=capture_urls):
            more_work = scraper_discovery.wp_api_enqueue(
                self.db, "najdicislo", fetcher, self.cfg, max_pages=1
            )
        self.assertTrue(more_work)
        self.assertEqual(len(discovered), 100)
        self.assertEqual(self.cursor(), 2)

    def test_http_431_without_cursor_progress_stops_the_pass(self):
        blocked = (None, 431, None, "HTTP 431")
        fetcher = FakeFetcher([(wp_page(), 200, None, ""), blocked, blocked, blocked, blocked])
        with patch.object(scraper_discovery, "add_urls", return_value=0), \
             patch.object(scraper_discovery, "fetch_with_recovery",
                          side_effect=lambda current, url, context="": current.get(url)):
            first = scraper_discovery.wp_api_enqueue(
                self.db, "najdicislo", fetcher, self.cfg, max_pages=2
            )
            second = scraper_discovery.wp_api_enqueue(
                self.db, "najdicislo", fetcher, self.cfg, max_pages=2
            )
        self.assertTrue(first)   # page 1 advanced the cursor to page 2
        self.assertFalse(second) # page 2 failed twice; no further progress
        self.assertEqual(self.cursor(), 2)
        self.assertEqual(len(fetcher.calls), 3)


if __name__ == "__main__":
    unittest.main()
