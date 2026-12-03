<?php
declare(strict_types=1);

require_once __DIR__ . '/config.php';

/** Data pro stránku validátoru; žádná data se při vykreslení nemění. */
function kfv_page_data(): array
{
    $root = realpath(VALIDATOR_ROOT);
    return [
        'api_url' => url('validator/api.php'),
        'available' => $root !== false && is_dir($root),
        'workspace' => 'data/seed-priprava/json/',
    ];
}
