-- NUMBERSP – normalizované SQLite schéma nové databáze.
-- Textové názvy zdrojů a verdiktů se ukládají pouze v číselnících.

PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS sources (
  id INTEGER PRIMARY KEY,
  code TEXT NOT NULL UNIQUE,
  trust INTEGER NOT NULL CHECK (trust BETWEEN 0 AND 10),
  is_official INTEGER NOT NULL DEFAULT 0 CHECK (is_official IN (0,1)),
  lock_days INTEGER NOT NULL DEFAULT 0 CHECK (lock_days >= 0),
  enabled INTEGER NOT NULL DEFAULT 1 CHECK (enabled IN (0,1))
);

CREATE TABLE IF NOT EXISTS verdicts (
  id INTEGER PRIMARY KEY,
  code TEXT NOT NULL UNIQUE
);

-- Číselník se stabilními ID; aplikace má pracovat s ID, ne s texty.
INSERT OR IGNORE INTO sources (id, code, trust, is_official, lock_days, enabled) VALUES
  (1, 'policie', 10, 1, 30, 1),
  (2, 'banka', 10, 1, 30, 1),
  (3, 'kdovolal', 3, 0, 0, 1),
  (4, 'kdomivolal', 3, 0, 0, 1),
  (5, 'muzutozvednout', 3, 0, 0, 1),
  (6, 'rss_police', 10, 1, 30, 0),
  (7, 'rss_banky', 10, 1, 30, 0);

INSERT OR IGNORE INTO verdicts (id, code) VALUES
  (1, 'scam'),
  (2, 'spam'),
  (3, 'safe'),
  (4, 'unknown');

CREATE TABLE IF NOT EXISTS numbers (
  id INTEGER PRIMARY KEY,
  e164 TEXT NOT NULL UNIQUE,
  verdict_id INTEGER REFERENCES verdicts(id),
  score REAL NOT NULL DEFAULT 0,
  ok_score REAL NOT NULL DEFAULT 0,
  verdict_weight REAL NOT NULL DEFAULT 0,
  first_seen INTEGER NOT NULL,
  last_seen INTEGER NOT NULL,
  last_reported_at INTEGER,
  conflict INTEGER NOT NULL DEFAULT 0 CHECK (conflict IN (0,1)),
  active INTEGER NOT NULL DEFAULT 1 CHECK (active IN (0,1)),
  needs_review INTEGER NOT NULL DEFAULT 0 CHECK (needs_review IN (0,1))
);

CREATE INDEX IF NOT EXISTS ix_numbers_verdict
  ON numbers(verdict_id, active);
CREATE INDEX IF NOT EXISTS ix_numbers_reported
  ON numbers(last_reported_at);

-- Jeden aktuální/historicky průběžně aktualizovaný důkaz daného zdroje
-- pro konkrétní číslo. Různé zdroje mají vždy samostatné řádky.
CREATE TABLE IF NOT EXISTS observations (
  number_id INTEGER NOT NULL REFERENCES numbers(id) ON DELETE CASCADE,
  source_id INTEGER NOT NULL REFERENCES sources(id),
  verdict_id INTEGER NOT NULL REFERENCES verdicts(id),
  published_at INTEGER,
  source_updated_at INTEGER,
  first_reported INTEGER NOT NULL,
  last_reported INTEGER NOT NULL,
  last_checked_at INTEGER,
  valid_until INTEGER,
  cnt INTEGER NOT NULL DEFAULT 1 CHECK (cnt > 0),
  PRIMARY KEY (number_id, source_id)
) WITHOUT ROWID;

CREATE INDEX IF NOT EXISTS ix_observations_source_validity
  ON observations(source_id, valid_until);
CREATE INDEX IF NOT EXISTS ix_observations_verdict
  ON observations(verdict_id, number_id);

CREATE TABLE IF NOT EXISTS source_state (
  source_id INTEGER NOT NULL REFERENCES sources(id) ON DELETE CASCADE,
  key TEXT NOT NULL,
  value TEXT,
  PRIMARY KEY (source_id, key)
) WITHOUT ROWID;

CREATE TABLE IF NOT EXISTS runs (
  id INTEGER PRIMARY KEY,
  source_id INTEGER NOT NULL REFERENCES sources(id),
  started INTEGER NOT NULL,
  finished INTEGER,
  checked INTEGER NOT NULL DEFAULT 0,
  added INTEGER NOT NULL DEFAULT 0,
  updated INTEGER NOT NULL DEFAULT 0,
  known INTEGER NOT NULL DEFAULT 0,
  locked INTEGER NOT NULL DEFAULT 0,
  skipped INTEGER NOT NULL DEFAULT 0,
  invalid INTEGER NOT NULL DEFAULT 0,
  note TEXT
);

CREATE INDEX IF NOT EXISTS ix_runs_source_started
  ON runs(source_id, started);

CREATE TABLE IF NOT EXISTS whitelist (
  e164 TEXT PRIMARY KEY,
  note TEXT
) WITHOUT ROWID;
