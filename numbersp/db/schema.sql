PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS sources (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE IF NOT EXISTS verdicts (id INTEGER PRIMARY KEY, code TEXT NOT NULL UNIQUE);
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
