-- claude/seed/sql/004_seed_tours.sql
-- Nadřazený záznam turné; jednotlivé zastávky jsou samostatné seed_events.
CREATE TABLE IF NOT EXISTS `{prefix}seed_tours` (
  `id` BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  `name` VARCHAR(255) NOT NULL,
  `confidence` DECIMAL(4,3) NULL DEFAULT NULL,
  `status` VARCHAR(20) NOT NULL DEFAULT 'pending',
  `matched_tour_id` MEDIUMINT UNSIGNED NULL DEFAULT NULL,
  `created_at` INT UNSIGNED NOT NULL,
  `reviewed_at` INT UNSIGNED NULL DEFAULT NULL,
  `imported_at` INT UNSIGNED NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `idx_name` (`name`),
  KEY `idx_status` (`status`),
  KEY `idx_matched_tour` (`matched_tour_id`)
) ENGINE=InnoDB DEFAULT CHARSET={charset} COLLATE={collation};
