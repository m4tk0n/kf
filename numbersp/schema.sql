CREATE TABLE IF NOT EXISTS numbers(
  id INTEGER PRIMARY KEY,
  e164 TEXT NOT NULL UNIQUE,
  verdict TEXT NOT NULL CHECK(verdict IN ('spam','scam','ano')),
  score REAL NOT NULL DEFAULT 0,          -- součet efektivních vah záznamů pro spam/scam
  ok_score REAL NOT NULL DEFAULT 0,       -- součet efektivních vah protihlasů (ok)
  verdict_weight REAL NOT NULL DEFAULT 0, -- efektivní váha vítězného verdiktu
  origin TEXT NOT NULL,                   -- zdroj, který číslo založil
  first_seen INTEGER NOT NULL,            -- epoch UTC
  last_seen INTEGER NOT NULL,
  last_reported_at INTEGER,               -- nejnovější hlášení u kteréhokoli zdroje
  locked_until INTEGER,                   -- do kdy nic nepřidávají zdroje s nižší vahou
  conflict INTEGER NOT NULL DEFAULT 0,
  active INTEGER NOT NULL DEFAULT 1,
  needs_review INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX IF NOT EXISTS ix_numbers_verdict ON numbers(verdict, active);
CREATE INDEX IF NOT EXISTS ix_numbers_reported ON numbers(last_reported_at);

CREATE TABLE IF NOT EXISTS observations(
  number_id INTEGER NOT NULL REFERENCES numbers(id) ON DELETE CASCADE,
  source TEXT NOT NULL,
  verdict TEXT NOT NULL,                  -- spam/scam/ano/ok
  category TEXT,
  score REAL,
  first_reported INTEGER NOT NULL,
  last_reported INTEGER NOT NULL,
  cnt INTEGER NOT NULL DEFAULT 1,
  PRIMARY KEY(number_id, source)
);

CREATE TABLE IF NOT EXISTS source_state(
  source TEXT NOT NULL,
  key TEXT NOT NULL,
  value TEXT,
  PRIMARY KEY(source, key)
);

CREATE TABLE IF NOT EXISTS runs(
  id INTEGER PRIMARY KEY,
  source TEXT NOT NULL,
  started INTEGER NOT NULL,
  finished INTEGER,
  checked INTEGER DEFAULT 0,
  added INTEGER DEFAULT 0,
  updated INTEGER DEFAULT 0,
  known INTEGER DEFAULT 0,
  locked INTEGER DEFAULT 0,
  skipped INTEGER DEFAULT 0,
  invalid INTEGER DEFAULT 0,
  note TEXT
);

CREATE TABLE IF NOT EXISTS whitelist(
  e164 TEXT PRIMARY KEY,
  note TEXT
);
