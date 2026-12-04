// js/app.js
// Moduly a styly se načítají až při prvním použití.
const loadedAssetScripts = new Map();
const loadedAssetStyles = new Map();
const assetVersions = window.SMENARAM_ASSET_VERSIONS || {};
function loadAssetScript(file) {
    if (loadedAssetScripts.has(file)) return loadedAssetScripts.get(file);
    const promise = new Promise((resolve, reject) => {
        const script = document.createElement('script');
        const path = `js/${file}`;
        script.src = `./${path}?v=${encodeURIComponent(assetVersions[path] || '0')}`;
        script.onload = resolve;
        script.onerror = () => reject(new Error(`Modul ${file} se nepodařilo načíst.`));
        document.head.appendChild(script);
    });
    loadedAssetScripts.set(file, promise);
    return promise;
}
function loadAssetStyle(file) {
    if (loadedAssetStyles.has(file)) return loadedAssetStyles.get(file);
    const path = `css/${file}`;
    const promise = new Promise((resolve, reject) => {
        const link = document.createElement('link');
        link.rel = 'stylesheet';
        link.href = `./${path}?v=${encodeURIComponent(assetVersions[path] || '0')}`;
        link.onload = resolve;
        link.onerror = () => reject(new Error(`Styl ${file} se nepodařilo načíst.`));
        document.head.appendChild(link);
    });
    loadedAssetStyles.set(file, promise);
    return promise;
}

// Proměnné (currentDate, displayYear, isEditMode, isYearlyView, isFilterMode, shiftsData, activePreset, monthNames)
// a funkce formatDate() jsou přebírány z utils.js.

document.addEventListener('DOMContentLoaded', () => {
    const pencilBtn = document.getElementById('pencil-btn');
    const checkBtn = document.getElementById('check-btn');
    const menuBtn = document.getElementById('menu-btn');
    const medalBtn = document.getElementById('races-btn');
    const prevMonthBtn = document.getElementById('prev-month');
    const nextMonthBtn = document.getElementById('next-month');

    const modal = document.getElementById('preset-modal');
    const closeModalBtn = document.getElementById('close-modal-btn');
    const presetButtons = document.querySelectorAll('.preset-btn');

    // 1. Zámek / Tužka (Režim úprav)
    if (pencilBtn) {
        pencilBtn.textContent = '🔒';
        pencilBtn.addEventListener('click', function() {
            if (isYearlyView || this.classList.contains('disabled')) return;

            if (!isEditMode) {
                if (isRacesMode) {
                    isEditMode = true;
                    this.classList.add('active');
                    this.textContent = '✏️';
                    document.getElementById('calendar')?.classList.add('edit-mode');
                    renderCalendar();
                } else {
                    modal?.classList.remove('hidden');
                }
            } else {
                turnOffEditMode();
            }
        });
    }

    // Výběr předvolby z modálního okna
    presetButtons.forEach(btn => {
        btn.addEventListener('click', function() {
            activePreset = {
                osoba1: this.dataset.a,
                osoba2: this.dataset.m,
                osoba3: this.dataset.c,
                clear: this.dataset.clear === 'true'
            };

            isEditMode = true;
            if (pencilBtn) {
                pencilBtn.classList.add('active');
                pencilBtn.textContent = '✏️';
            }
            document.getElementById('calendar')?.classList.add('edit-mode');
            modal?.classList.add('hidden');
        });
    });

    closeModalBtn?.addEventListener('click', () => modal?.classList.add('hidden'));

    modal?.addEventListener('click', (e) => {
        if (e.target === modal) modal.classList.add('hidden');
    });

    // 2. Fajfka v běžném režimu / seznam akcí v režimu Závody
    if (checkBtn) {
        checkBtn.addEventListener('click', function() {
            if (this.classList.contains('disabled')) return;
            if (isRacesMode) {
                toggleRacesListView();
                return;
            }
            if (isYearlyView) return;
            if (isEditMode) turnOffEditMode();

            isFilterMode = !isFilterMode;
            this.classList.toggle('active', isFilterMode);
            document.body.classList.toggle('filter-mode', isFilterMode);
            renderCalendar();
        });
    }

    // 3. Ikona medaile (Závody)
    medalBtn?.addEventListener('click', () => {
        if (isEditMode) turnOffEditMode();
        toggleRacesView();
    });

    // 4. Hamburger menu (Roční přehled)
    menuBtn?.addEventListener('click', () => {
        if (isEditMode) turnOffEditMode();
        toggleYearlyView();
    });


    // 4. Navigace
    prevMonthBtn?.addEventListener('click', () => changeMonth(-1));
    nextMonthBtn?.addEventListener('click', () => changeMonth(1));

    document.getElementById('prev-year')?.addEventListener('click', () => changeYear(-1));
    document.getElementById('next-year')?.addEventListener('click', () => changeYear(1));
    document.getElementById('prev-races-year')?.addEventListener('click', () => changeYear(-1));
    document.getElementById('next-races-year')?.addEventListener('click', () => changeYear(1));

    // Formulář závodní akce se inicializuje při prvním vstupu do režimu Závody.

    // První načtení měsíce
    renderCalendar();
});

// Vypnutí režimu úprav (zamknutí)
function turnOffEditMode() {
    isEditMode = false;
    activePreset = { osoba1: undefined, osoba2: undefined, osoba3: undefined, clear: false };
    const pencilBtn = document.getElementById('pencil-btn');
    if (pencilBtn) {
        pencilBtn.classList.remove('active');
        pencilBtn.textContent = '🔒';
    }
    document.getElementById('calendar')?.classList.remove('edit-mode');
}

// Přepínání mezi Měsíčním a Ročním pohledem
async function toggleYearlyView() {
    const monthlyView = document.getElementById('monthly-view');
    const yearlyView = document.getElementById('yearly-view');
    const racesView = document.getElementById('races-view');
    const checkBtn = document.getElementById('check-btn');
    const pencilBtn = document.getElementById('pencil-btn');
    const menuBtn = document.getElementById('menu-btn');

    const opening = yearlyView?.classList.contains('hidden');

    if (opening) {
        isYearlyView = true;
        displayYear = currentDate.getFullYear();
        turnOffEditMode();
        isFilterMode = false;
        isRacesListView = false;
        document.body.classList.remove('filter-mode');
        checkBtn?.classList.toggle('active', isRacesMode);
        checkBtn?.classList.toggle('disabled', !isRacesMode);
        pencilBtn?.classList.add('disabled');
        monthlyView?.classList.add('hidden');
        racesView?.classList.add('hidden');
        yearlyView?.classList.remove('hidden');
        menuBtn?.classList.add('active');
        try {
            await Promise.all([loadAssetStyle('year-calendar.css'), loadAssetScript('year-calendar.js'), ...(isRacesMode ? [loadAssetScript('races-api.js')] : [])]);
            renderYearlyOverview();
        } catch (error) { console.error(error); }
        return;
    }

    isYearlyView = false;
    checkBtn?.classList.remove('disabled');
    pencilBtn?.classList.remove('disabled');
    yearlyView?.classList.add('hidden');
    monthlyView?.classList.remove('hidden');
    menuBtn?.classList.remove('active');
    renderCalendar();
}

async function toggleRacesListView() {
    if (!isRacesMode) return;

    const monthlyView = document.getElementById('monthly-view');
    const yearlyView = document.getElementById('yearly-view');
    const racesView = document.getElementById('races-view');
    const checkBtn = document.getElementById('check-btn');
    const menuBtn = document.getElementById('menu-btn');
    const pencilBtn = document.getElementById('pencil-btn');
    const opening = !isRacesListView;

    turnOffEditMode();
    isFilterMode = false;
    document.body.classList.remove('filter-mode');

    if (opening) {
        isRacesListView = true;
        isYearlyView = false;
        yearlyView?.classList.add('hidden');
        monthlyView?.classList.add('hidden');
        racesView?.classList.remove('hidden');
        menuBtn?.classList.remove('active');
        checkBtn?.classList.add('active');
        pencilBtn?.classList.add('disabled');
        try {
            await Promise.all([
                loadAssetStyle('race-form.css'),
                loadAssetStyle('races.css'),
                loadAssetScript('races-api.js'),
                loadAssetScript('races-list.js'),
                loadAssetScript('race-form.js')
            ]);
            if (!window.__smenaramRaceFormInitialized) {
                window.initRaceForm();
                window.__smenaramRaceFormInitialized = true;
            }
            renderRacesOverview();
        } catch (error) {
            console.error(error);
            const container = document.getElementById('races-container');
            if (container) container.textContent = 'Seznam akcí se nepodařilo načíst.';
        }
    } else {
        isRacesListView = false;
        racesView?.classList.add('hidden');
        monthlyView?.classList.remove('hidden');
        menuBtn?.classList.remove('active');
        checkBtn?.classList.remove('active');
        pencilBtn?.classList.remove('disabled');
        renderCalendar();
    }
}

function changeMonth(delta) {
    currentDate.setMonth(currentDate.getMonth() + delta);
    renderCalendar();
}

function changeYear(delta) {
    displayYear += delta;
    if (isRacesListView) renderRacesOverview();
    else renderYearlyOverview();
}

async function toggleRacesView() {
    const monthlyView = document.getElementById('monthly-view');
    const yearlyView = document.getElementById('yearly-view');
    const menuBtn = document.getElementById('menu-btn');
    const racesBtn = document.getElementById('races-btn');
    const racesView = document.getElementById('races-view');
    const checkBtn = document.getElementById('check-btn');
    const pencilBtn = document.getElementById('pencil-btn');

    isRacesMode = !isRacesMode;
    isYearlyView = false;
    isRacesListView = false;
    turnOffEditMode();
    isFilterMode = false;
    document.body.classList.remove('filter-mode');
    checkBtn?.classList.remove('active');

    yearlyView?.classList.add('hidden');
    racesView?.classList.add('hidden');
    monthlyView?.classList.remove('hidden');
    menuBtn?.classList.remove('active');
    racesBtn?.classList.toggle('active', isRacesMode);
    if (racesBtn) racesBtn.textContent = isRacesMode ? '🏃🏼‍♀️' : '🧘🏼‍♀️';
    const titleSuffix = document.getElementById('races-title-suffix');
    if (titleSuffix) titleSuffix.textContent = isRacesMode ? ' - akce' : '';
    if (checkBtn) {
        checkBtn.textContent = isRacesMode ? '📋' : '✅';
        checkBtn.title = isRacesMode ? 'Seznam závodních akcí' : 'Zvýraznit volné dny';
        checkBtn.setAttribute('aria-label', checkBtn.title);
    }

    checkBtn?.classList.remove('disabled');
    pencilBtn?.classList.remove('disabled');

    if (isRacesMode) {
        try {
            await Promise.all([loadAssetStyle('races.css'), loadAssetStyle('race-form.css'), loadAssetScript('races-api.js'), loadAssetScript('race-form.js')]);
            if (!window.__smenaramRaceFormInitialized) { window.initRaceForm(); window.__smenaramRaceFormInitialized = true; }
        } catch (error) { console.error(error); }
    }
    renderCalendar();
}
