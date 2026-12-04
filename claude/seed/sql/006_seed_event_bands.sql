-- claude/seed/sql/006_seed_event_bands.sql
-- Účinkující na akci; jedna akce může mít libovolný počet kapel.
CREATE TABLE IF NOT EXISTS `{prefix}seed_event_bands` (
  `event_id` BIGINT UNSIGNED NOT NULL,
  `band_id` BIGINT UNSIGNED NOT NULL,
  `role` VARCHAR(30) NOT NULL DEFAULT 'unknown',
  `sort_order` SMALLINT UNSIGNED NOT NULL DEFAULT 0,
  `time_play` TIME NULL DEFAULT NULL,
  PRIMARY KEY (`event_id`, `band_id`),
  KEY `idx_band` (`band_id`),
  CONSTRAINT `{prefix}fk_seed_eb_event` FOREIGN KEY (`event_id`) REFERENCES `{prefix}seed_events` (`id`) ON DELETE CASCADE,
  CONSTRAINT `{prefix}fk_seed_eb_band` FOREIGN KEY (`band_id`) REFERENCES `{prefix}seed_bands` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET={charset} COLLATE={collation};
