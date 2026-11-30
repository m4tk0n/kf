// js/app.js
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

    // Formulář závodní akce
    const raceModal = document.getElementById('race-modal');
    const raceForm = document.getElementById('race-form');
    const raceType = document.getElementById('race-type');
    const raceDateFrom = document.getElementById('race-date-from');
    const raceDateTo = document.getElementById('race-date-to');
    const raceError = document.getElementById('race-form-error');
    const raceColor = document.getElementById('race-color');
    const raceColorTrigger = document.getElementById('race-color-trigger');
    const raceColorModal = document.getElementById('race-color-modal');
    const raceCity = document.getElementById('race-city');

    function updateRaceColorState() {
        if (!raceType || !raceColor) return;

        const isRace = raceType.value === 'zavod';
        if (isRace) {
            raceColor.value = '#28a745';
        } else if (raceColor.value === '#28a745') {
            raceColor.value = '#4090ff';
        }

        if (raceColorTrigger) {
            raceColorTrigger.disabled = isRace;
            raceColorTrigger.style.backgroundColor = raceColor.value;
        }
        raceColorModal?.classList.add('hidden');
        raceColorModal?.querySelectorAll('.race-color-option').forEach(option => {
            option.classList.toggle('selected', option.dataset.color === raceColor.value);
        });
    }

    function updateRaceDateTo() {
        const isRace = raceType?.value === 'zavod';
        updateRaceColorState();

        if (raceDateTo && raceDateFrom) {
            raceDateTo.disabled = isRace;
            raceDateTo.value = isRace ? raceDateFrom.value : '';
        }

        if (raceCity) {
            raceCity.disabled = !isRace;
            if (!isRace) raceCity.value = '';
        }
    }

    function closeRaceModal() {
        raceModal?.classList.add('hidden');
        raceColorModal?.classList.add('hidden');
        raceForm?.reset();
        if (raceError) raceError.textContent = '';
    }

    window.openRaceForm = dateStr => {
        if (!isRacesMode || !isEditMode || !raceModal || !raceForm) return;
        raceForm.reset();
        raceDateFrom.value = dateStr;
        raceDateTo.value = '';
        if (raceError) raceError.textContent = '';
        updateRaceDateTo();
        raceModal.classList.remove('hidden');
    };

    document.getElementById('calendar')?.addEventListener('click', event => {
        if (!isRacesMode || !isEditMode) return;
        const dayCell = event.target.closest('.day-cell');
        if (!dayCell || !dayCell.dataset.date) return;
        window.openRaceForm(dayCell.dataset.date);
    });

    raceType?.addEventListener('change', updateRaceDateTo);
    raceColorTrigger?.addEventListener('click', () => {
        if (raceType?.value !== 'zavod') raceColorModal?.classList.remove('hidden');
    });
    raceColorModal?.querySelectorAll('.race-color-option').forEach(option => {
        option.addEventListener('click', () => {
            if (raceType?.value === 'zavod') return;
            raceColor.value = option.dataset.color;
            updateRaceColorState();
        });
    });
    raceColorModal?.addEventListener('click', event => {
        if (event.target === raceColorModal) raceColorModal.classList.add('hidden');
    });
    raceDateFrom?.addEventListener('change', updateRaceDateTo);
    document.getElementById('race-cancel-btn')?.addEventListener('click', closeRaceModal);
    raceModal?.addEventListener('click', event => {
        if (event.target === raceModal) closeRaceModal();
    });
    raceForm?.addEventListener('submit', async event => {
        event.preventDefault();
        if (!isRacesMode || !isEditMode) return;
        const from = raceDateFrom.value;
        const isRace = raceType.value === 'zavod';
        if (isRace) {
            raceColor.value = '#28a745';
            raceColor.disabled = true;
        }
        const to = isRace ? from : raceDateTo.value;
        if (!from || (to && to < from)) {
            raceError.textContent = 'Zkontroluj datum od a datum do.';
            return;
        }
        const submitButton = raceForm.querySelector('[type="submit"]');
        submitButton.disabled = true;
        raceError.textContent = '';
        try {
            await saveRaceEvent({
                typ: raceType.value,
                datum_od: from,
                datum_do: to,
                nazev: document.getElementById('race-name').value.trim(),
                mesto: raceType.value === 'zavod' ? raceCity.value.trim() : '',
                popis: document.getElementById('race-description').value.trim(),
                barva: isRace ? '#28a745' : raceColor.value
            });
            closeRaceModal();
            await renderCalendar();
        } catch (error) {
            raceError.textContent = error.message || 'Akci se nepodařilo uložit.';
        } finally {
            submitButton.disabled = false;
        }
    });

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
function toggleYearlyView() {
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
        renderYearlyOverview();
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

function toggleRacesListView() {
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
        renderRacesOverview();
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

async function renderRacesOverview() {
    const yearDisplay = document.getElementById('races-year-display');
    const nextEventInfo = document.getElementById('races-next-event-info');
    const container = document.getElementById('races-container');
    if (!container) return;

    const year = displayYear;
    if (yearDisplay) yearDisplay.textContent = year;
    container.textContent = 'Načítání…';

    try {
        const today = new Date();
        const todayDate = formatDate(today);
        const [events, allUpcomingEvents] = await Promise.all([
            loadRaceEvents(`${year}-01-01`, `${year}-12-31`),
            loadRaceEvents(todayDate, '9999-12-31')
        ]);
        if (year !== displayYear || !isRacesMode || document.getElementById('races-view')?.classList.contains('hidden')) return;

        container.replaceChildren();

        const todayUtc = Date.UTC(today.getFullYear(), today.getMonth(), today.getDate());
        const ongoingEvents = allUpcomingEvents.filter(event =>
            event.datum_od <= todayDate && (event.datum_do || event.datum_od) >= todayDate
        );
        const upcomingEvents = allUpcomingEvents.filter(event => event.datum_od > todayDate)
            .sort((a, b) => a.datum_od.localeCompare(b.datum_od));
        if (nextEventInfo) {
            if (ongoingEvents.length) {
                const nextEndingDate = ongoingEvents
                    .map(event => event.datum_do || event.datum_od)
                    .sort()[0];
                const [endYear, endMonth, endDay] = nextEndingDate.split('-').map(Number);
                const endUtc = Date.UTC(endYear, endMonth - 1, endDay);
                const daysToEnd = Math.round((endUtc - todayUtc) / 86400000);
                const endText = daysToEnd === 0
                    ? 'končí dnes'
                    : `končí za ${daysToEnd} ${daysToEnd === 1 ? 'den' : daysToEnd >= 2 && daysToEnd <= 4 ? 'dny' : 'dní'}`;
                nextEventInfo.textContent = `Právě probíhající akce: ${ongoingEvents.length}, ${endText}`;
                nextEventInfo.style.backgroundColor = daysToEnd < 3 ? '#f8d7da' : '#d4edda';
                nextEventInfo.classList.remove('hidden');
            } else if (upcomingEvents.length) {
                const [eventYear, eventMonth, eventDay] = upcomingEvents[0].datum_od.split('-').map(Number);
                const eventUtc = Date.UTC(eventYear, eventMonth - 1, eventDay);
                const days = Math.round((eventUtc - todayUtc) / 86400000);
                const unit = days === 1 ? 'den' : days >= 2 && days <= 4 ? 'dny' : 'dní';
                nextEventInfo.textContent = `Nejbližší akce za ${days} ${unit}`;
                nextEventInfo.style.backgroundColor = '#d4edda';
                nextEventInfo.classList.remove('hidden');
            } else {
                nextEventInfo.textContent = '';
                nextEventInfo.classList.add('hidden');
            }
        }

        if (events.length === 0) {
            container.textContent = 'V tomto roce nejsou naplánované žádné akce.';
            return;
        }

        events.forEach(event => {
            const item = document.createElement('article');
            item.className = `race-event race-event-${event.typ}`;
            if (event.barva) item.style.borderLeftColor = event.barva;

            const dates = document.createElement('div');
            dates.className = 'race-event-dates';
            const formatShortDate = value => {
                const [, month, day] = value.split('-');
                return `${Number(day)}.${Number(month)}.`;
            };
            const eventEndDate = event.datum_do || event.datum_od;
            dates.textContent = event.datum_od === eventEndDate
                ? formatShortDate(event.datum_od)
                : `${formatShortDate(event.datum_od)} – ${formatShortDate(eventEndDate)}`;

            const details = document.createElement('div');
            details.className = 'race-event-details';
            const name = document.createElement('div');
            name.className = 'race-event-name';
            name.textContent = event.nazev || '';
            details.appendChild(name);

            if (event.popis) {
                const description = document.createElement('div');
                description.className = 'race-event-description';
                description.textContent = event.popis;
                details.appendChild(description);
            }

            item.append(dates, details);
            container.appendChild(item);
        });
    } catch (error) {
        console.error('Seznam závodních akcí se nepodařilo načíst.', error);
        if (year === displayYear) {
            container.textContent = 'Akce se nepodařilo načíst.';
            nextEventInfo?.classList.add('hidden');
        }
    }
}

function toggleRacesView() {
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

    renderCalendar();
}
