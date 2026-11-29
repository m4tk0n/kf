import os
import sys
import unittest
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import collectors

class FutureEventTests(unittest.TestCase):
    def setUp(self):
        collectors.ALLOW_FUTURE_EVENTS = True

    def tearDown(self):
        collectors.ALLOW_FUTURE_EVENTS = False

    def test_darkzin_upcoming_event_table(self):
        html = """
        <html><body><h2>Nadcházející události</h2><table><tr>
        <td>04.12.2026</td><td><a href="/akce/123">VISION DAYS &amp; Driák - Žilina 2026</a></td>
        <td>Smer Klub 77</td><td>Žilina</td><td>Slovensko</td>
        </tr></table></body></html>
        """
        items = collectors.extract_darkzin(html, "https://www.darkzin.cz/shlednute-kapely/vision-days/", {"name":"Vision Days","country":"CZ"})
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["event"]["date_from"], "2026-12-04")
        self.assertEqual(items[0]["event"]["city"], "Žilina")
        self.assertEqual(items[0]["event"]["country_iso2"], "SK")

    def test_bandzone_search_page_is_not_artist_profile(self):
        self.assertEqual(collectors._bandzone_profile("https://bandzone.cz/hledani?at=gig"), "")

    def test_future_jsonld_event(self):
        html = """
        <script type="application/ld+json">
        {"@type":"MusicEvent","name":"Vision Days - Brno","startDate":"2026-12-11T19:00:00",
         "performer":[{"@type":"MusicGroup","name":"Vision Days"},{"@type":"MusicGroup","name":"Driák"}],
         "location":{"name":"Melodka","address":{"addressLocality":"Brno","addressCountry":"CZ"}}}
        </script>
        """
        items = collectors.extract_jsonld(html, "https://example.org/event", {"name":"Vision Days","country":"CZ"})
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["event"]["date_from"], "2026-12-11")
        self.assertEqual([band["name"] for band in items[0]["bands"]], ["Vision Days", "Driák"])
        self.assertEqual(items[0]["bands"][0]["country_iso2"], "CZ")
        self.assertEqual(items[0]["bands"][1]["country_iso2"], "")

if __name__ == "__main__":
    unittest.main()
