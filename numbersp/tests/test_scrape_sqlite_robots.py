import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import scrape_sqlite


class RobotsFetchRetryTests(unittest.TestCase):
    @staticmethod
    def make_response(status=200, body="User-agent: *\nAllow: /\n"):
        response = Mock()
        response.status_code = status
        response.headers = {}
        response.text = body
        response.content = body.encode("utf-8")
        response.encoding = "utf-8"
        return response

    def build_fetcher(self, session):
        with (
            patch.object(scrape_sqlite, "cffi_requests", None),
            patch.object(scrape_sqlite.requests, "Session", return_value=session),
            patch.object(scrape_sqlite._http_module, "pause_source") as pause,
            patch.object(scrape_sqlite._http_module, "wait_for_source_resume") as resume,
            patch.object(scrape_sqlite.time, "sleep") as sleep,
        ):
            fetcher = scrape_sqlite.SiteFetcher(
                "https://example.test", 0, None, "test"
            )
        return fetcher, sleep, pause, resume

    def test_robots_timeout_is_retried_and_then_loaded(self):
        session = Mock()
        session.headers = {}
        session.get.side_effect = [
            scrape_sqlite.requests.Timeout("temporary timeout"),
            self.make_response(),
        ]
        fetcher, sleep, pause, resume = self.build_fetcher(session)
        self.assertIsNot(fetcher.robots, False)
        self.assertEqual(fetcher.robots_status, "HTTP 200")
        self.assertEqual(session.get.call_count, 2)
        sleep.assert_called_once_with(2)
        pause.assert_not_called()
        resume.assert_not_called()

    def test_robots_retries_transient_server_errors(self):
        session = Mock()
        session.headers = {}
        session.get.side_effect = [
            self.make_response(502),
            self.make_response(),
        ]
        fetcher, sleep, pause, resume = self.build_fetcher(session)
        self.assertIsNot(fetcher.robots, False)
        self.assertEqual(fetcher.robots_status, "HTTP 200")
        self.assertEqual(session.get.call_count, 2)
        pause.assert_called_once()
        resume.assert_called_once()
        sleep.assert_not_called()

    def test_robots_stays_unavailable_after_retry_budget(self):
        session = Mock()
        session.headers = {}
        session.get.side_effect = scrape_sqlite.requests.Timeout("offline")
        fetcher, _, _, _ = self.build_fetcher(session)
        self.assertIs(fetcher.robots, False)
        self.assertEqual(fetcher.robots_status, "Timeout")
        self.assertEqual(session.get.call_count, 4)


if __name__ == "__main__":
    unittest.main()
