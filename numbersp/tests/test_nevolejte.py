import os
import sys
import unittest

BASE = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, os.path.join(BASE, "lib"))
sys.path.insert(0, BASE)

from source.nevolejte import Source


class NoNetwork:
    def get(self, url):
        raise AssertionError("URL is not configured for this source")


class NevolejteTests(unittest.TestCase):
    def test_source_has_no_authorization_gate(self):
        source = Source({"page_url": ""}, NoNetwork(), None)
        self.assertEqual(list(source.run()), [])


if __name__ == "__main__":
    unittest.main()
