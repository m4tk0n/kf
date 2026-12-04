import os
import sys
import unittest
from unittest.mock import Mock
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from run import search

class SearchParserTests(unittest.TestCase):
    def test_ddg_redirect_is_decoded(self):
        session = Mock()
        response = Mock(status_code=200, text='<html><title>Results</title><a href="https://html.duckduckgo.com/l/?uddg=https%3A%2F%2Fexample.org%2Fevent">Event</a></html>')
        session.get.return_value = response
        urls = search("band concert 2026", session, Mock())
        self.assertIn("https://example.org/event", urls)

    def test_challenge_page_is_not_treated_as_results(self):
        session = Mock()
        session.get.return_value = Mock(status_code=202, text="<html><title>DuckDuckGo</title>captcha challenge</html>")
        self.assertEqual(search("band concert 2026", session, Mock()), [])

if __name__ == "__main__": unittest.main()
