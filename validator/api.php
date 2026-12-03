<?php
declare(strict_types=1);

// API validátoru je pouze pro čtení a používá stejnou ochranu jako ostatní Seed nástroje.
require_once dirname(__DIR__) . '/bootstrap.php';
require_once __DIR__ . '/config.php';

send_security_headers(true);
seed_admin_guard();
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');

function validator_fail(int $code, string $message): never
{
    http_response_code($code);
    echo json_encode(['error' => $message], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

$root = realpath(VALIDATOR_ROOT);
if ($root === false || !is_dir($root)) {
    validator_fail(404, 'Adresář data/seed-priprava nebyl nalezen.');
}

$files = [];
$skipped = [];
$total = 0;
$prefix = basename($root) . '/';
$iterator = new RecursiveIteratorIterator(
    new RecursiveDirectoryIterator($root, FilesystemIterator::SKIP_DOTS),
    RecursiveIteratorIterator::LEAVES_ONLY
);

foreach ($iterator as $file) {
    if (!$file->isFile() || $file->isLink() || strtolower($file->getExtension()) !== 'json') {
        continue;
    }

    $real = $file->getRealPath();
    if ($real === false || strncmp($real, $root . DIRECTORY_SEPARATOR, strlen($root) + 1) !== 0) {
        continue;
    }

    $relative = str_replace('\\', '/', substr($real, strlen($root) + 1));
    if (preg_match('#(^|/)\\.#', $relative) || preg_match('#(^|/)_examples(/|$)#', $relative)) {
        continue;
    }

    $size = (int)$file->getSize();
    if ($size > VALIDATOR_MAX_FILE) {
        $skipped[] = ['rp' => $prefix . $relative, 'reason' => 'příliš velký'];
        continue;
    }
    if ($total + $size > VALIDATOR_MAX_TOTAL) {
        $skipped[] = ['rp' => $prefix . $relative, 'reason' => 'překročen celkový limit'];
        continue;
    }

    $contents = file_get_contents($real);
    if ($contents === false) {
        $skipped[] = ['rp' => $prefix . $relative, 'reason' => 'nečitelný'];
        continue;
    }
    if (!mb_check_encoding($contents, 'UTF-8')) {
        $skipped[] = ['rp' => $prefix . $relative, 'reason' => 'není UTF-8'];
        continue;
    }

    $total += $size;
    $files[] = ['rp' => $prefix . $relative, 'text' => $contents];
}

usort($files, static fn(array $a, array $b): int => strcmp($a['rp'], $b['rp']));
echo json_encode(
    ['files' => $files, 'skipped' => $skipped],
    JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_PARTIAL_OUTPUT_ON_ERROR
);
