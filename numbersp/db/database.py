"""Minimalistická SQLite vrstva NUMBERSP."""
import os
import sqlite3
import time

from lib.normalize import format_number, normalize

DAY = 86400
VALID_VERDICTS = {"scam", "spam", "safe", "telemarketing", "debt_collection", "survey", "robocall", "unknown"}
ALIASES = {"ano": "spam", "ok": "safe"}
SPOOFING_STATUSES = {"suspected", "confirmed"}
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
    _migrate_sources_table(con)
    _migrate_spoofing_columns(con)
    _migrate_whitelist_columns(con)
    return con


class State:
    """Dočasný stav parseru v paměti; do databáze se neukládá."""

    def __init__(self, con=None, source=None):
        self.data = {}

    def get(self, key, default=None):
        return self.data.get(key, default)

    def set(self, key, value):
        self.data[key] = str(value)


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
        and now < r["last_reported"] + int(_source_cfg(cfg, r["source_name"]).get("lock_days", 0)) * DAY
    ]
    used = active_official if active_official else rows

    totals = {}
    latest = 0
    for r in used:
        totals[r["verdict"]] = totals.get(r["verdict"], 0.0) + _effective(
            int(_source_cfg(cfg, r["source_name"]).get("weight", 3)), int(_source_cfg(cfg, r["source_name"]).get("half_life", 365)), r["last_reported"], now
        )
        latest = max(latest, r["last_reported"])

    priority = {"scam": 8, "spam": 7, "robocall": 6, "telemarketing": 5, "debt_collection": 4, "survey": 3, "safe": 2, "unknown": 1}
    verdict = max(totals, key=lambda x: (totals[x], priority.get(x, 0)))
    con.execute(
        "UPDATE numbers SET verdict_id=?, last_seen=MAX(last_seen, ?) WHERE id=?",
        (_verdict_id(con, verdict), latest, nid),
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
    reported = int(rec.reported_at) if rec.reported_at is not None else now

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
    elif rec.reported_at is None or reported >= old["last_reported"]:
        con.execute(
            """UPDATE observations
               SET verdict_id=?, first_reported=MIN(first_reported, ?),
                   last_reported=MAX(last_reported, ?)
               WHERE number_id=? AND source_id=?""",
            (verdict_id, reported, reported, nid, source_id),
        )
        status = "updated" if old["verdict_id"] != verdict_id or reported > old["last_reported"] else "known"
    elif reported < old["first_reported"]:
        con.execute(
            "UPDATE observations SET first_reported=? WHERE number_id=? AND source_id=?",
            (reported, nid, source_id),
        )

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


def add_logged(con, cfg, source, rec):
    """Zapíše hlášení a vypíše konkrétní změnu evidence."""
    e164 = normalize(rec.number)
    if not e164:
        return "invalid"

    before = con.execute(
        """SELECT n.id, v.code FROM numbers n
           JOIN verdicts v ON v.id=n.verdict_id WHERE n.e164=?""",
        (e164,),
    ).fetchone()
    source_id = _source_id(con, source, cfg) if before is not None else None
    old_observation = None
    if before is not None:
        old_observation = con.execute(
            """SELECT v.code AS verdict, o.first_reported, o.last_reported
               FROM observations o JOIN verdicts v ON v.id=o.verdict_id
               WHERE o.number_id=? AND o.source_id=?""",
            (before["id"], source_id),
        ).fetchone()

    status = add(con, cfg, source, rec)
    after = con.execute(
        """SELECT n.id, v.code FROM numbers n
           JOIN verdicts v ON v.id=n.verdict_id WHERE n.e164=?""",
        (e164,),
    ).fetchone()

    if status == "added" and after is not None:
        print("+ NOVÉ ČÍSLO %s | výsledný verdikt: %s" %
              (format_number(e164), after["code"]), flush=True)
    elif status == "updated" and after is not None:
        current_observation = con.execute(
            """SELECT v.code AS verdict, o.first_reported, o.last_reported
               FROM observations o JOIN verdicts v ON v.id=o.verdict_id
               WHERE o.number_id=? AND o.source_id=?""",
            (after["id"], _source_id(con, source, cfg)),
        ).fetchone()
        if old_observation is None:
            detail = "nové hlášení tohoto zdroje"
        else:
            old_verdict = old_observation["verdict"]
            new_verdict = current_observation["verdict"]
            old_time = old_observation["last_reported"]
            new_time = current_observation["last_reported"]
            old_stamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(old_time))
            new_stamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(new_time))
            detail = "verdikt zdroje %s -> %s | čas evidence %s -> %s" % (
                old_verdict, new_verdict, old_stamp, new_stamp)
        print("~ AKTUALIZACE EVIDENCE %s | %s | výsledný verdikt: %s" %
              (format_number(e164), detail, after["code"]), flush=True)

    if before is not None and after is not None and before["code"] != after["code"]:
        print("- ZMĚNA VÝSLEDNÉHO VERDIKTU %s: %s -> %s" %
              (format_number(e164), before["code"], after["code"]), flush=True)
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
        lines.append("  %-6s %d" % (r["code"], r["n"]))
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
