"""CLI exit-status regression tests for the SQLite scraper."""
import argparse
import unittest
from unittest.mock import Mock, patch

from numbersp import scraper_cli


def cli_args(**overrides):
    values = {
        "db": ":memory:",
        "max": 1,
        "delay": 0.0,
        "odezva": False,
        "sites": ["kdovolal"],
        "spam": False,
        "scam": False,
        "safe": False,
        "unknown": False,
        "status": False,
        "latest_every": 0,
        "latest_only": False,
        "latest_limit": 1,
        "no_watch": True,
        "watch": False,
        "max_age": 7,
        "recheck": False,
        "no_auto_recheck": True,
        "reset_queue": False,
    }
    values.update(overrides)
    return argparse.Namespace(**values)


class ScraperCliExitStatusTests(unittest.TestCase):
    def run_main(self, scrape_result=None, scrape_error=None, latest_only=False):
        db = Mock()
        db.execute.return_value.fetchone.return_value = (0,)
        args = cli_args(latest_only=latest_only)
        with (
            patch.object(scraper_cli.argparse.ArgumentParser, "parse_args",
                         return_value=args),
            patch.object(scraper_cli, "open_db", return_value=db),
            patch.object(scraper_cli, "count_numbers", return_value=0),
            patch.object(scraper_cli, "lock_source", return_value=object()),
            patch.object(scraper_cli.signal, "signal"),
            patch.object(scraper_cli, "scrape_site",
                         side_effect=scrape_error or None,
                         return_value=scrape_result),
            patch.object(scraper_cli, "set_state"),
            patch.object(scraper_cli, "retry_locked"),
        ):
            return scraper_cli.main()

    def test_robots_failure_is_nonzero(self):
        self.assertEqual(self.run_main(scrape_result=-1), 1)

    def test_source_exception_is_nonzero(self):
        self.assertEqual(self.run_main(scrape_error=RuntimeError("source failed")), 1)

    def test_successful_source_is_zero(self):
        self.assertEqual(self.run_main(scrape_result=0), 0)


if __name__ == "__main__":
    unittest.main()
