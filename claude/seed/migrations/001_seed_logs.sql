-- claude/seed/migrations/001_seed_logs.sql
-- Logy externího AI workeru; oddělené od bezpečnostního logu aplikace.
CREATE TABLE IF NOT EXISTS \`{prefix}seed_logs\` (
  \`id\` BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  \`level\` VARCHAR(12) NOT NULL DEFAULT 'info',
  \`message\` TEXT NOT NULL,
  \`created_at\` INT UNSIGNED NOT NULL,
  PRIMARY KEY (\`id\`),
  KEY \`idx_created\` (\`created_at\`),
  KEY \`idx_level_created\` (\`level\`, \`created_at\`)
) ENGINE=InnoDB DEFAULT CHARSET={charset} COLLATE={collation};
