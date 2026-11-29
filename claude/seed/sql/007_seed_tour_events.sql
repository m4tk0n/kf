-- claude/seed/sql/007_seed_tour_events.sql
-- Propojení samostatných akcí (zastávek) s nadřazeným turné.
CREATE TABLE IF NOT EXISTS `{prefix}seed_tour_events` (
  `tour_id` BIGINT UNSIGNED NOT NULL,
  `event_id` BIGINT UNSIGNED NOT NULL,
  PRIMARY KEY (`tour_id`, `event_id`),
  KEY `idx_event` (`event_id`),
  CONSTRAINT `{prefix}fk_seed_te_tour` FOREIGN KEY (`tour_id`) REFERENCES `{prefix}seed_tours` (`id`) ON DELETE CASCADE,
  CONSTRAINT `{prefix}fk_seed_te_event` FOREIGN KEY (`event_id`) REFERENCES `{prefix}seed_events` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET={charset} COLLATE={collation};
