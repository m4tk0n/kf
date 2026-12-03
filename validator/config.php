<?php
declare(strict_types=1);

/** Kořen seed dat (obsahuje counters.json, status.json a složku json/). */
const VALIDATOR_ROOT = __DIR__ . '/../data/seed-priprava';
/** Přístupový token pro serverový režim. Prázdný = serverový režim je zamčený (zbývá načtení složky v prohlížeči). */
const VALIDATOR_TOKEN = '';
const VALIDATOR_MAX_FILE = 2 * 1024 * 1024;
const VALIDATOR_MAX_TOTAL = 64 * 1024 * 1024;

function e(string $s): string
{
    return htmlspecialchars($s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

/** Sem lze napojit přihlášení aplikace (např. kontrola ID uživatele) místo tokenu. */
function validator_authorized(): bool
{
    if (VALIDATOR_TOKEN === '') {
        return false;
    }
    $given = (string)($_GET['token'] ?? $_SERVER['HTTP_X_VALIDATOR_TOKEN'] ?? '');
    return hash_equals(VALIDATOR_TOKEN, $given);
}
