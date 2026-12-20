"""SQLite vrstva: připojení, zápis záznamů, váhy, útlum, zámek čerstvosti."""
import os
import sqlite3
import time

from normalize import normalize

BAD = ("spam", "scam", "ano")
DAY = 86400
_SCHEMA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "schema.sql")


def connect(path):
    path = os.path.expanduser(path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    con = sqlite3.connect(path, timeout=30)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA busy_timeout=30000")
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("PRAGMA synchronous=NORMAL")
    con.execute("PRAGMA foreign_keys=ON")
    with open(_SCHEMA, encoding="utf-8") as f:
        con.executescript(f.read())
    return con


class State:
    """Malé key-value úložiště (checkpointy) pro jeden zdroj."""

    def __init__(self, con, source):
        self.con, self.source = con, source

    def get(self, key, default=None):
        r = self.con.execute("SELECT value FROM source_state WHERE source=? AND key=?",
                             (self.source, key)).fetchone()
        return r["value"] if r else default

    def set(self, key, value):
        self.con.execute(
            "INSERT INTO source_state(source,key,value) VALUES(?,?,?) "
            "ON CONFLICT(source,key) DO UPDATE SET value=excluded.value",
            (self.source, key, str(value)))
        self.con.commit()


def load_whitelist(con, path):
    if not os.path.exists(path):
        return 0
    n = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.split("#", 1)[0].strip()
            e = normalize(line)
            if e:
                con.execute("INSERT OR IGNORE INTO whitelist(e164,note) VALUES(?,?)", (e, "whitelist.txt"))
                n += 1
    con.commit()
    return n


def _eff(cfg, source, last_reported, now):
    c = cfg.get(source, {})
    w = float(c.get("weight", 1))
    hl = float(c.get("half_life", 365))
    age = max(0.0, (now - last_reported) / DAY)
    return w * 0.5 ** (age / hl)


def recompute(con, cfg, nid, now=None):
    """Přepočítá verdikt čísla ze všech záznamů s útlumem podle stáří."""
    now = now or int(time.time())
    sums, last = {}, 0
    for o in con.execute("SELECT source,verdict,last_reported FROM observations WHERE number_id=?", (nid,)):
        sums[o["verdict"]] = sums.get(o["verdict"], 0.0) + _eff(cfg, o["source"], o["last_reported"], now)
        last = max(last, o["last_reported"])
    bad = {k: v for k, v in sums.items() if k in BAD}
    if not bad:
        return
    verdict = max(bad, key=bad.get)
    score, ok = sum(bad.values()), sums.get("ok", 0.0)
    con.execute(
        "UPDATE numbers SET verdict=?, score=?, ok_score=?, verdict_weight=?, conflict=?, active=?, "
        "last_reported_at=? WHERE id=?",
        (verdict, round(score, 4), round(ok, 4), round(bad[verdict], 4),
         int(ok > 0), int(score >= ok), last, nid))


def recompute_all(con, cfg):
    now = int(time.time())
    ids = [r["id"] for r in con.execute("SELECT id FROM numbers")]
    for i, nid in enumerate(ids, 1):
        recompute(con, cfg, nid, now)
        if i % 500 == 0:
            con.commit()
    con.commit()
    return len(ids)


def add(con, cfg, source, rec, now=None):
    """Zapíše jeden záznam. Vrací: added/updated/known/locked/skipped/invalid/whitelist."""
    now = now or int(time.time())
    sc = cfg[source]
    official_w = float(cfg.get("global", {}).get("official_weight", 10))
    weight = float(sc.get("weight", 1))
    official = weight >= official_w
    lock_days = float(sc.get("lock_days", 0))

    e164 = normalize(rec.number)
    if not e164:
        return "invalid"
    if con.execute("SELECT 1 FROM whitelist WHERE e164=?", (e164,)).fetchone():
        return "whitelist"

    v = rec.verdict
    dated = rec.reported_at is not None
    rep = int(rec.reported_at) if dated else now
    row = con.execute("SELECT * FROM numbers WHERE e164=?", (e164,)).fetchone()

    if row is None:
        if v not in BAD:                       # nové číslo jen s jednoznačným typem
            return "skipped"
        cur = con.execute(
            "INSERT OR IGNORE INTO numbers(e164,verdict,origin,first_seen,last_seen,last_reported_at,needs_review) "
            "VALUES(?,?,?,?,?,?,?)",
            (e164, v, source, now, now, rep, 1 if (official and rec.review) else 0))
        if cur.rowcount == 1:
            nid, status = cur.lastrowid, "added"
        else:                                  # mezitím ho založil jiný proces
            row = con.execute("SELECT * FROM numbers WHERE e164=?", (e164,)).fetchone()
    if row is not None:
        nid = row["id"]
        if row["locked_until"] and now < row["locked_until"] and not official:
            if v == "ok":                      # protihlas projde jen jako příznak
                con.execute("UPDATE numbers SET conflict=1 WHERE id=?", (nid,))
            return "locked"
        if v not in BAD and v != "ok":
            return "skipped"
        status = "known"

    obs = con.execute("SELECT * FROM observations WHERE number_id=? AND source=?", (nid, source)).fetchone()
    if obs is None:
        con.execute(
            "INSERT OR IGNORE INTO observations(number_id,source,verdict,category,score,first_reported,last_reported,cnt) "
            "VALUES(?,?,?,?,?,?,?,1)", (nid, source, v, rec.category, rec.score, rep, rep))
        if status == "known":
            status = "updated"
    elif dated and rep > obs["last_reported"]:
        con.execute(
            "UPDATE observations SET verdict=?, category=COALESCE(?,category), score=COALESCE(?,score), "
            "last_reported=?, cnt=cnt+1 WHERE number_id=? AND source=?",
            (v, rec.category, rec.score, rep, nid, source))
        status = "updated"
    elif not dated and obs["verdict"] != v:
        con.execute(
            "UPDATE observations SET verdict=?, category=COALESCE(?,category), score=COALESCE(?,score), "
            "last_reported=?, cnt=cnt+1 WHERE number_id=? AND source=?",
            (v, rec.category, rec.score, now, nid, source))
        status = "updated"
    elif dated and rep < obs["first_reported"]:
        con.execute("UPDATE observations SET first_reported=? WHERE number_id=? AND source=?", (rep, nid, source))

    con.execute("UPDATE numbers SET last_seen=? WHERE id=?", (now, nid))
    if v in BAD:
        if official and lock_days > 0:
            con.execute("UPDATE numbers SET locked_until=MAX(COALESCE(locked_until,0),?) WHERE id=?",
                        (rep + int(lock_days * DAY), nid))
        if not official and status != "added":
            con.execute("UPDATE numbers SET needs_review=0 WHERE id=?", (nid,))
    if status in ("added", "updated"):
        recompute(con, cfg, nid, now)
    return status


def stats(con):
    q = lambda sql, *a: con.execute(sql, a).fetchall()
    lines = []
    t = q("SELECT COUNT(*) c, SUM(active) a, SUM(needs_review) r, SUM(conflict) k FROM numbers")[0]
    lines.append("Čísel v DB: %d (aktivní %d, ke kontrole %d, s konfliktem %d)" %
                 (t["c"], t["a"] or 0, t["r"] or 0, t["k"] or 0))
    for r in q("SELECT verdict, COUNT(*) c FROM numbers GROUP BY verdict ORDER BY c DESC"):
        lines.append("  %-5s %d" % (r["verdict"], r["c"]))
    lines.append("Podle zdroje (založilo / záznamů):")
    origin = {r["origin"]: r["c"] for r in q("SELECT origin, COUNT(*) c FROM numbers GROUP BY origin")}
    obsn = {r["source"]: r["c"] for r in q("SELECT source, COUNT(*) c FROM observations GROUP BY source")}
    for s in sorted(set(origin) | set(obsn)):
        lines.append("  %-18s %6d / %d" % (s, origin.get(s, 0), obsn.get(s, 0)))
    lines.append("Poslední běhy:")
    for r in q("SELECT * FROM runs ORDER BY id DESC LIMIT 8"):
        when = time.strftime("%d.%m. %H:%M", time.localtime(r["started"]))
        lines.append("  %s %-16s zkontrolováno %d, nových %d, aktualizováno %d, beze změny %d, zámek %d%s" % (
            when, r["source"], r["checked"] or 0, r["added"] or 0, r["updated"] or 0,
            r["known"] or 0, r["locked"] or 0, ("  [" + r["note"] + "]") if r["note"] else ""))
    return "\n".join(lines)
