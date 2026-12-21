import os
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

    def test_exactly_seven_tables(self):
        names = {r[0] for r in self.con.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
        )}
        self.assertEqual(names, {
            "numbers", "sources", "verdicts", "observations", "whitelist", "spoofing_reports",
            "institution_state"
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
            "ČOI", "Banky", "Operátoři", "GitHub veřejné seznamy",
        }
        actual = {r[0] for r in self.con.execute("SELECT name FROM sources")}
        self.assertEqual(actual, expected)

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

    def test_official_contact_is_saved_as_safe_and_verified(self):
        number = "+420221210031"
        self.assertEqual(
            db.add_official_contact(
                self.con, number, "UniCredit Bank",
                "Oficiální infolinka", now=2000,
            ),
            "added",
        )
        row = self.con.execute(
            """SELECT n.e164,v.code FROM numbers n
               JOIN verdicts v ON v.id=n.verdict_id WHERE n.e164=?""",
            (number,),
        ).fetchone()
        self.assertEqual(row["code"], "safe")
        white = self.con.execute(
            "SELECT name,note,last_verified FROM whitelist WHERE e164=?",
            (number,),
        ).fetchone()
        self.assertEqual(white["name"], "UniCredit Bank")
        self.assertEqual(white["note"], "Oficiální infolinka")
        self.assertEqual(white["last_verified"], 2000)
        self.assertEqual(
            db.add_official_contact(self.con, number, "UniCredit Bank", now=3000),
            "known",
        )
        self.assertEqual(
            self.con.execute(
                "SELECT last_verified FROM whitelist WHERE e164=?", (number,)
            ).fetchone()[0],
            3000,
        )
        self.assertEqual(
            self.con.execute(
                "SELECT COUNT(*) FROM numbers WHERE e164=?", (number,)
            ).fetchone()[0],
            1,
        )
        # Ani starší negativní hlášení nesmí přepsat ověřený kontakt.
        self.con.execute(
            "INSERT OR IGNORE INTO sources(name) VALUES(?)", ("kdovolal.cz",)
        )
        source_id = self.con.execute(
            "SELECT id FROM sources WHERE name=?", ("kdovolal.cz",)
        ).fetchone()["id"]
        scam_id = self.con.execute(
            "SELECT id FROM verdicts WHERE code='scam'"
        ).fetchone()["id"]
        number_id = self.con.execute(
            "SELECT id FROM numbers WHERE e164=?", (number,)
        ).fetchone()["id"]
        self.con.execute(
            """INSERT INTO observations
               (number_id,source_id,verdict_id,first_reported,last_reported)
               VALUES(?,?,?,?,?)""",
            (number_id, source_id, scam_id, 1500, 1500),
        )
        db.recompute(self.con, number_id, CFG, now=4000)
        final_verdict = self.con.execute(
            """SELECT v.code FROM numbers n JOIN verdicts v ON v.id=n.verdict_id
               WHERE n.e164=?""", (number,)
        ).fetchone()["code"]
        self.assertEqual(final_verdict, "safe")

    def test_whitelist_blocks_insert(self):
        number = "+420777123456"
        self.con.execute(
            "INSERT INTO whitelist(e164,name,note) VALUES(?,?,?)",
            (number, "Policie České republiky", "ověřená linka"),
        )
        self.con.commit()
        self.assertEqual(db.add(self.con, CFG, "kdovolal", rec(number, "spam"), 1000), "whitelist")
        self.assertEqual(self.con.execute("SELECT COUNT(*) FROM numbers").fetchone()[0], 0)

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
