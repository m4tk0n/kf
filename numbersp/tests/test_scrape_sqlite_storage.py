import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scrape_sqlite import (open_db, save_record, refresh_known_urls, add_urls,
                           skip_invalid_detail_queue)
from scrape_numbers import SITES, normalize
from build_database import build


class SourceRecordStorageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp.name) / "numbers.db"
        self.db = open_db(self.db_path)

    def tearDown(self):
        self.db.close()
        self.temp.cleanup()

    def record(self, category="unknown", source_data=None):
        return {
            "number": "+420123456789",
            "country": "CZ",
            "company": "Test company",
            "category": category,
            "source_label": "test source label",
            "category_source": "test_label",
            "source": "tellows",
            "url": "https://www.tellows.cz/num/123456789",
            "title": "Test",
            "sample": "Test sample",
            "source_data": source_data or {"tellows_score": 2, "tellows_searches": 17},
            "fetched_at": "2026-12-19T00:00:00+00:00",
        }

    def test_category_filter_saves_selected_new_categories_only(self):
        selected = {"scam", "spam", "safe", "unknown"}
        for category, number in (
            ("scam", "+420111111111"),
            ("spam", "+420222222222"),
            ("safe", "+420333333333"),
        ):
            record = self.record(category=category)
            record["number"] = number
            self.assertTrue(save_record(self.db, record, selected))

        unknown = self.record(category="unknown")
        unknown["number"] = "+420444444444"
        self.assertIsNone(save_record(self.db, unknown, selected))
        self.assertIsNone(self.db.execute(
            "SELECT 1 FROM phones WHERE number=?", (unknown["number"],)
        ).fetchone())

    def test_unknown_filter_only_enriches_existing_phone(self):
        selected = {"scam", "spam", "safe", "unknown"}
        unknown = self.record(category="unknown")
        unknown["number"] = "+420555555555"
        self.assertIsNone(save_record(self.db, unknown, selected))

        existing = self.record(category="scam")
        existing["number"] = unknown["number"]
        save_record(self.db, existing)
        self.assertFalse(save_record(self.db, unknown, selected))

    def test_category_filter_can_be_omitted_for_legacy_behavior(self):
        unknown = self.record(category="unknown")
        self.assertTrue(save_record(self.db, unknown))

    def test_source_metadata_is_queryable_and_raw_json_is_preserved(self):
        record = self.record()
        save_record(self.db, record)

        row = self.db.execute("""
            SELECT source_category,source_label,category_source,company,source_url,source_data_json,raw_json,presentation_status,presentation_label
            FROM source_records WHERE source='tellows' AND number=?
        """, (record["number"],)).fetchone()
        self.assertEqual(row["source_category"], "unknown")
        self.assertEqual(row["source_label"], "test source label")
        self.assertEqual(row["category_source"], "test_label")
        self.assertEqual(row["company"], "Test company")
        self.assertEqual(row["source_url"], record["url"])
        self.assertEqual(row["presentation_status"], "evidence")
        self.assertEqual(row["presentation_label"], "Nelze určit")
        self.assertEqual(json.loads(row["source_data_json"])["tellows_score"], 2)
        raw = json.loads(row["raw_json"])
        self.assertEqual(raw["source_data"]["tellows_searches"], 17)
        self.assertNotIn("_old_category", raw)

        vote = self.db.execute(
            "SELECT category FROM votes WHERE source='tellows' AND number=?",
            (record["number"],),
        ).fetchone()
        self.assertEqual(vote["category"], "unknown")

    def test_old_tellows_no_review_queue_rows_are_reprocessed_immediately(self):
        self.db.execute("""
            INSERT INTO scrape_queue(source,url,hint,status,attempts,last_error,created_at,finished_at)
            VALUES(?,?,?,?,?,?,?,?)
        """, (
            "tellows", "https://www.tellows.cz/num/123456789",
            "+420123456789", "skipped", 0, "tellows_no_reviews",
            "2026-12-19T00:00:00+00:00", "2026-12-19T00:00:00+00:00",
        ))

        refreshed = refresh_known_urls(
            self.db, "tellows", SITES["tellows"]["num_re"], max_age_days=7
        )
        row = self.db.execute(
            "SELECT status,last_error FROM scrape_queue WHERE source='tellows'"
        ).fetchone()
        self.assertEqual(refreshed, 1)
        self.assertEqual(row["status"], "pending")
        self.assertEqual(row["last_error"], "")

    def test_unknown_latest_snapshot_replaces_stale_source_vote(self):
        record = self.record(category="scam")
        save_record(self.db, record)
        record["category"] = "unknown"
        record["fetched_at"] = "2026-12-19T00:01:00+00:00"
        record["source_data"] = {"tellows_no_reviews": True}
        save_record(self.db, record)

        vote = self.db.execute(
            "SELECT category FROM votes WHERE source='tellows' AND number=?",
            (record["number"],),
        ).fetchone()
        self.assertEqual(vote["category"], "unknown")

    def test_exported_phone_record_keeps_per_source_details(self):
        root = Path(self.temp.name) / "export"
        source_dir = root / "source-data" / "tellows" / "CZ" / "1" / "2"
        source_dir.mkdir(parents=True)
        observation = {
            "number": "+420123456789",
            "country": "CZ",
            "company": "Test company",
            "category": "unknown",
            "source_label": "komerční telefonní číslo",
            "category_source": "none",
            "source": "tellows",
            "url": "https://www.tellows.cz/num/123456789",
            "source_data": {"tellows_score": 2, "tellows_searches": 17},
            "fetched_at": "2026-12-19T00:00:00+00:00",
        }
        (source_dir / "observations-00001.jsonl").write_text(
            json.dumps(observation, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

        build(root, 1_000_000)

        shards = list((root / "db").rglob("phones-*.jsonl"))
        self.assertEqual(len(shards), 1)
        exported = json.loads(shards[0].read_text(encoding="utf-8").splitlines()[0])
        tellows = exported["source_details"]["tellows"]
        self.assertEqual(tellows["category"], "unknown")
        self.assertEqual(tellows["status"], "evidence")
        self.assertTrue(tellows["presentation"]["has_information"])
        self.assertNotIn("label", tellows)
        self.assertEqual(tellows["presentation_label"], "Nelze určit")
        self.assertEqual(tellows["data"]["tellows_score"], 2)
        self.assertEqual(tellows["data"]["tellows_searches"], 17)

    def test_old_database_is_migrated_without_losing_raw_json(self):
        self.db.close()
        old_path = Path(self.temp.name) / "legacy.db"
        legacy = sqlite3.connect(old_path)
        legacy.executescript("""
            PRAGMA foreign_keys=ON;
            CREATE TABLE phones (
                number TEXT PRIMARY KEY, country TEXT NOT NULL DEFAULT '',
                company TEXT NOT NULL DEFAULT '', updated_at TEXT NOT NULL DEFAULT ''
            );
            CREATE TABLE source_records (
                source TEXT NOT NULL, number TEXT NOT NULL,
                fetched_at TEXT NOT NULL DEFAULT '', raw_json TEXT NOT NULL,
                PRIMARY KEY(source,number)
            );
            INSERT INTO phones(number) VALUES('+420987654321');
            INSERT INTO source_records(source,number,fetched_at,raw_json)
            VALUES('legacy','+420987654321','2026-01-01',
            '{"kept":true,"category":"scam","source_label":"legacy label","category_source":"explicit","company":"Old Co","url":"https://example.test/number","source_data":{"score":2}}');
        """)
        legacy.close()

        self.db = open_db(old_path)
        columns = {row["name"] for row in self.db.execute("PRAGMA table_info(source_records)")}
        self.assertTrue({
            "source_category", "source_label", "category_source", "company",
            "source_url", "source_data_json"
        }.issubset(columns))
        raw = self.db.execute(
            "SELECT raw_json FROM source_records WHERE source='legacy'"
        ).fetchone()[0]
        self.assertEqual(json.loads(raw)["kept"], True)
        migrated = self.db.execute("""
            SELECT source_category,source_label,category_source,company,source_url,source_data_json
            FROM source_records WHERE source='legacy'
        """).fetchone()
        self.assertEqual(migrated["source_category"], "scam")
        self.assertEqual(migrated["source_label"], "legacy label")
        self.assertEqual(migrated["category_source"], "explicit")
        self.assertEqual(migrated["company"], "Old Co")
        self.assertEqual(migrated["source_url"], "https://example.test/number")
        self.assertEqual(json.loads(migrated["source_data_json"]), {"score": 2})


    def test_normalize_rejects_repeated_czech_country_prefix(self):
        self.assertEqual(normalize("+420420734267331"), (None, None))
        self.assertEqual(normalize("+420420734831415"), (None, None))

    def test_normalize_keeps_possible_czech_e164_number(self):
        number, country = normalize("+420602123456")
        self.assertEqual(number, "+420602123456")
        self.assertEqual(country, "CZ")

    def test_add_urls_rejects_invalid_detail_but_keeps_seed(self):
        added = add_urls(self.db, "kdovolal", [
            ("https://kdo-volal.eu/numbers/detail/+420420734267331", None),
            ("https://kdo-volal.eu/numbers/detail/+420602123456", None),
            ("https://kdo-volal.eu/", None),
        ])
        self.assertEqual(added, 2)
        urls = {
            row[0] for row in self.db.execute(
                "SELECT url FROM scrape_queue WHERE source='kdovolal'"
            )
        }
        self.assertNotIn(
            "https://kdo-volal.eu/numbers/detail/+420420734267331", urls
        )
        self.assertIn("https://kdo-volal.eu/numbers/detail/+420602123456", urls)
        self.assertIn("https://kdo-volal.eu/", urls)

    def test_queue_validation_scans_large_kdovolal_queue_one_url_at_a_time(self):
        stamp = "2026-12-19T00:00:00+00:00"
        rows = [
            (
                "kdovolal",
                f"https://kdo-volal.eu/numbers/detail/+420602{index:06d}",
                "pending",
                stamp,
            )
            for index in range(100000, 100501)
        ]
        rows.append((
            "kdovolal",
            "https://kdo-volal.eu/numbers/detail/+420420734267331",
            "pending",
            stamp,
        ))
        rows.append(("kdovolal", "https://kdo-volal.eu/", "pending", stamp))
        self.db.executemany("""
            INSERT INTO scrape_queue(source,url,status,created_at)
            VALUES(?,?,?,?)
        """, rows)

        from contextlib import redirect_stdout
        from io import StringIO
        output = StringIO()
        with redirect_stdout(output):
            changed = skip_invalid_detail_queue(self.db, "kdovolal")

        self.assertEqual(changed, 1)
        self.assertIn("Kontrola fronty: 503 čekajících URL, zpracování po jedné.", output.getvalue())
        self.assertIn("Kontrola fronty: 1/503", output.getvalue())
        self.assertIn("Kontrola fronty: 503/503", output.getvalue())
        statuses = dict(self.db.execute(
            "SELECT url,status FROM scrape_queue WHERE source='kdovolal'"
        ).fetchall())
        self.assertEqual(
            statuses["https://kdo-volal.eu/numbers/detail/+420420734267331"],
            "skipped",
        )
        self.assertEqual(statuses["https://kdo-volal.eu/"], "pending")
        self.assertEqual(
            statuses["https://kdo-volal.eu/numbers/detail/+420602100000"],
            "pending",
        )

    def test_existing_invalid_detail_queue_entry_is_quarantined(self):
        self.db.execute("""
            INSERT INTO scrape_queue(source,url,status,created_at)
            VALUES(?,?,?,?)
        """, (
            "kdovolal",
            "https://kdo-volal.eu/numbers/detail/+420420734267331",
            "pending",
            "2026-12-19T00:00:00+00:00",
        ))
        changed = skip_invalid_detail_queue(self.db, "kdovolal")
        row = self.db.execute(
            "SELECT status,last_error FROM scrape_queue WHERE source='kdovolal'"
        ).fetchone()
        self.assertEqual(changed, 1)
        self.assertEqual(row["status"], "skipped")
        self.assertEqual(row["last_error"], "invalid_phone_number")



if __name__ == "__main__":
    unittest.main()
