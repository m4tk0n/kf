import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agent import _record_event, canonical_url, domain_of


class AgentStateTests(unittest.TestCase):
    def setUp(self):
        self.state = {
            "visited": {
                "https://example.org/events": {
                    "title": "Example event",
                    "domain": "example.org",
                    "excerpt": "Example band at Example Fest, 2026-06-12, Brno, Czechia."
                }
            },
            "events": []
        }

    def test_records_only_opened_sources(self):
        result = _record_event(self.state, {
            "name": "Example Fest",
            "type": "festival",
            "date_from": "2026-06-12",
            "city": "Brno",
            "country_iso2": "CZ",
            "source_urls": ["https://example.org/events"],
            "performers": [{"name": "Example Band", "time_play": "19:30"}]
        }, 2026, 2026)
        self.assertTrue(result["ok"])
        self.assertEqual(self.state["events"][0]["source_urls"], ["https://example.org/events"])
        self.assertEqual(self.state["events"][0]["performers"][0]["time_play"], "19:30")

    def test_records_numeric_genre_id_from_catalogue(self):
        self.state["genre_ids"] = [4, 5]
        result = _record_event(self.state, {
            "name": "Genre Fest", "type": "festival", "date_from": "2026-06-12",
            "city": "Brno", "country_iso2": "CZ",
            "source_urls": ["https://example.org/events"],
            "performers": [{"name": "Punk Band", "genre_id": 4}]
        }, 2026, 2026)
        self.assertTrue(result["ok"])
        self.assertEqual(self.state["events"][0]["performers"][0]["genre_id"], 4)

    def test_records_verified_band_home_city_separately(self):
        result = _record_event(self.state, {
            "name": "Home City Fest", "type": "festival", "date_from": "2026-06-12",
            "city": "Prague", "country_iso2": "CZ",
            "source_urls": ["https://example.org/events"],
            "performers": [{
                "name": "Home City Band",
                "city": "Brno",
                "city_country_iso2": "CZ",
                "country_iso2": "CZ"
            }]
        }, 2026, 2026)
        self.assertTrue(result["ok"])
        performer = self.state["events"][0]["performers"][0]
        self.assertEqual(performer["city"], "Brno")
        self.assertEqual(performer["city_country_iso2"], "CZ")
        self.assertNotEqual(performer["city"], self.state["events"][0]["city"])

    def test_ignores_band_city_without_country(self):
        result = _record_event(self.state, {
            "name": "Unknown Home City Fest", "type": "festival", "date_from": "2026-06-12",
            "city": "Prague", "country_iso2": "CZ",
            "source_urls": ["https://example.org/events"],
            "performers": [{"name": "Unknown City Band", "city": "Brno"}]
        }, 2026, 2026)
        self.assertTrue(result["ok"])
        performer = self.state["events"][0]["performers"][0]
        self.assertNotIn("city", performer)
        self.assertNotIn("city_country_iso2", performer)

    def test_ignores_unknown_genre_id(self):
        self.state["genre_ids"] = [4, 5]
        result = _record_event(self.state, {
            "name": "Genre Fest", "type": "festival", "date_from": "2026-06-12",
            "city": "Brno", "country_iso2": "CZ",
            "source_urls": ["https://example.org/events"],
            "performers": [{"name": "Unknown Genre Band", "genre_id": 9999}]
        }, 2026, 2026)
        self.assertTrue(result["ok"])
        self.assertNotIn("genre_id", self.state["events"][0]["performers"][0])

    def test_rejects_unopened_source(self):
        result = _record_event(self.state, {
            "name": "Made Up", "type": "concert", "date_from": "2026-06-12",
            "city": "Brno", "country_iso2": "CZ",
            "source_urls": ["https://not-opened.example/event"]
        }, 2026, 2026)
        self.assertFalse(result["ok"])
        self.assertEqual(result["error"], "no_opened_supporting_source")

    def test_rejects_invalid_date(self):
        result = _record_event(self.state, {
            "name": "Bad Date", "type": "concert", "date_from": "2026-02-31",
            "city": "Brno", "country_iso2": "CZ",
            "source_urls": ["https://example.org/events"]
        }, 2026, 2026)
        self.assertFalse(result["ok"])

    def test_canonical_url(self):
        self.assertEqual(canonical_url("../event#line", "https://example.org/archive/"), "https://example.org/event")
        self.assertEqual(canonical_url("file:///etc/passwd"), "")

    def test_domain_normalization(self):
        self.assertEqual(domain_of("https://www.example.org/page"), "example.org")


if __name__ == "__main__":
    unittest.main()
