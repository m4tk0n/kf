-- claude/seed/migrations/002_seed_live_runner.sql
ALTER TABLE {prefix}seed_jobs ADD COLUMN search_state LONGTEXT NULL;
ALTER TABLE {prefix}seed_logs ADD COLUMN job_id BIGINT UNSIGNED NULL DEFAULT NULL;
ALTER TABLE {prefix}seed_logs ADD KEY idx_job_created (job_id, created_at);
