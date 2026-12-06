// js/month-calendar.js
const SMENARAM_TODAY_IMAGE_URL = new URL('../images/todayblue.png', document.currentScript.src).href;

// Jeden delegovaný handler reaguje podle právě aktivního režimu.
// Zabraňuje tomu, aby po přepnutí režimu zůstala na buňkách stará akce.
document.getElementById('calendar')?.addEventListener('click', async event => {
    const dayCell = event.target.closest('.day-cell[data-date]');
    if (!dayCell || !isEditMode) return;

    const dateStr = dayCell.dataset.date;
    if (isRacesMode) {
        window.openRaceForm?.(dateStr);
    } else {
        await applyPresetToDay(dateStr);
    }
});

async function renderCalendar() {
    const renderingRacesMode = isRacesMode;
    const year = currentDate.getFullYear();
    const month = currentDate.getMonth();
    const todayStr = formatDate(new Date());

    const monthDisplay = document.getElementById('month-display');
    if (monthDisplay) monthDisplay.innerText = `${monthNames[month]} ${year}`;

    const calendarEl = document.getElementById('calendar');
    if (!calendarEl) return;
    calendarEl.innerHTML = '';

    // Výpočet počátečního dne (pondělí)
    let firstDayOfMonth = new Date(year, month, 1);
    let dayOfWeek = firstDayOfMonth.getDay();
    let isoDay = dayOfWeek === 0 ? 7 : dayOfWeek;

    let startDate = new Date(firstDayOfMonth);
    startDate.setDate(startDate.getDate() - (isoDay - 1));

    let endDate = new Date(startDate);
    endDate.setDate(endDate.getDate() + 41);

    let raceEvents = [];
    if (isRacesMode) {
        try {
            raceEvents = (await loadRaceEvents(formatDate(startDate), formatDate(endDate))).filter(event =>
                Number(event.splneno) !== 1 && (event.datum_do || event.datum_od) >= todayStr
            );
        } catch (error) {
            // Kalendář musí zůstat vykreslený i bez dostupných závodních dat.
            // Chyba načtení nesmí nahradit celou mřížku chybovou hláškou.
            console.error('Závodní akce nelze načíst.', error);
            raceEvents = [];
        }
    } else {
        try {
            await loadShifts(formatDate(startDate), formatDate(endDate));
        } catch (error) {
            console.error('Kalendář nelze vykreslit bez aktuálních dat.', error);
            calendarEl.textContent = 'Směny se nepodařilo načíst.';
            return;
        }
    }

    // Ignoruj výsledek staršího načítání, pokud uživatel mezitím přepnul režim.
    if (renderingRacesMode !== isRacesMode) return;

    // Každá akce dostane jednu pevnou řadu pro celé své trvání.
    // Řadu lze znovu použít až po skončení předchozí akce.
    const raceLineLanes = new Map();
    let maxRaceLineLanes = 0;
    if (renderingRacesMode) {
        const laneEnds = [];
        raceEvents
            .filter(event => event.typ !== 'zavod')
            .slice()
            .sort((a, b) => (a.datum_od || '').localeCompare(b.datum_od || '') || (a.datum_do || a.datum_od || '').localeCompare(b.datum_do || b.datum_od || '') || (a.nazev || '').localeCompare(b.nazev || ''))
            .forEach(event => {
                const eventEnd = event.datum_do || event.datum_od;
                let lane = laneEnds.findIndex(endDate => endDate < event.datum_od);
                if (lane === -1) lane = laneEnds.length;
                laneEnds[lane] = eventEnd;
                raceLineLanes.set(event, lane);
                maxRaceLineLanes = Math.max(maxRaceLineLanes, laneEnds.length);
            });
        calendarEl.style.setProperty('--race-line-height', maxRaceLineLanes >= 6 ? '5px' : '6px');
        calendarEl.style.setProperty('--race-line-step', maxRaceLineLanes >= 6 ? '7px' : '8px');
    } else {
        calendarEl.style.removeProperty('--race-line-height');
        calendarEl.style.removeProperty('--race-line-step');
    }

    let iteratorDate = new Date(startDate);

    for (let i = 0; i < 42; i++) {
        const dayCell = document.createElement('div');
        dayCell.className = 'day-cell';

        const cellMonth = iteratorDate.getMonth();
        const dateStr = formatDate(iteratorDate);

        if (cellMonth === month) {
            dayCell.classList.add('current-month');
        } else {
            dayCell.classList.add('other-month');
        }

        if (isRacesMode) {
            const eventsForDay = raceEvents.filter(event =>
                event.datum_od <= dateStr && (event.datum_do || event.datum_od) >= dateStr
            );

            if (eventsForDay.length > 0) {
                dayCell.classList.add('has-race-event');
            }

            // Typ závod se zobrazuje stejně jako Osoba3 – v prvním řádku směn.
            const hasRace = eventsForDay.some(event => event.typ === 'zavod');
            const shifts = document.createElement('div');
            shifts.className = 'shifts-container';

            const raceSlot = document.createElement('div');
            raceSlot.className = 'shift-slot';
            if (hasRace) {
                const badge = document.createElement('div');
                badge.className = 'shift-badge shift-person3';
                badge.textContent = 'závod';
                badge.style.backgroundColor = eventsForDay.find(event => event.typ === 'zavod')?.barva || '#28a745';
                badge.title = eventsForDay
                    .filter(event => event.typ === 'zavod')
                    .map(event => event.nazev)
                    .join(', ');
                raceSlot.appendChild(badge);
            }
            shifts.appendChild(raceSlot);
            shifts.appendChild(Object.assign(document.createElement('div'), { className: 'shift-slot' }));
            shifts.appendChild(Object.assign(document.createElement('div'), { className: 'shift-slot' }));

            // Virtuální akce a medaile si ponechávají barevné tečky.
            const dots = document.createElement('div');
            dots.className = 'race-dots';
            eventsForDay
                .filter(event => event.typ !== 'zavod')
                .slice(0, 8)
                .forEach(event => {
                    const dot = document.createElement('span');
                    dot.className = `race-dot race-dot-${event.typ}`;
                    if (event.barva) dot.style.backgroundColor = event.barva;
                    dot.title = event.nazev;
                    dot.setAttribute('aria-label', event.nazev);
                    dots.appendChild(dot);
                });

            const isToday = (dateStr === todayStr);
            if (isToday) dayCell.classList.add('is-today');
            const todayImgHtml = isToday ? `<img src="${SMENARAM_TODAY_IMAGE_URL}" class="today-circle-img" alt="Dnes">` : '';

            const header = document.createElement('div');
            header.className = 'day-header';
            const number = document.createElement('span');
            number.className = 'day-number';
            number.textContent = iteratorDate.getDate();
            header.appendChild(number);
            dayCell.appendChild(header);

            // Barevné linky ukazují souvislou platnost každé akce.
            const eventLines = document.createElement('div');
            eventLines.className = 'race-event-lines';
            let sameDayStartIndex = 0;
            eventsForDay
                .filter(event => event.typ !== 'zavod')
                .slice()
                .sort((a, b) => (a.datum_od || '').localeCompare(b.datum_od || '') || (a.nazev || '').localeCompare(b.nazev || ''))
                .forEach(event => {
                    const line = document.createElement('span');
                    line.className = 'race-event-line';
                    line.style.setProperty('--race-line-lane', raceLineLanes.get(event) ?? 0);
                    line.style.backgroundColor = event.barva || (event.typ === 'medaile' ? '#d6a400' : '#4090ff');
                    const isStart = (event.datum_od || '') === dateStr;
                    line.classList.toggle('is-start', isStart);
                    line.classList.toggle('is-end', (event.datum_do || event.datum_od || '') === dateStr);
                    // Nově začínající akce odsazujeme od levého okraje po 5 px.
                    line.style.left = isStart ? `${5 + sameDayStartIndex * 5}px` : '0';
                    if (isStart) sameDayStartIndex++;
                    line.title = event.nazev || 'Akce';
                    eventLines.appendChild(line);
                });
            if (eventLines.childElementCount > 0) dayCell.appendChild(eventLines);

            dayCell.appendChild(shifts);
            if (dots.childElementCount > 0) dayCell.appendChild(dots);
            if (todayImgHtml) {
                const todayImage = document.createElement('img');
                todayImage.src = SMENARAM_TODAY_IMAGE_URL;
                todayImage.className = 'today-circle-img';
                todayImage.alt = 'Dnes';
                dayCell.appendChild(todayImage);
            }

            dayCell.dataset.date = dateStr;
            calendarEl.appendChild(dayCell);
            iteratorDate.setDate(iteratorDate.getDate() + 1);
            continue;
        }

        const shift1 = shiftsData[dateStr]?.['Osoba1'];
        const shift2 = shiftsData[dateStr]?.['Osoba2'];
        const shift3 = shiftsData[dateStr]?.['Osoba3'];

        // Pořadí v dni: 1. Osoba3 (A - Z, zelená), 2. Osoba1, 3. Osoba2
        const badge3 = shift3 ? `<div class="shift-badge shift-person3">${shift3}</div>` : '';
        const badge1 = shift1 ? `<div class="shift-badge shift-person1">${shift1}</div>` : '';
        const badge2 = shift2 ? `<div class="shift-badge shift-person2">${shift2}</div>` : '';

        const shiftsHtml = `
            <div class="shift-slot">${badge3}</div>
            <div class="shift-slot">${badge1}</div>
            <div class="shift-slot">${badge2}</div>
        `;

        if (shift1 || shift2 || shift3) {
            dayCell.classList.add('has-shift');
        }

        const isToday = (dateStr === todayStr);
        if (isToday) {
            dayCell.classList.add('is-today');
        }

        const todayImgHtml = isToday ? `<img src="${SMENARAM_TODAY_IMAGE_URL}" class="today-circle-img" alt="Dnes">` : '';

        dayCell.innerHTML = `
            <div class="day-header">
                <span class="day-number">${iteratorDate.getDate()}</span>
            </div>
            <div class="shifts-container">${shiftsHtml}</div>
            ${todayImgHtml}
        `;

        dayCell.dataset.date = dateStr;
        calendarEl.appendChild(dayCell);
        iteratorDate.setDate(iteratorDate.getDate() + 1);
    }
}

// Logika aplikování předvolby
async function applyPresetToDay(dateStr) {
    const currentOsoba1 = shiftsData[dateStr]?.['Osoba1'] || '';
    const currentOsoba2 = shiftsData[dateStr]?.['Osoba2'] || '';
    const currentOsoba3 = shiftsData[dateStr]?.['Osoba3'] || '';

    let newOsoba1 = currentOsoba1;
    let newOsoba2 = currentOsoba2;
    let newOsoba3 = currentOsoba3;

    if (activePreset.clear) {
        newOsoba1 = '';
        newOsoba2 = '';
        newOsoba3 = '';
    } else {
        if (activePreset.osoba1 !== undefined) {
            newOsoba1 = (currentOsoba1 === activePreset.osoba1) ? '' : activePreset.osoba1;
        }
        if (activePreset.osoba2 !== undefined) {
            newOsoba2 = (currentOsoba2 === activePreset.osoba2) ? '' : activePreset.osoba2;
        }
        if (activePreset.osoba3 !== undefined) {
            newOsoba3 = (currentOsoba3 === activePreset.osoba3) ? '' : activePreset.osoba3;
        }
    }

    const saved = await saveDayShifts(dateStr, newOsoba1, newOsoba2, newOsoba3);
    if (saved) {
        await renderCalendar();
    }
}
