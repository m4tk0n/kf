import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from collectors import parse_date, country_code, extract_darkzin, extract_bandzone

class CollectorTests(unittest.TestCase):
    def test_czech_date(self):
        self.assertEqual(parse_date("8.8.2026 - 9.8.2026")[0], "2026-08-08")

    def test_iso_date(self):
        self.assertEqual(parse_date("2026-01-23T18:00:00+01:00")[0], "2026-01-23")

    def test_country(self):
        self.assertEqual(country_code("Česko"), "CZ")
        self.assertEqual(country_code("Slovensko"), "SK")

    def test_darkzin_archive_row(self):
        html = """
        <h3>Archiv události</h3>
        <table><tr><td>8.8.2025 - 9.8.2025</td><td><a href="/udalost/1">Kravín fest 2025</a></td>
        <td>kravín Chválkov</td><td>Chválkov</td><td>Česko</td></tr></table>
        """
        band = {"name": "Vision Days", "country": "CZ"}
        rows = extract_darkzin(html, "https://www.darkzin.cz/shlednute-kapely/vision-days/", band)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["event"]["date_from"], "2025-08-08")
        self.assertEqual(rows[0]["event"]["city"], "Chválkov")

    def test_bandzone_archive_row(self):
        html = """
        <div class="gig"><time datetime="2026-01-23T00:00:00+01:00"></time>
        <a href="/koncert/123" title="Vision Days - Dům kultury">Houba, Vision Days, Nežfaleš, Ústí nad Labem, ČR Klub Dům kultury</a></div>
        """
        band = {"name": "Vision Days", "country": "CZ"}
        rows = extract_bandzone(html, "https://bandzone.cz/visiondays?at=gig&gy=2026", band)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["event"]["date_from"], "2026-01-23")

if __name__ == "__main__":
    unittest.main()
