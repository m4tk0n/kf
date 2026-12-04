-- claude/seed/sql/008_seed_sources.sql
-- Internetové stránky a další zdroje, ze kterých agent čerpá.
CREATE TABLE IF NOT EXISTS `{prefix}seed_sources` (
  `id` BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  `job_id` BIGINT UNSIGNED NULL DEFAULT NULL,
  `url` VARCHAR(2048) NOT NULL,
  `url_hash` CHAR(64) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `domain` VARCHAR(255) NOT NULL,
  `title` VARCHAR(500) NULL DEFAULT NULL,
  `source_type` VARCHAR(30) NOT NULL DEFAULT 'other',
  `published_at` DATETIME NULL DEFAULT NULL,
  `accessed_at` INT UNSIGNED NOT NULL,
  `http_status` SMALLINT UNSIGNED NULL DEFAULT NULL,
  `content_hash` CHAR(64) CHARACTER SET ascii COLLATE ascii_bin NULL DEFAULT NULL,
  `page_excerpt` TEXT NULL,
  `reliability` DECIMAL(4,3) NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uq_job_url_hash` (`job_id`, `url_hash`),
  KEY `idx_domain` (`domain`),
  KEY `idx_source_type` (`source_type`),
  KEY `idx_accessed` (`accessed_at`),
  CONSTRAINT `{prefix}fk_seed_sources_job` FOREIGN KEY (`job_id`) REFERENCES `{prefix}seed_jobs` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET={charset} COLLATE={collation};
