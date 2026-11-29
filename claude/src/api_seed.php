<?php
// claude/src/api_seed.php
declare(strict_types=1);

/**
 * GitHub Actions seed worker API. Writes research proposals to seed_* tables and verified cities to the shared cities catalogue.
 * Authentication reuses AI_WRITE_KEY but never calls the production AI import API.
 */
function api_seed_handle(string $sub): never
{
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    $key = (string)env('AI_WRITE_KEY', '');
    $sent = (string)($_SERVER['HTTP_X_AI_KEY'] ?? '');
    if ($key === '' || $sent === '' || !hash_equals($key, $sent)) {
        json_out(['error' => 'forbidden'], 403);
    }
    $body = static function (): array {
        $raw = (string)file_get_contents('php://input', false, null, 0, 1000000);
        $data = json_decode($raw, true);
        if (!is_array($data)) json_out(['error' => 'invalid_json'], 400);
        return $data;
    };
    foreach (['seed_jobs','seed_logs','seed_sources','seed_source_links','seed_events','seed_bands','seed_venues','seed_event_bands'] as $table) {
        if (!seed_table_exists($table)) json_out(['error' => 'seed_not_installed', 'table' => $table], 503);
    }

    foreach (['seed_bands' => ['city_id', 'genre_id'], 'seed_events' => ['city_id'], 'seed_venues' => ['city_id']] as $table => $columns) {
        foreach ($columns as $column) {
            $exists = (int)q(
                'SELECT COUNT(*) FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=DATABASE() AND TABLE_NAME=? AND COLUMN_NAME=?',
                [(string)cfg('db.prefix') . $table, $column]
            )->fetchColumn();
            if (!$exists) {
                json_out([
                    'error' => 'seed_schema_update_required',
                    'message' => 'Nejdříve spusť kontrolu a aktualizaci databáze v /claude/seed/install.',
                    'table' => seed_table($table),
                    'column' => $column
                ], 503);
            }
        }
    }
    require_once KF_ROOT . '/claude/seed/runner.php';

    if ($sub === 'retry-last' && ($_SERVER['REQUEST_METHOD'] ?? '') === 'POST') {
        db()->beginTransaction();
        try {
            $job = q('SELECT id,status,started_at,search_iterations,pages_visited,events_found,events_verified,error_message FROM ' . seed_table('seed_jobs') . ' ORDER BY id DESC LIMIT 1 FOR UPDATE')->fetch();
            if (!$job) { db()->commit(); json_out(['ok'=>false,'reason'=>'no_jobs'],404); }
            if ($job['status'] === 'queued') {
                db()->commit();
                json_out(['ok'=>false,'reason'=>'already_queued','job_id'=>(int)$job['id'],'status'=>'queued']);
            }
            // Worker workflow is serialized by GitHub concurrency. A new retry run can only
            // reach this endpoint after the previous run has ended/cancelled, so a leftover
            // running row is an abandoned claim and must be requeued instead of deadlocking.
            q("UPDATE " . seed_table('seed_jobs') . " SET status='queued',search_iterations=0,pages_visited=0,events_found=0,events_verified=0,error_message=NULL,started_at=NULL,finished_at=NULL WHERE id=?", [(int)$job['id']]);
            db()->commit();
            seed_live_log((int)$job['id'], 'info', 'Úloha byla znovu zařazena do Python worker fronty.');
            json_out(['ok'=>true,'job_id'=>(int)$job['id']]);
        } catch (Throwable $e) {
            if (db()->inTransaction()) db()->rollBack();
            json_out(['error'=>'retry_failed'],500);
        }
    }

    if ($sub === 'next' && ($_SERVER['REQUEST_METHOD'] ?? '') === 'GET') {
        db()->beginTransaction();
        try {
            $job = q("SELECT id,band_name,year_from,year_to,country_code,search_state FROM " . seed_table('seed_jobs') . " WHERE status='queued' OR (status='running' AND started_at < ?) ORDER BY id ASC LIMIT 1 FOR UPDATE", [time() - 1800])->fetch();
            if (!$job) {
                db()->commit();
                json_out(['job' => null]);
            }
            q("UPDATE " . seed_table('seed_jobs') . " SET status='running',started_at=?,error_message=NULL WHERE id=?", [time(), (int)$job['id']]);
            db()->commit();
            $job['id'] = (int)$job['id'];
            $job['year_from'] = (int)$job['year_from'];
            $job['year_to'] = (int)$job['year_to'];
            $job['genres'] = q('SELECT id,name FROM ' . tbl('genres') . ' ORDER BY id')->fetchAll();
            json_out(['job' => $job]);
        } catch (Throwable $e) {
            if (db()->inTransaction()) db()->rollBack();
            error_log('seed api claim: ' . $e->getMessage());
            json_out(['error' => 'claim_failed'], 500);
        }
    }

    if ($sub === 'status' && ($_SERVER['REQUEST_METHOD'] ?? '') === 'GET') {
        $jobId = max(0, (int)($_GET['id'] ?? 0));
        $status = $jobId > 0
            ? q('SELECT status FROM ' . seed_table('seed_jobs') . ' WHERE id=?', [$jobId])->fetchColumn()
            : false;
        if ($status === false) json_out(['error' => 'job_not_found'], 404);
        json_out(['job_id' => $jobId, 'status' => (string)$status, 'cancelled' => $status === 'cancelled']);
    }

    if ($sub === 'checkpoint' && ($_SERVER['REQUEST_METHOD'] ?? '') === 'POST') {
        $d = $body(); $jobId = max(0, (int)($d['job_id'] ?? 0));
        $state = $d['state'] ?? null;
        if ($jobId < 1 || !is_array($state)) json_out(['error' => 'invalid_checkpoint'], 422);
        $encoded = json_encode($state, JSON_UNESCAPED_UNICODE | JSON_INVALID_UTF8_SUBSTITUTE);
        if (!is_string($encoded) || strlen($encoded) > 900000) json_out(['error' => 'checkpoint_too_large'], 413);
        $updated = q("UPDATE " . seed_table('seed_jobs') . " SET search_state=? WHERE id=? AND status <> 'cancelled'", [$encoded, $jobId])->rowCount();
        if (!$updated && q('SELECT status FROM ' . seed_table('seed_jobs') . ' WHERE id=?', [$jobId])->fetchColumn() === false) {
            json_out(['error' => 'job_not_found'], 404);
        }
        json_out(['ok' => true]);
    }

    if ($sub === 'log' && ($_SERVER['REQUEST_METHOD'] ?? '') === 'POST') {
        $d = $body(); $job = max(0, (int)($d['job_id'] ?? 0)); $saved = 0;
        if ($job < 1) json_out(['error' => 'invalid_job'], 422);
        foreach (array_slice((array)($d['logs'] ?? []), 0, 50) as $entry) {
            if (!is_array($entry)) continue;
            $level = strtolower((string)($entry['level'] ?? 'info'));
            if (!in_array($level, ['debug','info','warning','error','success'], true)) $level = 'info';
            $message = trim((string)($entry['message'] ?? ''));
            if ($message === '') continue;
            seed_live_log($job, $level, mb_substr($message, 0, 3500));
            if (str_starts_with($message, 'Hledám:')) q('UPDATE ' . seed_table('seed_jobs') . ' SET search_iterations=search_iterations+1 WHERE id=?', [$job]);
            if (str_starts_with($message, 'PAGE ')) q('UPDATE ' . seed_table('seed_jobs') . ' SET pages_visited=pages_visited+1 WHERE id=?', [$job]);
            $saved++;
        }
        json_out(['ok' => true, 'saved' => $saved]);
    }

    if ($sub === 'source' && ($_SERVER['REQUEST_METHOD'] ?? '') === 'POST') {
        $d = $body(); $jobId = max(0, (int)($d['job_id'] ?? 0));
        $url = (string)($d['url'] ?? '');
        if ($jobId < 1 || !filter_var($url, FILTER_VALIDATE_URL) || !preg_match('~^https?://~i', $url)) json_out(['error'=>'invalid_source'],422);
        $title = mb_substr((string)($d['title'] ?? ''),0,450);
        $excerpt = mb_substr((string)($d['excerpt'] ?? ''),0,1600);
        $html = ($title !== '' ? '<title>'.htmlspecialchars($title,ENT_QUOTES|ENT_SUBSTITUTE,'UTF-8').'</title>' : '')
            . ($excerpt !== '' ? '<p>'.htmlspecialchars($excerpt,ENT_QUOTES|ENT_SUBSTITUTE,'UTF-8').'</p>' : '');
        $http = max(0,min(599,(int)($d['http_status'] ?? 0)));
        $sourceId = seed_live_source($jobId,$url,$html,$http);
        json_out(['ok'=>$sourceId>0,'source_id'=>$sourceId]);
    }

    if ($sub === 'result' && ($_SERVER['REQUEST_METHOD'] ?? '') === 'POST') {
        $d = $body(); $jobId = max(0, (int)($d['job_id'] ?? 0));
        $item = $d['item'] ?? null;
        if ($jobId > 0 && q('SELECT status FROM ' . seed_table('seed_jobs') . ' WHERE id=?', [$jobId])->fetchColumn() === 'cancelled') json_out(['ok'=>false,'cancelled'=>true]);
        if ($jobId < 1 || !is_array($item) || !is_array($item['event'] ?? null)) json_out(['error' => 'invalid_result'], 422);
        $ev = $item['event']; $venue = is_array($item['venue'] ?? null) ? $item['venue'] : null;
        $url = (string)($item['source_url'] ?? $ev['www'] ?? '');
        if (!filter_var($url, FILTER_VALIDATE_URL) || !preg_match('~^https?://~i', $url)) json_out(['error' => 'invalid_source_url'], 422);
        $title = (string)($ev['name'] ?? '');
        $sourceTitle = mb_substr((string)($item['source_title'] ?? $title), 0, 450);
        $sourceExcerpt = mb_substr((string)($item['source_excerpt'] ?? ''), 0, 1600);
        $html = '<title>' . htmlspecialchars($sourceTitle, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8') . '</title>'
            . ($sourceExcerpt !== '' ? '<p>' . htmlspecialchars($sourceExcerpt, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8') . '</p>' : '');
        $sourceId = seed_live_source($jobId, $url, $html, 200);
        $location = [
            'name' => (string)($venue['name'] ?? ''),
            'address' => [
                'addressLocality' => (string)($ev['city'] ?? $venue['city'] ?? ''),
                'addressCountry' => (string)($ev['country_iso2'] ?? $venue['country_iso2'] ?? ''),
                'streetAddress' => (string)($venue['address'] ?? ''),
            ],
        ];
        if (isset($venue['lat'], $venue['lng'])) $location['geo'] = ['latitude' => $venue['lat'], 'longitude' => $venue['lng']];
        $schema = [
            '@type' => (($ev['type'] ?? 'concert') === 'festival' ? 'Festival' : 'MusicEvent'),
            'name' => $title,
            'startDate' => (string)($ev['date_from'] ?? '') . (preg_match('/^\\d{1,2}:\\d{2}$/', (string)($ev['time_start'] ?? '')) ? 'T' . (string)$ev['time_start'] : ''),
            'endDate' => (string)($ev['date_to'] ?? $ev['date_from'] ?? ''),
            'url' => (string)($ev['www'] ?? $url),
            'description' => (string)($ev['description'] ?? ''),
            'location' => $location,
            'performer' => [],
        ];
        $jobBand = (string)q('SELECT band_name FROM ' . seed_table('seed_jobs') . ' WHERE id=?', [$jobId])->fetchColumn();
        foreach ((array)($item['bands'] ?? []) as $performer) {
            $performerName = is_array($performer)
                ? trim((string)($performer['name'] ?? ''))
                : (is_string($performer) ? trim($performer) : '');
            if ($performerName !== '') {
                $performerData = ['name' => $performerName];
                $performerCountry = strtoupper(trim((string)(is_array($performer) ? ($performer['country_iso2'] ?? '') : '')));
                if (preg_match('/^[A-Z]{2}$/', $performerCountry)) $performerData['country_iso2'] = $performerCountry;
                $performerCity = trim((string)(is_array($performer) ? ($performer['city'] ?? '') : ''));
                if ($performerCity !== '') $performerData['city'] = mb_substr($performerCity, 0, 100);
                $performerCityCountry = strtoupper(trim((string)(is_array($performer) ? ($performer['city_country_iso2'] ?? '') : '')));
                if (preg_match('/^[A-Z]{2}$/', $performerCityCountry)) $performerData['city_country_iso2'] = $performerCityCountry;
                $playTime = trim((string)(is_array($performer) ? ($performer['time_play'] ?? '') : ''));
                if (preg_match('/^\d{1,2}:\d{2}$/', $playTime)) $performerData['time_play'] = $playTime;
                $role = trim((string)(is_array($performer) ? ($performer['role'] ?? '') : ''));
                if ($role !== '') $performerData['role'] = mb_substr($role, 0, 30);
                $genreId = is_array($performer) ? (int)($performer['genre_id'] ?? 0) : 0;
                if ($genreId > 0) $performerData['genre_id'] = $genreId;
                $performerData['sort_order'] = count($schema['performer']);
                $schema['performer'][] = $performerData;
            }
        }
        $performerNames = array_map(static fn(array $p): string => mb_strtolower($p['name']), $schema['performer']);
        if ($jobBand !== '' && !in_array(mb_strtolower($jobBand), $performerNames, true)) {
            $schema['performer'][] = ['name' => $jobBand];
        }
        $ok = seed_live_save_event($jobId, $sourceId, $schema, $url, (string)$jobBand, (string)($ev['country_iso2'] ?? ''), 1900, 2099);
        if ($ok) q('UPDATE ' . seed_table('seed_jobs') . ' SET events_found=events_found+1 WHERE id=?', [$jobId]);
        json_out(['ok' => $ok, 'source_id' => $sourceId]);
    }

    if ($sub === 'done' && ($_SERVER['REQUEST_METHOD'] ?? '') === 'POST') {
        $d = $body(); $jobId = max(0, (int)($d['job_id'] ?? 0));
        $status = (string)($d['status'] ?? 'completed');
        if ($jobId < 1 || !in_array($status, ['completed','error','queued','cancelled'], true)) json_out(['error' => 'invalid_status'], 422);
        $stats = is_array($d['stats'] ?? null) ? $d['stats'] : [];
        q('UPDATE ' . seed_table('seed_jobs') . ' SET status=?,search_iterations=?,pages_visited=?,events_found=?,events_verified=?,error_message=?,finished_at=? WHERE id=? AND status <> \'cancelled\'', [
            $status, (int)($stats['queries'] ?? 0), (int)($stats['pages'] ?? 0), (int)($stats['events'] ?? 0),
            (int)($stats['verified'] ?? 0), isset($d['error']) ? mb_substr((string)$d['error'],0,3500) : null,
            $status === 'queued' ? null : time(), $jobId
        ]);
        json_out(['ok' => true]);
    }
    json_out(['error' => 'not_found'], 404);
}

// Deployment marker: isolated Python seed API, including retry/progress endpoints.
