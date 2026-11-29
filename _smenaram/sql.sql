CREATE TABLE IF NOT EXISTS smenaram (
    datum DATE PRIMARY KEY,
    osoba1 VARCHAR(10) DEFAULT NULL,
    osoba2 VARCHAR(10) DEFAULT NULL,
    osoba3 VARCHAR(10) DEFAULT NULL
);

-- Samostatná tabulka závodních akcí.
-- Bezpečné pro stávající databáze: pouze vytvoří novou tabulku, pokud neexistuje.
CREATE TABLE IF NOT EXISTS smenaram_z (
    id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    typ ENUM('zavod', 'virtual', 'medaile') NOT NULL,
    nazev VARCHAR(255) NOT NULL,
    popis TEXT DEFAULT NULL,
    datum_od DATE NOT NULL,
    datum_do DATE NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    KEY idx_smenaram_z_datum_od (datum_od),
    KEY idx_smenaram_z_datum_do (datum_do),
    KEY idx_smenaram_z_rozsah (datum_od, datum_do)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
