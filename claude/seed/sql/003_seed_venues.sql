-- claude/seed/sql/003_seed_venues.sql
-- Kluby a další místa nalezená agentem.
CREATE TABLE IF NOT EXISTS `{prefix}seed_venues` (
  `id` BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  `name` VARCHAR(255) NOT NULL,
  `name_normalized` VARCHAR(255) NOT NULL,
  `country_code` CHAR(2) CHARACTER SET ascii COLLATE ascii_bin NULL DEFAULT NULL,
  `city` VARCHAR(150) NULL DEFAULT NULL,
  `address` VARCHAR(255) NULL DEFAULT NULL,
  `postal_code` VARCHAR(20) NULL DEFAULT NULL,
  `latitude` DECIMAL(10,7) NULL DEFAULT NULL,
  `longitude` DECIMAL(10,7) NULL DEFAULT NULL,
  `website` VARCHAR(1000) NULL DEFAULT NULL,
  `facebook_url` VARCHAR(1000) NULL DEFAULT NULL,
  `confidence` DECIMAL(4,3) NULL DEFAULT NULL,
  `status` VARCHAR(20) NOT NULL DEFAULT 'pending',
  `matched_venue_id` SMALLINT UNSIGNED NULL DEFAULT NULL,
  `created_at` INT UNSIGNED NOT NULL,
  `reviewed_at` INT UNSIGNED NULL DEFAULT NULL,
  `imported_at` INT UNSIGNED NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `idx_name_normalized` (`name_normalized`),
  KEY `idx_country_city` (`country_code`, `city`),
  KEY `idx_status` (`status`),
  KEY `idx_matched_venue` (`matched_venue_id`)
) ENGINE=InnoDB DEFAULT CHARSET={charset} COLLATE={collation};
