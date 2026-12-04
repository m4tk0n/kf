<?php
declare(strict_types=1);

header('Content-Type: application/json; charset=utf-8');
require_once __DIR__ . '/config.php';

function racesApiResponse(array $data, int $status = 200): never
{
    http_response_code($status);
    echo json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

function racesApiDate(mixed $value): ?string
{
    if (!is_string($value) || $value === '') {
        return null;
    }

    $date = DateTimeImmutable::createFromFormat('!Y-m-d', $value);
    return $date && $date->format('Y-m-d') === $value ? $value : null;
}

function racesApiCountDays(DateTimeImmutable $from, DateTimeImmutable $to): int
{
    return (int)$from->diff($to)->days + 1;
}

try {
    $pdo = getDbConnection();
    $tableName = DB_PREFIX . 'smenaram_z';

    if (!preg_match('/^[a-zA-Z0-9_]+$/', $tableName)) {
        throw new RuntimeException('Nepovolený název databázové tabulky.');
    }

    $quotedTable = '`' . $tableName . '`';
    $colorColumn = $pdo->query("SHOW COLUMNS FROM {$quotedTable} LIKE 'barva'")->fetch();
    if (!$colorColumn) {
        $pdo->exec("ALTER TABLE {$quotedTable} ADD COLUMN barva CHAR(7) NULL");
    }
    $cityColumn = $pdo->query("SHOW COLUMNS FROM {$quotedTable} LIKE 'mesto'")->fetch();
    if (!$cityColumn) {
        $pdo->exec("ALTER TABLE {$quotedTable} ADD COLUMN mesto VARCHAR(255) NULL");
    }
    $completedColumn = $pdo->query("SHOW COLUMNS FROM {$quotedTable} LIKE 'splneno'")->fetch();
    if (!$completedColumn) {
        $pdo->exec("ALTER TABLE {$quotedTable} ADD COLUMN splneno TINYINT(1) NOT NULL DEFAULT 0");
    }
    $dateToColumn = $pdo->query("SHOW COLUMNS FROM {$quotedTable} LIKE 'datum_do'")->fetch();
    if ($dateToColumn && strtoupper((string)($dateToColumn['Null'] ?? 'NO')) !== 'YES') {
        $pdo->exec("ALTER TABLE {$quotedTable} MODIFY datum_do DATE NULL");
    }
    $method = $_SERVER['REQUEST_METHOD'] ?? 'GET';

    if ($method === 'GET') {
        $start = racesApiDate($_GET['start'] ?? null);
        $end = racesApiDate($_GET['end'] ?? null);

        if ($start === null || $end === null || $start > $end) {
            racesApiResponse(['status' => 'error', 'message' => 'Zadej platný rozsah dat.'], 400);
        }

        $stmt = $pdo->prepare(
            "SELECT id, typ, nazev, popis, mesto, datum_od, datum_do, barva, splneno
             FROM {$quotedTable}
             WHERE datum_od <= :end_date AND COALESCE(datum_do, datum_od) >= :start_date
             ORDER BY datum_od, id"
        );
        $stmt->execute([':start_date' => $start, ':end_date' => $end]);
        racesApiResponse(['status' => 'success', 'events' => $stmt->fetchAll()]);
    }

    if ($method === 'POST') {
        $input = json_decode(file_get_contents('php://input') ?: '', true);
        if (!is_array($input)) {
            racesApiResponse(['status' => 'error', 'message' => 'Neplatný JSON požadavek.'], 400);
        }

        $action = (string)($input['action'] ?? 'save');

        // Serializace zápisů zajistí, že souběžné požadavky nepřekročí limit 8 akcí za den.
        $lockName = 'smenaram_z_write_' . substr(hash('sha256', DB_NAME . ':' . $tableName), 0, 40);
        $lockStmt = $pdo->prepare('SELECT GET_LOCK(:lock_name, 10)');
        $lockStmt->execute([':lock_name' => $lockName]);
        if ((int)$lockStmt->fetchColumn() !== 1) {
            racesApiResponse(['status' => 'error', 'message' => 'Databázi se nepodařilo uzamknout. Zkus to znovu.'], 503);
        }

        // apiResponse() ukončuje požadavek přes exit; shutdown handler proto
        // uvolní zámek i při předčasném ukončení odpovědi.
        register_shutdown_function(static function () use ($pdo, $lockName): void {
            try {
                $releaseStmt = $pdo->prepare('SELECT RELEASE_LOCK(:lock_name)');
                $releaseStmt->execute([':lock_name' => $lockName]);
            } catch (Throwable $e) {
                error_log('[SmenarAM races API] Nepodařilo se uvolnit databázový zámek: ' . $e->getMessage());
            }
        });

        try {
            if ($action === 'complete') {
                $id = filter_var($input['id'] ?? null, FILTER_VALIDATE_INT);
                $completed = filter_var($input['splneno'] ?? null, FILTER_VALIDATE_INT);
                if (!$id || $id < 1 || !in_array($completed, [0, 1], true)) {
                    racesApiResponse(['status' => 'error', 'message' => 'Neplatné označení akce.'], 400);
                }
                $stmt = $pdo->prepare("UPDATE {$quotedTable} SET splneno = :splneno WHERE id = :id");
                $stmt->execute([':splneno' => $completed, ':id' => $id]);
                racesApiResponse(['status' => 'success', 'id' => $id, 'splneno' => $completed]);
            }

            if ($action === 'delete') {
                $id = filter_var($input['id'] ?? null, FILTER_VALIDATE_INT);
                if (!$id || $id < 1) {
                    racesApiResponse(['status' => 'error', 'message' => 'Neplatné ID akce.'], 400);
                }

                $stmt = $pdo->prepare("DELETE FROM {$quotedTable} WHERE id = :id");
                $stmt->execute([':id' => $id]);
                racesApiResponse(['status' => 'success', 'deleted' => $stmt->rowCount() > 0]);
            }

            if ($action !== 'save') {
                racesApiResponse(['status' => 'error', 'message' => 'Neznámá operace.'], 400);
            }

            $id = null;
            if (isset($input['id']) && $input['id'] !== '') {
                $id = filter_var($input['id'], FILTER_VALIDATE_INT);
                if (!$id || $id < 1) {
                    racesApiResponse(['status' => 'error', 'message' => 'Neplatné ID akce.'], 400);
                }
            }

            $type = (string)($input['typ'] ?? '');
            if (!in_array($type, ['zavod', 'virtual', 'medaile'], true)) {
                racesApiResponse(['status' => 'error', 'message' => 'Neplatný typ akce.'], 400);
            }

            $name = trim((string)($input['nazev'] ?? ''));
            if ($name === '' || mb_strlen($name) > 255) {
                racesApiResponse(['status' => 'error', 'message' => 'Název je povinný a může mít nejvýše 255 znaků.'], 400);
            }

            $description = trim((string)($input['popis'] ?? ''));
            $city = trim((string)($input['mesto'] ?? ''));
            if ($type !== 'zavod') {
                $city = '';
            }
            if (mb_strlen($city) > 255) {
                racesApiResponse(['status' => 'error', 'message' => 'Město může mít nejvýše 255 znaků.'], 400);
            }
            $color = strtoupper((string)($input['barva'] ?? '#28A745'));
            if (!preg_match('/^#[0-9A-F]{6}$/', $color)) {
                racesApiResponse(['status' => 'error', 'message' => 'Vyber platnou barvu.'], 400);
            }
            $fromValue = racesApiDate($input['datum_od'] ?? null);
            $toValue = racesApiDate($input['datum_do'] ?? null);
            if ($fromValue === null || (($input['datum_do'] ?? '') !== '' && $toValue === null)) {
                racesApiResponse(['status' => 'error', 'message' => 'Zadej platné datum začátku a případně konce akce.'], 400);
            }
            if ($type === 'zavod') {
                if ($toValue !== null && $fromValue !== $toValue) {
                    racesApiResponse(['status' => 'error', 'message' => 'Závod může trvat pouze jeden den.'], 400);
                }
                $toValue = $fromValue;
            } elseif ($toValue !== null && $fromValue > $toValue) {
                racesApiResponse(['status' => 'error', 'message' => 'Datum do nesmí být před datem od.'], 400);
            }

            $from = new DateTimeImmutable($fromValue);
            $to = new DateTimeImmutable($toValue ?? $fromValue);
            if (racesApiCountDays($from, $to) > 366) {
                racesApiResponse(['status' => 'error', 'message' => 'Akce může trvat nejvýše 366 dní.'], 400);
            }

            $overlapSql = "SELECT id, datum_od, datum_do
                           FROM {$quotedTable}
                           WHERE datum_od <= :to_date AND COALESCE(datum_do, datum_od) >= :from_date";
            if ($id !== null) {
                $overlapSql .= ' AND id <> :id';
            }
            $overlapStmt = $pdo->prepare($overlapSql);
            $overlapParams = [':from_date' => $fromValue, ':to_date' => $toValue];
            if ($id !== null) {
                $overlapParams[':id'] = $id;
            }
            $overlapStmt->execute($overlapParams);

            $dailyCounts = [];
            foreach ($overlapStmt->fetchAll() as $row) {
                $eventFrom = new DateTimeImmutable($row['datum_od']);
                $eventTo = new DateTimeImmutable($row['datum_do'] ?? $row['datum_od']);
                for ($day = $eventFrom; $day <= $eventTo; $day = $day->modify('+1 day')) {
                    $key = $day->format('Y-m-d');
                    $dailyCounts[$key] = ($dailyCounts[$key] ?? 0) + 1;
                }
            }

            for ($day = $from; $day <= $to; $day = $day->modify('+1 day')) {
                $key = $day->format('Y-m-d');
                if (($dailyCounts[$key] ?? 0) >= 8) {
                    racesApiResponse([
                        'status' => 'error',
                        'message' => 'V termínu ' . $key . ' už je naplánováno 8 akcí. Změna nebyla uložena.',
                        'date' => $key,
                    ], 409);
                }
            }

            if ($id === null) {
                $stmt = $pdo->prepare(
                    "INSERT INTO {$quotedTable} (typ, nazev, popis, mesto, datum_od, datum_do, barva)
                     VALUES (:typ, :nazev, :popis, :mesto, :datum_od, :datum_do, :barva)"
                );
                $stmt->execute([
                    ':typ' => $type,
                    ':nazev' => $name,
                    ':popis' => $description === '' ? null : $description,
                    ':mesto' => $city === '' ? null : $city,
                    ':datum_od' => $fromValue,
                    ':datum_do' => $toValue,
                    ':barva' => $color,
                ]);
                $savedId = (int)$pdo->lastInsertId();
            } else {
                $stmt = $pdo->prepare(
                    "UPDATE {$quotedTable}
                     SET typ = :typ, nazev = :nazev, popis = :popis, mesto = :mesto, barva = :barva,
                         datum_od = :datum_od, datum_do = :datum_do
                     WHERE id = :id"
                );
                $stmt->execute([
                    ':typ' => $type,
                    ':nazev' => $name,
                    ':popis' => $description === '' ? null : $description,
                    ':mesto' => $city === '' ? null : $city,
                    ':datum_od' => $fromValue,
                    ':datum_do' => $toValue,
                    ':barva' => $color,
                    ':id' => $id,
                ]);
                if ($stmt->rowCount() === 0) {
                    $check = $pdo->prepare("SELECT id FROM {$quotedTable} WHERE id = :id");
                    $check->execute([':id' => $id]);
                    if (!$check->fetchColumn()) {
                        racesApiResponse(['status' => 'error', 'message' => 'Upravovaná akce nebyla nalezena.'], 404);
                    }
                }
                $savedId = $id;
            }

            racesApiResponse(['status' => 'success', 'id' => $savedId]);
        } finally {
            $releaseStmt = $pdo->prepare('SELECT RELEASE_LOCK(:lock_name)');
            $releaseStmt->execute([':lock_name' => $lockName]);
        }
    }

    racesApiResponse(['status' => 'error', 'message' => 'Nepodporovaná metoda.'], 405);
} catch (Throwable $e) {
    error_log('[SmenarAM races API] ' . $e->getMessage());
    racesApiResponse([
        'status' => 'error',
        'message' => 'Operaci závodní akce se nepodařilo dokončit. Zkontroluj tabulku smenaram_z.',
    ], 500);
}
