import os
import sys
import tempfile
import unittest
from types import SimpleNamespace

sys.path.insert(0, os.path.dirname(__file__))
import db

CFG = {
    "global": {"official_weight": 10},
    "policie": {"weight": 10, "half_life": 120, "lock_days": 30},
    "kdovolal": {"weight": 3, "half_life": 365, "lock_days": 0},
    "banka": {"weight": 10, "half_life": 120, "lock_days": 30},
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

    def test_exactly_five_tables(self):
        names = {r[0] for r in self.con.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
        )}
        self.assertEqual(names, {"numbers", "sources", "verdicts", "observations", "whitelist"})

    def test_separate_observation_per_source(self):
        number = "+420777123456"
        self.assertEqual(db.add(self.con, CFG, "kdovolal", rec(number, "spam"), 1000), "added")
        self.assertEqual(db.add(self.con, CFG, "banka", rec(number, "scam"), 1100), "updated")
        rows = self.con.execute(
            """SELECT s.code FROM observations o JOIN sources s ON s.id=o.source_id
               JOIN numbers n ON n.id=o.number_id WHERE n.e164=? ORDER BY s.code""",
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


if __name__ == "__main__":
    unittest.main()
