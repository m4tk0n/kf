"""Minimalistická SQLite vrstva NUMBERSP."""
import json
import os
import sqlite3
import time

from lib.normalize import format_number, normalize
from lib.vocabulary import (
    VALID_VERDICTS, ALIASES, VERDICT_PRIORITY, SPOOFING_STATUSES,
    verdict_display_name,
)

DAY = 86400
_SCHEMA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "schema.sql")


def connect(path):
    path = os.path.expanduser(path)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    con = sqlite3.connect(path, timeout=30)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA busy_timeout=30000")
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("PRAGMA synchronous=FULL")
    con.execute("PRAGMA foreign_keys=ON")
    with open(_SCHEMA, encoding="utf-8") as f:
        con.executescript(f.read())
    # Jediný zdroj pravdy pro verdikty je lib/vocabulary.py.
    for code in VERDICT_PRIORITY:
        con.execute("INSERT OR IGNORE INTO verdicts(code) VALUES(?)", (code,))
    con.commit()
    _migrate_sources_table(con)
    _migrate_source_names(con)
    _migrate_spoofing_columns(con)
    _migrate_whitelist_columns(con)
    _migrate_observation_dates(con)
    _migrate_source_checks(con)
    return con


class State:
    """Trvalý stav parseru konkrétního zdroje v samostatném JSON souboru."""

    def __init__(self, con=None, source=None):
        self.source = str(source or "")
        safe_source = "".join(ch for ch in self.source if ch.isalnum() or ch in "-_")
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.path = os.path.join(root, "data", "state", safe_source + ".json")
        self.data = {}

    def _read(self):
        if not self.source:
            return self.data
        try:
            with open(self.path, encoding="utf-8") as stream:
                value = json.load(stream)
            return value if isinstance(value, dict) else {}
        except (OSError, TypeError, ValueError):
            return {}

    def get(self, key, default=None):
        return self._read().get(str(key), default)

    def set(self, key, value):
        if not self.source:
            self.data[str(key)] = value
            return
        state = self._read()
        state[str(key)] = value
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        temporary = self.path + ".tmp"
        with open(temporary, "w", encoding="utf-8") as stream:
            json.dump(state, stream, ensure_ascii=False)
        os.replace(temporary, self.path)


def _migrate_source_checks(con):
    """Vytvoří historii kontrol a bezpečně převede případnou starší variantu."""
    columns = {row["name"] for row in con.execute("PRAGMA table_info(source_checks)")}
    if "number_id" in columns and "e164" not in columns:
        con.commit()
        con.execute("BEGIN")
        con.execute("""CREATE TABLE source_checks_new (
            e164 TEXT NOT NULL, source_id INTEGER NOT NULL REFERENCES sources(id),
            first_comment_at INTEGER, last_comment_at INTEGER,
            last_checked_at INTEGER NOT NULL,
            PRIMARY KEY(e164,source_id)) WITHOUT ROWID""")
        con.execute("""INSERT OR REPLACE INTO source_checks_new
            (e164,source_id,first_comment_at,last_comment_at,last_checked_at)
            SELECT n.e164,sc.source_id,sc.first_comment_at,sc.last_comment_at,sc.last_checked_at
            FROM source_checks sc JOIN numbers n ON n.id=sc.number_id""")
        con.execute("DROP TABLE source_checks")
        con.execute("ALTER TABLE source_checks_new RENAME TO source_checks")
        con.commit()
    else:
        con.execute("""CREATE TABLE IF NOT EXISTS source_checks (
            e164 TEXT NOT NULL, source_id INTEGER NOT NULL REFERENCES sources(id),
            first_comment_at INTEGER, last_comment_at INTEGER,
            last_checked_at INTEGER NOT NULL,
            PRIMARY KEY(e164,source_id)) WITHOUT ROWID""")
        con.commit()
    con.execute("CREATE INDEX IF NOT EXISTS ix_source_checks_source_checked ON source_checks(source_id,last_checked_at)")
    con.commit()


def record_source_check(con, cfg, source, number, first_comment_at=None,
                        last_comment_at=None, checked_at=None):
    """Eviduje každý profil zdroje, i bez hodnocení a bez čísla v hlavní DB."""
    e164 = normalize(number)
    if not e164:
        return "invalid"
    sid = _source_id(con, source, cfg)
    checked_at = int(time.time() if checked_at is None else checked_at)
    first_comment_at = int(first_comment_at) if first_comment_at is not None else None
    last_comment_at = int(last_comment_at) if last_comment_at is not None else None
    old = con.execute(
        "SELECT first_comment_at,last_comment_at FROM source_checks WHERE e164=? AND source_id=?",
        (e164, sid),
    ).fetchone()
    if old is None:
        con.execute(
            "INSERT INTO source_checks VALUES(?,?,?,?,?)",
            (e164, sid, first_comment_at, last_comment_at, checked_at),
        )
        return "added"
    first, last = old["first_comment_at"], old["last_comment_at"]
    if first_comment_at is not None:
        first = first_comment_at if first is None else min(first, first_comment_at)
    if last_comment_at is not None:
        last = last_comment_at if last is None else max(last, last_comment_at)
    con.execute(
        "UPDATE source_checks SET first_comment_at=?,last_comment_at=?,last_checked_at=? WHERE e164=? AND source_id=?",
        (first, last, checked_at, e164, sid),
    )
    return "updated"


def _migrate_sources_table(con):
    """Převod starší tabulky sources na sloupce id a name."""
    cols = {r["name"] for r in con.execute("PRAGMA table_info(sources)")}
    if cols == {"id", "name"}:
        return
    con.commit()
    con.execute("PRAGMA foreign_keys=OFF")
    try:
        con.execute("BEGIN")
        con.execute("CREATE TABLE sources_new (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE)")
        old_col = "name" if "name" in cols else "code"
        con.execute("INSERT INTO sources_new(id,name) SELECT id," + old_col + " FROM sources")
        con.execute("DROP TABLE sources")
        con.execute("ALTER TABLE sources_new RENAME TO sources")
        con.commit()
    except Exception:
        con.rollback()
        raise
    finally:
        con.execute("PRAGMA foreign_keys=ON")

def _migrate_source_names(con):
    """Přejmenuje dříve chybně zaregistrovaný zdroj na správnou doménu."""
    con.execute(
        """UPDATE sources SET name='telefonnidatabaze.cz'
           WHERE name='callinsider.cz'
             AND NOT EXISTS (
                 SELECT 1 FROM sources WHERE name='telefonnidatabaze.cz'
             )"""
    )
    # Po převodu historického chybného názvu zachovej také samostatný Callinsider.
    con.execute("INSERT OR IGNORE INTO sources(id,name) VALUES(16,'callinsider.cz')")
    con.commit()


def _migrate_spoofing_columns(con):
    """Převede starší DB z reported_at na first_seen/last_seen."""
    cols = {r["name"] for r in con.execute("PRAGMA table_info(spoofing_reports)")}
    if "first_seen" not in cols:
        con.execute("ALTER TABLE spoofing_reports ADD COLUMN first_seen INTEGER")
    if "last_seen" not in cols:
        con.execute("ALTER TABLE spoofing_reports ADD COLUMN last_seen INTEGER")
    cols = {r["name"] for r in con.execute("PRAGMA table_info(spoofing_reports)")}
    if "reported_at" in cols:
        con.execute(
            """UPDATE spoofing_reports
               SET first_seen=COALESCE(first_seen, reported_at),
                   last_seen=COALESCE(last_seen, reported_at)
               WHERE first_seen IS NULL OR last_seen IS NULL"""
        )
    con.commit()


def _migrate_whitelist_columns(con):
    """Doplní čas posledního ověření oficiálního kontaktu bez nové tabulky."""
    cols = {r["name"] for r in con.execute("PRAGMA table_info(whitelist)")}
    if "last_verified" not in cols:
        con.execute("ALTER TABLE whitelist ADD COLUMN last_verified INTEGER")
        con.commit()


def _migrate_observation_dates(con):
    """Povolí NULL u zdrojových dat; neznámé datum se nesmí nahradit časem scrapingu."""
    columns = {row["name"]: row for row in con.execute("PRAGMA table_info(observations)")}
    if not columns or not any(
        columns.get(name) and columns[name]["notnull"]
        for name in ("first_reported", "last_reported")
    ):
        return
    con.commit()
    con.execute("PRAGMA foreign_keys=OFF")
    try:
        con.execute("BEGIN")
        con.execute("DROP TABLE IF EXISTS observations_new")
        con.execute("""
            CREATE TABLE observations_new (
                number_id INTEGER NOT NULL REFERENCES numbers(id) ON DELETE CASCADE,
                source_id INTEGER NOT NULL REFERENCES sources(id),
                verdict_id INTEGER NOT NULL REFERENCES verdicts(id),
                first_reported INTEGER,
                last_reported INTEGER,
                PRIMARY KEY(number_id,source_id)
            ) WITHOUT ROWID
        """)
        con.execute("""
            INSERT INTO observations_new
                (number_id,source_id,verdict_id,first_reported,last_reported)
            SELECT number_id,source_id,verdict_id,first_reported,last_reported
            FROM observations
        """)
        con.execute("DROP TABLE observations")
        con.execute("ALTER TABLE observations_new RENAME TO observations")
        con.execute("CREATE INDEX IF NOT EXISTS ix_observations_source ON observations(source_id)")
        con.commit()
    except Exception:
        con.rollback()
        raise
    finally:
        con.execute("PRAGMA foreign_keys=ON")


def record_official_contact(con, number, institution, source_url, context=None,
                           contact_type="unverified", now=None):
    """Uloží doložený institucionální kontakt; nikdy nemění verdict čísla."""
    e164 = normalize(number)
    institution = str(institution or "").strip()
    source_url = str(source_url or "").strip()
    if not e164 or not institution or not source_url:
        return "invalid"

    now = int(time.time() if now is None else now)
    old = con.execute(
        "SELECT id FROM official_contact_evidence WHERE e164=? AND source_url=?",
        (e164, source_url),
    ).fetchone()
    con.execute(
        """INSERT INTO official_contact_evidence
           (e164,institution,source_url,context,contact_type,first_seen,last_checked)
           VALUES(?,?,?,?,?,?,?)
           ON CONFLICT(e164,source_url) DO UPDATE SET
             institution=excluded.institution,
             context=excluded.context,
             contact_type=excluded.contact_type,
             last_checked=excluded.last_checked""",
        (e164, institution, source_url, (context or "").strip() or None,
         contact_type or "unverified", now, now),
    )
    con.commit()
    return "updated" if old else "added"


def institution_state(con, source_name):
    row = con.execute(
        """SELECT st.* FROM institution_state st
           JOIN sources s ON s.id=st.source_id WHERE s.name=?""",
        (source_name,),
    ).fetchone()
    return dict(row) if row else None


def set_institution_state(con, source_name, *, checked_at=None, success_at=None,
                          full_scan_at=None, last_item_date=None, pages_scanned=0):
    con.execute("INSERT OR IGNORE INTO sources(name) VALUES(?)", (source_name,))
    source_id = con.execute(
        "SELECT id FROM sources WHERE name=?", (source_name,)
    ).fetchone()["id"]
    old = con.execute(
        "SELECT * FROM institution_state WHERE source_id=?", (source_id,)
    ).fetchone()
    checked_at = int(time.time() if checked_at is None else checked_at)
    success_at = checked_at if success_at is None else int(success_at)
    if old is None:
        con.execute(
            """INSERT INTO institution_state
               (source_id,last_checked,last_success,last_full_scan,last_item_date,pages_scanned)
               VALUES(?,?,?,?,?,?)""",
            (source_id,checked_at,success_at,full_scan_at,last_item_date,pages_scanned),
        )
    else:
        con.execute(
            """UPDATE institution_state SET last_checked=?,last_success=?,
               last_full_scan=COALESCE(?,last_full_scan),
               last_item_date=COALESCE(?,last_item_date),pages_scanned=?
               WHERE source_id=?""",
            (checked_at,success_at,full_scan_at,last_item_date,pages_scanned,source_id),
        )
    con.commit()


def cleanup_expired_spoofing(con, now=None):
    """Ruční úklid prošlých záznamů; automaticky se zatím nespouští."""
    now = int(time.time() if now is None else now)
    cur = con.execute("DELETE FROM spoofing_reports WHERE expires_at<=?", (now,))
    con.commit()
    return cur.rowcount


def report_spoofing(con, cfg, source, number, status="suspected",
                    details=None, reported_at=None, now=None):
    """Udržuje jeden souhrnný záznam spoofingu na číslo."""
    e164 = normalize(number)
    if not e164:
        return "invalid"
    if status not in SPOOFING_STATUSES:
        raise ValueError("Neplatný stav spoofingu: %s" % status)

    now = int(time.time() if now is None else now)
    reported = int(reported_at) if reported_at is not None else now
    source_cfg = cfg.get(source, {})
    confidence = max(0, min(10, int(source_cfg.get("weight", 0))))
    validity_days = max(1, int(source_cfg.get("spoofing_days", 7)))
    expires = reported + validity_days * DAY

    old = con.execute(
        "SELECT * FROM spoofing_reports WHERE e164=?", (e164,)
    ).fetchone()

    if old is None:
        con.execute(
            """INSERT INTO spoofing_reports
               (e164,status,last_source,confidence,confidence_source,
                first_seen,last_seen,expires_at,details)
               VALUES(?,?,?,?,?,?,?,?,?)""",
            (e164, status, source, confidence, source,
             reported, reported, expires, details),
        )
        con.commit()
        return "added"

    # Později doručený starší záznam může posunout pouze první nález.
    first_seen = min(old["first_seen"] or old["last_seen"], reported)
    newer = reported >= old["last_seen"]
    last_seen = max(old["last_seen"], reported)

    # Platnost a poslední zdroj mění pouze skutečně novější nález.
    latest_source = source if newer else old["last_source"]
    latest_expiry = expires if newer else old["expires_at"]
    latest_details = details if newer and details else old["details"]

    strongest_status = (
        "confirmed" if status == "confirmed" or old["status"] == "confirmed"
        else "suspected"
    )
    if confidence > old["confidence"]:
        strongest_confidence, confidence_source = confidence, source
    else:
        strongest_confidence = old["confidence"]
        confidence_source = old["confidence_source"]

    con.execute(
        """UPDATE spoofing_reports
           SET status=?, last_source=?, confidence=?, confidence_source=?,
               first_seen=?, last_seen=?, expires_at=?, details=?
           WHERE e164=?""",
        (strongest_status, latest_source, strongest_confidence,
         confidence_source, first_seen, last_seen, latest_expiry,
         latest_details, e164),
    )
    con.commit()
    return "updated"


def active_spoofing(con, number=None, now=None):
    """Vrátí pouze platná hlášení; prošlé záznamy v databázi zůstávají."""
    now = int(time.time() if now is None else now)
    if number is not None:
        e164 = normalize(number)
        if not e164:
            return None
        return con.execute(
            "SELECT * FROM spoofing_reports WHERE e164=? AND expires_at>?",
            (e164, now),
        ).fetchone()
    return con.execute(
        "SELECT * FROM spoofing_reports WHERE expires_at>? ORDER BY last_seen DESC",
        (now,),
    ).fetchall()


def _verdict_id(con, code):
    row = con.execute("SELECT id FROM verdicts WHERE code=?", (code,)).fetchone()
    if row is None:
        raise ValueError("Neznámý verdikt: %s" % code)
    return row["id"]


def _source_id(con, source, cfg):
    """Zdroje jsou v DB pouze jako ID a název; parametry zůstávají v TOML."""
    name = str(cfg.get(source, {}).get("name", source)).strip() or source
    con.execute("INSERT OR IGNORE INTO sources(name) VALUES(?)", (name,))
    return con.execute("SELECT id FROM sources WHERE name=?", (name,)).fetchone()["id"]


def _source_cfg(cfg, source_name):
    if source_name in cfg:
        return cfg[source_name]
    for key, value in cfg.items():
        if isinstance(value, dict) and value.get("name") == source_name:
            return value
    return {}

def _effective(trust, half_life, reported, now):
    # Neznámé datum nezískává falešné stáří ani falešnou aktuálnost.
    # Do výsledku vstupuje pouze důvěryhodnost zdroje, bez časového útlumu.
    if reported is None:
        return float(trust)
    age = max(0.0, (now - reported) / DAY)
    return float(trust) * 0.5 ** (age / max(1, int(half_life)))


def recompute(con, nid, cfg, now=None):
    """Výsledný verdikt vypočítá ze všech samostatných hlášení zdrojů."""
    now = int(now or time.time())
    rows = con.execute(
        """SELECT v.code AS verdict, o.last_reported, s.name AS source_name
           FROM observations o
           JOIN sources s ON s.id=o.source_id
           JOIN verdicts v ON v.id=o.verdict_id
           WHERE o.number_id=?""",
        (nid,),
    ).fetchall()
    if not rows:
        return None

    active_official = [
        r for r in rows
        if int(_source_cfg(cfg, r["source_name"]).get("weight", 3)) >= 10
        and int(_source_cfg(cfg, r["source_name"]).get("lock_days", 0)) > 0
        and r["last_reported"] is not None
        and now < r["last_reported"] + int(_source_cfg(cfg, r["source_name"]).get("lock_days", 0)) * DAY
    ]
    used = active_official if active_official else rows

    totals = {}
    latest = None
    for r in used:
        totals[r["verdict"]] = totals.get(r["verdict"], 0.0) + _effective(
            int(_source_cfg(cfg, r["source_name"]).get("weight", 3)), int(_source_cfg(cfg, r["source_name"]).get("half_life", 365)), r["last_reported"], now
        )
        if r["last_reported"] is not None:
            latest = r["last_reported"] if latest is None else max(latest, r["last_reported"])

    verdict = max(totals, key=lambda x: (totals[x], VERDICT_PRIORITY.get(x, 0)))
    con.execute("UPDATE numbers SET verdict_id=? WHERE id=?", (_verdict_id(con, verdict), nid))
    if latest is not None:
        con.execute(
            "UPDATE numbers SET last_seen=MAX(last_seen, ?) WHERE id=?",
            (latest, nid),
        )

    return verdict


def recompute_all(con, cfg):
    now = int(time.time())
    ids = [r["id"] for r in con.execute("SELECT id FROM numbers")]
    for i, nid in enumerate(ids, 1):
        recompute(con, nid, cfg, now)
        if i % 500 == 0:
            con.commit()
    con.commit()
    return len(ids)


def add(con, cfg, source, rec, now=None):
    """Zapíše hlášení jednoho zdroje. Vrací stav operace."""
    now = int(now or time.time())
    e164 = normalize(rec.number)
    if not e164:
        return "invalid"

    verdict = ALIASES.get((rec.verdict or "").lower(), (rec.verdict or "").lower())
    if verdict not in VALID_VERDICTS:
        return "skipped"

    source_id = _source_id(con, source, cfg)
    verdict_id = _verdict_id(con, verdict)
    source_cfg = cfg.get(source, {})
    trust = int(source_cfg.get("weight", 3))
    official = trust >= 10
    reported = int(rec.reported_at) if rec.reported_at is not None else None

    number = con.execute("SELECT id FROM numbers WHERE e164=?", (e164,)).fetchone()
    if number is None:
        con.execute(
            "INSERT INTO numbers(e164,verdict_id,first_seen,last_seen) VALUES(?,?,?,?)",
            (e164, verdict_id, now, now),
        )
        nid = con.execute("SELECT id FROM numbers WHERE e164=?", (e164,)).fetchone()["id"]
        status = "added"
    else:
        nid = number["id"]
        status = "known"

    if not official:
        locked_rows = con.execute(
            "SELECT s.name, o.last_reported FROM observations o JOIN sources s ON s.id=o.source_id WHERE o.number_id=?", (nid,)
        ).fetchall()
        if any(
            int(_source_cfg(cfg, r["name"]).get("weight", 3)) >= 10
            and int(_source_cfg(cfg, r["name"]).get("lock_days", 0)) > 0
            and r["last_reported"] is not None
            and now < r["last_reported"] + int(_source_cfg(cfg, r["name"]).get("lock_days", 0)) * DAY
            for r in locked_rows
        ):
            return "locked"

    old = con.execute(
        "SELECT verdict_id,first_reported,last_reported FROM observations "
        "WHERE number_id=? AND source_id=?",
        (nid, source_id),
    ).fetchone()

    if old is None:
        con.execute(
            """INSERT INTO observations
               (number_id,source_id,verdict_id,first_reported,last_reported)
               VALUES(?,?,?,?,?)""",
            (nid, source_id, verdict_id, reported, reported),
        )
        status = "added" if status == "added" else "updated"
    else:
        old_first = old["first_reported"]
        old_last = old["last_reported"]
        first_reported = old_first
        last_reported = old_last
        if reported is not None:
            first_reported = reported if old_first is None else min(old_first, reported)
            last_reported = reported if old_last is None else max(old_last, reported)
        con.execute(
            """UPDATE observations
               SET verdict_id=?, first_reported=?, last_reported=?
               WHERE number_id=? AND source_id=?""",
            (verdict_id, first_reported, last_reported, nid, source_id),
        )
        status = "updated" if (
            old["verdict_id"] != verdict_id
            or first_reported != old_first
            or last_reported != old_last
        ) else "known"

    recompute(con, nid, cfg, now)
    con.execute("UPDATE numbers SET last_seen=? WHERE id=?", (now, nid))
    return status




def remove_source_number(con, cfg, source, number):
    """Odstraní chybné přiřazení čísla jednomu zdroji, jiné zdroje zachová."""
    e164 = normalize(number)
    if not e164:
        return "invalid"
    source_id = _source_id(con, source, cfg)
    row = con.execute("SELECT id FROM numbers WHERE e164=?", (e164,)).fetchone()
    if row is None:
        return "missing"
    nid = row["id"]
    cur = con.execute(
        "DELETE FROM observations WHERE number_id=? AND source_id=?",
        (nid, source_id),
    )
    if not cur.rowcount:
        return "missing"
    remaining = con.execute(
        "SELECT 1 FROM observations WHERE number_id=? LIMIT 1", (nid,)
    ).fetchone()
    if remaining is None:
        con.execute("DELETE FROM numbers WHERE id=?", (nid,))
        con.commit()
        return "deleted"
    recompute(con, nid, cfg)
    con.commit()
    return "detached"


def recompute_stale(con, cfg, source, days=7, now=None):
    """Přepočítá výsledné verdikty čísel se starou evidencí daného zdroje."""
    now = int(time.time() if now is None else now)
    cutoff = now - max(1, int(days)) * DAY
    source_name = str(cfg.get(source, {}).get("name", source)).strip() or source
    row = con.execute("SELECT id FROM sources WHERE name=?", (source_name,)).fetchone()
    if row is None:
        return 0
    ids = [r["id"] for r in con.execute(
        """SELECT DISTINCT n.id FROM numbers n
           JOIN observations o ON o.number_id=n.id
           WHERE o.source_id=? AND o.last_reported<? ORDER BY n.id""",
        (row["id"], cutoff),
    )]
    for index, nid in enumerate(ids, 1):
        recompute(con, nid, cfg, now)
        if index % 500 == 0:
            con.commit()
    con.commit()
    return len(ids)


def add_logged(con, cfg, source, rec, show_new=True, detail=False, show_output=True):
    """Zapíše hlášení; --detail vypíše přesný důvod nové nebo změněné evidence."""
    e164 = normalize(rec.number)
    if not e164:
        return "invalid"

    source_name = str(cfg.get(source, {}).get("name", source)).strip() or source
    before_number = con.execute(
        """SELECT v.code FROM numbers n
           JOIN verdicts v ON v.id=n.verdict_id WHERE n.e164=?""",
        (e164,),
    ).fetchone()
    before_source = con.execute(
        """SELECT v.code AS verdict,o.first_reported,o.last_reported
           FROM observations o JOIN sources s ON s.id=o.source_id
           JOIN verdicts v ON v.id=o.verdict_id
           JOIN numbers n ON n.id=o.number_id
           WHERE n.e164=? AND s.name=?""",
        (e164, source_name),
    ).fetchone()

    status = add(con, cfg, source, rec)
    after_number = con.execute(
        """SELECT v.code FROM numbers n
           JOIN verdicts v ON v.id=n.verdict_id WHERE n.e164=?""",
        (e164,),
    ).fetchone()
    after_source = con.execute(
        """SELECT v.code AS verdict,o.first_reported,o.last_reported
           FROM observations o JOIN sources s ON s.id=o.source_id
           JOIN verdicts v ON v.id=o.verdict_id
           JOIN numbers n ON n.id=o.number_id
           WHERE n.e164=? AND s.name=?""",
        (e164, source_name),
    ).fetchone()

    if detail and status in {"added", "updated"} and after_source is not None:
        number = format_number(e164)
        old_source_verdict = verdict_display_name(before_source["verdict"]) if before_source else "—"
        new_source_verdict = verdict_display_name(after_source["verdict"])
        old_total = verdict_display_name(before_number["code"]) if before_number else "—"
        new_total = verdict_display_name(after_number["code"]) if after_number else "—"

        if before_number is None:
            prefix, reason = "+nové", "nové číslo"
        elif before_source is None:
            prefix, reason = "+zdroj", "první evidence tohoto zdroje"
        elif old_source_verdict != new_source_verdict:
            prefix, reason = "~změna", "změna verdiktu zdroje"
        elif (after_source["last_reported"] or 0) > (before_source["last_reported"] or 0):
            prefix, reason = "~aktualizace", "novější datum hlášení"
        elif (after_source["first_reported"] or 0) < (before_source["first_reported"] or 0):
            prefix, reason = "~aktualizace", "doplněno starší datum hlášení"
        else:
            prefix, reason = "~aktualizace", "změna evidence"

        print("%s %s | zdroj: %s | verdikt zdroje: %s -> %s | výsledný: %s -> %s | důvod: %s" %
              (prefix, number, source_name, old_source_verdict, new_source_verdict,
               old_total, new_total, reason), flush=True)
    elif not detail and show_output:
        number = format_number(e164)
        if show_new and status == "added" and after_number is not None:
            print("+nové %s %s" % (number, verdict_display_name(after_number["code"])), flush=True)
        elif status == "updated" and before_source is not None and after_source is not None:
            if before_source["verdict"] != after_source["verdict"]:
                print("~aktu %s %s -> %s" %
                      (number, verdict_display_name(before_source["verdict"]), verdict_display_name(after_source["verdict"])),
                      flush=True)
            elif (after_source["last_reported"] or 0) > (before_source["last_reported"] or 0):
                print("~aktu %s %s" %
                      (number, verdict_display_name(after_source["verdict"])), flush=True)
    return status

def load_whitelist(con, path):
    """Načte řádky: číslo | název instituce | poznámka."""
    if not os.path.exists(path):
        return 0
    count = 0
    with open(path, encoding="utf-8") as f:
        for raw in f:
            line = raw.split("#", 1)[0].strip()
            if not line:
                continue
            parts = [x.strip() for x in line.split("|", 2)]
            number = normalize(parts[0])
            if not number:
                continue
            name = parts[1] if len(parts) > 1 and parts[1] else "Neurčená instituce"
            note = parts[2] if len(parts) > 2 else None
            con.execute(
                """INSERT INTO whitelist(e164,name,note) VALUES(?,?,?)
                   ON CONFLICT(e164) DO UPDATE SET name=excluded.name,note=excluded.note""",
                (number, name, note),
            )
            count += 1
    con.commit()
    return count


def stats(con):
    lines = []
    total = con.execute("SELECT COUNT(*) FROM numbers").fetchone()[0]
    lines.append("Telefonních čísel: %d" % total)
    for r in con.execute(
        """SELECT v.code,COUNT(*) AS n FROM numbers p
           JOIN verdicts v ON v.id=p.verdict_id GROUP BY v.code ORDER BY n DESC"""
    ):
        lines.append("  %-24s %d" % (verdict_display_name(r["code"]), r["n"]))
    lines.append("Hlášení podle zdroje:")
    for r in con.execute(
        """SELECT s.name,COUNT(*) AS n FROM observations o
           JOIN sources s ON s.id=o.source_id GROUP BY s.name ORDER BY s.name"""
    ):
        lines.append("  %-20s %d" % (r["name"], r["n"]))
    lines.append("Aktivní spoofing: %d" % len(active_spoofing(con)))
    lines.append("Celkem evidovaných spoofingů: %d" % con.execute(
        "SELECT COUNT(*) FROM spoofing_reports"
    ).fetchone()[0])
    lines.append("Whitelist: %d" % con.execute("SELECT COUNT(*) FROM whitelist").fetchone()[0])
    return "\n".join(lines)
