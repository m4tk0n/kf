<?php
declare(strict_types=1);
require __DIR__ . '/config.php';

$asset = static fn(string $p): string => e('assets/' . $p . '?v=' . (string)(@filemtime(__DIR__ . '/assets/' . $p) ?: 0));
$server = validator_authorized() && is_dir(VALIDATOR_ROOT);
header('X-Content-Type-Options: nosniff');
header('Referrer-Policy: no-referrer');
header('Cache-Control: no-store');
?>
<!doctype html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
<title>Validátor seed dat</title>
<link rel="stylesheet" href="<?= $asset('validator.css') ?>">
</head>
<body>
<?php readfile(__DIR__ . '/templates/app.html'); ?>
<?php if ($server): ?><script>window.VALIDATOR = {api: "api.php"};</script><?php endif; ?>
<script src="<?= $asset('js/core.js') ?>"></script>
<script src="<?= $asset('js/rules.js') ?>"></script>
<script src="<?= $asset('js/ui.js') ?>"></script>
<script src="<?= $asset('js/server.js') ?>"></script>
</body>
</html>
