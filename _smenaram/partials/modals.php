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
        <h3 id="race-modal-title">Nová akce</h3>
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
            <button type="button" id="race-delete-btn" class="race-delete-btn hidden">Smazat</button>
            <button type="submit" class="race-save-btn">Uložit</button>
            <button type="button" id="race-complete-btn" class="race-complete-btn hidden">Splněno</button>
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
