-- claude/seed/sql/009_seed_source_links.sql
-- Konkrétní důkaz, který zdroj poskytuje k akci, kapele, místu nebo turné.
-- Každý řádek má vyplněnou právě jednu z entit event_id, band_id, venue_id, tour_id.
CREATE TABLE IF NOT EXISTS `{prefix}seed_source_links` (
  `id` BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  `source_id` BIGINT UNSIGNED NOT NULL,
  `event_id` BIGINT UNSIGNED NULL DEFAULT NULL,
  `band_id` BIGINT UNSIGNED NULL DEFAULT NULL,
  `venue_id` BIGINT UNSIGNED NULL DEFAULT NULL,
  `tour_id` BIGINT UNSIGNED NULL DEFAULT NULL,
  `field_name` VARCHAR(100) NULL DEFAULT NULL,
  `evidence` TEXT NULL,
  PRIMARY KEY (`id`),
  KEY `idx_source` (`source_id`),
  KEY `idx_event` (`event_id`),
  KEY `idx_band` (`band_id`),
  KEY `idx_venue` (`venue_id`),
  KEY `idx_tour` (`tour_id`),
  CONSTRAINT `{prefix}fk_seed_sl_source` FOREIGN KEY (`source_id`) REFERENCES `{prefix}seed_sources` (`id`) ON DELETE CASCADE,
  CONSTRAINT `{prefix}fk_seed_sl_event` FOREIGN KEY (`event_id`) REFERENCES `{prefix}seed_events` (`id`) ON DELETE CASCADE,
  CONSTRAINT `{prefix}fk_seed_sl_band` FOREIGN KEY (`band_id`) REFERENCES `{prefix}seed_bands` (`id`) ON DELETE CASCADE,
  CONSTRAINT `{prefix}fk_seed_sl_venue` FOREIGN KEY (`venue_id`) REFERENCES `{prefix}seed_venues` (`id`) ON DELETE CASCADE,
  CONSTRAINT `{prefix}fk_seed_sl_tour` FOREIGN KEY (`tour_id`) REFERENCES `{prefix}seed_tours` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET={charset} COLLATE={collation};
