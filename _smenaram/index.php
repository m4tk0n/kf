<?php
function assetVersion($relativePath) {
    $relativePath = str_replace('\\', '/', (string)$relativePath);
    if ($relativePath === '' || str_starts_with($relativePath, '/') || preg_match('~(^|/)\.\.(/|$)~', $relativePath)) return '0';
    $filePath = __DIR__ . '/' . $relativePath;
    return is_file($filePath) ? (string) filemtime($filePath) : '0';
}
?>
<!DOCTYPE html>
<html lang="cs">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<title>SmenarAM</title>
<link rel="stylesheet" href="./css/base.css?v=<?= assetVersion('css/base.css') ?>">
<link rel="stylesheet" href="./css/month-calendar.css?v=<?= assetVersion('css/month-calendar.css') ?>">
<link rel="stylesheet" href="./css/modals.css?v=<?= assetVersion('css/modals.css') ?>">
</head>
<body>
<?php
require __DIR__ . '/partials/top-bar.php';
require __DIR__ . '/partials/views.php';
require __DIR__ . '/partials/modals.php';
?>
<script>
window.SMENARAM_ASSET_VERSIONS = <?= json_encode([
'js/year-calendar.js'=>assetVersion('js/year-calendar.js'),
'js/races-api.js'=>assetVersion('js/races-api.js'),
'js/races-list.js'=>assetVersion('js/races-list.js'),
'js/race-form.js'=>assetVersion('js/race-form.js'),
'css/year-calendar.css'=>assetVersion('css/year-calendar.css'),
'css/races.css'=>assetVersion('css/races.css'),
'css/race-form.css'=>assetVersion('css/race-form.css')
], JSON_UNESCAPED_SLASHES) ?>;
</script>
<script src="./js/utils.js?v=<?= assetVersion('js/utils.js') ?>"></script>
<script src="./js/shifts-api.js?v=<?= assetVersion('js/shifts-api.js') ?>"></script>
<script src="./js/month-calendar.js?v=<?= assetVersion('js/month-calendar.js') ?>"></script>
<script src="./js/app.js?v=<?= assetVersion('js/app.js') ?>"></script>
</body>
</html>
