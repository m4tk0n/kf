"""Smoke tests for the modular SQLite scraper entry point."""
import importlib
import sys
import unittest
from pathlib import Path

# Match the supported Termux invocation: run from the numbersp directory,
# where scrape_sqlite.py and its sibling modules are importable directly.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


class ModularScraperImportTests(unittest.TestCase):
    def test_all_runtime_modules_import(self):
        for name in (
            "source_config",
            "http_client",
            "scraper_core",
            "scraper_http",
            "scraper_discovery",
            "scraper_latest",
            "scraper_runner",
            "scraper_cli",
        ):
            with self.subTest(module=name):
                self.assertIsNotNone(importlib.import_module(name))

    def test_legacy_entry_point_keeps_public_functions(self):
        scraper = importlib.import_module("scrape_sqlite")
        for name in (
            "open_db",
            "save_record",
            "add_urls",
            "refresh_known_urls",
            "SiteFetcher",
            "latest_pass",
            "scrape_site",
            "show_status",
            "main",
        ):
            with self.subTest(symbol=name):
                self.assertTrue(callable(getattr(scraper, name, None)))


if __name__ == "__main__":
    unittest.main()
