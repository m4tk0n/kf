-- Store the selected genre by its stable numeric ID, referencing the shared catalogue.
ALTER TABLE {prefix}seed_bands
  ADD COLUMN genre_id SMALLINT UNSIGNED NULL DEFAULT NULL AFTER country_code,
  ADD KEY idx_genre_id (genre_id),
  ADD CONSTRAINT fk_seed_bands_genre FOREIGN KEY (genre_id) REFERENCES {prefix}genres (id) ON DELETE SET NULL;
