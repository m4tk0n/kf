// js/api.js
// API zůstává uvnitř aplikace i po přesunutí nebo přejmenování její složky.
const SMENARAM_API_URL = new URL('../api.php', document.currentScript.src).href;

// Načtení směn pro definované období
async function loadShifts(start, end) {
    try {
        const response = await fetch(`${SMENARAM_API_URL}?start=${encodeURIComponent(start)}&end=${encodeURIComponent(end)}`, {
            cache: 'no-store'
        });
        const text = await response.text();

        if (!response.ok) {
            throw new Error(`HTTP ${response.status}: ${text}`);
        }

        let data;
        try {
            data = JSON.parse(text);
        } catch (jsonErr) {
            throw new Error(`Server nevrátil platný JSON: ${text}`);
        }

        if (!data || typeof data !== 'object' || Array.isArray(data)) {
            throw new Error('Server vrátil neočekávaný formát dat.');
        }

        shiftsData = data;
    } catch (e) {
        console.error('Chyba při načítání směn:', e);
        throw e;
    }
}

// Uložení směn všech osob v jednom dotazu
async function saveDayShifts(datum, osoba1, osoba2, osoba3) {
    try {
        const response = await fetch(SMENARAM_API_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            cache: 'no-store',
            body: JSON.stringify({ datum, osoba1, osoba2, osoba3 })
        });

        const text = await response.text();
        let result;
        try {
            result = JSON.parse(text);
        } catch (jsonErr) {
            throw new Error(`Server nevrátil platný JSON: ${text}`);
        }

        if (!response.ok || result.status !== 'success') {
            throw new Error(result.message || `HTTP ${response.status}`);
        }

        return true;
    } catch (e) {
        console.error('Chyba při ukládání směny:', e);
        alert('Směnu se nepodařilo uložit. Zkontroluj připojení a databázi. Podrobnosti jsou v konzoli.');
        return false;
    }
}

// Samostatné API závodních akcí; nesahá do tabulky směn.
const SMENARAM_RACES_API_URL = new URL('../races-api.php', document.currentScript.src).href;

async function racesApiRequest(url, options = {}) {
    const response = await fetch(url, {
        cache: 'no-store',
        ...options
    });
    const text = await response.text();

    let result;
    try {
        result = JSON.parse(text);
    } catch (error) {
        throw new Error(`Server závodů nevrátil platný JSON: ${text}`);
    }

    if (!response.ok || result.status === 'error') {
        throw new Error(result.message || `HTTP ${response.status}`);
    }

    return result;
}

async function loadRaceEvents(start, end) {
    const url = new URL(SMENARAM_RACES_API_URL);
    url.searchParams.set('start', start);
    url.searchParams.set('end', end);

    const result = await racesApiRequest(url.href);
    if (!Array.isArray(result.events)) {
        throw new Error('Server závodů vrátil neočekávaný formát dat.');
    }
    return result.events;
}

async function saveRaceEvent(event) {
    return racesApiRequest(SMENARAM_RACES_API_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ action: 'save', ...event })
    });
}

async function deleteRaceEvent(id) {
    return racesApiRequest(SMENARAM_RACES_API_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ action: 'delete', id })
    });
}

