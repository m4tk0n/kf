<?php
function assetVersion($relativePath) {
    $relativePath = str_replace('\\', '/', (string)$relativePath);
    if ($relativePath === '' || str_starts_with($relativePath, '/') || preg_match('~(^|/)\.\.(/|$)~', $relativePath)) {
        return '0';
    }
    $filePath = __DIR__ . '/' . $relativePath;
    return is_file($filePath) ? (string) filemtime($filePath) : '0';
}
?>
<!-- index.php -->
<!DOCTYPE html>
<html lang="cs">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>SmenarAM</title>
    <link rel="stylesheet" href="./style.css?v=<?= assetVersion('style.css') ?>">
</head>
<body>

<!-- Horní lišta -->
<div class="top-bar">
    <a href="./" class="app-title" title="Obnovit stránku" aria-label="Obnovit stránku" style="text-decoration: none;">SměnářAM<span id="races-title-suffix"></span></a>
    <div class="icons-group">
        <span id="races-btn" class="icon-btn" title="Závody" aria-label="Závody">🧘🏼‍♀️</span>
        <span id="pencil-btn" class="icon-btn" title="Režim úprav">🔒</span>
        <span id="check-btn" class="icon-btn" title="Zvýraznit volné dny">✅</span>
        <span id="menu-btn" class="icon-btn" title="Roční přehled">☰</span>
    </div>
</div>

<!-- 1. MĚSÍČNÍ POHLED -->
<div id="monthly-view">
    <div class="month-picker">
        <span id="prev-month" class="nav-btn">&lt;</span>
        <span id="month-display"></span>
        <span id="next-month" class="nav-btn">&gt;</span>
    </div>

    <div class="weekdays">
        <div>Po</div><div>Út</div><div>St</div><div>Čt</div><div>Pá</div><div>So</div><div>Ne</div>
    </div>

    <div id="calendar" class="calendar-grid"></div>
</div>

<!-- 2. ROČNÍ POHLED -->
<div id="yearly-view" class="hidden">
    <div class="year-picker">
        <span id="prev-year" class="nav-btn">&lt;</span>
        <span id="year-display">2026</span>
        <span id="next-year" class="nav-btn">&gt;</span>
    </div>
    <div id="yearly-container" class="yearly-container"></div>
</div>

<!-- 2a. ROČNÍ SEZNAM ZÁVODNÍCH AKCÍ -->
<div id="races-view" class="hidden">
    <div class="year-picker">
        <span id="prev-races-year" class="nav-btn">&lt;</span>
        <span id="races-year-display"></span>
        <span id="next-races-year" class="nav-btn">&gt;</span>
    </div>
    <div id="races-next-event-info" class="races-next-event hidden" aria-live="polite"></div>
    <div id="races-container" class="races-container"></div>
</div>

<!-- Vyskakovací dialog pro výběr razítka -->
<div id="preset-modal" class="modal-overlay hidden">
    <div class="modal-content">
        <h3>Vyberte směnu</h3>
        <div class="modal-buttons">
            <button class="preset-btn btn-person1" data-a="N">A - N</button>
            <button class="preset-btn btn-person3" data-c="Z">A - Z</button>
            <button class="preset-btn btn-person2" data-m="R">M - R</button>
            <button class="preset-btn btn-person2" data-m="N">M - N</button>
            <button class="preset-btn btn-delete" data-clear="true">Vymazat den</button>
        </div>
        <button id="close-modal-btn" class="btn-cancel">Zrušit</button>
    </div>
</div>

<!-- Formulář nové závodní akce -->
<div id="race-modal" class="modal-overlay hidden">
    <form id="race-form" class="modal-content race-modal-content">
        <h3>Nová akce</h3>
        <div class="race-type-color-row">
            <select id="race-type" name="typ" aria-label="Typ" required>
                <option value="zavod">Závod</option>
                <option value="virtual">Virtuál</option>
                <option value="medaile">Garmin (🏅)</option>
            </select>
            <input type="hidden" id="race-color" name="barva" value="#4090ff">
            <button type="button" id="race-color-trigger" class="race-color-trigger" aria-label="Vybrat barvu"></button>
        </div>
        <label for="race-date-from">Datum</label>
        <div class="race-date-row">
            <input id="race-date-from" name="datum_od" type="date" required>
            <input id="race-date-to" name="datum_do" type="date" aria-label="Datum do" disabled>
        </div>
        <label for="race-city">Město</label>
        <input id="race-city" name="mesto" type="text" maxlength="255" disabled>
        <label for="race-name">Název</label>
        <input id="race-name" name="nazev" type="text" maxlength="255" required>
        <label for="race-description">Popis</label>
        <textarea id="race-description" name="popis" rows="3"></textarea>
        <div id="race-form-error" class="race-form-error" role="alert"></div>
        <div class="race-form-actions">
            <button type="button" id="race-cancel-btn" class="btn-cancel">Zrušit</button>
            <button type="submit" class="race-save-btn">Uložit</button>
        </div>
    </form>
</div>

<div id="race-color-modal" class="modal-overlay hidden">
    <div class="modal-content race-color-modal-content" role="dialog" aria-modal="true" aria-label="Výběr barvy">
        <div class="race-color-grid">
            <button type="button" class="race-color-option" data-color="#e53935" style="--swatch-color:#e53935" aria-label="Červená"></button>
            <button type="button" class="race-color-option" data-color="#4090ff" style="--swatch-color:#4090ff" aria-label="Modrá"></button>
            <button type="button" class="race-color-option" data-color="#f57c00" style="--swatch-color:#f57c00" aria-label="Oranžová"></button>
            <button type="button" class="race-color-option" data-color="#8e44ad" style="--swatch-color:#8e44ad" aria-label="Fialová"></button>
            <button type="button" class="race-color-option" data-color="#d81b60" style="--swatch-color:#d81b60" aria-label="Růžová"></button>
            <button type="button" class="race-color-option" data-color="#00acc1" style="--swatch-color:#00acc1" aria-label="Tyrkysová"></button>
            <button type="button" class="race-color-option" data-color="#607d8b" style="--swatch-color:#607d8b" aria-label="Šedá"></button>
            <button type="button" class="race-color-option" data-color="#d6a400" style="--swatch-color:#d6a400" aria-label="Zlatá"></button>
        </div>
    </div>
</div>

<!-- Načtení skriptů -->
<script src="./js/utils.js?v=<?= assetVersion('js/utils.js') ?>"></script>
<script src="./js/api.js?v=<?= assetVersion('js/api.js') ?>"></script>
<script src="./js/month-calendar.js?v=<?= assetVersion('js/month-calendar.js') ?>"></script>
<script src="./js/year-calendar.js?v=<?= assetVersion('js/year-calendar.js') ?>"></script>
<script src="./js/app.js?v=<?= assetVersion('js/app.js') ?>"></script>
</body>
</html>
