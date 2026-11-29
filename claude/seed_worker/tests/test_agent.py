import json
import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agent import _log_http_failure, _record_event, _search_result_links, canonical_url, domain_of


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


    def test_http_failure_log_contains_numeric_status_and_request_metrics(self):
        class FakeResponse:
            status_code = 429
            url = "https://www.google.com/search?q=test"
            headers = {
                "Content-Type": "text/html",
                "Content-Length": "1234",
                "x-request-id": "req-123"
            }
            request = type("Request", (), {"url": "https://www.google.com/search?q=test"})()
            _content = b""

        captured = []
        _log_http_failure(
            lambda message, level: captured.append((message, level)),
            "Google",
            "https://www.google.com/search",
            FakeResponse(),
            245,
            detail="blocked=True"
        )
        self.assertEqual(len(captured), 1)
        message, level = captured[0]
        self.assertEqual(level, "warning")
        record = json.loads(message.removeprefix("HTTP REQUEST FAILURE "))
        self.assertEqual(record["http_status"], 429)
        self.assertEqual(record["requested_url"], "https://www.google.com/search?q=test")
        self.assertEqual(record["final_url"], "https://www.google.com/search?q=test")
        self.assertEqual(record["duration_ms"], 245)
        self.assertEqual(record["response_size_bytes"], 1234)
        self.assertEqual(record["request_id"], "req-123")

    def test_http_network_failure_is_logged_as_error(self):
        captured = []
        from requests import Timeout
        _log_http_failure(
            lambda message, level: captured.append((message, level)),
            "Google",
            "https://www.google.com/search",
            elapsed_ms=30000,
            exc=Timeout("request timed out")
        )
        self.assertEqual(captured[0][1], "error")
        record = json.loads(captured[0][0].removeprefix("HTTP REQUEST FAILURE "))
        self.assertIsNone(record["http_status"])
        self.assertEqual(record["error_type"], "Timeout")
        self.assertEqual(record["duration_ms"], 30000)


class SearchResultParserTests(unittest.TestCase):
    def test_google_generic_anchor_fallback(self):
        html = """
        <html><head><title>Google Search</title></head><body>
        <a href="https://example.org/vision-days-2020">Vision Days 2020 – koncerty</a>
        <a href="https://www.google.com/preferences">Settings</a>
        </body></html>
        """
        results, diagnostics = _search_result_links(html, "Google", "https://www.google.com/search", 8)
        self.assertEqual([item["url"] for item in results], ["https://example.org/vision-days-2020"])
        self.assertEqual(diagnostics["anchors"], 2)
        self.assertEqual(diagnostics["external"], 1)

    def test_bing_redirect_decoding(self):
        html = """
        <html><body><li class="b_algo"><h2>
        <a href="https://www.bing.com/ck/a?u=https%3A%2F%2Fexample.org%2Fconcert">Example concert</a>
        </h2></li></body></html>
        """
        results, _ = _search_result_links(html, "Bing", "https://www.bing.com/search", 8)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["url"], "https://example.org/concert")

    def test_duckduckgo_redirect_decoding(self):
        html = """
        <html><body><a class="result__a" href="https://duckduckgo.com/l/?uddg=https%3A%2F%2Fexample.org%2Fevent">Event</a></body></html>
        """
        results, _ = _search_result_links(html, "DuckDuckGo", "https://html.duckduckgo.com/html/", 8)
        self.assertEqual(results[0]["url"], "https://example.org/event")


if __name__ == "__main__":
    unittest.main()
