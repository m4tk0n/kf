<?php
declare(strict_types=1);

/**
 * Konfigurace validátoru K&F.
 * Přístup neřeší samostatný token: všechny vstupy vedou přes autentizaci aplikace.
 */
const VALIDATOR_ROOT = __DIR__ . '/../data/seed-priprava';
const VALIDATOR_MAX_FILE = 2 * 1024 * 1024;
const VALIDATOR_MAX_TOTAL = 64 * 1024 * 1024;

function validator_authorized(): bool
{
    if (!function_exists('auth_real_resolve')) {
        return false;
    }
    $user = auth_real_resolve();
    return $user !== null
        && (int)($user['id'] ?? 0) === 2
        && (int)($user['user_state'] ?? 0) === (int)cfg('enums.user_state.active');
}
