import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "lib"))
sys.path.insert(0, ROOT)

from source.github_lists import Source


class FakeHttp:
    def get(self, url):
        return "\n".join(
            "Podvodník volal z čísla +420777%06d." % index
            for index in range(120)
        )


class GithubListSourceTests(unittest.TestCase):
    def test_static_list_has_no_implicit_item_limit(self):
        source = Source(
            {"urls": ["https://raw.githubusercontent.com/example/list/main/phones.txt"]},
            FakeHttp(),
            None,
        )
        records = list(source.run())
        self.assertEqual(len(records), 120)
        self.assertEqual(records[-1].number, "+420777000119")

    def test_explicit_item_limit_is_respected(self):
        source = Source(
            {"urls": ["https://raw.githubusercontent.com/example/list/main/phones.txt"]},
            FakeHttp(),
            None,
        )
        self.assertEqual(len(list(source.run(max_items=12))), 12)


if __name__ == "__main__":
    unittest.main()
