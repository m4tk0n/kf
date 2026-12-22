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
 (14,'GitHub veřejné seznamy'),
 (15,'nevolejte.cz');
CREATE TABLE IF NOT EXISTS verdicts (id INTEGER PRIMARY KEY, code TEXT NOT NULL UNIQUE);
-- Kódy verdiktů se při inicializaci načítají z lib/vocabulary.py.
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
 first_reported INTEGER, last_reported INTEGER,
 PRIMARY KEY(number_id,source_id)
) WITHOUT ROWID;
CREATE INDEX IF NOT EXISTS ix_observations_source ON observations(source_id);
CREATE TABLE IF NOT EXISTS whitelist (
 e164 TEXT PRIMARY KEY, name TEXT NOT NULL, note TEXT,
 last_verified INTEGER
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


-- Pouze stav kontrol institucí; neukládá se obsah článků ani upozornění.
CREATE TABLE IF NOT EXISTS institution_state (
 source_id INTEGER PRIMARY KEY REFERENCES sources(id) ON DELETE CASCADE,
 last_checked INTEGER,
 last_success INTEGER,
 last_full_scan INTEGER,
 last_item_date INTEGER,
 pages_scanned INTEGER NOT NULL DEFAULT 0
);

-- Evidence zveřejněných institucionálních kontaktů. Není to verdikt bezpečnosti.
-- Jeden kontakt může mít více nezávislých oficiálních URL.
CREATE TABLE IF NOT EXISTS official_contact_evidence (
 id INTEGER PRIMARY KEY,
 e164 TEXT NOT NULL,
 institution TEXT NOT NULL,
 source_url TEXT NOT NULL,
 context TEXT,
 contact_type TEXT NOT NULL DEFAULT 'unverified',
 first_seen INTEGER NOT NULL,
 last_checked INTEGER NOT NULL,
 UNIQUE(e164, source_url)
);
CREATE INDEX IF NOT EXISTS ix_official_contact_e164
 ON official_contact_evidence(e164);

-- Whitelist zůstává záměrně prázdný: vloží se pouze telefonní čísla
-- ověřená na oficiálním webu příslušné instituce.

-- Evidence kontroly zdroje nezávislá na hodnocení.
CREATE TABLE IF NOT EXISTS source_checks (number_id INTEGER NOT NULL REFERENCES numbers(id) ON DELETE CASCADE, source_id INTEGER NOT NULL REFERENCES sources(id), first_comment_at INTEGER, last_comment_at INTEGER, last_checked_at INTEGER NOT NULL, PRIMARY KEY(number_id,source_id)) WITHOUT ROWID;
CREATE INDEX IF NOT EXISTS ix_source_checks_source_checked ON source_checks(source_id,last_checked_at);
