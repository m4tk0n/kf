import os
import sys
import unittest

BASE = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, os.path.join(BASE, "lib"))
sys.path.insert(0, BASE)

from source.nevolejte import Source


class NoNetwork:
    def get(self, url):
        raise AssertionError("Nevolejte.cz must not be scraped")


class NevolejteTests(unittest.TestCase):
    def test_requires_official_api_authorization_and_never_scrapes(self):
        source = Source({"api_authorized": False}, NoNetwork(), None)
        with self.assertRaisesRegex(RuntimeError, "oficiální API přístup"):
            list(source.run())


if __name__ == "__main__":
    unittest.main()
