<?php
declare(strict_types=1);

$apiUrl = (string)($validator['api_url'] ?? url('validator/api.php'));
$available = !empty($validator['available']);
?>
<div class="validator-app" data-validator-api="<?= e($apiUrl) ?>">
    <?php if (!$available): ?>
        <p class="empty">Adresář data/seed-priprava nebyl nalezen.</p>
    <?php endif; ?>
    <?php readfile(__DIR__ . '/templates/app.html'); ?>
</div>
