<?php
declare(strict_types=1);

/**
 * Migrace 001: vytvoření samostatné tabulky závodních akcí.
 *
 * Spuštění z příkazové řádky:
 *   php migrations/001_create_smenaram_z.php
 *
 * Migrace je bezpečná pro opakované spuštění. Existující tabulky ani data
 * neupravuje; pouze vytvoří novou tabulku, pokud ještě neexistuje.
 */

if (PHP_SAPI !== 'cli') {
    http_response_code(403);
    exit("Tuto migraci lze spustit pouze z příkazové řádky.\n");
}

require_once dirname(__DIR__) . '/config.php';

$prefix = DB_PREFIX;
if ($prefix !== '' && !preg_match('/^[a-zA-Z0-9_]+$/', $prefix)) {
    throw new RuntimeException('DB_PREFIX obsahuje nepovolené znaky.');
}

$tableName = $prefix . 'smenaram_z';
$quotedTableName = '`' . $tableName . '`';

$pdo = getDbConnection();

$existsStatement = $pdo->prepare(
    'SELECT COUNT(*)
     FROM information_schema.tables
     WHERE table_schema = DATABASE()
       AND table_name = :table_name'
);
$existsStatement->execute([':table_name' => $tableName]);
$alreadyExists = (int)$existsStatement->fetchColumn() > 0;

$sql = "CREATE TABLE IF NOT EXISTS {$quotedTableName} (
    id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    typ ENUM('zavod', 'virtual', 'medaile') NOT NULL,
    nazev VARCHAR(255) NOT NULL,
    popis TEXT NULL,
    datum_od DATE NOT NULL,
    datum_do DATE NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    KEY idx_smenaram_z_datum_od (datum_od),
    KEY idx_smenaram_z_datum_do (datum_do),
    KEY idx_smenaram_z_rozsah (datum_od, datum_do)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci";

$pdo->exec($sql);

if ($alreadyExists) {
    echo "Tabulka {$tableName} již existuje. Databáze nebyla změněna.\n";
} else {
    echo "Migrace dokončena. Byla vytvořena tabulka {$tableName}.\n";
}
