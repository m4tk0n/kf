import unittest

from numbersp.parsers.tellows import parse_detail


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


if __name__ == "__main__":
    unittest.main()
