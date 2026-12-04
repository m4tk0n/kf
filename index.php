<?php
// index.php
declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

// Cron se načítá pouze při výslovném zapnutí v config.php.
// Při enabled = false se cron.php vůbec nenačte ani nezaregistruje žádnou akci.
if (cfg('cron.enabled', false) === true && is_file(__DIR__ . '/cron/cron.php')) {
    require_once __DIR__ . '/cron/cron.php';
}

send_security_headers(false);
header('Content-Type: text/html; charset=utf-8');

/** Obslouží přihlášení, profil, filtry, oblíbené a administraci; ostatní cesty vrací do výpisu. */
function kf_dispatch(): void
{
    $path = req_path();
    $post = is_post();
    $m = [];

    $get = [
        'login' => 'route_login',
        'login/confirm' => 'route_login_confirm',
        'profile' => 'route_profile',
        'diagnostics' => 'route_diagnostics',
        'db' => 'route_db',
        'seed/history' => 'route_seed_tool',
        'seed/run' => 'route_seed_tool',
        'seed/suggest' => 'route_seed_tool',
        'seed/process' => 'route_seed_process',
        'seed/log' => 'route_seed_tool',
        'seed/review' => 'route_seed_tool',
        'validator' => 'route_validator',
        // Backward-compatible URL; the Validator is now a standalone page.
        'seed/validator' => 'route_validator',
        'seed/db' => 'route_seed_tool',
        'seed/test' => 'route_seed_tool',
        'diagnostics/log' => 'route_diagnostics_log',
        'debug/users' => 'route_debug_test_profiles',
        'filters' => 'route_filters',
        'quick-filters' => 'route_quick_filters',
        'admin/users' => 'route_admin_users',
        'admin/settings' => 'route_admin_settings',
        'event/new' => 'route_event_new',
        'venue/new' => 'route_venue_new',
        'band/new' => 'route_band_new',
        'band/preview' => 'route_band_preview',
        'band/draft-image' => 'route_band_draft_image',
        'venue/city-suggest' => 'route_venue_city_suggest',
        'venue/country-suggest' => 'route_venue_country_suggest',
        'venue/preview' => 'route_venue_preview',
        'venue/draft-image' => 'route_venue_draft_image',
        'event/name-suggest' => 'route_event_name_suggest',
        'venue/name-suggest' => 'route_venue_name_suggest',
        'event/preview' => 'route_event_preview',
        'event/draft-image' => 'route_event_draft_image',
        'pending/image' => 'route_pending_image',
        'my' => 'route_my',
        'review' => 'route_review',
        'review/edit' => 'route_review_edit',
    ];
    $posts = [
        'logout' => 'route_logout',
        'login/confirm' => 'route_login_confirm_post',
        'lang' => 'route_lang',
        'profile' => 'route_profile_post',
        'diagnostics' => 'route_diagnostics_post',
        'debug/users' => 'route_debug_test_profiles_post',
        'profile/delete' => 'route_profile_delete',
        'filters' => 'route_filters_post',
        'seed/run' => 'route_seed_run_post',
        'seed/stop' => 'route_seed_stop_post',
        'seed/retry' => 'route_seed_retry_post',
        'seed/test/query' => 'route_seed_test_query',
        'fav' => 'route_fav',
        'admin/users' => 'route_admin_users_post',
        'event/new' => 'route_event_new_post',
        'venue/new' => 'route_venue_new_post',
        'band/new' => 'route_band_new_post',
        'venue/submit' => 'route_venue_submit',
        'venue/cancel' => 'route_venue_cancel',
        'band/submit' => 'route_band_submit',
        'band/cancel' => 'route_band_cancel',
        'event/submit' => 'route_event_submit',
        'event/cancel' => 'route_event_cancel',
        'my/delete' => 'route_my_delete',
        'review' => 'route_review_post',
        'review/edit' => 'route_review_edit_post',
    ];

    $handler = null;
    $args = [];
    if (preg_match('~^auth/([a-z]+)/(login|callback)$~', $path, $m)) {
        if ($post) {
            abort(405, 'Method Not Allowed');
        }
        $handler = $m[2] === 'login' ? 'route_oauth_start' : 'route_oauth_callback';
        $args = [$m];
    } elseif ($post && isset($posts[$path])) {
        $handler = $posts[$path];
    } elseif (!$post && isset($get[$path])) {
        $handler = $get[$path];
    }
    if ($handler === null) {
        return;
    }

    send_security_headers(auth_resolve() !== null);
    if ($post) {
        if (ratelimit_hit('post', (int)cfg('limits.rate_limit_max_hits'))) {
            security_log('post_rate_exceeded');
            abort(429, t('error.429'));
        }
        csrf_verify();
    }
    $handler(...$args);
}

kf_dispatch();

// JSON data pro měsíční kalendář v pageru akcí (respektuje hledání i oblíbené: fav=1).
if (isset($_GET['cal'])) {
    $month = is_string($_GET['cal']) ? $_GET['cal'] : '';
    if (!preg_match('/^([0-9]{4})-(0[1-9]|1[0-2])$/', $month)) {
        http_response_code(400);
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['error' => 'invalid_month']);
        exit;
    }
    $qa = kf_text_normalize(mb_substr(trim(is_string($_GET['q'] ?? null) ? $_GET['q'] : ''), 0, 100));
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    echo json_encode(
        ['month' => $month, 'days' => kf_calendar($month, $qa)],
        JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES
    );
    exit;
}

// Detail akce / kapely / klubu: ?event=ID, ?band=ID, ?venue=ID
$detail = kf_detail_request();
if ($detail !== null) {
    kf_detail_page($detail[0], $detail[1]);
}

$req = kf_request();
$view = kf_load($req);

// Částečná odpověď (jen pager + výpis + stav) pro app.js: hvězdička v liště, stránkování, kalendář.
if (kf_get('partial') === '1') {
    header('Cache-Control: no-store');
    $user = auth_resolve();
    $favActive = $user !== null && (int)$req['fav'] === 1;
    require abs_path((string)cfg('paths.templates')) . '/list.php';
    echo '<div hidden data-view-state data-fav="' . ($favActive ? 1 : 0) . '" data-fav-href="'
        . e(kf_url($req, ['fav' => $favActive ? 0 : 1, 'p' => 1, 'k' => 0])) . '"></div>';
    exit;
}

require abs_path((string)cfg('paths.templates')) . '/layout.php';

// Seed stop form is routed through the normal CSRF-protected POST dispatcher.
