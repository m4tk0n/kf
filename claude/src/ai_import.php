<?php
// src/ai_import.php
declare(strict_types=1);

/**
 * Import balíčků z externího workeru (GitHub Actions) a fronta kapel k procházení.
 * Všechna porovnávání jdou přes `name` (kolace utf8mb4_unicode_ci = bez ohledu na diakritiku a velikost písmen),
 * nikdy přes name_ascii. Sloupec name_ascii plní jen stávající kód aplikace (kf_*_pending_create, kf_city_resolve_or_create).
 */

if (!function_exists('json_out')) {
    function json_out(array $data, int $code = 200): never
    {
        http_response_code($code);
        header('Content-Type: application/json; charset=utf-8');
        header('Cache-Control: no-store');
        echo json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
        exit;
    }
}

function ai_uid(): int
{
    return (int)cfg('users.ai_user_id', 1);
}

function ai_str(mixed $v, int $max): string
{
    return is_string($v) ? mb_substr(trim($v), 0, $max) : '';
}

function ai_country_id(string $iso2): int
{
    $iso2 = strtoupper(trim($iso2));
    if (!preg_match('/^[A-Z]{2}$/', $iso2)) {
        return 0;
    }
    return (int)(q('SELECT id FROM ' . tbl('countries') . ' WHERE iso2 = ?', [$iso2])->fetchColumn() ?: 0);
}

/** Země, jejichž kapely se procházejí (výchozí CZ, SK). */
function ai_crawl_countries(): array
{
    return array_map('strtoupper', (array)cfg('ai_import.crawl_countries', ['CZ', 'SK']));
}

function ai_genre_id(string $name): int
{
    if ($name !== '') {
        $id = q('SELECT id FROM ' . tbl('genres') . ' WHERE name COLLATE utf8mb4_unicode_ci = ? LIMIT 1', [$name])->fetchColumn();
        if ($id !== false) {
            return (int)$id;
        }
    }
    $def = (string)cfg('ai_import.default_genre', 'Punk rock');
    $id = q('SELECT id FROM ' . tbl('genres') . ' WHERE name COLLATE utf8mb4_unicode_ci = ? LIMIT 1', [$def])->fetchColumn();
    if ($id === false) {
        $id = q('SELECT MIN(id) FROM ' . tbl('genres'))->fetchColumn();
    }
    return (int)$id;
}

function ai_pending_id(string $type, string $title, ?string $date): int
{
    return (int)(q(
        'SELECT id FROM ' . tbl('pending') . ' WHERE type = ? AND title COLLATE utf8mb4_unicode_ci = ? AND date_from <=> ? LIMIT 1',
        [(int)cfg('enums.pending_type.' . $type), $title, $date]
    )->fetchColumn() ?: 0);
}

/** Doplní do pending JSON informace o původu (zdroje, nevyřešené vazby) a nastaví source_url. */
function ai_pending_mark(int $id, string $src, array $meta): void
{
    q('UPDATE ' . tbl('pending') . ' SET source_url = ? WHERE id = ?', [mb_substr($src, 0, 255), $id]);
    $rel = json_bucket_rel('pending', $id);
    $j = json_read_file($rel);
    $j['ai'] = $meta + ['source_url' => $src];
    json_write_file($rel, $j, true);
}

function ai_json_merge(string $bucket, int $id, array $extra): void
{
    $rel = json_bucket_rel($bucket, $id);
    json_write_file($rel, array_merge(json_read_file($rel), $extra), true);
}

/** @return array{id:int,pending:int,created:bool,error:?string} */
function ai_resolve_venue(array $vn, bool $publish, string $src, array $meta): array
{
    $uid = ai_uid();
    $name = ai_str($vn['name'] ?? '', 120);
    $city = ai_str($vn['city'] ?? '', 120);
    $cid = ai_country_id((string)($vn['country_iso2'] ?? ''));
    $out = ['id' => 0, 'pending' => 0, 'created' => false, 'error' => null];
    if ($name === '' || $cid < 1 || !kf_form_valid_city($city)) {
        $out['error'] = 'venue_incomplete';
        return $out;
    }
    $cityId = kf_city_existing_id(0, $city, $cid);
    if ($cityId > 0) {
        $id = q('SELECT id FROM ' . tbl('venues') . ' WHERE name COLLATE utf8mb4_unicode_ci = ? AND city_id = ? LIMIT 1', [$name, $cityId])->fetchColumn();
        if ($id !== false) {
            $out['id'] = (int)$id;
            return $out;
        }
    }
    $lat = is_numeric($vn['lat'] ?? null) ? (float)$vn['lat'] : null;
    $lng = is_numeric($vn['lng'] ?? null) ? (float)$vn['lng'] : null;
    $maps = '';
    if ($lat !== null && $lng !== null && abs($lat) <= 90 && abs($lng) <= 180) {
        $maps = sprintf('https://www.google.com/maps?q=%.6F,%.6F', $lat, $lng);
    }
    $v = kf_venue_clean([
        'name' => $name, 'city_id' => $cityId, 'city_name' => $city, 'country_id' => $cid,
        'address' => ai_str($vn['address'] ?? '', 255), 'www' => ai_str($vn['www'] ?? '', 300),
        'google_maps' => $maps, 'description' => ai_str($vn['description'] ?? '', 5000),
    ]);
    if ($v['www'] !== '' && !kf_form_valid_url($v['www'])) {
        $v['www'] = '';
    }
    $errs = kf_venue_validate($v);
    if ($errs) {
        $out['error'] = 'venue_invalid:' . implode(',', $errs); // typicky "location": chybí adresa i souřadnice
        return $out;
    }
    if (!$publish) {
        $pid = ai_pending_id('venue', $name, null);
        if ($pid > 0) {
            $out['pending'] = $pid;
            return $out;
        }
        $pid = kf_venue_pending_create($v, null, $uid);
        ai_pending_mark($pid, $src, $meta + ['lat' => $lat, 'lng' => $lng]);
        $out['pending'] = $pid;
        $out['created'] = true;
        return $out;
    }
    $id = kf_venue_publish($v, null, $uid);
    if ($lat !== null && $lng !== null) {
        ai_json_merge('venues', $id, ['lat' => round($lat, 6), 'lng' => round($lng, 6)]);
    }
    $out['id'] = $id;
    $out['created'] = true;
    return $out;
}

/** @return array{id:int,pending:int,created:bool,country:string,error:?string} */
function ai_resolve_band(array $b, bool $publish, string $src, array $meta): array
{
    $uid = ai_uid();
    $name = ai_str($b['name'] ?? '', 120);
    $iso = strtoupper(ai_str($b['country_iso2'] ?? '', 2));
    $cid = ai_country_id($iso);
    $out = ['id' => 0, 'pending' => 0, 'created' => false, 'country' => $iso, 'error' => null];
    if ($name === '') {
        $out['error'] = 'band_name';
        return $out;
    }
    // Existující kapela: se známou zemí jen ze stejné země, jinak podle názvu.
    if ($cid > 0) {
        $row = q(
            'SELECT b.id FROM ' . tbl('bands') . ' b JOIN ' . tbl('cities') . ' c ON c.id = b.city_id
             WHERE b.name COLLATE utf8mb4_unicode_ci = ? AND c.country_id = ? ORDER BY b.id LIMIT 1',
            [$name, $cid]
        )->fetchColumn();
    } else {
        $row = q('SELECT id FROM ' . tbl('bands') . ' WHERE name COLLATE utf8mb4_unicode_ci = ? ORDER BY id LIMIT 1', [$name])->fetchColumn();
        if ($row !== false) {
            $out['country'] = (string)q(
                'SELECT co.iso2 FROM ' . tbl('bands') . ' b JOIN ' . tbl('cities') . ' c ON c.id = b.city_id
                 JOIN ' . tbl('countries') . ' co ON co.id = c.country_id WHERE b.id = ?',
                [(int)$row]
            )->fetchColumn();
        }
    }
    if ($row !== false) {
        $out['id'] = (int)$row;
        return $out;
    }
    if ($cid < 1) {
        $out['error'] = 'band_country_unknown'; // bez země kapelu nezakládáme
        return $out;
    }
    $city = ai_str($b['city'] ?? '', 120);
    if (!kf_form_valid_city($city)) {
        $city = (string)cfg('ai_import.unknown_city', 'Neuvedeno');
    }
    $cityId = kf_city_existing_id(0, $city, $cid);
    $v = kf_band_clean([
        'name' => $name, 'city_id' => $cityId, 'city_name' => $city, 'country_id' => $cid,
        'genre_id' => ai_genre_id(ai_str($b['genre'] ?? '', 60)),
        'www' => ai_str($b['www'] ?? '', 300), 'facebook' => ai_str($b['facebook'] ?? '', 300),
        'bandzone' => ai_str($b['bandzone'] ?? '', 300), 'description' => ai_str($b['description'] ?? '', 5000),
    ]);
    foreach (['www', 'facebook', 'bandzone'] as $k) {
        if ($v[$k] !== '' && !kf_form_valid_url($v[$k])) {
            $v[$k] = '';
        }
    }
    $errs = kf_band_validate($v);
    if ($errs) {
        $out['error'] = 'band_invalid:' . implode(',', $errs);
        return $out;
    }
    if (!$publish) {
        $pid = ai_pending_id('band', $name, null);
        if ($pid > 0) {
            $out['pending'] = $pid;
            return $out;
        }
        $pid = kf_band_pending_create($v, null, null, $uid);
        ai_pending_mark($pid, $src, $meta);
        $out['pending'] = $pid;
        $out['created'] = true;
        return $out;
    }
    $out['id'] = kf_band_publish($v, null, null, $uid);
    $out['created'] = true;
    return $out;
}

function ai_time(mixed $t): string
{
    $t = is_string($t) ? trim($t) : '';
    return preg_match('/^([01]\d|2[0-3]):[0-5]\d$/', $t) ? $t : '';
}

/**
 * Balíček: {source_url, verified, conflict, sources[], event{name,type,date_from,date_to,time_start,price,www,description,city,country_iso2},
 *           venue{name,city,country_iso2,address,lat,lng,www}, bands[{name,country_iso2,city,genre,time,www,facebook,bandzone}]}
 */
function ai_import_package(array $d): array
{
    $src = (string)$d['source_url'];
    $ev = (array)$d['event'];
    $verified = !empty($d['verified']);
    $publish = (bool)cfg('ai_import.auto_approve', false) || ((bool)cfg('ai_import.publish_verified', true) && $verified);
    $meta = ['verified' => $verified, 'sources' => array_values(array_slice((array)($d['sources'] ?? [$src]), 0, 10)), 'conflict' => !empty($d['conflict'])];
    $uid = ai_uid();
    $res = ['mode' => $publish ? 'publish' : 'pending', 'bands' => []];

    $types = (array)cfg('enums.event_type');
    $type = (int)($types[(string)($ev['type'] ?? 'concert')] ?? $types['concert'] ?? 1);
    $name = kf_event_name_normalize(ai_str($ev['name'] ?? '', 160));
    $from = (string)$ev['date_from'];
    $to = ai_str($ev['date_to'] ?? '', 10) ?: $from;

    // Místo konání
    $venue = ['id' => 0, 'pending' => 0, 'created' => false, 'error' => null];
    if (is_array($d['venue'] ?? null)) {
        $venue = ai_resolve_venue($d['venue'], $publish, $src, $meta);
        $res['venue'] = ['id' => $venue['id'], 'pending_id' => $venue['pending'], 'created' => $venue['created'], 'error' => $venue['error']];
    }
    // Město akce: z místa, jinak z event.city + event.country_iso2
    $cityName = ai_str($ev['city'] ?? ($d['venue']['city'] ?? ''), 120);
    $countryId = ai_country_id((string)($ev['country_iso2'] ?? ($d['venue']['country_iso2'] ?? '')));
    if ($venue['id'] > 0) {
        $vc = q('SELECT c.name, c.country_id FROM ' . tbl('venues') . ' v JOIN ' . tbl('cities') . ' c ON c.id = v.city_id WHERE v.id = ?', [$venue['id']])->fetch();
        $cityName = (string)$vc['name'];
        $countryId = (int)$vc['country_id'];
    }
    if (!kf_form_valid_city($cityName) || $countryId < 1) {
        json_out(['error' => 'event_city_unknown', 'venue' => $res['venue'] ?? null], 422);
    }

    // Kapely
    $bandRefs = [];
    $unresolved = [];
    $seen = [];
    foreach ((array)($d['bands'] ?? []) as $b) {
        if (!is_array($b)) {
            continue;
        }
        $key = mb_strtolower(ai_str($b['name'] ?? '', 120));
        if ($key === '' || isset($seen[$key])) {
            continue;
        }
        $seen[$key] = true;
        $r = ai_resolve_band($b, $publish, $src, $meta);
        $res['bands'][] = ['name' => ai_str($b['name'] ?? '', 120), 'id' => $r['id'], 'pending_id' => $r['pending'], 'created' => $r['created'], 'country' => $r['country'], 'error' => $r['error']];
        if ($r['id'] > 0) {
            $bandRefs[] = ['id' => $r['id'], 'time' => ai_time($b['time'] ?? '')];
        } else {
            $unresolved[] = ['name' => ai_str($b['name'] ?? '', 120), 'time' => ai_time($b['time'] ?? ''), 'pending_id' => $r['pending'], 'error' => $r['error']];
        }
    }

    // Akce: existuje už?
    $existing = q('SELECT id FROM ' . tbl('events') . ' WHERE name COLLATE utf8mb4_unicode_ci = ? AND date_from = ? LIMIT 1', [$name, $from])->fetchColumn();
    if ($existing === false && $venue['id'] > 0) {
        // stejné místo a den = stejná akce, i když se název mezi zdroji liší
        $existing = q('SELECT id FROM ' . tbl('events') . ' WHERE venue_id = ? AND date_from = ? LIMIT 1', [$venue['id'], $from])->fetchColumn();
    }
    if ($existing !== false) {
        $eid = (int)$existing;
        $added = 0;
        if ($publish) {
            $have = array_map('intval', q('SELECT band_id FROM ' . tbl('event_bands') . ' WHERE event_id = ?', [$eid])->fetchAll(PDO::FETCH_COLUMN));
            $order = (int)q('SELECT COALESCE(MAX(sort_order), 0) FROM ' . tbl('event_bands') . ' WHERE event_id = ?', [$eid])->fetchColumn();
            foreach ($bandRefs as $b) {
                if (in_array($b['id'], $have, true) || $order >= 255) {
                    continue;
                }
                q(
                    'INSERT INTO ' . tbl('event_bands') . ' (event_id, band_id, sort_order, time_play) VALUES (?, ?, ?, ?)',
                    [$eid, $b['id'], ++$order, $b['time'] !== '' ? $b['time'] . ':00' : null]
                );
                $added++;
            }
            $j = json_read_file(json_bucket_rel('events', $eid));
            $srcs = array_values(array_unique(array_merge((array)($j['sources'] ?? []), $meta['sources'])));
            ai_json_merge('events', $eid, ['sources' => array_slice($srcs, 0, 20)]);
        }
        return $res + ['status' => 'event_exists', 'event_id' => $eid, 'bands_added' => $added];
    }
    if (!$publish && ai_pending_id('event', $name, $from) > 0) {
        return $res + ['status' => 'pending_exists', 'pending_id' => ai_pending_id('event', $name, $from)];
    }

    $v = [
        'name' => $name, 'type' => $type, 'date_from' => $from, 'date_to' => $to, 'time_start' => ai_time($ev['time_start'] ?? ''),
        'city_id' => 0, 'city_name' => $cityName, 'country_id' => $countryId, 'venue_id' => $venue['id'],
        'description' => ai_str($ev['description'] ?? '', 5000), 'www' => ai_str($ev['www'] ?? '', 300), 'bands' => $bandRefs,
    ];
    if ($v['www'] !== '' && !kf_form_valid_url($v['www'])) {
        $v['www'] = '';
    }
    $err = kf_event_validate($v);
    if ($err) {
        json_out(['error' => 'event_invalid', 'fields' => $err], 422);
    }
    $extra = array_filter(['price' => ai_str($ev['price'] ?? '', 100), 'sources' => $meta['sources']], static fn($x) => $x !== '' && $x !== []);

    if ($publish) {
        $id = kf_event_publish($v, null, $uid);
        ai_json_merge('events', $id, $extra);
        return $res + ['status' => $unresolved ? 'published_partial' : 'published', 'event_id' => $id, 'unresolved_bands' => $unresolved];
    }
    $pid = kf_event_pending_create($v, null, $uid);
    ai_pending_mark($pid, $src, $meta + $extra + ['unresolved_bands' => $unresolved, 'venue_pending_id' => $venue['pending']]);
    return $res + ['status' => 'pending', 'pending_id' => $pid];
}

/** Hledání pro worker (kontrola duplicit a existence): type = band|venue|event|city. */
function ai_lookup(string $type, string $name, string $country, string $date): array
{
    $name = ai_str($name, 160);
    $cid = ai_country_id($country);
    if ($name === '') {
        return ['items' => []];
    }
    $p = [$name];
    $cc = '';
    if ($cid > 0 && $type !== 'event') {
        $cc = ' AND co.id = ?';
        $p[] = $cid;
    }
    if ($type === 'band') {
        $sql = 'SELECT b.id, b.name, c.name AS city, co.iso2 FROM ' . tbl('bands') . ' b JOIN ' . tbl('cities') . ' c ON c.id = b.city_id
                JOIN ' . tbl('countries') . ' co ON co.id = c.country_id WHERE b.name COLLATE utf8mb4_unicode_ci = ?' . $cc;
    } elseif ($type === 'venue') {
        $sql = 'SELECT v.id, v.name, c.name AS city, co.iso2 FROM ' . tbl('venues') . ' v JOIN ' . tbl('cities') . ' c ON c.id = v.city_id
                JOIN ' . tbl('countries') . ' co ON co.id = c.country_id WHERE v.name COLLATE utf8mb4_unicode_ci = ?' . $cc;
    } elseif ($type === 'city') {
        $sql = 'SELECT c.id, c.name, co.iso2 FROM ' . tbl('cities') . ' c JOIN ' . tbl('countries') . ' co ON co.id = c.country_id
                WHERE c.name COLLATE utf8mb4_unicode_ci = ?' . $cc;
    } elseif ($type === 'event') {
        $sql = 'SELECT e.id, e.name, e.date_from, e.venue_id FROM ' . tbl('events') . ' e WHERE e.name COLLATE utf8mb4_unicode_ci = ?';
        if (preg_match('/^\d{4}-\d{2}-\d{2}$/', $date)) {
            $sql .= ' AND e.date_from = ?';
            $p[] = $date;
        }
    } else {
        return ['items' => []];
    }
    return ['items' => q($sql . ' LIMIT 10', $p)->fetchAll()];
}

// ---------- Fronta kapel k procházení (jeden sdílený soubor, zámek flock) ----------

function ai_queue_file(): string
{
    return (string)cfg('ai_import.queue_file', 'data/ai_queue.json');
}

/** Přidá kapelu do fronty. Kapely mimo crawl_countries se do fronty nedávají. */
function ai_queue_add(string $name, string $country, bool $force = false, int $yearFrom = 2007, int $yearTo = 0, int $jobId = 0): array
{
    $name = ai_str($name, 120);
    $country = strtoupper(ai_str($country, 2));
    if ($name === '') {
        return ['added' => false, 'reason' => 'name'];
    }
    if ($country !== '' && !in_array($country, ai_crawl_countries(), true)) {
        return ['added' => false, 'reason' => 'foreign'];
    }
    $max = (int)cfg('ai_import.queue_max', 3000);
    if ($yearTo < 1) { $yearTo = (int)date('Y'); }
    return json_locked(ai_queue_file(), static function (array &$d) use ($name, $country, $max, $force, $yearFrom, $yearTo, $jobId): array {
        $d['items'] = $d['items'] ?? [];
        foreach ($d['items'] as $k => $it) {
            if (mb_strtolower((string)$it['name']) === mb_strtolower($name) && ($it['country'] === $country || $it['country'] === '' || $country === '')) {
                if ($it['country'] === '' && $country !== '') {
                    $d['items'][$k]['country'] = $country;
                }
                if ($force) {
                    if (($it['status'] ?? '') === 'doing') {
                        return ['added' => false, 'reason' => 'busy', 'status' => 'doing'];
                    }
                    $d['items'][$k]['status'] = 'todo';
                    $d['items'][$k]['progress'] = new stdClass();
                    $d['items'][$k]['updated'] = time();
                    $d['items'][$k]['tries'] = 0;
                    $d['items'][$k]['years_from'] = $yearFrom;
                    $d['items'][$k]['years_to'] = $yearTo;
                    $d['items'][$k]['job_id'] = $jobId;
                    return ['added' => true, 'reason' => 'requeued', 'status' => 'todo'];
                }
                return ['added' => false, 'reason' => 'known', 'status' => $it['status']];
            }
        }
        if (count($d['items']) >= $max) {
            return ['added' => false, 'reason' => 'queue_full'];
        }
        $d['items'][] = ['name' => $name, 'country' => $country, 'status' => 'todo', 'progress' => new stdClass(), 'updated' => time(), 'tries' => 0, 'years_from' => $yearFrom, 'years_to' => $yearTo, 'job_id' => $jobId];
        return ['added' => true];
    });
}

/** Přidělí další kapelu ke zpracování (nedokončené "doing" starší než claim_ttl se berou znovu). */
function ai_queue_next(): array
{
    $ttl = (int)cfg('ai_import.queue_claim_ttl_sec', 3600);
    $maxTries = (int)cfg('ai_import.queue_max_tries', 5);
    $result = json_locked(ai_queue_file(), static function (array &$d) use ($ttl, $maxTries): array {
        $now = time();
        foreach (($d['items'] ?? []) as $k => $it) {
            $stale = $it['status'] === 'doing' && ($now - (int)$it['updated']) > $ttl;
            if (($it['status'] === 'todo' || $stale) && (int)$it['tries'] < $maxTries) {
                $d['items'][$k]['status'] = 'doing';
                $d['items'][$k]['updated'] = $now;
                $d['items'][$k]['tries'] = (int)$it['tries'] + 1;
                return ['band' => ['name' => $it['name'], 'country' => $it['country'], 'progress' => $it['progress'], 'years_from' => (int)($it['years_from'] ?? 2007), 'years_to' => (int)($it['years_to'] ?? date('Y')), 'job_id' => (int)($it['job_id'] ?? 0)]];
            }
        }
        return ['band' => null];
    });
    $jobId = (int)($result['band']['job_id'] ?? 0);
    if ($jobId > 0 && function_exists('seed_table_exists') && seed_table_exists('seed_jobs')) {
        q(
            'UPDATE ' . seed_table('seed_jobs') . ' SET status = ?, started_at = COALESCE(started_at, ?), error_message = NULL WHERE id = ?',
            ['running', time(), $jobId]
        );
    }
    return $result;
}

function ai_queue_update(string $name, string $country, string $status, array $progress, int $jobId = 0): array
{
    if (!in_array($status, ['todo', 'done', 'failed'], true)) {
        return ['ok' => false];
    }
    $country = strtoupper($country);
    return json_locked(ai_queue_file(), static function (array &$d) use ($name, $country, $status, $progress, $jobId): array {
        foreach (($d['items'] ?? []) as $k => $it) {
            if (mb_strtolower((string)$it['name']) === mb_strtolower($name) && ($it['country'] === $country || $country === '')) {
                $d['items'][$k]['status'] = $status;
                $d['items'][$k]['progress'] = $progress ?: new stdClass();
                $d['items'][$k]['updated'] = time();
                if ($status === 'done') {
                    $d['items'][$k]['tries'] = 0;
                }
                $storedJobId = $jobId > 0 ? $jobId : (int)($it['job_id'] ?? 0);
                if ($storedJobId > 0 && function_exists('seed_table_exists') && seed_table_exists('seed_jobs')) {
                    $jobStatus = $status === 'done' ? 'completed' : ($status === 'failed' ? 'error' : 'queued');
                    $finished = in_array($status, ['done', 'failed'], true) ? time() : null;
                    q(
                        'UPDATE ' . seed_table('seed_jobs') . '
                         SET status = ?, search_iterations = ?, pages_visited = ?, events_found = ?, events_verified = ?,
                             error_message = ?, finished_at = ?
                         WHERE id = ?',
                        [
                            $jobStatus,
                            (int)($progress['search_queries'] ?? 0),
                            (int)($progress['fetched_pages'] ?? 0),
                            (int)($progress['events_merged'] ?? 0),
                            (int)($progress['events_verified'] ?? 0),
                            isset($progress['last_error']) ? mb_substr((string)$progress['last_error'], 0, 4000) : null,
                            $finished,
                            $storedJobId,
                        ]
                    );
                }
                return ['ok' => true];
            }
        }
        return ['ok' => false];
    });
}

function ai_queue_refresh(): array
{
    $interval = max(3600, (int)cfg('ai_import.queue_recheck_sec', 604800));
    return json_locked(ai_queue_file(), static function (array &$d) use ($interval): array {
        $now = time();
        $requeued = 0;
        foreach (($d['items'] ?? []) as $k => $it) {
            if (($it['status'] ?? '') === 'done' && ($now - (int)($it['updated'] ?? 0)) >= $interval) {
                $d['items'][$k]['status'] = 'todo';
                $d['items'][$k]['progress'] = ['recheck' => true, 'previous_progress' => $it['progress'] ?? []];
                $d['items'][$k]['updated'] = $now;
                $d['items'][$k]['tries'] = 0;
                $requeued++;
            }
        }
        return ['requeued' => $requeued, 'interval_sec' => $interval];
    });
}

function ai_queue_stats(): array
{
    $c = ['todo' => 0, 'doing' => 0, 'done' => 0, 'failed' => 0];
    foreach ((json_read_file(ai_queue_file())['items'] ?? []) as $it) {
        $c[$it['status']] = ($c[$it['status']] ?? 0) + 1;
    }
    return $c;
}
