-- Ruční migrace existující databáze K&F.
-- Spustit pouze jednou před spuštěním seed souboru 51_venues_2020_2026.sql.
-- Nahraďte {prefix} hodnotou TABLE_PREFIX z konfigurace aplikace.
-- Tento soubor není součástí automatické instalace a nemaže žádná data.

ALTER TABLE `{prefix}venues`
  ADD COLUMN `gps` VARCHAR(50) NULL DEFAULT NULL COMMENT 'WGS84: latitude, longitude' AFTER `address`,
  ADD COLUMN `phone` VARCHAR(50) NULL DEFAULT NULL AFTER `gps`,
  ADD COLUMN `url` VARCHAR(255) NULL DEFAULT NULL AFTER `phone`,
  ADD COLUMN `description` TEXT NULL DEFAULT NULL AFTER `url`;
