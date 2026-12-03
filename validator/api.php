<?php
declare(strict_types=1);
// Pouze čtení: vrátí JSON soubory ze seed adresáře. Nic nezapisuje, nemění ani nemaže.
require __DIR__ . '/config.php';

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');

function fail(int $code, string $msg): never
{
    http_response_code($code);
    echo json_encode(['error' => $msg], JSON_UNESCAPED_UNICODE);
    exit;
}

if (!validator_authorized()) {
    fail(403, 'Přístup zamítnut');
}
$root = realpath(VALIDATOR_ROOT);
if ($root === false || !is_dir($root)) {
    fail(404, 'Adresář se seed daty nenalezen');
}

$files = [];
$skipped = [];
$total = 0;
$prefix = basename($root) . '/';
$it = new RecursiveIteratorIterator(
    new RecursiveDirectoryIterator($root, FilesystemIterator::SKIP_DOTS),
    RecursiveIteratorIterator::LEAVES_ONLY
);
foreach ($it as $f) {
    if (!$f->isFile() || $f->isLink() || strtolower($f->getExtension()) !== 'json') {
        continue;
    }
    $real = $f->getRealPath();
    if ($real === false || strncmp($real, $root . DIRECTORY_SEPARATOR, strlen($root) + 1) !== 0) {
        continue;
    }
    $rel = str_replace('\\', '/', substr($real, strlen($root) + 1));
    if (preg_match('#(^|/)\.#', $rel)) {
        continue;
    }
    $size = (int)$f->getSize();
    if ($size > VALIDATOR_MAX_FILE) {
        $skipped[] = ['rp' => $rel, 'reason' => 'příliš velký'];
        continue;
    }
    if ($total + $size > VALIDATOR_MAX_TOTAL) {
        $skipped[] = ['rp' => $rel, 'reason' => 'překročen celkový limit'];
        continue;
    }
    $text = file_get_contents($real);
    if ($text === false) {
        $skipped[] = ['rp' => $rel, 'reason' => 'nečitelný'];
        continue;
    }
    if (!mb_check_encoding($text, 'UTF-8')) {
        $skipped[] = ['rp' => $rel, 'reason' => 'není UTF-8'];
        continue;
    }
    $total += $size;
    $files[] = ['rp' => $prefix . $rel, 'text' => $text];
}
usort($files, static fn(array $a, array $b): int => strcmp($a['rp'], $b['rp']));
echo json_encode(['files' => $files, 'skipped' => $skipped], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_PARTIAL_OUTPUT_ON_ERROR);
