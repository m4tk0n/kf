-- claude/seed/migrations/003_seed_identity_verification.sql
-- Normalizované webové domény a explicitní stav ověření oficiálních profilů.
-- Původní URL zůstávají zachované; NULL/UNVERIFIED nikdy neznamená potvrzenou identitu.

ALTER TABLE {prefix}seed_bands ADD COLUMN website_domain VARCHAR(255) NULL DEFAULT NULL AFTER website;
ALTER TABLE {prefix}seed_bands ADD COLUMN website_verification_status VARCHAR(20) NOT NULL DEFAULT 'unverified' AFTER website_domain;
ALTER TABLE {prefix}seed_bands ADD COLUMN website_verified_at INT UNSIGNED NULL DEFAULT NULL AFTER website_verification_status;
ALTER TABLE {prefix}seed_bands ADD COLUMN facebook_verification_status VARCHAR(20) NOT NULL DEFAULT 'unverified' AFTER facebook_url;
ALTER TABLE {prefix}seed_bands ADD COLUMN facebook_verified_at INT UNSIGNED NULL DEFAULT NULL AFTER facebook_verification_status;
ALTER TABLE {prefix}seed_bands ADD COLUMN bandzone_verification_status VARCHAR(20) NOT NULL DEFAULT 'unverified' AFTER bandzone_url;
ALTER TABLE {prefix}seed_bands ADD COLUMN bandzone_verified_at INT UNSIGNED NULL DEFAULT NULL AFTER bandzone_verification_status;
ALTER TABLE {prefix}seed_bands ADD KEY idx_seed_bands_website_domain (website_domain);

ALTER TABLE {prefix}seed_venues ADD COLUMN website_domain VARCHAR(255) NULL DEFAULT NULL AFTER website;
ALTER TABLE {prefix}seed_venues ADD COLUMN website_verification_status VARCHAR(20) NOT NULL DEFAULT 'unverified' AFTER website_domain;
ALTER TABLE {prefix}seed_venues ADD COLUMN website_verified_at INT UNSIGNED NULL DEFAULT NULL AFTER website_verification_status;
ALTER TABLE {prefix}seed_venues ADD COLUMN facebook_verification_status VARCHAR(20) NOT NULL DEFAULT 'unverified' AFTER facebook_url;
ALTER TABLE {prefix}seed_venues ADD COLUMN facebook_verified_at INT UNSIGNED NULL DEFAULT NULL AFTER facebook_verification_status;
ALTER TABLE {prefix}seed_venues ADD KEY idx_seed_venues_website_domain (website_domain);
