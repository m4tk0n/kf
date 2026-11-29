-- claude/seed/sql/002_seed_bands.sql
-- Kapely nalezené agentem; žánr zůstává jednoduchý text pro ruční opravu při schválení.
CREATE TABLE IF NOT EXISTS `{prefix}seed_bands` (
  `id` BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  `name` VARCHAR(255) NOT NULL,
  `name_normalized` VARCHAR(255) NOT NULL,
  `country_code` CHAR(2) CHARACTER SET ascii COLLATE ascii_bin NULL DEFAULT NULL,
  `city` VARCHAR(150) NULL DEFAULT NULL,
  `genre` VARCHAR(255) NULL DEFAULT NULL,
  `description` TEXT NULL,
  `website` VARCHAR(1000) NULL DEFAULT NULL,
  `facebook_url` VARCHAR(1000) NULL DEFAULT NULL,
  `bandzone_url` VARCHAR(1000) NULL DEFAULT NULL,
  `confidence` DECIMAL(4,3) NULL DEFAULT NULL,
  `status` VARCHAR(20) NOT NULL DEFAULT 'pending',
  `matched_band_id` MEDIUMINT UNSIGNED NULL DEFAULT NULL,
  `created_at` INT UNSIGNED NOT NULL,
  `reviewed_at` INT UNSIGNED NULL DEFAULT NULL,
  `imported_at` INT UNSIGNED NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `idx_name_normalized` (`name_normalized`),
  KEY `idx_country_city` (`country_code`, `city`),
  KEY `idx_status` (`status`),
  KEY `idx_matched_band` (`matched_band_id`)
) ENGINE=InnoDB DEFAULT CHARSET={charset} COLLATE={collation};
