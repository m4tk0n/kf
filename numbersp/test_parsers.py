"""Offline regression tests for the source-specific phone parsers."""
import unittest
from unittest.mock import Mock, patch

from numbersp.scrape_numbers import Fetcher

from numbersp.parsers import get
from numbersp.parsers.base import extract_company
from numbersp.parsers.presentation import (
    build_presentation, update_unknown_streak, UNKNOWN_STREAK_LIMIT,
)


class ParserTests(unittest.TestCase):
    def test_unknown_category_with_source_evidence_still_displays_cannot_determine(self):
        result = build_presentation(
            "unknown", "Vodafone Czech Republic a.s.", "komerční telefonní číslo",
            "none", {"tellows_score": 2, "tellows_searches": 3073},
        )
        self.assertEqual(result["status"], "evidence")
        self.assertEqual(result["label"], "Nelze určit")
        self.assertTrue(result["has_information"])
        self.assertEqual(result["category"], "unknown")
        self.assertEqual(result["company"], "Vodafone Czech Republic a.s.")

    def test_generic_unknown_label_without_evidence_becomes_uncertain(self):
        result = build_presentation("unknown", None, "neznámé", "none", {})
        self.assertEqual(result["status"], "uncertain")
        self.assertEqual(result["label"], "Nelze určit")
        self.assertFalse(result["has_information"])
        self.assertIsNone(result["source_label"])

    def test_company_alone_is_useful_information(self):
        result = build_presentation("unknown", "Česká pošta", None, "none", {})
        self.assertEqual(result["status"], "evidence")
        self.assertEqual(result["label"], "Nelze určit")

    def test_tellows_bookkeeping_without_real_data_is_uncertain(self):
        result = build_presentation(
            "unknown", None, None, "none",
            {
                "tellows_no_reviews": True,
                "tellows_comments": [],
                "tellows_comments_status": "not_extracted_unverified_markup",
            },
        )
        self.assertEqual(result["status"], "uncertain")
        self.assertFalse(result["has_information"])

    def test_unknown_streak_counts_only_uncertain_and_resets_on_evidence(self):
        uncertain = build_presentation("unknown", None, None, "none", {})
        evidence = build_presentation(
            "unknown", None, None, "none", {"tellows_score": 2}
        )
        streak = 0
        for _ in range(UNKNOWN_STREAK_LIMIT - 1):
            streak = update_unknown_streak(streak, uncertain)
        self.assertEqual(streak, UNKNOWN_STREAK_LIMIT - 1)
        streak = update_unknown_streak(streak, evidence)
        self.assertEqual(streak, 0)
        for _ in range(UNKNOWN_STREAK_LIMIT):
            streak = update_unknown_streak(streak, uncertain)
        self.assertEqual(streak, UNKNOWN_STREAK_LIMIT)

    def test_only_explicit_risk_categories_have_classified_labels(self):
        expected = {
            "scam": "Podvodné číslo",
            "spam": "Obtěžující číslo",
            "safe": "Bezpečné číslo",
        }
        for category, label in expected.items():
            with self.subTest(category=category):
                result = build_presentation(category)
                self.assertEqual(result["status"], "classified")
                self.assertEqual(result["label"], label)



    def test_neutral_is_normalized_to_unknown_and_never_displayed_as_neutral(self):
        for category in ("neutral", "Neutrální", "unknown", "unknown "):
            with self.subTest(category=category):
                result = build_presentation(category, None, "neutrální", "source", {"raw": "neutral"})
                self.assertEqual(result["category"], "unknown")
                self.assertIn(result["status"], ("evidence", "uncertain"))
                self.assertEqual(result["label"], "Nelze určit")
                self.assertEqual(result["source_label"], "neutrální")

    def test_kdomivolal_explicit_rating(self):
        html = """
        <html><title>702219536</title><body>
        <h2>Hodnocení:</h2><p>3 - Užitečné</p>
        <p>Počet komentářů: 1</p><p>Všechny komentáře</p>
        </body></html>"""
        result = get("kdomivolal").parse_detail(html)
        self.assertEqual(result["category"], "safe")
        self.assertEqual(result["category_source"], "site_rating_votes")

    def test_kdovolal_overall_verdict(self):
        html = """
        <html><title>Kdo volal</title><body>
        <h2>Celkové hodnocení</h2><p>Pozitivní</p>
        <p>U čísla komunita sdílí své zkušenosti.</p></body></html>"""
        result = get("kdovolal").parse_detail(html)
        self.assertEqual(result["category"], "safe")
        self.assertEqual(result["category_source"], "overall_community_verdict")

    def test_muzutozvednout_vote_totals(self):
        html = """
        <html><title>Telefonní číslo</title><body>
        <h2>Hodnocení 608892357</h2>
        <p>2x pozitivní</p><p>1x neutrální</p><p>0x negativní</p>
        <h2>Kategorie</h2><p>2x Telemarketing</p></body></html>"""
        result = get("muzutozvednout").parse_detail(html)
        self.assertEqual(result["category"], "safe")
        self.assertEqual(result["category_source"], "site_rating_vote_totals")

    def test_muzutozvednout_tie_is_unknown(self):
        html = """
        <html><body><h2>Hodnocení 601204805</h2>
        <p>1x pozitivní</p><p>0x neutrální</p><p>1x negativní</p>
        <h2>Kategorie</h2></body></html>"""
        result = get("muzutozvednout").parse_detail(html)
        self.assertEqual(result["category"], "unknown")
        self.assertEqual(result["category_source"], "site_rating_vote_tie")

    def test_vyhledatcislo_zero_ratings_is_unknown(self):
        html = """
        <html><body>
        <p>Míra nebezpečnosti: 0 %</p>
        <p>Počet hodnocení: 0</p>
        <p>Poslední hodnocení: Nehodnoceno</p>
        <section>Komentáře k číslu</section>
        <p>Neutrální</p>
        </body></html>"""
        result = get("vyhledatcislo").parse_detail(html)
        self.assertEqual(result["category"], "unknown")
        self.assertEqual(result["category_source"], "no_ratings")

    def test_vyhledatcislo_explicit_comment_majority(self):
        html = """
        <html><body><section>Komentáře k číslu</section>
        <p>Neutrální</p><p>Neutrální</p><p>Bezpečné</p>
        <p>Tipy na články</p></body></html>"""
        result = get("vyhledatcislo").parse_detail(html)
        self.assertEqual(result["category"], "neutral")
        self.assertEqual(build_presentation(result["category"])["category"], "unknown")
        self.assertEqual(build_presentation(result["category"])["label"], "Nelze určit")
        self.assertEqual(result["category_source"], "comment_verdict_majority")

    def test_no_rating_is_unknown_for_every_source(self):
        html = "<html><title>Neznámé číslo</title><body>Zatím bez hodnocení.</body></html>"
        for name in ("kdomivolal", "vyhledatcislo", "kdovolal",
                     "cisloinfo", "kdovolal_hledam", "muzutozvednout"):
            with self.subTest(source=name):
                self.assertEqual(get(name).parse_detail(html)["category"], "unknown")

    def test_unknown_text_hint_is_not_a_verdict(self):
        html = "<html><body>Stránka obsahuje slovo podvod, ale není zde hlasování.</body></html>"
        result = get("kdomivolal").parse_detail(html, "podvod")
        self.assertEqual(result["category"], "unknown")


    def test_najdicislo_explicit_community_summary(self):
        html = """
        <html><body>
        <p>Uživatelé toto číslo nejčastěji označují jako nebezpečné.</p>
        <p>Podvodníci se vydávají za banku.</p>
        </body></html>"""
        result = get("najdicislo").parse_detail(html)
        self.assertEqual(result["category"], "scam")
        self.assertEqual(result["category_source"], "community_summary_verdict")

    def test_najdicislo_neutral_summary(self):
        html = """
        <html><body>
        <p>Uživatelé toto číslo nejčastěji označují jako neutrální.</p>
        </body></html>"""
        result = get("najdicislo").parse_detail(html)
        self.assertEqual(result["category"], "neutral")

    def test_najdicislo_visitors_summary(self):
        html = """
        <html><body>
        <p>Návštěvníci toto číslo nejčastěji označují jako otravné.</p>
        </body></html>"""
        result = get("najdicislo").parse_detail(html)
        self.assertEqual(result["category"], "spam")

    def test_najdicislo_does_not_infer_from_free_text(self):
        html = """
        <html><body>
        <p>Komentář obsahuje slovo podvod, ale není zde souhrn hodnocení.</p>
        <p>Hlášeno jako: Podvod (2×)</p>
        </body></html>"""
        result = get("najdicislo").parse_detail(html)
        self.assertEqual(result["category"], "unknown")
        self.assertEqual(result["category_source"], "none")

    def test_najdicislo_extracts_detail_links(self):
        html = '<a href="/telefon/773634575/">Detail čísla</a>'
        found = get("najdicislo").extract_links(
            html, "https://najdicislo.cz/", r"^/telefon/(\+?\d{6,16})/?$"
        )
        self.assertIn("https://najdicislo.cz/telefon/773634575/", found)

    def test_company_requires_explicit_standalone_label(self):
        self.assertEqual(extract_company("Firma: Vodafone Czech Republic a.s."), "Vodafone Czech Republic a.s.")
        self.assertIsNone(extract_company("s tím že máte založen investiční účet na kterém máte finanční…"))
        self.assertIsNone(extract_company("Komentář: volal mi operátor: nabídka půjčky"))



    def test_fetcher_does_not_retry_forbidden_url(self):
        fetcher = Fetcher.__new__(Fetcher)
        fetcher.delay = 0
        fetcher.rp = None
        fetcher.blocked = 0
        fetcher.session = Mock()
        fetcher.session.get.return_value = Mock(status_code=403, headers={"server": "nginx"}, text="Forbidden")
        with patch("numbersp.scrape_numbers.time.sleep") as sleep:
            self.assertIsNone(fetcher.get("https://example.test/blocked"))
        fetcher.session.get.assert_called_once()
        sleep.assert_called_once()
        self.assertEqual(fetcher.blocked, 1)

    def test_fetcher_retries_rate_limit_after_retry_after(self):
        fetcher = Fetcher.__new__(Fetcher)
        fetcher.delay = 0
        fetcher.rp = None
        fetcher.blocked = 0
        fetcher.session = Mock()
        fetcher.session.get.side_effect = [
            Mock(status_code=429, headers={"Retry-After": "1"}, text="Too many requests"),
            Mock(status_code=200, headers={}, text="<html>ok</html>"),
        ]
        with patch("numbersp.scrape_numbers.time.sleep") as sleep:
            self.assertEqual(
                fetcher.get("https://example.test/limited"),
                "<html>ok</html>",
            )
        self.assertEqual(fetcher.session.get.call_count, 2)
        sleep.assert_any_call(1)
        self.assertEqual(fetcher.blocked, 0)

    def test_fetcher_retries_transient_server_error_once(self):
        fetcher = Fetcher.__new__(Fetcher)
        fetcher.delay = 0
        fetcher.rp = None
        fetcher.blocked = 0
        fetcher.session = Mock()
        fetcher.session.get.side_effect = [
            Mock(status_code=503, headers={}, text="Unavailable"),
            Mock(status_code=200, headers={}, text="<html>ok</html>"),
        ]
        with patch("numbersp.scrape_numbers.time.sleep"):
            self.assertEqual(fetcher.get("https://example.test/transient"), "<html>ok</html>")
        self.assertEqual(fetcher.session.get.call_count, 2)

    def test_cisloinfo_current_heading_and_counts(self):
        html = """<html><body><h3>Jak hodnotí komunita</h3>
        <p>Nebezpečné</p><p>0</p><p>Obtěžující</p><p>2</p><p>Neutrální</p><p>0</p>
        <p>Bezpečné</p><p>0</p><p>Užitečné</p><p>1</p><p>· 3 hodnocení</p></body></html>"""
        result = get("cisloinfo").parse_detail(html)
        self.assertEqual(result["category"], "spam")
        self.assertEqual(result["category_source"], "community_vote_totals")

    def test_hledam_badge_in_article_ignores_sidebar(self):
        html = """<html><body><ul><li><a>POZITIVNÍ ČÍSLA</a></li></ul>
        <article><h1>774198821</h1><span>OBTĚŽUJÍCÍ</span></article>
        <div class="widget"><span>NEBEZPEČNÉ</span></div></body></html>"""
        result = get("kdovolal_hledam").parse_detail(html)
        self.assertEqual(result["category"], "spam")

    def test_hledam_navigation_only_is_unknown(self):
        html = "<html><body><ul><li><a>POZITIVNÍ ČÍSLA</a></li><li><a>NEBEZPEČNÁ ČÍSLA</a></li></ul></body></html>"
        self.assertEqual(get("kdovolal_hledam").parse_detail(html)["category"], "unknown")



if __name__ == "__main__":
    unittest.main()
