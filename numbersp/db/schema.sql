PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS sources (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
-- Výchozí registr zdrojů. Názvy odpovídají config/sources.toml.
-- Konfigurace sběru (váha, interval, URL atd.) zůstává výhradně v TOML.
INSERT OR IGNORE INTO sources(id,name) VALUES
 (1,'kdovolal.cz'),
 (2,'kdomivolal.cz'),
 (3,'telefonnidatabaze.cz'),
 (4,'muzutozvednout.cz'),
 (5,'vyhledatcislo.cz'),
 (6,'tellows.cz'),
 (7,'zmeskane.cz'),
 (8,'neznamicislo.cz'),
 (9,'Policie ČR'),
 (10,'NÚKIB'),
 (11,'ČOI'),
 (12,'Banky'),
 (13,'Operátoři'),
 (14,'GitHub veřejné seznamy');
CREATE TABLE IF NOT EXISTS verdicts (id INTEGER PRIMARY KEY, code TEXT NOT NULL UNIQUE);
-- Povolené výsledné klasifikace telefonních čísel.
INSERT OR IGNORE INTO verdicts(id,code) VALUES
 (1,'scam'),
 (2,'spam'),
 (3,'safe'),
 (4,'telemarketing'),
 (5,'debt_collection'),
 (6,'survey'),
 (7,'robocall'),
 (8,'unknown');
CREATE TABLE IF NOT EXISTS numbers (
 id INTEGER PRIMARY KEY, e164 TEXT NOT NULL UNIQUE,
 verdict_id INTEGER NOT NULL REFERENCES verdicts(id),
 first_seen INTEGER NOT NULL, last_seen INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS ix_numbers_verdict ON numbers(verdict_id);
CREATE TABLE IF NOT EXISTS observations (
 number_id INTEGER NOT NULL REFERENCES numbers(id) ON DELETE CASCADE,
 source_id INTEGER NOT NULL REFERENCES sources(id),
 verdict_id INTEGER NOT NULL REFERENCES verdicts(id),
 first_reported INTEGER NOT NULL, last_reported INTEGER NOT NULL,
 PRIMARY KEY(number_id,source_id)
) WITHOUT ROWID;
CREATE INDEX IF NOT EXISTS ix_observations_source ON observations(source_id);
CREATE TABLE IF NOT EXISTS whitelist (
 e164 TEXT PRIMARY KEY, name TEXT NOT NULL, note TEXT
) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS spoofing_reports (
 e164 TEXT PRIMARY KEY,
 status TEXT NOT NULL CHECK(status IN ('suspected','confirmed')),
 last_source TEXT NOT NULL,
 confidence INTEGER NOT NULL DEFAULT 0 CHECK(confidence BETWEEN 0 AND 10),
 confidence_source TEXT NOT NULL,
 first_seen INTEGER NOT NULL, last_seen INTEGER NOT NULL,
 expires_at INTEGER NOT NULL, details TEXT
) WITHOUT ROWID;
CREATE INDEX IF NOT EXISTS ix_spoofing_expires ON spoofing_reports(expires_at);

-- Whitelist zůstává záměrně prázdný: vloží se pouze telefonní čísla
-- ověřená na oficiálním webu příslušné instituce.


-- Oficiální upozornění a články institucí. Jeden záznam na URL a instituci.
CREATE TABLE IF NOT EXISTS institution_updates (
 id INTEGER PRIMARY KEY,
 source_id INTEGER NOT NULL REFERENCES sources(id),
 url TEXT NOT NULL,
 title TEXT NOT NULL,
 published_at INTEGER,
 fetched_at INTEGER NOT NULL,
 content TEXT NOT NULL,
 content_hash TEXT NOT NULL,
 first_seen INTEGER NOT NULL,
 revision_count INTEGER NOT NULL DEFAULT 1,
 UNIQUE(source_id,url)
);
CREATE INDEX IF NOT EXISTS ix_institution_updates_date
 ON institution_updates(source_id,published_at DESC);

-- Trvalý stav kontrol; aktualizuje se až po úspěšném dokončení sběru.
CREATE TABLE IF NOT EXISTS institution_state (
 source_id INTEGER PRIMARY KEY REFERENCES sources(id),
 last_checked INTEGER,
 last_success INTEGER,
 last_full_scan INTEGER,
 last_item_date INTEGER,
 pages_scanned INTEGER NOT NULL DEFAULT 0
);
