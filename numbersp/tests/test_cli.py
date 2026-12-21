import contextlib
import io
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, "numbersp/lib")
sys.path.insert(0, "numbersp")

from cli import main


class CliCompatibilityTests(unittest.TestCase):
    def test_start_all_loop_flag_is_accepted(self):
        output = io.StringIO()
        with patch.object(sys, "argv", ["run.py", "--list", "--loop"]):
            with contextlib.redirect_stdout(output):
                main()
        self.assertIn("tellows", output.getvalue())


if __name__ == "__main__":
    unittest.main()
