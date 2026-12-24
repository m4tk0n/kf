import contextlib
import io
import os
import sys
import tempfile
import tomllib
import unittest
from unittest.mock import patch

sys.path.insert(0, "numbersp/lib")
sys.path.insert(0, "numbersp")

from cli import main


class CliCompatibilityTests(unittest.TestCase):
    def _list_sources(self, enabled):
        config = """[global]
db = "/tmp/numbersp-test.db"

[kdovolal]
enabled = %s
page_url = "https://www.kdovolal.cz/"
""" % ("true" if enabled else "false")
        with tempfile.NamedTemporaryFile("w", suffix=".toml", encoding="utf-8") as stream:
            stream.write(config)
            stream.flush()
            output = io.StringIO()
            with patch.object(sys, "argv", ["run.py", "--list", "--config", stream.name]):
                with contextlib.redirect_stdout(output):
                    main()
        return output.getvalue()

    def test_source_is_listed_when_enabled_without_authorization_settings(self):
        self.assertIn("kdovolal", self._list_sources(True))

    def test_default_database_path_is_the_established_private_database(self):
        config_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)), "config", "sources.toml"
        )
        with open(config_path, "rb") as stream:
            config = tomllib.load(stream)
        self.assertEqual(config["global"]["db"], "~/numbersp/numbers.db")

    def test_config_disabled_source_is_not_listed(self):
        self.assertNotIn("kdovolal", self._list_sources(False))

    def test_nukib_source_is_selectable(self):
        output = io.StringIO()
        with patch.object(sys, "argv", ["run.py", "--list"]):
            with contextlib.redirect_stdout(output):
                main()
        self.assertIn("nukib", output.getvalue())

    def test_callinsider_is_listed_from_its_own_config_section(self):
        output = io.StringIO()
        with patch.object(sys, "argv", ["run.py", "--list"]):
            with contextlib.redirect_stdout(output):
                main()
        self.assertIn("callinsider", output.getvalue())
        self.assertIn("telefonnidatabaze", output.getvalue())

    def test_start_all_loop_flag_is_accepted(self):
        output = io.StringIO()
        with patch.object(sys, "argv", ["run.py", "--list", "--loop"]):
            with contextlib.redirect_stdout(output):
                main()
        self.assertIn("tellows", output.getvalue())


if __name__ == "__main__":
    unittest.main()
