PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS sources (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE IF NOT EXISTS verdicts (id INTEGER PRIMARY KEY, code TEXT NOT NULL UNIQUE);
INSERT OR IGNORE INTO verdicts(id,code) VALUES(1,'scam'),(2,'spam'),(3,'safe');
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

 
-- Pevné číselníky: textové kódy jsou uloženy pouze jednou.
CREATE TABLE IF NOT EXISTS spoofing_statuses (
 id INTEGER PRIMARY KEY,
 code TEXT NOT NULL UNIQUE
);
INSERT OR IGNORE INTO spoofing_statuses(id,code)
 VALUES(1,'suspected'),(2,'confirmed');

CREATE TABLE IF NOT EXISTS number_types (
 id INTEGER PRIMARY KEY,
 code TEXT NOT NULL UNIQUE
);
INSERT OR IGNORE INTO number_types(id,code)
 VALUES
 (1,'mobile'),
 (2,'landline'),
 (3,'toll_free'),
 (4,'premium'),
 (5,'voip'),
 (6,'short_code'),
 (7,'unknown');

CREATE TABLE IF NOT EXISTS institution_types (
 id INTEGER PRIMARY KEY,
 code TEXT NOT NULL UNIQUE
);
INSERT OR IGNORE INTO institution_types(id,code)
 VALUES
 (1,'police'),
 (2,'bank'),
 (3,'operator'),
 (4,'government'),
 (5,'security'),
 (6,'other');

CREATE TABLE IF NOT EXISTS evidence_types (
 id INTEGER PRIMARY KEY,
 code TEXT NOT NULL UNIQUE
);
INSERT OR IGNORE INTO evidence_types(id,code)
 VALUES
 (1,'community_report'),
 (2,'official_warning'),
 (3,'automated_check'),
 (4,'community_rating'),
 (5,'verified_information');
