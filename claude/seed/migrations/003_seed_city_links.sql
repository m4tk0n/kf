-- Link seed proposals to the shared production city catalogue.
-- The city itself is created/reused by seed_live_city() only after source verification.
ALTER TABLE {prefix}seed_venues
  ADD COLUMN city_id SMALLINT UNSIGNED NULL DEFAULT NULL AFTER country_code,
  ADD KEY idx_city_id (city_id),
  ADD CONSTRAINT fk_seed_venues_city FOREIGN KEY (city_id) REFERENCES {prefix}cities (id) ON DELETE SET NULL;

ALTER TABLE {prefix}seed_events
  ADD COLUMN city_id SMALLINT UNSIGNED NULL DEFAULT NULL AFTER country_code,
  ADD KEY idx_city_id (city_id),
  ADD CONSTRAINT fk_seed_events_city FOREIGN KEY (city_id) REFERENCES {prefix}cities (id) ON DELETE SET NULL;
