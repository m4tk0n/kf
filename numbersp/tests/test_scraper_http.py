"""Shared HTTP recovery and source registry contract tests."""
import unittest
from unittest.mock import patch

from numbersp import source_config
from numbersp import scraper_http
from numbersp.http_client import SharedHTTPClient
from numbersp.parsers import PARSERS


class FakeCookies:
    def __init__(self):
        self.clears = 0

    def clear(self):
        self.clears += 1


class FakeResponse:
    def __init__(self, status, body=b"<html>ok</html>", headers=None):
        self.status_code = status
        self.content = body
        self.headers = headers or {}
        self.encoding = None


class FakeSession:
    def __init__(self, responses):
        self.responses = list(responses)
        self.cookies = FakeCookies()
        self.calls = []

    def get(self, url, timeout=None):
        self.calls.append((url, timeout))
        return self.responses.pop(0)


class ScraperHTTPTests(unittest.TestCase):
    def make_fetcher(self, responses):
        fetcher = scraper_http.SiteFetcher.__new__(scraper_http.SiteFetcher)
        fetcher.base = "https://najdicislo.cz"
        fetcher.delay = 0
        fetcher.db = object()
        fetcher.name = "najdicislo"
        fetcher.show_latency = False
        fetcher.robots = None
        client = SharedHTTPClient.__new__(SharedHTTPClient)
        client.delay = 0
        client.session = FakeSession(responses)
        client.engine = "test"
        fetcher.client = client
        fetcher.session = client.session
        return fetcher

    def test_http_431_clears_cookies_and_retries_same_url(self):
        fetcher = self.make_fetcher([
            FakeResponse(431),
            FakeResponse(200),
        ])
        html, status, retry, error = fetcher.get(
            "https://najdicislo.cz/telefon/602123456"
        )
        self.assertEqual(status, 200)
        self.assertIn("ok", html)
        self.assertEqual(fetcher.session.cookies.clears, 1)
        self.assertEqual(len(fetcher.session.calls), 2)
        self.assertEqual(
            fetcher.session.calls[0][0], fetcher.session.calls[1][0]
        )
        self.assertTrue(all(call[1] == source_config.HTTP_TIMEOUT
                            for call in fetcher.session.calls))

    def test_persistent_http_431_is_returned_for_queue_cooldown(self):
        fetcher = self.make_fetcher([
            FakeResponse(431),
            FakeResponse(431),
        ])
        html, status, retry, error = fetcher.get(
            "https://najdicislo.cz/telefon/602123456"
        )
        self.assertIsNone(html)
        self.assertEqual(status, 431)
        self.assertEqual(fetcher.session.cookies.clears, 1)
        self.assertEqual(len(fetcher.session.calls), 2)

    def test_all_registered_sources_have_the_same_parser_contract(self):
        self.assertEqual(set(source_config.SITES), set(PARSERS))
        for name, parser in PARSERS.items():
            with self.subTest(source=name):
                self.assertTrue(callable(parser.parse_detail))
                self.assertTrue(callable(parser.extract_links))

    def test_retryable_http_statuses_are_shared(self):
        self.assertTrue({408, 425, 429, 431, 500, 502, 503, 504}
                        .issubset(source_config.RETRYABLE_HTTP_STATUSES))


class RecoveryPolicyTests(unittest.TestCase):
    def test_transient_http_error_retries_same_url_after_cooldown(self):
        class Fetcher:
            name = "test-source"
            db = object()

            def __init__(self):
                self.urls = []

            def get(self, url):
                self.urls.append(url)
                if len(self.urls) == 1:
                    return None, 503, "1", "HTTP 503"
                return "<html>ok</html>", 200, None, ""

        fetcher = Fetcher()
        with patch.object(scraper_http, "pause_source") as pause, \
             patch.object(scraper_http, "wait_for_source_resume") as resume:
            result = scraper_http.fetch_with_recovery(fetcher, "https://example.test/a")
        self.assertEqual(result[1], 200)
        self.assertEqual(fetcher.urls, [
            "https://example.test/a", "https://example.test/a"
        ])
        pause.assert_called_once()
        resume.assert_called_once()


if __name__ == "__main__":
    unittest.main()
