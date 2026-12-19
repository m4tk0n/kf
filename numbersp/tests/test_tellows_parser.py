import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scrape_sqlite import build_record

from numbersp.parsers.tellows import extract_latest_reports, merge_comments, parse_detail


SAMPLE = """
<html>
<head>
<title>Oblastní nemocnice Kladno, a.s., nemocnice Středočeského kraje z Středočeský kraj s 312606111 | Skóre telefonního čísla: 2 - 312606111 tellows.cz</title>
</head>
<body>
<div id="tellowsscore">
  <img alt="tellows Hodnocení pro 312606111 : Score 2" src="/images/score/s2.jpg">
</div>
<div id="details" class="card">
  <div>Posouzení:</div>
  <div>Jedná se o komerční telefonní číslo</div>
  <div>Aktivita:</div>
  <div>mnoho vyhledávání po delší dobu</div>
  <div>Vyhledávání:</div>
  <div>3073</div>
</div>
<div class="numberlink nopad">
  <a href="/num/312826888"><span>312826888</span></a>
  <span class="small">532 Vyhledávky</span>
  <span class="small">1 Hodnocení</span>
</div>
<div class="card-body">
  <h4 id="kommentar">Nové hodnocení pro 312606111</h4>
  <div id="createRating">
    <select><option>9 - nebezpečný</option></select>
    <textarea id="comment"></textarea>
  </div>
</div>
</body>
</html>
"""


class TellowsParserTests(unittest.TestCase):
    def test_no_review_page_is_still_a_persistable_observation(self):
        html = """
        <html><head><title>Volající firma z Praha s 123456789 | Tellows</title></head>
        <body><div id="details">
          Dosud nebyly přidány žádné hodnocení
          <div>Vyhledávání:</div><div>42</div>
        </div></body></html>
        """
        parsed = parse_detail(html, "https://www.tellows.cz/num/123456789")
        self.assertEqual(parsed["category"], "unknown")
        self.assertTrue(parsed["source_data"]["tellows_no_reviews"])
        self.assertEqual(parsed["source_data"]["tellows_searches"], 42)
        self.assertNotIn("skip", parsed)

    def test_extracts_homepage_comment_for_matching_number(self):
        html = """
        <html><body>
          <div class="report">
            <a href="/num/774215111">774215111</a>
            <div>To je asi jedno hlásil neznámé s číslem ‎774215111 jako Finanční past</div>
            <div>17.12.26 16:24</div>
            <div>Podvodný bankéř....</div>
            <div>1 Hodnocení pro 774215111 (Vodafone česká republika)</div>
          </div>
          <div class="report">
            <a href="/num/553617752">553617752</a>
            <div>Pleška hlásil Káča/energetické centrum s číslem ‎553617752 jako Finanční past</div>
            <div>15.12.26 12:26</div>
            <div>Káča z Energetického centra</div>
            <div>1 Hodnocení pro 553617752 (Moravskoslezský kraj)</div>
          </div>
        </body></html>
        """
        reports = extract_latest_reports(html, "https://www.tellows.cz/")
        self.assertEqual(len(reports["774215111"]), 1)
        report = reports["774215111"][0]
        self.assertEqual(report["author"], "To je asi jedno")
        self.assertEqual(report["company"], "neznámé")
        self.assertEqual(report["call_type"], "Finanční past")
        self.assertEqual(report["text"], "Podvodný bankéř....")
        self.assertEqual(report["review_count"], 1)
        self.assertEqual(reports["553617752"][0]["text"], "Káča z Energetického centra")

    def test_extracts_full_profile_review_history(self):
        html = """
        <html><head><title>773770845 z Vodafone | Tellows</title></head>
        <body>
          <div id="details">Hodnocení: 2</div>
          <h3>Kdo volá s 773770845?</h3>
          <div class="review">
            danx hlásil číslo ‎773770845 jako neznámé
            07.04.14 20:33
            Každou chvíli mi tohle číslo volá a po zvednutí hned zavěsí.
            Odpovědět
          </div>
          <div class="review">
            emilio hlásil neznámé s číslem ‎+420773770845 jako Horká linka prodejce
            13.05.15 10:02
            Pánovi nabízeli investice typu FOREX.
            Odpovědět
          </div>
          <h4>Nové hodnocení pro 773770845</h4>
        </body></html>
        """
        parsed = parse_detail(html, "https://www.tellows.cz/num/773770845")
        data = parsed["source_data"]
        self.assertEqual(data["tellows_review_count"], 2)
        self.assertEqual(data["tellows_comments_status"], "extracted")
        self.assertEqual(len(data["tellows_comments"]), 2)
        self.assertEqual(data["tellows_comments"][0]["author"], "danx")
        self.assertEqual(data["tellows_comments"][0]["date"], "07.04.14 20:33")
        self.assertIn("zvednutí hned zavěsí", data["tellows_comments"][0]["text"])
        self.assertEqual(data["tellows_comments"][1]["company"], "neznámé")
        self.assertEqual(data["tellows_comments"][1]["call_type"], "Horká linka prodejce")

    def test_merges_homepage_reports_without_dropping_profile_history(self):
        profile = [
            {"author": "A", "date": "01.01.24 10:00", "text": "starší komentář"}
        ]
        latest = [
            {"author": "A", "date": "01.01.24 10:00", "text": "starší komentář",
             "review_count": 2},
            {"author": "B", "date": "02.01.24 10:00", "text": "nový komentář",
             "review_count": 2},
        ]
        merged = merge_comments(profile, latest)
        self.assertEqual(len(merged), 2)
        self.assertEqual(merged[0]["text"], "starší komentář")
        self.assertEqual(merged[1]["text"], "nový komentář")
        self.assertEqual(merged[1]["review_count"], 2)

    def test_extracts_only_current_number_evidence(self):
        parsed = parse_detail(SAMPLE)
        data = parsed["source_data"]
        self.assertEqual(parsed["category"], "unknown")
        self.assertEqual(parsed["company"], "Oblastní nemocnice Kladno, a.s., nemocnice Středočeského kraje")
        self.assertEqual(data["tellows_score"], 2)
        self.assertEqual(data["tellows_searches"], 3073)
        self.assertEqual(data["tellows_region"], "Středočeský kraj")
        self.assertIsNone(data["tellows_review_count"])
        self.assertEqual(data["tellows_comments"], [])
        self.assertEqual(data["tellows_comments_status"], "not_extracted_unverified_markup")
        self.assertNotIn("skip", parsed)


    def test_build_record_passes_profile_url_to_tellows_parser(self):
        class URLCheckingParser:
            received_hint = None

            def parse_detail(self, html, hint=None):
                self.received_hint = hint
                return {
                    "title": "477100111 volá! 7 Hodnocení",
                    "text": "Profil Tellows",
                    "company": "Test firma",
                    "category": "unknown",
                    "source_label": "komerční telefonní číslo",
                    "category_source": "none",
                    "source_data": {"tellows_score": 2},
                }

        parser = URLCheckingParser()
        url = "https://www.tellows.cz/num/477100111"
        record = build_record(
            "tellows",
            {"num_re": r"^/num/(\+?\d{6,16})/?$"},
            parser,
            url,
            "<html><title>477100111 volá! 7 Hodnocení</title></html>",
        )
        self.assertEqual(parser.received_hint, url)
        self.assertEqual(record["number"], "+420477100111")
        self.assertEqual(record["presentation"]["status"], "evidence")
        self.assertTrue(record["presentation"]["has_information"])


if __name__ == "__main__":
    unittest.main()
