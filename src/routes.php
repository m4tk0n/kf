<?php
// src/routes.php
declare(strict_types=1);

function post_str(string $key, int $max = 255): string
{
    $v = $_POST[$key] ?? '';
    return is_string($v) ? mb_substr(trim($v), 0, $max) : '';
}

/** Kdo nemá oprávnění: 403 + záznam do bezpečnostního logu (hosté i uživatelé). */
function guard(string $action, ?array $rec = null): array
{
    $u = require_login();
    require_can($action, $rec);
    return $u;
}

/** Citlivé akce vyžadují nedávné přihlášení: jinak se uživatel znovu přihlásí u svého poskytovatele a vrátí se zpět. */
function require_fresh(string $backPath): void
{
    if (auth_is_fresh()) {
        return;
    }
    $u = auth_real_resolve();
    $prov = $u !== null ? oauth_provider_name((int)$u['provider']) : null;
    if ($prov === null) {
        abort(403, t('error.403'));
    }
    security_log('fresh_login_required', ['user_id' => $u['id']]);
    header('Location: ' . oauth_login_url($prov, $backPath), true, 303);
    exit;
}

function route_home(): never
{
    page(t('nav.home'), 'home');
}

function route_login(): never
{
    $next = safe_next((string)($_GET['next'] ?? ''), '');
    if (auth_resolve() !== null) {
        redirect($next);
    }
    page(t('nav.login'), 'login', ['providers' => oauth_available(), 'next' => $next]);
}

function route_login_confirm(): never
{
    $pending = oauth_pending_payload();
    if ($pending === null) {
        oauth_pending_cookie_set('', time() - 86400);
        redirect('login?m=oauth_failed');
    }
    page(t('login.confirm.title'), 'login_confirm', ['expires' => (int)$pending['e']]);
}

function route_login_confirm_post(): never
{
    $pending = oauth_pending_payload();
    if ($pending === null) {
        oauth_pending_cookie_set('', time() - 86400);
        redirect('login?m=oauth_failed');
    }
    $action = post_str('action', 10);
    oauth_pending_cookie_set('', time() - 86400);
    if ($action === 'cancel') {
        redirect('login');
    }
    if ($action !== 'confirm') {
        redirect('login?m=oauth_failed');
    }
    $user = user_get((int)$pending['u']);
    if ($user === null || (int)$user['user_state'] === (int)cfg('enums.user_state.deleted')) {
        redirect('login?m=account_inactive');
    }
    session_login_replace((int)$pending['u']);
    redirect(safe_next((string)($pending['nx'] ?? ''), ''));
}

function route_oauth_start(array $m): never
{
    oauth_start($m[1], (string)($_GET['next'] ?? ''));
}

function route_oauth_callback(array $m): never
{
    oauth_callback($m[1]);
}

function route_logout(): never
{
    session_destroy_current();
    redirect('');
}

function route_lang(): never
{
    $lang = post_str('lang', 5);
    if (lang_valid($lang)) {
        $u = auth_resolve();
        if ($u !== null) {
            user_set_lang((int)$u['id'], $lang);
        } else {
            lang_set_cookie($lang);
        }
    }
    redirect(post_str('next', 300));
}

function route_profile(): never
{
    $u = guard('edit_profile');
    $prof = user_profile_get((int)$u['id']);
    page(t('menu.profile'), 'profile', [
        'email' => (string)($prof['email'] ?? ''),
        'email_verified' => !empty($prof['email_verified']),
        'provider' => (string)oauth_provider_name((int)$u['provider']),
        'fresh' => auth_is_fresh(),
        'can_delete' => can('delete_account'),
    ]);
}

function route_profile_post(): never
{
    $u = guard('edit_profile');
    $action = post_str('action', 20);
    if ($action === 'name') {
        redirect(user_rename((int)$u['id'], post_str('display_name', 200)) ? 'profile?m=saved' : 'profile?m=invalid');
    }
    if ($action === 'lang') {
        user_set_lang((int)$u['id'], post_str('lang', 5));
        redirect('profile?m=saved');
    }
    redirect('profile');
}

function route_profile_delete(): never
{
    $u = guard('delete_account');
    require_fresh('profile');
    if (post_str('confirm', 5) !== '1') {
        redirect('profile?m=confirm_needed');
    }
    security_log('account_deleted', ['user_id' => $u['id']]);
    user_delete((int)$u['id']);
    if (!empty($u['is_impersonating'])) {
        debug_test_profiles_cookie_clear();
    } else {
        session_clear_cookie();
    }
    redirect('?m=account_deleted');
}

function route_filters(): never
{
    $u = guard('edit_profile');
    $f = filters_get((int)$u['id']);
    $options = [];
    foreach ((array)cfg('filters.sections') as $section => $fields) {
        foreach ($fields as $field) {
            $options[$section][$field] = filters_options((string)$section, (string)$field);
        }
    }
    page(t('menu.filters'), 'filter_page', [
        'filter_mode' => 'profile',
        'section' => 'events',
        'filters' => $f,
        'options' => $options,
    ]);
}

function route_filters_post(): never
{
    $u = guard('edit_profile');
    filters_save((int)$u['id'], $_POST);
    redirect('filters?m=filters_saved&clear_filter_session=1');
}

/** Rychlé filtry platné pouze pro aktuální relaci a právě vybranou sekci katalogu. */
function route_quick_filters(): never
{
    $section = (string)($_GET['s'] ?? 'events');
    if (!in_array($section, ['events', 'bands', 'venues'], true)) {
        $section = 'events';
    }

    $user = auth_resolve();
    $filters = $user !== null
        ? filters_get((int)$user['id'])
        : ['show_all' => true, 'none' => false, 'sets' => []];

    // Výchozí výběr se při show_all řídí příznakem; není nutné vypisovat všechna ID.
    $baseSets = (array)$filters['sets'];

    $options = [];
    foreach ((array)cfg('filters.sections') as $kind => $fields) {
        foreach ($fields as $field) {
            $options[$kind][$field] = filters_options((string)$kind, (string)$field);
        }
        $options[$kind]['countries'] = filters_quick_country_options((string)$kind);
    }

    $backParams = ['s' => $section];
    foreach (['q', 'p', 'd', 'k', 'fav'] as $key) {
        if (isset($_GET[$key]) && is_scalar($_GET[$key]) && (string)$_GET[$key] !== '') {
            $backParams[$key] = (string)$_GET[$key];
        }
    }

    page(t('filters.quick_title'), 'filter_page', [
        'filter_mode' => 'quick',
        'section' => $section,
        'options' => $options,
        'base_state' => ['show_all' => (bool)$filters['show_all'], 'sets' => $baseSets],
        'back_url' => url('') . '?' . http_build_query($backParams),
    ]);
}

function admin_error_flash(string $code): string
{
    return $code === '' ? 'saved' : ['last_admin' => 'last_admin', 'denied' => 'denied', 'invalid' => 'invalid', 'not_found' => 'invalid'][$code] ?? 'denied';
}

function route_admin_users(): never
{
    guard('manage_users');
    $per = (int)cfg('paging.per_page_users');
    $pageNo = max(1, (int)($_GET['page'] ?? 1));
    $total = (int)q('SELECT COUNT(*) FROM ' . tbl('users'))->fetchColumn();
    $pages = max(1, (int)ceil($total / $per));
    $pageNo = min($pageNo, $pages);
    $rows = q(
        'SELECT id, provider, display_name, role, user_state, approved_count, last_login_at FROM ' . tbl('users')
        . ' ORDER BY id LIMIT ' . $per . ' OFFSET ' . (($pageNo - 1) * $per)
    )->fetchAll();
    page(t('menu.users'), 'users', ['rows' => $rows, 'page_no' => $pageNo, 'pages' => $pages, 'total' => $total]);
}

function route_admin_users_post(): never
{
    guard('manage_users');
    require_fresh('admin/users');
    $id = (int)post_str('id', 10);
    $action = post_str('action', 10);
    $back = 'admin/users?page=' . max(1, (int)post_str('page', 6));
    $sep = '&m=';
    if ($action === 'save') {
        $err = user_change_role($id, (int)post_str('role', 3));
        if ($err === '') {
            $err = user_change_state($id, (int)post_str('state', 3));
        }
        redirect($back . $sep . admin_error_flash($err));
    }
    if ($action === 'delete') {
        $err = user_admin_delete($id);
        redirect($back . $sep . ($err === '' ? 'user_deleted' : admin_error_flash($err)));
    }
    if ($action === 'logout') {
        $t = user_get($id);
        if ($t !== null && can('change_state', $t)) {
            session_destroy_user($id);
            security_log('sessions_revoked', ['target' => $id]);
            redirect($back . $sep . 'sessions_revoked');
        }
        redirect($back . $sep . 'denied');
    }
    redirect($back);
}

/** Posledních $n řádků textového souboru (čte jen konec souboru). */
function tail_lines(string $rel, int $n): array
{
    $f = abs_path($rel);
    if (!is_file($f)) {
        return [];
    }
    $size = (int)filesize($f);
    $fh = fopen($f, 'rb');
    if (!$fh) {
        return [];
    }
    fseek($fh, max(0, $size - 16384));
    $raw = (string)stream_get_contents($fh);
    fclose($fh);
    $lines = array_values(array_filter(explode("\n", $raw), static fn(string $l): bool => $l !== ''));
    return array_slice($lines, -$n);
}

function count_files_limited(string $absDir, int $limit): int
{
    if (!is_dir($absDir)) {
        return 0;
    }
    $n = 0;
    $it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($absDir, FilesystemIterator::SKIP_DOTS));
    foreach ($it as $f) {
        if ($f->isFile() && ++$n >= $limit) {
            break;
        }
    }
    return $n;
}

function route_admin_settings(): never
{
    guard('settings');
    $names = array_map(static fn($n): string => (string)cfg('db.prefix') . $n, array_values((array)cfg('db.tables')));
    $in = implode(',', array_fill(0, count($names), '?'));
    $dbBytes = (int)q('SELECT COALESCE(SUM(data_length + index_length), 0) FROM information_schema.TABLES WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME IN (' . $in . ')', $names)->fetchColumn();
    $byRole = [];
    foreach (q('SELECT role, COUNT(*) AS n FROM ' . tbl('users') . ' GROUP BY role ORDER BY role')->fetchAll() as $r) {
        $byRole[(int)$r['role']] = (int)$r['n'];
    }
    $inodeLimit = (int)cfg('storage.max_inodes');
    $files = count_files_limited(abs_path((string)cfg('paths.data')), $inodeLimit) + count_files_limited(abs_path((string)cfg('paths.img')), $inodeLimit);
    $cron = json_read_file((string)cfg('cron.state_file'));
    page(t('menu.settings'), 'settings', [
        'db_mb' => round($dbBytes / 1048576, 2),
        'db_max' => (int)cfg('storage.max_db_mb'),
        'files' => $files,
        'files_max' => $inodeLimit,
        'by_role' => $byRole,
        'pending' => pending_count(),
        'cron_last' => (int)($cron['last_run'] ?? 0),
        'log' => tail_lines((string)cfg('storage.security_log_file'), 30),
    ]);
}


/** Databázové nástroje jsou dostupné výhradně nejvyššímu administrátorovi (user ID 2). */
function route_db(): never
{
    require_login();
    $u = auth_real_resolve();
    if ($u === null || (int)$u['id'] !== 2) {
        security_log('forbidden', ['action' => 'db']);
        abort(403, 'Přístup odepřen');
    }
    page(t('menu.db'), 'db');
}


/** Seed nástroje jsou dostupné pouze skutečnému, aktivnímu uživateli ID 2. */
function seed_admin_guard(): void
{
    require_login();
    $u = auth_real_resolve();
    if ($u === null || (int)$u['id'] !== 2 || (int)($u['user_state'] ?? 0) !== (int)cfg('enums.user_state.active')) {
        security_log('forbidden', ['action' => 'seed_admin']);
        abort(403, 'Přístup odepřen');
    }
}

function seed_table(string $suffix): string
{
    if (!preg_match('/^seed_[a-z0-9_]+$/', $suffix)) {
        throw new InvalidArgumentException('Neplatná seed tabulka.');
    }
    $name = (string)cfg('db.prefix') . $suffix;
    return chr(96) . str_replace(chr(96), chr(96) . chr(96), $name) . chr(96);
}

function seed_table_exists(string $suffix): bool
{
    return (int)q(
        'SELECT COUNT(*) FROM information_schema.TABLES WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = ?',
        [(string)cfg('db.prefix') . $suffix]
    )->fetchColumn() > 0;
}

/** Našeptávač kapel napříč produkcí, pending a seed databází. */
function seed_band_suggest(): never
{
    $query = trim(is_string($_GET['q'] ?? null) ? $_GET['q'] : '');
    $query = mb_substr($query, 0, 80);
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    if (mb_strlen($query) < 2) {
        echo json_encode(['items' => []], JSON_UNESCAPED_UNICODE);
        exit;
    }
    $like = '%' . addcslashes($query, '\\\\%_') . '%';
    $items = [];

    foreach (q(
        'SELECT b.id, b.name, co.iso2 AS country_code
         FROM ' . tbl('bands') . ' b
         LEFT JOIN ' . tbl('cities') . ' c ON c.id = b.city_id
         LEFT JOIN ' . tbl('countries') . ' co ON co.id = c.country_id
         WHERE b.name LIKE ? ORDER BY b.name LIMIT 15',
        [$like]
    )->fetchAll() as $row) {
        $items[] = ['id' => (int)$row['id'], 'name' => (string)$row['name'], 'country' => (string)($row['country_code'] ?? ''), 'source' => 'production'];
    }

    foreach (q(
        'SELECT id, title AS name FROM ' . tbl('pending') . ' WHERE type = ? AND title LIKE ? ORDER BY title LIMIT 15',
        [(int)cfg('enums.pending_type.band'), $like]
    )->fetchAll() as $row) {
        $items[] = ['id' => (int)$row['id'], 'name' => (string)$row['name'], 'country' => '', 'source' => 'pending'];
    }

    if (seed_table_exists('seed_bands')) {
        foreach (q(
            'SELECT id, name, country_code, matched_band_id FROM ' . seed_table('seed_bands') . ' WHERE name LIKE ? ORDER BY name LIMIT 15',
            [$like]
        )->fetchAll() as $row) {
            $items[] = ['id' => (int)$row['id'], 'name' => (string)$row['name'], 'country' => (string)($row['country_code'] ?? ''), 'source' => 'seed', 'matched_band_id' => (int)($row['matched_band_id'] ?? 0)];
        }
    }

    // Stejný název sloučíme do jednoho výsledku a zobrazíme všechny dostupné zdroje.
    $grouped = [];
    foreach ($items as $item) {
        $key = mb_strtolower(preg_replace('/\\s+/u', ' ', trim($item['name'])));
        if (!isset($grouped[$key])) {
            $grouped[$key] = $item + ['sources' => []];
        }
        $grouped[$key]['sources'][] = $item['source'];
        if ($grouped[$key]['country'] === '' && $item['country'] !== '') {
            $grouped[$key]['country'] = $item['country'];
        }
        // Pokud už existuje produkční záznam, je primárním výběrem.
        $priority = ['production' => 0, 'pending' => 1, 'seed' => 2];
        if ($priority[$item['source']] < $priority[$grouped[$key]['source']]) {
            $grouped[$key]['id'] = $item['id'];
            $grouped[$key]['source'] = $item['source'];
        }
    }
    $result = [];
    foreach ($grouped as $item) {
        $item['sources'] = array_values(array_unique($item['sources']));
        $result[] = $item;
    }
    usort($result, static fn(array $a, array $b): int => strcasecmp($a['name'], $b['name']));
    echo json_encode(['items' => array_slice($result, 0, 20)], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

/** Vyhledávací test je samostatný nástroj; nezakládá Seed úlohu ani historii. */
function route_seed_test_query(): never
{
    seed_admin_guard();
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    // Přímý režim: zadání URL provede skutečný HTTP GET ze serveru.
    $directUrl = trim(post_str('url', 2048));
    if ($directUrl !== '') {
        if (!filter_var($directUrl, FILTER_VALIDATE_URL) || !preg_match('~^https?://~i', $directUrl)) {
            http_response_code(400);
            echo json_encode(['error' => 'Zadej platnou HTTP nebo HTTPS URL.'], JSON_UNESCAPED_UNICODE);
            exit;
        }
        try {
            $response = http_request($directUrl, [
                'method' => 'GET', 'timeout' => 20, 'max_bytes' => 524288, 'max_redirects' => 4,
                'headers' => ['Accept: text/html,application/xhtml+xml,application/json,text/plain,*/*'],
            ]);
            $contentType = (string)($response['headers']['content-type'] ?? '');
            $body = (string)$response['body'];
            $title = '';
            if (preg_match('~<title[^>]*>(.*?)</title>~is', $body, $match)) {
                $title = trim(html_entity_decode(strip_tags($match[1]), ENT_QUOTES | ENT_HTML5, 'UTF-8'));
            }
            $decoded = json_decode($body, true);
            if (json_last_error() === JSON_ERROR_NONE && is_array($decoded)) {
                $output = json_encode($decoded, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
            } elseif (stripos($contentType, 'html') !== false || preg_match('~<html|<!doctype~i', $body)) {
                $clean = preg_replace('~<(script|style|noscript|svg)[^>]*>.*?</\\\\1>~is', ' ', $body) ?? $body;
                $output = trim(preg_replace('/[ \\t]+/u', ' ', html_entity_decode(strip_tags($clean), ENT_QUOTES | ENT_HTML5, 'UTF-8')) ?? '');
            } else {
                $output = trim($body);
            }
            echo json_encode([
                'source' => 'Přímé načtení URL', 'url' => (string)$response['url'],
                'status' => (int)$response['status'], 'bytes' => strlen($body),
                'content_type' => $contentType, 'title' => $title,
                'result' => mb_substr($output !== '' ? $output : 'Server vrátil prázdné tělo odpovědi.', 0, 30000),
            ], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
        } catch (Throwable $e) {
            http_response_code(502);
            echo json_encode(['error' => $e->getMessage()], JSON_UNESCAPED_UNICODE);
        }
        exit;
    }
    $source = post_str('source', 20);
    $query = mb_substr(trim(post_str('query', 250)), 0, 250);
    $targets = [
        'google' => ['label' => 'Google', 'url' => 'https://www.google.com/search?q=' . rawurlencode($query)],
        'bing' => ['label' => 'Bing', 'url' => 'https://www.bing.com/search?q=' . rawurlencode($query)],
        'wiki' => ['label' => 'Wikipedia', 'url' => 'https://' . (current_lang() === 'cs' ? 'cs' : 'en') . '.wikipedia.org/w/api.php?action=query&list=search&srsearch=' . rawurlencode($query) . '&format=json&utf8=1'],
        'bandzone' => ['label' => 'Bandzone · hledání v indexu', 'url' => 'https://www.google.com/search?q=' . rawurlencode('site:bandzone.cz ' . $query)],
        'punkhudba' => ['label' => 'hudbapunk.wz.cz · hledání v indexu', 'url' => 'https://www.google.com/search?q=' . rawurlencode('(site:hudbapunk.wz.cz OR site:punkhudba.wz.cz) ' . $query)],
        'festivaly' => ['label' => 'festivaly.eu · hledání v indexu', 'url' => 'https://www.google.com/search?q=' . rawurlencode('site:festivaly.eu ' . $query)],
    ];
    if ($query === '' || !isset($targets[$source])) {
        http_response_code(400);
        echo json_encode(['error' => 'Vyber zdroj a zadej hledaný výraz.'], JSON_UNESCAPED_UNICODE);
        exit;
    }
    $target = $targets[$source];
    try {
        $response = http_request($target['url'], ['timeout' => 15, 'max_bytes' => 524288]);
        if ($response['status'] < 200 || $response['status'] >= 300) {
            throw new RuntimeException('Zdroj vrátil HTTP ' . $response['status'] . '.');
        }
        if ($source !== 'wiki' && preg_match('~(?:emsg=SG_REL|SG_REL)~i', $response['body'])) {
            $output = "Google vrátil pomocnou nebo chybovou stránku místo výsledků vyhledávání.\n"
                . "HTTP 200 potvrzuje pouze načtení stránky, nikoli úspěšné vyhledání.\n"
                . "Zkus dotaz zopakovat později nebo použij jiný zdroj.";
        } elseif ($source === 'wiki') {
            $data = json_decode($response['body'], true);
            $lines = [];
            foreach ((array)($data['query']['search'] ?? []) as $item) {
                $title = (string)($item['title'] ?? '');
                $snippet = trim(html_entity_decode(strip_tags((string)($item['snippet'] ?? '')), ENT_QUOTES | ENT_HTML5, 'UTF-8'));
                if ($title !== '') $lines[] = $title . "\n" . $snippet;
            }
            $output = $lines ? implode("\n\n", $lines) : 'Wikipedia nevrátila žádné výsledky.';
        } else {
            $html = preg_replace("~<(script|style|noscript|svg)[^>]*>.*?</\\1>~is", ' ', $response['body']) ?? $response['body'];
            $items = [];
            if (preg_match_all("~<a\\b[^>]*href=[\"']([^\"']+)[\"'][^>]*>(.*?)</a>~is", $html, $matches, PREG_SET_ORDER)) {
                foreach ($matches as $match) {
                    $href = html_entity_decode($match[1], ENT_QUOTES | ENT_HTML5, 'UTF-8');
                    $label = trim(preg_replace('/\\s+/u', ' ', html_entity_decode(strip_tags($match[2]), ENT_QUOTES | ENT_HTML5, 'UTF-8')) ?? '');
                    if ($label === '' || mb_strlen($label) < 3 || str_starts_with($href, '#') || str_starts_with($href, 'javascript:')) continue;
                    if (str_starts_with($href, '//')) $href = 'https:' . $href;
                    if (str_contains($href, 'google.com/url?')) { parse_str((string)parse_url($href, PHP_URL_QUERY), $urlParams); if (!empty($urlParams['q']) && is_string($urlParams['q'])) $href = $urlParams['q']; }
                    $items[$label] = $label . "\n" . $href;
                    if (count($items) >= 40) break;
                }
            }
            $plain = trim(preg_replace('/\\s+/u', ' ', html_entity_decode(strip_tags($html), ENT_QUOTES | ENT_HTML5, 'UTF-8')) ?? '');
            $output = $items ? implode("\n\n", array_values($items)) : ($plain !== '' ? mb_substr($plain, 0, 12000) : 'Stránka nevrátila čitelný text.');
        }
        echo json_encode(['source' => $target['label'], 'url' => $response['url'], 'status' => $response['status'], 'result' => mb_substr($output, 0, 30000)], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    } catch (Throwable $e) {
        http_response_code(502);
        echo json_encode(['error' => $e->getMessage()], JSON_UNESCAPED_UNICODE);
    }
    exit;
}

/** Vytvoří samostatnou úlohu a ihned otevře její živý log. */
function route_seed_run_post(): never
{
    seed_admin_guard();
    if (!seed_table_exists('seed_jobs') || !seed_table_exists('seed_logs')) redirect('seed/run?m=not_installed');
    if (post_str('kind', 20) !== 'band') redirect('seed/run?m=invalid');
    $source=post_str('band_source',20); $id=(int)post_str('band_id',20); $name=''; $country='';
    if($id>0 && $source==='production') {
        $row=q('SELECT b.name,co.iso2 AS country_code FROM '.tbl('bands').' b LEFT JOIN '.tbl('cities').' c ON c.id=b.city_id LEFT JOIN '.tbl('countries').' co ON co.id=c.country_id WHERE b.id=?',[$id])->fetch();
        if($row){$name=(string)$row['name'];$country=(string)($row['country_code']??'');}
    } elseif($id>0 && $source==='pending') {
        $row=q('SELECT title AS name FROM '.tbl('pending').' WHERE id=? AND type=?',[$id,(int)cfg('enums.pending_type.band')])->fetch();
        if($row){$name=(string)$row['name'];$j=json_read_file(json_bucket_rel('pending',$id));$cid=(int)($j['values']['country_id']??0);if($cid)$country=(string)(q('SELECT iso2 FROM '.tbl('countries').' WHERE id=?',[$cid])->fetchColumn()?:'');}
    } elseif($id>0 && $source==='seed' && seed_table_exists('seed_bands')) {
        $row=q('SELECT name,country_code FROM '.seed_table('seed_bands').' WHERE id=?',[$id])->fetch();
        if($row){$name=(string)$row['name'];$country=(string)($row['country_code']??'');}
    }
    $yf=(int)post_str('year_from',4);$yt=(int)post_str('year_to',4);$now=(int)date('Y');
    if($name===''||$yf<1900||$yt<$yf||$yt>$now) redirect('seed/run?m=invalid');
    try {
        q('INSERT INTO '.seed_table('seed_jobs').' (band_name,year_from,year_to,country_code,status,created_at) VALUES (?,?,?,?,?,?)',
          [$name,$yf,$yt,$country!==''?$country:null,'queued',time()]);
        $jobId=(int)db()->lastInsertId();
        redirect('seed/log?id='.$jobId);
    } catch(Throwable $e) { error_log('seed start: '.$e->getMessage()); redirect('seed/run?m=queue_error'); }
}

/** Samostatný krátký krok seed procesu, volaný stránkou živého logu (jeden dotaz nebo jedna stránka na požadavek). */
function route_seed_process(): never
{
    seed_admin_guard();
    $jobId = max(1, (int)($_GET['id'] ?? 0));
    require_once KF_ROOT . '/claude/seed/runner.php';
    seed_process_step($jobId);
}

/** Znovu zařadí neúspěšnou seed úlohu se zachováním dosavadního výzkumu. */
function route_seed_retry_post(): never
{
    seed_admin_guard();
    $jobId = max(1, (int)post_str('id', 20));
    if (!seed_table_exists('seed_jobs') || !seed_table_exists('seed_logs')) {
        redirect('seed/log?id=' . $jobId);
    }

    $job = q('SELECT id,status,search_state,year_from,year_to FROM ' . seed_table('seed_jobs') . ' WHERE id=?', [$jobId])->fetch();
    if (!$job) redirect('seed/log');

    if ((string)$job['status'] !== 'error') {
        redirect('seed/log?id=' . $jobId);
    }

    $state = json_decode((string)($job['search_state'] ?? ''), true);
    if (!is_array($state)) {
        $state = ['qi' => 0, 'urls' => [], 'seen' => [], 'events' => 0, 'band' => 0];
    }
    $queryCount = max(0, ((int)$job['year_to'] - (int)$job['year_from'] + 1) * 8);
    if ((int)($state['qi'] ?? 0) >= $queryCount) {
        $state['qi'] = 0;
    }
    // A retry starts a fresh consecutive-empty counter while preserving all other progress.
    $state['empty'] = 0;
    $checkpoint = json_encode($state, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    q(
        "UPDATE " . seed_table('seed_jobs') . " SET status='queued', error_message=NULL, finished_at=NULL, search_state=? WHERE id=? AND status='error'",
        [$checkpoint, $jobId]
    );
    q(
        'INSERT INTO ' . seed_table('seed_logs') . ' (job_id,level,message,created_at) VALUES (?,?,?,?)',
        [$jobId, 'info', 'Úloha znovu zařazena správcem. Dosavadní checkpoint a nalezená data zůstaly zachovány.', time()]
    );
    redirect('seed/log?id=' . $jobId);
}

/** Ruční ukončení aktivní seed úlohy správcem. */
function route_seed_stop_post(): never
{
    seed_admin_guard();
    $jobId = max(1, (int)post_str('id', 20));
    if (!seed_table_exists('seed_jobs') || !seed_table_exists('seed_logs')) {
        redirect('seed/log?id=' . $jobId);
    }
    $job = q('SELECT id,status FROM ' . seed_table('seed_jobs') . ' WHERE id=?', [$jobId])->fetch();
    if (!$job) redirect('seed/log');
    if (in_array((string)$job['status'], ['queued', 'running'], true)) {
        q("UPDATE " . seed_table('seed_jobs') . " SET status='cancelled',error_message=?,finished_at=? WHERE id=? AND status IN ('queued','running')",
            ['Ukončeno správcem.', time(), $jobId]);
        q('INSERT INTO ' . seed_table('seed_logs') . ' (job_id,level,message,created_at) VALUES (?,?,?,?)', [$jobId, 'warning', 'Běh byl ručně ukončen správcem.', time()]);
    }
    redirect('seed/log?id=' . $jobId);
}

/** Jednotný vstup do soukromých seed nástrojů. */
function route_seed_tool(): never
{
    seed_admin_guard();
    $section = req_path();
    $jobsExists = seed_table_exists('seed_jobs');
    $vars = ['section' => $section, 'jobs' => [], 'table_exists' => $jobsExists];

    if ($section === 'seed/suggest') {
        seed_band_suggest();
    }

    if ($section === 'seed/test') {
        page(t('seed.menu.test'), 'seed_test', $vars);
    }

    if ($section === 'seed/run') {
        page(t('seed.menu.run'), 'seed_run', $vars + [
            'seed_installed' => $jobsExists && seed_table_exists('seed_bands'),
            'year_from' => 2007,
            'year_to' => (int)date('Y'),
        ]);
    }

    if ($section === 'seed/history') {
        if ($jobsExists) {
            $vars['jobs'] = q(
                'SELECT id, band_name, year_from, year_to, country_code, status, search_iterations,
                        pages_visited, events_found, events_verified, error_message, created_at, started_at, finished_at
                 FROM ' . seed_table('seed_jobs') . ' ORDER BY id DESC LIMIT 100'
            )->fetchAll();
        }
        page(t('menu.seed_history'), 'seed_history', $vars);
    }

    if ($section === 'seed/log') {
        $exists=seed_table_exists('seed_logs');
        $jobId=max(0,(int)($_GET['id']??0));
        $vars['job']=$exists&&$jobId>0?q('SELECT id,band_name,year_from,year_to,country_code,status,search_iterations,pages_visited,events_found,error_message FROM '.seed_table('seed_jobs').' WHERE id=?',[$jobId])->fetch():null;
        if(!$vars['job']&&$exists&&$jobId===0){$vars['job']=q('SELECT id,band_name,year_from,year_to,country_code,status,search_iterations,pages_visited,events_found,error_message FROM '.seed_table('seed_jobs').' ORDER BY id DESC LIMIT 1')->fetch();$jobId=(int)($vars['job']['id']??0);}
        $vars['job_id']=$jobId;$vars['logs']=[];
        if($exists&&$jobId>0){try{$vars['logs']=q('SELECT id,level,message,created_at FROM '.seed_table('seed_logs').' WHERE job_id=? ORDER BY id ASC LIMIT 500',[$jobId])->fetchAll();}catch(Throwable $e){$exists=false;}}
        $vars['logs_exists']=$exists;
        page(t('seed.menu.log'),'seed_log',$vars);
    }

    if ($section === 'seed/review') {
        $records = [];
        $counts = [];
        foreach ([
            'seed_events' => ['label' => 'Akce', 'title' => 'name', 'date' => 'date_from'],
            'seed_bands' => ['label' => 'Kapely', 'title' => 'name', 'date' => null],
            'seed_venues' => ['label' => 'Místa', 'title' => 'name', 'date' => null],
            'seed_tours' => ['label' => 'Turné', 'title' => 'name', 'date' => null],
        ] as $suffix => $meta) {
            if (!seed_table_exists($suffix)) {
                $counts[$suffix] = null;
                continue;
            }
            $counts[$suffix] = (int)q('SELECT COUNT(*) FROM ' . seed_table($suffix) . " WHERE status = 'pending'")->fetchColumn();
            $dateSelect = $meta['date'] !== null ? ', ' . $meta['date'] . ' AS item_date' : ', NULL AS item_date';
            $rows = q(
                'SELECT id, ' . $meta['title'] . ' AS title, status, created_at' . $dateSelect
                . ' FROM ' . seed_table($suffix) . " WHERE status = 'pending' ORDER BY id DESC LIMIT 100"
            )->fetchAll();
            foreach ($rows as $row) {
                $row['kind'] = $meta['label'];
                $records[] = $row;
            }
        }
        usort($records, static fn(array $a, array $b): int => (int)$b['created_at'] <=> (int)$a['created_at']);
        $vars['counts'] = $counts;
        $vars['records'] = array_slice($records, 0, 100);
        page(t('seed.menu.review'), 'seed_review', $vars);
    }

    if ($section === 'seed/validator') {
        $checks = [];
        if (seed_table_exists('seed_jobs')) {
            $checks[] = ['name' => 'Úlohy s obráceným rozsahem let', 'count' => (int)q('SELECT COUNT(*) FROM ' . seed_table('seed_jobs') . ' WHERE year_from > year_to')->fetchColumn()];
        }
        if (seed_table_exists('seed_bands')) {
            $checks[] = ['name' => 'Kapely bez názvu nebo normalizovaného názvu', 'count' => (int)q("SELECT COUNT(*) FROM " . seed_table('seed_bands') . " WHERE TRIM(name) = '' OR TRIM(name_normalized) = ''")->fetchColumn()];
        }
        if (seed_table_exists('seed_venues')) {
            $checks[] = ['name' => 'Místa bez názvu nebo normalizovaného názvu', 'count' => (int)q("SELECT COUNT(*) FROM " . seed_table('seed_venues') . " WHERE TRIM(name) = '' OR TRIM(name_normalized) = ''")->fetchColumn()];
        }
        if (seed_table_exists('seed_events')) {
            $checks[] = ['name' => 'Akce s koncem před začátkem', 'count' => (int)q('SELECT COUNT(*) FROM ' . seed_table('seed_events') . ' WHERE date_to < date_from')->fetchColumn()];
            if (seed_table_exists('seed_venues')) {
                $checks[] = ['name' => 'Akce s neexistujícím místem', 'count' => (int)q('SELECT COUNT(*) FROM ' . seed_table('seed_events') . ' e LEFT JOIN ' . seed_table('seed_venues') . ' v ON v.id = e.venue_id WHERE e.venue_id IS NOT NULL AND v.id IS NULL')->fetchColumn()];
            }
        }
        if (seed_table_exists('seed_event_bands') && seed_table_exists('seed_events') && seed_table_exists('seed_bands')) {
            $checks[] = ['name' => 'Vazby účinkujících s chybějící akcí nebo kapelou', 'count' => (int)q('SELECT COUNT(*) FROM ' . seed_table('seed_event_bands') . ' eb LEFT JOIN ' . seed_table('seed_events') . ' e ON e.id = eb.event_id LEFT JOIN ' . seed_table('seed_bands') . ' b ON b.id = eb.band_id WHERE e.id IS NULL OR b.id IS NULL')->fetchColumn()];
        }
        if (seed_table_exists('seed_tour_events') && seed_table_exists('seed_tours') && seed_table_exists('seed_events')) {
            $checks[] = ['name' => 'Vazby turné s chybějícím turné nebo akcí', 'count' => (int)q('SELECT COUNT(*) FROM ' . seed_table('seed_tour_events') . ' te LEFT JOIN ' . seed_table('seed_tours') . ' t ON t.id = te.tour_id LEFT JOIN ' . seed_table('seed_events') . ' e ON e.id = te.event_id WHERE t.id IS NULL OR e.id IS NULL')->fetchColumn()];
        }
        if (seed_table_exists('seed_source_links')) {
            $checks[] = ['name' => 'Důkazy bez právě jedné propojené entity', 'count' => (int)q('SELECT COUNT(*) FROM ' . seed_table('seed_source_links') . ' WHERE (event_id IS NOT NULL) + (band_id IS NOT NULL) + (venue_id IS NOT NULL) + (tour_id IS NOT NULL) <> 1')->fetchColumn()];
        }
        $vars['checks'] = $checks;
        page(t('seed.menu.validator'), 'seed_validator', $vars);
    }

    if ($section === 'seed/db') {
        $suffixes = ['seed_jobs', 'seed_bands', 'seed_venues', 'seed_tours', 'seed_events', 'seed_event_bands', 'seed_tour_events', 'seed_sources', 'seed_source_links', 'seed_logs', 'seed_schema_migrations'];
        $tables = [];
        foreach ($suffixes as $suffix) {
            $name = (string)cfg('db.prefix') . $suffix;
            $meta = q(
                'SELECT DATA_LENGTH, INDEX_LENGTH, UPDATE_TIME FROM information_schema.TABLES WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = ?',
                [$name]
            )->fetch();
            if (!$meta) {
                $tables[] = ['name' => $name, 'exists' => false, 'rows' => 0, 'kb' => 0, 'updated' => null, 'last_write' => null];
                continue;
            }
            $rows = (int)q('SELECT COUNT(*) FROM ' . seed_table($suffix))->fetchColumn();
            $timeExpression = match ($suffix) {
                'seed_jobs' => 'GREATEST(created_at, COALESCE(started_at, 0), COALESCE(finished_at, 0))',
                'seed_bands', 'seed_venues', 'seed_tours', 'seed_events' => 'GREATEST(created_at, COALESCE(reviewed_at, 0), COALESCE(imported_at, 0))',
                'seed_sources' => 'accessed_at',
                'seed_logs' => 'created_at',
                'seed_schema_migrations' => 'applied_at',
                default => null,
            };
            $lastWrite = null;
            if ($timeExpression !== null) {
                $value = q('SELECT MAX(' . $timeExpression . ') FROM ' . seed_table($suffix))->fetchColumn();
                $lastWrite = $value ? (int)$value : null;
            }
            $tables[] = [
                'name' => $name, 'exists' => true, 'rows' => $rows,
                'kb' => round(((int)$meta['DATA_LENGTH'] + (int)$meta['INDEX_LENGTH']) / 1024, 1),
                'updated' => $meta['UPDATE_TIME'] ?: null, 'last_write' => $lastWrite,
            ];
        }
        $vars['tables']=$tables;
        $vars['recent']=[];
        foreach(['seed_events'=>['name','date_from'],'seed_bands'=>['name','country_code'],'seed_venues'=>['name','city'],'seed_sources'=>['url','domain']] as $suffix=>$cols){
            if(seed_table_exists($suffix)) $vars['recent'][$suffix]=q('SELECT id,'.$cols[0].' AS title,'.$cols[1].' AS detail FROM '.seed_table($suffix).' ORDER BY id DESC LIMIT 20')->fetchAll();
        }
        page(t('seed.menu.db'),'seed_db',$vars);
    }

    abort(404, t('error.404'));
}
