CREATE TABLE IF NOT EXISTS smenaram (
    datum DATE PRIMARY KEY,
    osoba1 VARCHAR(10) DEFAULT NULL,
    osoba2 VARCHAR(10) DEFAULT NULL
);

-- Bezpečná jednorázová migrace existující tabulky:
-- Pokud sloupec osoba3 existuje, bude odstraněn včetně uložených hodnot.
SET @has_osoba3 = (
    SELECT COUNT(*)
    FROM INFORMATION_SCHEMA.COLUMNS
    WHERE TABLE_SCHEMA = DATABASE()
      AND TABLE_NAME = 'smenaram'
      AND COLUMN_NAME = 'osoba3'
);
SET @drop_osoba3_sql = IF(
    @has_osoba3 > 0,
    'ALTER TABLE smenaram DROP COLUMN osoba3',
    'SELECT 1'
);
PREPARE drop_osoba3_stmt FROM @drop_osoba3_sql;
EXECUTE drop_osoba3_stmt;
DEALLOCATE PREPARE drop_osoba3_stmt;
