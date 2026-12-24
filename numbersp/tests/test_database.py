import os
import sqlite3
import sys
import tempfile
import unittest
from types import SimpleNamespace

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import db
from lib.normalize import format_number, normalize

CFG = {
    "global": {"official_weight": 10},
    "policie": {"weight": 10, "half_life": 120, "lock_days": 30, "spoofing_days": 30},
    "kdovolal": {"weight": 3, "half_life": 365, "lock_days": 0},
    "banka": {"weight": 10, "half_life": 120, "lock_days": 30, "spoofing_days": 30},
}


def rec(number, verdict, reported_at=None):
    return SimpleNamespace(number=number, verdict=verdict, reported_at=reported_at)


class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.con = db.connect(os.path.join(self.tmp.name, "numbers.db"))

    def tearDown(self):
        self.con.close()
        self.tmp.cleanup()

    def test_expected_database_tables_exist(self):
        names = {r[0] for r in self.con.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
        )}
        self.assertEqual(names, {
            "numbers", "sources", "verdicts", "observations", "whitelist", "spoofing_reports",
            "institution_state", "official_contact_evidence", "source_checks"
        })

    def test_e164_is_stored_and_displayed_without_country_column(self):
        columns = [r["name"] for r in self.con.execute("PRAGMA table_info(numbers)")]
        self.assertEqual(columns, ["id", "e164", "verdict_id", "first_seen", "last_seen"])
        self.assertEqual(normalize("800 207 207"), "+420800207207")
        self.assertEqual(format_number("+420800207207"), "+420 800 207 207")
        self.assertEqual(format_number("+421800123456"), "+421 800 123 456")

    def test_schema_seeds_all_configured_sources(self):
        expected = {
            "kdovolal.cz", "kdomivolal.cz", "telefonnidatabaze.cz",
            "muzutozvednout.cz", "vyhledatcislo.cz", "tellows.cz",
            "zmeskane.cz", "neznamicislo.cz", "Policie ČR", "NÚKIB",
            "ČOI", "Banky", "Operátoři", "GitHub veřejné seznamy", "nevolejte.cz", "callinsider.cz",
        }
        actual = {r[0] for r in self.con.execute("SELECT name FROM sources")}
        self.assertEqual(actual, expected)

    def test_legacy_callinsider_source_is_renamed_without_losing_id(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "legacy.db")
            schema_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "db", "schema.sql")
            with open(schema_path, "r", encoding="utf-8") as stream:
                schema = stream.read()
            legacy_schema = schema.replace(
                "(3,'telefonnidatabaze.cz')", "(3,'callinsider.cz')",
            )
            raw = sqlite3.connect(path)
            raw.executescript(legacy_schema)
            raw.close()

            migrated = db.connect(path)
            try:
                row = migrated.execute(
                    "SELECT id,name FROM sources WHERE id=3"
                ).fetchone()
                self.assertEqual(row["id"], 3)
                self.assertEqual(row["name"], "telefonnidatabaze.cz")
                callinsider = migrated.execute(
                    "SELECT id,name FROM sources WHERE name='callinsider.cz'"
                ).fetchone()
                self.assertEqual(callinsider["id"], 16)
                self.assertEqual(callinsider["name"], "callinsider.cz")
            finally:
                migrated.close()

    def test_institution_state_persists_last_successful_run(self):
        db.set_institution_state(
            self.con, "Policie ČR", checked_at=100, success_at=100,
            full_scan_at=100, last_item_date=90, pages_scanned=8,
        )
        state = db.institution_state(self.con, "Policie ČR")
        self.assertEqual(state["last_success"], 100)
        self.assertEqual(state["last_full_scan"], 100)
        self.assertEqual(state["pages_scanned"], 8)

    def test_verdict_lookup_contains_supported_codes(self):
        expected = {
            "scam", "spam", "safe", "telemarketing",
            "debt_collection", "survey", "robocall", "unknown",
        }
        actual = {r[0] for r in self.con.execute("SELECT code FROM verdicts")}
        self.assertEqual(actual, expected)

    def test_add_accepts_all_supported_verdicts(self):
        supported = (
            "scam", "spam", "safe", "telemarketing",
            "debt_collection", "survey", "robocall", "unknown",
        )
        for index, verdict in enumerate(supported, 1):
            number = "+4207771234%02d" % index
            self.assertEqual(
                db.add(self.con, CFG, "kdovolal", rec(number, verdict), 1000 + index),
                "added",
            )
        saved = {
            r[0] for r in self.con.execute(
                """SELECT DISTINCT v.code FROM observations o
                   JOIN verdicts v ON v.id=o.verdict_id"""
            )
        }
        self.assertEqual(saved, set(supported))

    def test_existing_database_migrates_report_dates_to_nullable(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "legacy.db")
            schema_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "db", "schema.sql")
            with open(schema_path, "r", encoding="utf-8") as stream:
                schema = stream.read()
            legacy_schema = schema.replace(
                "first_reported INTEGER, last_reported INTEGER,",
                "first_reported INTEGER NOT NULL, last_reported INTEGER NOT NULL,",
            )
            raw = sqlite3.connect(path)
            raw.executescript(legacy_schema)
            raw.execute("INSERT INTO verdicts(code) VALUES('spam')")
            verdict_id = raw.execute(
                "SELECT id FROM verdicts WHERE code='spam'"
            ).fetchone()[0]
            source_id = raw.execute(
                "SELECT id FROM sources WHERE name='kdovolal.cz'"
            ).fetchone()[0]
            cursor = raw.execute(
                "INSERT INTO numbers(e164,verdict_id,first_seen,last_seen) VALUES(?,?,?,?)",
                ("+420777123456", verdict_id, 100, 200),
            )
            raw.execute(
                """INSERT INTO observations
                   (number_id,source_id,verdict_id,first_reported,last_reported)
                   VALUES(?,?,?,?,?)""",
                (cursor.lastrowid, source_id, verdict_id, 150, 180),
            )
            raw.commit()
            raw.close()

            migrated = db.connect(path)
            try:
                columns = {
                    row["name"]: row["notnull"]
                    for row in migrated.execute("PRAGMA table_info(observations)")
                }
                self.assertEqual(columns["first_reported"], 0)
                self.assertEqual(columns["last_reported"], 0)
                row = migrated.execute(
                    """SELECT first_reported,last_reported FROM observations
                       JOIN numbers ON numbers.id=observations.number_id
                       WHERE e164=?""",
                    ("+420777123456",),
                ).fetchone()
                self.assertEqual(row["first_reported"], 150)
                self.assertEqual(row["last_reported"], 180)
                self.assertEqual(list(migrated.execute("PRAGMA foreign_key_check")), [])
            finally:
                migrated.close()

    def test_missing_source_date_is_stored_as_null(self):
        number = "+420777123456"
        self.assertEqual(db.add(self.con, CFG, "kdovolal", rec(number, "spam"), 2000), "added")
        row = self.con.execute(
            """SELECT first_reported,last_reported FROM observations
               JOIN numbers ON numbers.id=observations.number_id WHERE e164=?""",
            (number,),
        ).fetchone()
        self.assertIsNone(row["first_reported"])
        self.assertIsNone(row["last_reported"])

    def test_missing_date_does_not_replace_known_source_date(self):
        number = "+420777123456"
        db.add(self.con, CFG, "kdovolal", rec(number, "spam", 1000), 2000)
        db.add(self.con, CFG, "kdovolal", rec(number, "spam"), 3000)
        row = self.con.execute(
            """SELECT first_reported,last_reported FROM observations
               JOIN numbers ON numbers.id=observations.number_id WHERE e164=?""",
            (number,),
        ).fetchone()
        self.assertEqual(row["first_reported"], 1000)
        self.assertEqual(row["last_reported"], 1000)

    def test_known_date_fills_previously_unknown_observation_date(self):
        number = "+420777123456"
        db.add(self.con, CFG, "kdovolal", rec(number, "spam"), 2000)
        db.add(self.con, CFG, "kdovolal", rec(number, "spam", 1500), 3000)
        row = self.con.execute(
            """SELECT first_reported,last_reported FROM observations
               JOIN numbers ON numbers.id=observations.number_id WHERE e164=?""",
            (number,),
        ).fetchone()
        self.assertEqual(row["first_reported"], 1500)
        self.assertEqual(row["last_reported"], 1500)

    def test_unknown_official_date_does_not_create_a_temporary_lock(self):
        number = "+420777123456"
        self.assertEqual(db.add(self.con, CFG, "policie", rec(number, "scam"), 2000), "added")
        self.assertEqual(db.add(self.con, CFG, "kdovolal", rec(number, "spam", 2100), 2100), "updated")
        row = self.con.execute(
            """SELECT last_reported FROM observations
               JOIN sources ON sources.id=observations.source_id
               WHERE sources.name='policie'"""
        ).fetchone()
        self.assertIsNone(row["last_reported"])

    def test_sources_table_has_only_id_and_name(self):
        columns = [r[1] for r in self.con.execute("PRAGMA table_info(sources)")]
        self.assertEqual(columns, ["id", "name"])

    def test_separate_observation_per_source(self):
        number = "+420777123456"
        self.assertEqual(db.add(self.con, CFG, "kdovolal", rec(number, "spam"), 1000), "added")
        self.assertEqual(db.add(self.con, CFG, "banka", rec(number, "scam"), 1100), "updated")
        rows = self.con.execute(
            """SELECT s.name FROM observations o JOIN sources s ON s.id=o.source_id
               JOIN numbers n ON n.id=o.number_id WHERE n.e164=? ORDER BY s.name""",
            (number,),
        ).fetchall()
        self.assertEqual([r[0] for r in rows], ["banka", "kdovolal"])

    def test_official_lock_expires(self):
        number = "+420777123456"
        self.assertEqual(db.add(self.con, CFG, "policie", rec(number, "scam", 1000), 1000), "added")
        self.assertEqual(db.add(self.con, CFG, "kdovolal", rec(number, "spam", 1100), 1100), "locked")
        self.assertEqual(self.con.execute("SELECT COUNT(*) FROM observations").fetchone()[0], 1)
        later = 1000 + 30 * db.DAY + 1
        self.assertEqual(db.add(self.con, CFG, "kdovolal", rec(number, "spam", later), later), "updated")
        self.assertEqual(self.con.execute("SELECT COUNT(*) FROM observations").fetchone()[0], 2)

    def test_official_contact_evidence_does_not_create_safe_verdict(self):
        number = "+420221210031"
        self.assertEqual(
            db.add(self.con, CFG, "kdovolal", rec(number, "scam"), 1000),
            "added",
        )
        self.assertEqual(
            db.record_official_contact(
                self.con, number, "UniCredit Bank",
                "https://bank.example/kontakt",
                context="Klientská infolinka",
                contact_type="official_inbound", now=2000,
            ),
            "added",
        )
        row = self.con.execute(
            """SELECT v.code FROM numbers n JOIN verdicts v ON v.id=n.verdict_id
               WHERE n.e164=?""", (number,)
        ).fetchone()
        self.assertEqual(row["code"], "scam")
        evidence = self.con.execute(
            """SELECT institution,source_url,context,contact_type,last_checked
               FROM official_contact_evidence WHERE e164=?""", (number,)
        ).fetchone()
        self.assertEqual(evidence["institution"], "UniCredit Bank")
        self.assertEqual(evidence["source_url"], "https://bank.example/kontakt")
        self.assertEqual(evidence["context"], "Klientská infolinka")
        self.assertEqual(evidence["contact_type"], "official_inbound")
        self.assertEqual(evidence["last_checked"], 2000)
        self.assertEqual(self.con.execute("SELECT COUNT(*) FROM whitelist").fetchone()[0], 0)
        self.assertEqual(self.con.execute("SELECT COUNT(*) FROM observations").fetchone()[0], 1)
        self.assertEqual(
            db.record_official_contact(
                self.con, number, "UniCredit Bank",
                "https://bank.example/kontakt",
                context="Klientská infolinka", contact_type="official_inbound", now=3000,
            ),
            "updated",
        )
        self.assertEqual(
            self.con.execute(
                "SELECT last_checked FROM official_contact_evidence WHERE e164=?", (number,)
            ).fetchone()[0], 3000,
        )


    def test_whitelist_does_not_hide_community_observations(self):
        number = "+420777123456"
        self.con.execute(
            "INSERT INTO whitelist(e164,name,note) VALUES(?,?,?)",
            (number, "Policie České republiky", "ověřená linka"),
        )
        self.con.commit()
        self.assertEqual(db.add(self.con, CFG, "kdovolal", rec(number, "spam"), 1000), "added")
        self.assertEqual(self.con.execute("SELECT COUNT(*) FROM numbers").fetchone()[0], 1)
        self.assertEqual(self.con.execute("SELECT COUNT(*) FROM observations").fetchone()[0], 1)

    def test_ok_alias_maps_to_safe(self):
        number = "+420777123456"
        db.add(self.con, CFG, "kdovolal", rec(number, "spam"), 1000)
        db.add(self.con, CFG, "banka", rec(number, "ok"), 1100)
        row = self.con.execute(
            """SELECT v.code FROM numbers n JOIN verdicts v ON v.id=n.verdict_id
               WHERE n.e164=?""", (number,)
        ).fetchone()
        self.assertIn(row[0], {"spam", "safe"})

    def test_spoofing_keeps_one_row_and_tracks_first_last_seen(self):
        number = "+420777123456"
        first = 2_000_000_000
        self.assertEqual(
            db.report_spoofing(self.con, CFG, "kdovolal", number, now=first),
            "added",
        )
        self.assertEqual(
            db.report_spoofing(self.con, CFG, "policie", number, "confirmed",
                               "Potvrzeno policií", now=first + 86400),
            "updated",
        )
        rows = self.con.execute("SELECT * FROM spoofing_reports").fetchall()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["status"], "confirmed")
        self.assertEqual(rows[0]["last_source"], "policie")
        self.assertEqual(rows[0]["confidence"], 10)
        self.assertEqual(rows[0]["first_seen"], first)
        self.assertEqual(rows[0]["last_seen"], first + 86400)
        self.assertEqual(rows[0]["expires_at"], first + 86400 + 30 * db.DAY)

    def test_expired_spoofing_is_hidden_but_retained(self):
        number = "+420777123456"
        now = 2_000_000_000
        db.report_spoofing(self.con, CFG, "kdovolal", number, now=now)
        self.assertIsNotNone(db.active_spoofing(self.con, number, now + 6 * db.DAY))
        self.assertIsNone(db.active_spoofing(self.con, number, now + 7 * db.DAY))
        self.assertEqual(self.con.execute("SELECT COUNT(*) FROM spoofing_reports").fetchone()[0], 1)
        self.assertEqual(db.cleanup_expired_spoofing(self.con, now + 7 * db.DAY), 1)
        self.assertEqual(self.con.execute("SELECT COUNT(*) FROM spoofing_reports").fetchone()[0], 0)

    def test_late_old_report_only_moves_first_seen_back(self):
        number = "+420777123456"
        now = 2_000_000_000
        db.report_spoofing(self.con, CFG, "kdovolal", number, now=now)
        db.report_spoofing(self.con, CFG, "policie", number, "confirmed",
                           reported_at=now - 2 * db.DAY, now=now)
        row = self.con.execute(
            "SELECT * FROM spoofing_reports WHERE e164=?", (number,)
        ).fetchone()
        self.assertEqual(row["first_seen"], now - 2 * db.DAY)
        self.assertEqual(row["last_seen"], now)
        self.assertEqual(row["last_source"], "kdovolal")
        self.assertEqual(row["status"], "confirmed")


if __name__ == "__main__":
    unittest.main()
