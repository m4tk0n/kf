#!/usr/bin/env python3
"""Jednorázový úklid fronty: odstraní NESTAŽENÉ URL (pending, 0 pokusů, nikdy
dokončené), které se do fronty dostaly hromadně ze sitemap.

Nemaže: tabulku phones, votes, source_records, stažené/přeskočené/chybné položky
ani žádná telefonní čísla. Odkazy se při běhu znovu objeví z odkazů na stránkách.

  python3 cleanup_queue.py --source kdovolal          # jen spočítá (nic nemění)
  python3 cleanup_queue.py --source kdovolal --yes    # smaže po dávkách
Zastav před tím všechny session daného zdroje.
"""
import argparse, sqlite3, time
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--db", default="~/numbersp/numbers.db")
ap.add_argument("--source", required=True)
ap.add_argument("--yes", action="store_true")
ap.add_argument("--batch", type=int, default=50000)
a = ap.parse_args()

db = sqlite3.connect(str(Path(a.db).expanduser()), timeout=60, isolation_level=None)
db.execute("PRAGMA busy_timeout=60000")
WHERE = "source=? AND status='pending' AND attempts=0 AND finished_at='' AND url LIKE '%/detail/%'"
OVERFLOW_WHERE = "source=? AND url LIKE '%/detail/%'"
total = db.execute(f"SELECT COUNT(*) FROM scrape_queue WHERE {WHERE}", (a.source,)).fetchone()[0]
overflow_total = 0
has_overflow = db.execute(
    "SELECT 1 FROM sqlite_master WHERE type='table' AND name='scrape_discovery_overflow'"
).fetchone()
if has_overflow:
    overflow_total = db.execute(
        f"SELECT COUNT(*) FROM scrape_discovery_overflow WHERE {OVERFLOW_WHERE}",
        (a.source,),
    ).fetchone()[0]
keep = db.execute("SELECT status,COUNT(*) FROM scrape_queue WHERE source=? GROUP BY 1", (a.source,)).fetchall()
print(f"Zdroj {a.source}: ke smazání (nestažené detailní URL) {total + overflow_total}; "
      f"aktivní: {total}, odložené: {overflow_total}; stavy ve frontě: {keep}")
if not a.yes:
    print("Nic jsem nezměnil. Pro smazání přidej --yes."); raise SystemExit
done, t = 0, time.time()
while True:
    db.execute("BEGIN IMMEDIATE")
    n = db.execute(f"DELETE FROM scrape_queue WHERE id IN (SELECT id FROM scrape_queue WHERE {WHERE} LIMIT ?)",
                   (a.source, a.batch)).rowcount
    db.execute("COMMIT")
    done += n
    print(f"aktivní fronta: smazáno {done}/{total} ({time.time()-t:.0f} s)", flush=True)
    if n == 0: break

overflow_done = 0
if has_overflow:
    while True:
        db.execute("BEGIN IMMEDIATE")
        n = db.execute(
            f"DELETE FROM scrape_discovery_overflow WHERE id IN "
            f"(SELECT id FROM scrape_discovery_overflow WHERE {OVERFLOW_WHERE} LIMIT ?)",
            (a.source, a.batch),
        ).rowcount
        db.execute("COMMIT")
        overflow_done += n
        print(f"odložené odkazy: smazáno {overflow_done}/{overflow_total} "
              f"({time.time()-t:.0f} s)", flush=True)
        if n == 0:
            break

db.execute("PRAGMA wal_checkpoint(TRUNCATE)")
print("Hotovo. Soubor DB se nezmenší sám; volitelně: sqlite3 numbers.db VACUUM (potřebuje volné místo ~ velikost DB).")
