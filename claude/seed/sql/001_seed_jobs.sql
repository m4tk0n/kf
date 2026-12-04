-- claude/seed/sql/001_seed_jobs.sql
-- Zadání a průběh samostatného internetového dohledávání.
CREATE TABLE IF NOT EXISTS `{prefix}seed_jobs` (
  `id` BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  `band_name` VARCHAR(255) NOT NULL,
  `year_from` SMALLINT UNSIGNED NOT NULL,
  `year_to` SMALLINT UNSIGNED NOT NULL,
  `country_code` CHAR(2) CHARACTER SET ascii COLLATE ascii_bin NULL DEFAULT NULL,
  `status` VARCHAR(20) NOT NULL DEFAULT 'queued',
  `search_iterations` INT UNSIGNED NOT NULL DEFAULT 0,
  `pages_visited` INT UNSIGNED NOT NULL DEFAULT 0,
  `events_found` INT UNSIGNED NOT NULL DEFAULT 0,
  `events_verified` INT UNSIGNED NOT NULL DEFAULT 0,
  `error_message` TEXT NULL,
  `created_at` INT UNSIGNED NOT NULL,
  `started_at` INT UNSIGNED NULL DEFAULT NULL,
  `finished_at` INT UNSIGNED NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `idx_status_created` (`status`, `created_at`),
  KEY `idx_band_years` (`band_name`, `year_from`, `year_to`)
) ENGINE=InnoDB DEFAULT CHARSET={charset} COLLATE={collation};
