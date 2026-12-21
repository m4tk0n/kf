import contextlib
import io
import re
import sys
import unittest
import urllib.error
from unittest.mock import patch

sys.path.insert(0, "numbersp/lib")
sys.path.insert(0, "numbersp")

from base import ListingSource, Rec
from net import Blocked
from runner import one_pass


class FakeHttp:
    def get(self, url):
        match = re.search(r"/page/(\d+)$", url)
        if not match:
            raise AssertionError(url)
        number = int(match.group(1))
        if number > 120:
            raise urllib.error.HTTPError(url, 404, "Not Found", None, None)
        return "page:%d" % number


class TestListingSource(ListingSource):
    name = "test_listing"

    def parse_page(self, html):
        match = re.search(r"page:(\d+)", html)
        if not match:
            return []
        number = int(match.group(1))
        return [Rec("+420777%06d" % number, "spam")]


class SharedSourceEngineTests(unittest.TestCase):
    def test_listing_source_walks_all_pages_without_default_limit(self):
        source = TestListingSource(
            {"page_url": "https://example.test/page/{n}"},
            FakeHttp(),
            None,
        )
        records = list(source.run())
        self.assertEqual(len(records), 120)
        self.assertEqual(records[-1].number, "+420777000120")

    def test_explicit_page_limit_is_respected(self):
        source = TestListingSource(
            {"page_url": "https://example.test/page/{n}", "max_pages": 2},
            FakeHttp(),
            None,
        )
        self.assertEqual(len(list(source.run())), 2)

    def test_explicit_record_limit_is_respected(self):
        source = TestListingSource(
            {"page_url": "https://example.test/page/{n}"},
            FakeHttp(),
            None,
        )
        self.assertEqual(len(list(source.run(max_items=10))), 10)

    def test_latest_url_errors_are_visible_in_terminal(self):
        class BrokenSource:
            def run(self, max_items=None):
                raise RuntimeError("listing request failed")

        output = io.StringIO()
        with patch("runner.load_source", return_value=BrokenSource()):
            with contextlib.redirect_stdout(output):
                one_pass(object(), {"global": {"logs": ""}}, "tellows",
                         http=object(), phases=("url",))
        self.assertIn("CHYBA kontroly posledních URL", output.getvalue())
        self.assertIn("listing request failed", output.getvalue())

    def test_latest_url_block_is_visible_in_terminal(self):
        class BlockedSource:
            def run(self, max_items=None):
                raise Blocked("HTTP 403: test")

        output = io.StringIO()
        with patch("runner.load_source", return_value=BlockedSource()):
            with contextlib.redirect_stdout(output):
                blocked = one_pass(object(), {"global": {"logs": ""}},
                                   "tellows", http=object(), phases=("url",))
        self.assertTrue(blocked)
        self.assertIn("kontrola posledních URL pozastavena", output.getvalue())
        self.assertIn("HTTP 403", output.getvalue())


if __name__ == "__main__":
    unittest.main()
