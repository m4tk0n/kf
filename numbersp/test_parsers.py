"""Offline regression tests for the six source-specific phone parsers."""
import unittest
from unittest.mock import Mock, patch
from types import SimpleNamespace
from pathlib import Path

from numbersp.scrape_numbers import Fetcher, commit_checkpoint

from numbersp.parsers import get
from numbersp.parsers.base import extract_company


class ParserTests(unittest.TestCase):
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

    def test_fetcher_stops_source_on_rate_limit(self):
        fetcher = Fetcher.__new__(Fetcher)
        fetcher.delay = 0
        fetcher.rp = None
        fetcher.blocked = 0
        fetcher.session = Mock()
        fetcher.session.get.return_value = Mock(status_code=429, headers={"Retry-After": "120"}, text="Too many requests")
        with patch("numbersp.scrape_numbers.time.sleep") as sleep:
            self.assertIsNone(fetcher.get("https://example.test/limited"))
        fetcher.session.get.assert_called_once()
        sleep.assert_called_once()
        self.assertEqual(fetcher.blocked, 3)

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


    def test_checkpoint_stages_all_changes_and_retries_rejected_push(self):
        calls = []
        push_attempts = 0

        def fake_run(args, **kwargs):
            nonlocal push_attempts
            calls.append(args)
            if args == ["git", "diff", "--cached", "--quiet"]:
                return SimpleNamespace(returncode=1)
            if args == ["git", "push", "origin", "HEAD:main"]:
                push_attempts += 1
                if push_attempts == 1:
                    raise __import__("subprocess").CalledProcessError(1, args)
            return SimpleNamespace(returncode=0)

        with patch("numbersp.scrape_numbers.subprocess.run", side_effect=fake_run):
            commit_checkpoint([Path("numbersp/source-data/test/CZ/1/2/observations-00001.jsonl")])

        self.assertIn(["git", "add", "-A"], calls)
        self.assertEqual(calls.count(["git", "fetch", "origin", "main"]), 2)
        self.assertEqual(calls.count(["git", "rebase", "origin/main"]), 2)
        self.assertEqual(push_attempts, 2)
        self.assertNotIn(["git", "pull", "--rebase", "origin", "main"], calls)
        self.assertLess(calls.index(["git", "fetch", "origin", "main"]),
                        calls.index(["git", "push", "origin", "HEAD:main"]))

if __name__ == "__main__":
    unittest.main()
