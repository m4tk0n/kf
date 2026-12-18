"""Regression tests for cross-source deduplication and independent classifications."""
import json
import tempfile
import unittest
from pathlib import Path

from numbersp.build_database import build


class DatabaseSourceTests(unittest.TestCase):
    def test_one_number_keeps_latest_category_per_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source_root = root / "source-data"
            rows = {
                "alpha": [
                    {"number": "+420123456789", "country": "CZ", "source": "alpha",
                     "category": "spam", "fetched_at": "2026-01-01T00:00:00+00:00"},
                    {"number": "+420123456789", "country": "CZ", "source": "alpha",
                     "category": "safe", "fetched_at": "2026-01-02T00:00:00+00:00"},
                ],
                "beta": [
                    {"number": "+420123456789", "country": "CZ", "source": "beta",
                     "category": "scam", "fetched_at": "2026-01-01T12:00:00+00:00"},
                ],
            }
            for source, observations in rows.items():
                directory = source_root / source / "CZ" / "1" / "2"
                directory.mkdir(parents=True)
                with (directory / "observations-00001.jsonl").open("w", encoding="utf-8") as fh:
                    for row in observations:
                        fh.write(json.dumps(row) + "\n")

            build(root, 1_000_000)
            manifest = json.loads((root / "db" / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["records"], 1)
            shard = root / "db" / manifest["shards"][0]["file"]
            records = [json.loads(line) for line in shard.read_text(encoding="utf-8").splitlines()]
            self.assertEqual(len(records), 1)
            self.assertEqual(records[0]["number"], "+420123456789")
            self.assertEqual(records[0]["sources"], {"alpha": "safe", "beta": "scam"})
            self.assertEqual(records[0]["type"], "unknown")


if __name__ == "__main__":
    unittest.main()
