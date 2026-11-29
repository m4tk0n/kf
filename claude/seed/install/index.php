<?php
// claude/seed/install/index.php
declare(strict_types=1);

require_once dirname(__DIR__, 3) . '/bootstrap.php';

header('Content-Type: text/html; charset=utf-8');
header('Cache-Control: no-store, no-cache, must-revalidate, max-age=0');
header('X-Robots-Tag: noindex, nofollow');
send_security_headers(true);

/* Instalaci smí spustit výhradně skutečný, aktivní účet s ID 2. */
$seedInstallerUser = auth_real_resolve();
if (
    $seedInstallerUser === null
    || (int)($seedInstallerUser['id'] ?? 0) !== 2
    || (int)($seedInstallerUser['user_state'] ?? 0) !== (int)cfg('enums.user_state.active')
) {
    security_log('seed_install_forbidden', ['user_id' => (int)($seedInstallerUser['id'] ?? 0)]);
    http_response_code(403);
    echo '<!doctype html><html lang="cs"><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><title>Přístup odepřen</title><body><h1>Přístup odepřen</h1><p>Tato instalace je dostupná pouze uživateli s ID 2.</p></body></html>';
    exit;
}

function seed_install_page(string $title, string $body, int $status = 200): never
{
    http_response_code($status);
    echo '<!doctype html><html lang="cs"><head><meta charset="utf-8">'
        . '<meta name="viewport" content="width=device-width,initial-scale=1">'
        . '<meta name="robots" content="noindex,nofollow">'
        . '<title>' . e($title) . '</title><style>'
        . ':root{color-scheme:light dark;--bg:#f5f6f8;--fg:#1c2330;--card:#fff;--bd:#d9dde5;--ok:#1a7f37;--warn:#9a6700;--err:#cf222e;--ac:#0b5fff}'
        . '@media(prefers-color-scheme:dark){:root{--bg:#12151b;--fg:#e6e9ef;--card:#1b2029;--bd:#2f3745;--ok:#3fb950;--warn:#d29922;--err:#f85149;--ac:#5b9bff}}'
        . '*{box-sizing:border-box}body{margin:0;padding:16px;font:11px/1.45 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;background:var(--bg);color:var(--fg)}'
        . 'main{max-width:900px;margin:0 auto}h1{font-size:11px;margin:.2em 0 .7em}h2{font-size:11px;margin:0 0 .5em}'
        . '.card{background:var(--card);border:1px solid var(--bd);border-radius:10px;padding:14px 16px;margin:0 0 14px}'
        . 'table{width:100%;border-collapse:collapse}td,th{padding:7px 6px;border-bottom:1px solid var(--bd);text-align:left;vertical-align:top;font-size:11px}'
        . 'th{font-weight:600}.state{display:inline-block;border-radius:6px;padding:1px 7px;font-size:11px;font-weight:600;color:#fff}'
        . '.ok{background:var(--ok)}.warn{background:var(--warn)}.err{background:var(--err)}'
        . 'button{padding:10px 16px;border:0;border-radius:9px;background:var(--ac);color:#fff;font:inherit;font-weight:600;cursor:pointer}'
        . 'button:disabled{opacity:.5;cursor:not-allowed}.muted{opacity:.75}.error{border-left:4px solid var(--err);padding-left:10px}'
        . 'code{overflow-wrap:anywhere;font-size:11px}.actions{display:flex;gap:10px;align-items:center;flex-wrap:wrap}'
        . '</style></head><body><main><h1>' . e($title) . '</h1>' . $body . '</main></body></html>';
    exit;
}

/** @return array<string,string> */
function seed_install_sql_files(): array
{
    $dir = dirname(__DIR__) . '/sql';
    $files = [];
    foreach (glob($dir . '/*.sql') ?: [] as $path) {
        $name = basename($path);
        if (!preg_match('/^\d{3}_seed_[a-z0-9_]+\.sql$/', $name)) {
            continue;
        }
        $files[$path] = $name;
    }
    asort($files, SORT_NATURAL);
    return $files;
}

/** Rozdělí SQL podle středníku na konci řádku; odpovídá formátu seed SQL souborů. */
function seed_install_split_sql(string $sql): array
{
    $statements = [];
    $buffer = '';
    foreach (preg_split('/\r\n|\r|\n/', $sql) ?: [] as $line) {
        $trimmed = trim($line);
        if ($trimmed === '' || str_starts_with($trimmed, '--') || str_starts_with($trimmed, '#')) {
            continue;
        }
        $buffer .= $line . "\n";
        if (str_ends_with($trimmed, ';')) {
            $statements[] = trim($buffer);
            $buffer = '';
        }
    }
    if (trim($buffer) !== '') {
        $statements[] = trim($buffer);
    }
    return $statements;
}

function seed_install_fill_sql(string $sql): string
{
    $prefix = (string)cfg('db.prefix');
    $charset = (string)cfg('db.charset');
    $collation = (string)cfg('db.collation');

    if ($prefix === '' || !preg_match('/^[A-Za-z0-9_]+$/', $prefix)) {
        throw new RuntimeException('TABLE_PREFIX není nastaven nebo obsahuje nepovolené znaky.');
    }
    if (!preg_match('/^[A-Za-z0-9_]+$/', $charset) || !preg_match('/^[A-Za-z0-9_]+$/', $collation)) {
        throw new RuntimeException('Neplatné nastavení DB charset/collation.');
    }

    $sql = strtr($sql, [
        '{prefix}' => $prefix,
        '{charset}' => $charset,
        '{collation}' => $collation,
    ]);
    if (preg_match('/\{[a-z_]+\}/', $sql, $match)) {
        throw new RuntimeException('Nevyřešený SQL zástupný znak: ' . $match[0]);
    }
    return $sql;
}

/** @return array{exists:bool,rows:int} */
function seed_install_table_status(PDO $pdo, string $table): array
{
    $exists = (bool)q(
        'SELECT 1 FROM information_schema.TABLES WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = ?',
        [$table]
    )->fetchColumn();

    if (!$exists) {
        return ['exists' => false, 'rows' => 0];
    }

    $quoted = chr(96) . str_replace(chr(96), chr(96) . chr(96), $table) . chr(96);
    return ['exists' => true, 'rows' => (int)$pdo->query('SELECT COUNT(*) FROM ' . $quoted)->fetchColumn()];
}

/**
 * Keep existing seed tables aligned with the canonical CREATE TABLE definitions.
 * This replaces one-off schema migrations for shared catalogue references.
 */
function seed_install_ensure_reference_column(
    PDO $pdo,
    string $table,
    string $column,
    string $index,
    string $target,
    string $constraint
): string {
    foreach ([$table, $column, $index, $target, $constraint] as $identifier) {
        if (!preg_match('/^[A-Za-z0-9_]+$/', $identifier)) {
            throw new RuntimeException('Neplatný identifikátor databázového schématu.');
        }
    }

    $targetExists = (bool)q(
        'SELECT 1 FROM information_schema.TABLES WHERE TABLE_SCHEMA=DATABASE() AND TABLE_NAME=?',
        [$target]
    )->fetchColumn();
    if (!$targetExists) {
        throw new RuntimeException('Chybí referenční tabulka ' . $target . '.');
    }

    $changed = [];
    $columnExists = (bool)q(
        'SELECT 1 FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=DATABASE() AND TABLE_NAME=? AND COLUMN_NAME=?',
        [$table, $column]
    )->fetchColumn();
    if (!$columnExists) {
        $pdo->exec('ALTER TABLE `' . $table . '` ADD COLUMN `' . $column . '` SMALLINT UNSIGNED NULL DEFAULT NULL AFTER `country_code`');
        $changed[] = 'sloupec ' . $column;
    }

    $indexExists = (bool)q(
        'SELECT 1 FROM information_schema.STATISTICS WHERE TABLE_SCHEMA=DATABASE() AND TABLE_NAME=? AND INDEX_NAME=?',
        [$table, $index]
    )->fetchColumn();
    if (!$indexExists) {
        $pdo->exec('ALTER TABLE `' . $table . '` ADD KEY `' . $index . '` (`' . $column . '`)');
        $changed[] = 'index ' . $index;
    }

    $foreignKeyExists = (bool)q(
        'SELECT 1 FROM information_schema.KEY_COLUMN_USAGE
         WHERE CONSTRAINT_SCHEMA=DATABASE() AND TABLE_NAME=? AND COLUMN_NAME=?
           AND REFERENCED_TABLE_NAME=? AND REFERENCED_COLUMN_NAME=\'id\'',
        [$table, $column, $target]
    )->fetchColumn();
    if (!$foreignKeyExists) {
        $pdo->exec(
            'ALTER TABLE `' . $table . '` ADD CONSTRAINT `' . $constraint . '`
             FOREIGN KEY (`' . $column . '`) REFERENCES `' . $target . '` (`id`) ON DELETE SET NULL'
        );
        $changed[] = 'cizí klíč ' . $constraint;
    }

    return $changed ? 'Doplněno: ' . implode(', ', $changed) . '.' : 'Sloupec, index a cizí klíč již existují.';
}

/** @return array<string,string> */
function seed_install_migration_files(): array
{
    $dir = dirname(__DIR__) . '/migrations';
    $files = [];
    foreach (glob($dir . '/*.sql') ?: [] as $path) {
        $name = basename($path);
        if (!preg_match('/^\\d{3}_[a-z0-9_]+\\.sql$/', $name)) {
            continue;
        }
        $files[$path] = $name;
    }
    asort($files, SORT_NATURAL);
    return $files;
}

/**
 * Executes ALTER TABLE ADD COLUMN/KEY only when the target does not exist.
 * This makes recovery safe when a previous migration stopped halfway through.
 */
function seed_install_execute_migration_statement(PDO $pdo, string $statement): string
{
    $sql = trim($statement);
    if (!preg_match('/^ALTER\\s+TABLE\\s+([A-Za-z0-9_]+)\\s+ADD\\s+(?:COLUMN\\s+)?([A-Za-z0-9_]+)\\b/i', $sql, $match)) {
        $pdo->exec($statement);
        return 'provedeno';
    }

    $table = $match[1];
    $object = $match[2];
    $isColumn = (bool)preg_match('/^ALTER\\s+TABLE\\s+[A-Za-z0-9_]+\\s+ADD\\s+COLUMN\\b/i', $sql);
    if ($isColumn) {
        $exists = (bool)q(
            'SELECT 1 FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=DATABASE() AND TABLE_NAME=? AND COLUMN_NAME=?',
            [$table, $object]
        )->fetchColumn();
    } else {
        $exists = (bool)q(
            'SELECT 1 FROM information_schema.STATISTICS WHERE TABLE_SCHEMA=DATABASE() AND TABLE_NAME=? AND INDEX_NAME=?',
            [$table, $object]
        )->fetchColumn();
    }

    if ($exists) {
        return ($isColumn ? 'sloupec ' : 'index ') . $object . ' již existuje – přeskočeno';
    }
    $pdo->exec($statement);
    return 'přidáno ' . ($isColumn ? 'sloupec ' : 'index ') . $object;
}
/** @return array{ok:bool,log:array<int,array{file:string,ok:bool,message:string}>} */
function seed_install_run(): array
{
    $files = seed_install_sql_files();
    if (count($files) < 9) {
        throw new RuntimeException('Očekáváno je alespoň 9 základních SQL souborů, nalezeno ' . count($files) . '.');
    }

    $pdo = db();
    $prefix = (string)cfg('db.prefix');
    if ($prefix === '' || !preg_match('/^[A-Za-z0-9_]+$/', $prefix)) {
        throw new RuntimeException('TABLE_PREFIX není nastaven nebo není bezpečný.');
    }

    $log = [];

    // Základní instalace: vytvoří pouze tabulky, které ještě neexistují.
    foreach ($files as $path => $file) {
        $tableSuffix = (string)preg_replace('/^\\d{3}_(seed_[a-z0-9_]+)\\.sql$/', '$1', $file);
        if ($tableSuffix === $file || $tableSuffix === '') {
            throw new RuntimeException('Neplatný název SQL souboru: ' . $file);
        }
        $table = $prefix . $tableSuffix;
        $status = seed_install_table_status($pdo, $table);
        if ($status['exists']) {
            $log[] = ['file' => $file, 'ok' => true, 'message' => 'Tabulka již existuje (' . $status['rows'] . ' řádků), beze změny.'];
            continue;
        }

        $sql = seed_install_fill_sql((string)file_get_contents($path));
        $statements = seed_install_split_sql($sql);
        if (!$statements) {
            throw new RuntimeException('SQL soubor je prázdný: ' . $file);
        }

        try {
            foreach ($statements as $statement) {
                $pdo->exec($statement);
            }
            $check = seed_install_table_status($pdo, $table);
            if (!$check['exists']) {
                throw new RuntimeException('SQL doběhlo, ale tabulka ' . $table . ' nebyla nalezena.');
            }
            $log[] = ['file' => $file, 'ok' => true, 'message' => 'Vytvořeno (' . count($statements) . ' SQL příkazů).'];
        } catch (Throwable $e) {
            $log[] = ['file' => $file, 'ok' => false, 'message' => substr($e->getMessage(), 0, 350)];
            return ['ok' => false, 'log' => $log];
        }
    }

    // Referenční vazby jsou součástí kanonických CREATE TABLE souborů.
    // U existujících tabulek je instalátor bezpečně doplní bez ztráty dat.
    $referenceColumns = [
        ['seed_bands', 'city_id', 'idx_city_id', $prefix . 'cities', 'fk_seed_bands_city'],
        ['seed_bands', 'genre_id', 'idx_genre_id', $prefix . 'genres', 'fk_seed_bands_genre'],
        ['seed_venues', 'city_id', 'idx_city_id', $prefix . 'cities', 'fk_seed_venues_city'],
        ['seed_events', 'city_id', 'idx_city_id', $prefix . 'cities', 'fk_seed_events_city'],
    ];
    foreach ($referenceColumns as [$tableSuffix, $column, $index, $target, $constraint]) {
        $table = $prefix . $tableSuffix;
        try {
            $message = seed_install_ensure_reference_column($pdo, $table, $column, $index, $target, $constraint);
            $log[] = ['file' => $tableSuffix . '.' . $column, 'ok' => true, 'message' => $message];
        } catch (Throwable $e) {
            $log[] = ['file' => $tableSuffix . '.' . $column, 'ok' => false, 'message' => substr($e->getMessage(), 0, 350)];
            return ['ok' => false, 'log' => $log];
        }
    }

    // Původní migrace 001/002 zůstávají kvůli historickému schématu logů a checkpointů.
    // Reference na cities/genres se již spravují výše podle základních definic tabulek.
    // Evidence migrací. Každý soubor se provede právě jednou.
    $dbCharset = (string)cfg('db.charset');
    $dbCollation = (string)cfg('db.collation');
    if (!preg_match('/^[A-Za-z0-9_]+$/', $dbCharset) || !preg_match('/^[A-Za-z0-9_]+$/', $dbCollation)) {
        throw new RuntimeException('Neplatné nastavení DB charset/collation.');
    }

    $migrationTable = $prefix . 'seed_schema_migrations';
    $quotedMigrationTable = chr(96) . $migrationTable . chr(96);
    $pdo->exec(
        'CREATE TABLE IF NOT EXISTS ' . $quotedMigrationTable . ' (
            migration VARCHAR(190) NOT NULL,
            checksum CHAR(64) NOT NULL,
            applied_at INT UNSIGNED NOT NULL,
            PRIMARY KEY (migration)
        ) ENGINE=InnoDB DEFAULT CHARSET=' . $dbCharset . ' COLLATE=' . $dbCollation
    );

    foreach (seed_install_migration_files() as $path => $file) {
        $checksum = hash("sha256", (string)file_get_contents($path));
        $check = $pdo->prepare('SELECT checksum FROM ' . $quotedMigrationTable . ' WHERE migration = ?');
        $check->execute([$file]);
        $appliedChecksum = $check->fetchColumn();

        if ($appliedChecksum !== false) {
            if (!hash_equals((string)$appliedChecksum, $checksum)) {
                $log[] = ['file' => $file, 'ok' => false, 'message' => 'Již provedená migrace byla změněna. Vytvoř novou migraci s dalším číslem; historii neupravuj.'];
                return ['ok' => false, 'log' => $log];
            }
            $log[] = ['file' => $file, 'ok' => true, 'message' => 'Migrace již byla provedena.'];
            continue;
        }

        $sql = seed_install_fill_sql((string)file_get_contents($path));
        $statements = seed_install_split_sql($sql);
        if (!$statements) {
            $log[] = ['file' => $file, 'ok' => false, 'message' => 'Migrační SQL soubor je prázdný.'];
            return ['ok' => false, 'log' => $log];
        }

        try {
            $statementResults = [];
            foreach ($statements as $statement) {
                $statementResults[] = seed_install_execute_migration_statement($pdo, $statement);
            }
            $insert = $pdo->prepare('INSERT INTO ' . $quotedMigrationTable . ' (migration, checksum, applied_at) VALUES (?, ?, ?)');
            $insert->execute([$file, $checksum, time()]);
            $log[] = ['file' => $file, 'ok' => true, 'message' => 'Migrace dokončena (' . implode('; ', $statementResults) . ').'];
        } catch (Throwable $e) {
            $log[] = ['file' => $file, 'ok' => false, 'message' => substr($e->getMessage(), 0, 350)];
            return ['ok' => false, 'log' => $log];
        }
    }

    return ['ok' => true, 'log' => $log];
}

$action = is_post() ? (string)($_POST['action'] ?? '') : '';
if (is_post()) {
    csrf_verify();
    if ($action !== 'install' || (string)($_POST['confirm'] ?? '') !== 'yes') {
        security_log('seed_install_bad_action', ['user_id' => 2]);
        seed_install_page('Neplatný požadavek', '<div class="card"><p class="error">Požadavek nebyl rozpoznán.</p></div>', 400);
    }

    try {
        $result = seed_install_run();
    } catch (Throwable $e) {
        security_log('seed_install_failed', ['user_id' => 2, 'error' => substr($e->getMessage(), 0, 200)]);
        $result = ['ok' => false, 'log' => [['file' => 'Instalace', 'ok' => false, 'message' => substr($e->getMessage(), 0, 350)]]];
    }

    $rows = '';
    foreach ($result['log'] as $entry) {
        $rows .= '<tr><td><code>' . e($entry['file']) . '</code></td><td><span class="state ' . ($entry['ok'] ? 'ok' : 'err') . '">' . ($entry['ok'] ? 'OK' : 'CHYBA') . '</span></td><td>' . e($entry['message']) . '</td></tr>';
    }
    $body = '<div class="card"><h2>' . ($result['ok'] ? 'Instalace dokončena' : 'Instalace nedokončena') . '</h2>'
        . '<p>' . ($result['ok']
            ? 'Seed tabulky jsou připravené. Existující tabulky nebyly přepsány ani smazány.'
            : 'Instalace se zastavila při první chybě. Již vytvořené tabulky zůstávají zachovány; po opravě lze instalaci bezpečně spustit znovu.')
        . '</p><table><thead><tr><th>Soubor</th><th>Stav</th><th>Výsledek</th></tr></thead><tbody>' . $rows . '</tbody></table></div>'
        . '<div class="card"><a href="' . e(url('seed/history')) . '">Zpět na přehled seed instalace</a></div>';
    seed_install_page('Seed databáze – výsledek', $body, $result['ok'] ? 200 : 500);
}

// Přehled instalace bez změn v databázi.
$files = seed_install_sql_files();
$pdo = db();
$rows = '';
$allExists = count($files) === 9;
foreach ($files as $file) {
    $suffix = (string)preg_replace('/^\d{3}_(seed_[a-z0-9_]+)\.sql$/', '$1', $file);
    $table = (string)cfg('db.prefix') . $suffix;
    $status = seed_install_table_status($pdo, $table);
    $allExists = $allExists && $status['exists'];
    $rows .= '<tr><td><code>' . e($file) . '</code></td><td><code>' . e($table) . '</code></td><td>'
        . ($status['exists'] ? '<span class="state ok">existuje</span>' : '<span class="state warn">chybí</span>')
        . '</td><td>' . ($status['exists'] ? (int)$status['rows'] : '–') . '</td></tr>';
}

$body = '<div class="card"><p>Instalace vytvoří samostatné tabulky pro výzkumný seed. Produkční tabulky ani JSON soubory nemění.</p>'
    . '<p><strong>Přístup:</strong> pouze přihlášený a aktivní skutečný uživatel s ID 2.</p>'
    . '<p><strong>Bezpečnost:</strong> instalace používá CSRF ochranu. Existující tabulky ani data nemaže; referenční sloupce a vazby doplňuje podle základních definic tabulek.</p></div>'
    . '<div class="card"><h2>Stav tabulek</h2><table><thead><tr><th>SQL soubor</th><th>Tabulka</th><th>Stav</th><th>Řádků</th></tr></thead><tbody>' . $rows . '</tbody></table></div>';

$body .= '<div class="card"><h2>Instalace a aktualizace databáze</h2>'
    . '<p>Kontrola vytvoří chybějící tabulky, doplní chybějící vazby na číselníky a provede pouze původní migrace logů/checkpointů, které ještě nejsou zaznamenané v databázi.</p>'
    . '<p class="muted">Lze spustit opakovaně. Existující tabulky ani data se nemažou. Sloupce a vazby seed entit jsou definované v <code>claude/seed/sql/</code>.</p>'
    . '<form method="post"><input type="hidden" name="action" value="install">'
    . '<input type="hidden" name="confirm" value="yes">' . csrf_field()
    . '<div class="actions"><button type="submit">Zkontrolovat a aktualizovat seed databázi</button></div></form></div>';
$body .= '<div class="card"><p class="muted">SQL soubory: <code>claude/seed/sql/</code> · Dokumentace: <code>claude/seed/README.md</code></p></div>';
seed_install_page('Instalace seed databáze K&F', $body);
