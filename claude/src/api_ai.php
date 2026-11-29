<?php
// src/api_ai.php
declare(strict_types=1);

/**
 * Chráněný endpoint pro externí AI worker (GitHub Actions). Hlavička X-AI-Key musí odpovídat AI_WRITE_KEY.
 *   GET  api/ai/sources        – zdroje a už známé source_url
 *   POST api/ai/import         – balíček {source_url, event, venue?, bands[], verified?, sources?[]}
 *   GET  api/ai/lookup         – ?type=band|venue|event|city&name=…&country=CZ&date=YYYY-MM-DD
 *   POST api/ai/queue/add      – {name, country?}
 *   GET  api/ai/queue/next     – přidělí kapelu k procházení
 *   POST api/ai/queue/done     – {name, country?, status: todo|done|failed, progress?}
 *   GET  api/ai/queue/stats
 *   GET  api/ai/queue/refresh – vrátí dokončené kapely po intervalu do fronty k opakované kontrole
 */
function api_ai_handle(string $sub): never
{
    if (!cfg('ai_import.enabled')) {
        abort(404, 'not_found');
    }
    if (ratelimit_hit('ai', (int)cfg('limits.ai_endpoint_max_hits'))) {
        security_log('ai_rate_limit');
        json_out(['error' => 'rate_limited'], 429);
    }
    $key = (string)env('AI_WRITE_KEY', '');
    $sent = (string)($_SERVER['HTTP_X_AI_KEY'] ?? '');
    if ($key === '' || $sent === '' || !hash_equals($key, $sent)) {
        security_log('ai_key_invalid');
        json_out(['error' => 'forbidden'], 403);
    }

    $method = (string)($_SERVER['REQUEST_METHOD'] ?? 'GET');
    $body = static function (): array {
        $max = (int)cfg('ai_import.max_body_bytes');
        if ((int)($_SERVER['CONTENT_LENGTH'] ?? 0) > $max) {
            json_out(['error' => 'too_large'], 413);
        }
        $raw = (string)file_get_contents('php://input', false, null, 0, $max + 1);
        if (strlen($raw) > $max) {
            json_out(['error' => 'too_large'], 413);
        }
        $data = json_decode($raw, true);
        if (!is_array($data)) {
            json_out(['error' => 'invalid_json'], 400);
        }
        return $data;
    };

    if ($sub === 'log' && $method === 'POST') {
        $data = $body();
        $entries = [];
        if (is_array($data['logs'] ?? null)) {
            $entries = array_slice($data['logs'], 0, 50);
        } else {
            $entries = [$data];
        }
        $tableName = (string)cfg('db.prefix') . 'seed_logs';
        $exists = (bool)q(
            'SELECT 1 FROM information_schema.TABLES WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = ?',
            [$tableName]
        )->fetchColumn();
        if (!$exists) {
            json_out(['error' => 'seed_logs_not_installed'], 503);
        }
        $quoted = chr(96) . str_replace(chr(96), chr(96) . chr(96), $tableName) . chr(96);
        $insert = db()->prepare('INSERT INTO ' . $quoted . ' (level, message, created_at) VALUES (?, ?, ?)');
        $saved = 0;
        foreach ($entries as $entry) {
            if (!is_array($entry)) {
                continue;
            }
            $message = trim(is_string($entry['message'] ?? null) ? $entry['message'] : '');
            if ($message === '') {
                continue;
            }
            $level = is_string($entry['level'] ?? null) ? strtolower($entry['level']) : 'info';
            if (!in_array($level, ['debug', 'info', 'warning', 'error'], true)) {
                $level = 'info';
            }
            $insert->execute([$level, mb_substr($message, 0, 4000), time()]);
            $saved++;
        }
        json_out(['ok' => true, 'saved' => $saved]);
    }

    if ($sub === 'sources' && $method === 'GET') {
        $known = q('SELECT source_url FROM ' . tbl('pending') . ' WHERE source_url IS NOT NULL ORDER BY id DESC LIMIT 500')->fetchAll(PDO::FETCH_COLUMN);
        json_out(['sources' => array_values((array)cfg('ai_import.sources')), 'known_urls' => $known]);
    }
    if ($sub === 'lookup' && $method === 'GET') {
        json_out(ai_lookup(
            (string)($_GET['type'] ?? ''), (string)($_GET['name'] ?? ''),
            (string)($_GET['country'] ?? ''), (string)($_GET['date'] ?? '')
        ));
    }
    if ($sub === 'queue/next' && $method === 'GET') {
        json_out(ai_queue_next());
    }
    if ($sub === 'queue/stats' && $method === 'GET') {
        json_out(ai_queue_stats());
    }
    if ($sub === 'queue/refresh' && $method === 'GET') {
        json_out(ai_queue_refresh());
    }
    if ($sub === 'queue/add' && $method === 'POST') {
        $d = $body();
        json_out(ai_queue_add((string)($d['name'] ?? ''), (string)($d['country'] ?? ''), !empty($d['force'])));
    }
    if ($sub === 'queue/done' && $method === 'POST') {
        $d = $body();
        json_out(ai_queue_update(
            (string)($d['name'] ?? ''), (string)($d['country'] ?? ''),
            (string)($d['status'] ?? ''), is_array($d['progress'] ?? null) ? $d['progress'] : [],
            (int)($d['job_id'] ?? 0)
        ));
    }
    if ($sub === 'import' && $method === 'POST') {
        $data = $body();
        $src = (string)($data['source_url'] ?? '');
        $ev = $data['event'] ?? null;
        $venue = $data['venue'] ?? null;
        $bands = $data['bands'] ?? [];
        if (!filter_var($src, FILTER_VALIDATE_URL) || !preg_match('~^https?://~i', $src) || strlen($src) > 255) {
            json_out(['error' => 'invalid_source_url'], 422);
        }
        if (!is_array($ev) || trim((string)($ev['name'] ?? '')) === '' || mb_strlen((string)$ev['name']) > 160) {
            json_out(['error' => 'invalid_event_name'], 422);
        }
        $df = (string)($ev['date_from'] ?? '');
        if (!preg_match('/^(\d{4})-(\d{2})-(\d{2})$/', $df, $m) || !checkdate((int)$m[2], (int)$m[3], (int)$m[1])) {
            json_out(['error' => 'invalid_event_date'], 422);
        }
        if (!is_array($bands) || ($venue !== null && !is_array($venue))) {
            json_out(['error' => 'invalid_package'], 422);
        }
        $items = 1 + ($venue !== null ? 1 : 0) + count($bands);
        if ($items > (int)cfg('ai_import.max_items_per_request')) {
            json_out(['error' => 'too_many_items', 'max' => (int)cfg('ai_import.max_items_per_request')], 422);
        }
        try {
            json_out(ai_import_package($data));
        } catch (Throwable $e) {
            error_log('ai import: ' . $e->getMessage());
            json_out(['error' => 'import_failed'], 500);
        }
    }

    json_out(['error' => 'not_found'], 404);
}
