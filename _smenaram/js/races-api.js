// js/races-api.js – načítá se při aktivaci režimu Závody.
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

