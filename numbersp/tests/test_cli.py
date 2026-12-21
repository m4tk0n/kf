import contextlib
import io
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, "numbersp/lib")
sys.path.insert(0, "numbersp")

from cli import main


class CliCompatibilityTests(unittest.TestCase):
    def test_source_requiring_consent_is_blocked_without_authorization(self):
        import tempfile
        config = """[global]
db = "/tmp/numbersp-test.db"

[kdovolal]
enabled = true
page_url = "https://www.kdovolal.cz/"
consent_required = true
api_authorized = false
"""
        with tempfile.NamedTemporaryFile("w", suffix=".toml", encoding="utf-8") as stream:
            stream.write(config)
            stream.flush()
            output = io.StringIO()
            errors = io.StringIO()
            with patch.object(sys, "argv", ["run.py", "--kdovolal", "--config", stream.name]):
                with contextlib.redirect_stdout(output), contextlib.redirect_stderr(errors):
                    with self.assertRaises(SystemExit):
                        main()
        self.assertIn("předchozí písemný souhlas", errors.getvalue())

    def test_nukib_source_is_selectable(self):
        output = io.StringIO()
        with patch.object(sys, "argv", ["run.py", "--list"]):
            with contextlib.redirect_stdout(output):
                main()
        self.assertIn("nukib", output.getvalue())

    def test_start_all_loop_flag_is_accepted(self):
        output = io.StringIO()
        with patch.object(sys, "argv", ["run.py", "--list", "--loop"]):
            with contextlib.redirect_stdout(output):
                main()
        self.assertIn("tellows", output.getvalue())


if __name__ == "__main__":
    unittest.main()
