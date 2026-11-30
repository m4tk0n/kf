// js/races-list.js – načítá se až při otevření seznamu závodních akcí.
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
            Number(event.splneno) !== 1 && event.datum_od <= todayDate && (event.datum_do || event.datum_od) >= todayDate
        );
        const upcomingEvents = allUpcomingEvents.filter(event => Number(event.splneno) !== 1 && event.datum_od > todayDate)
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

        const activeEvents = events.filter(event =>
            Number(event.splneno) !== 1 && (event.datum_do || event.datum_od) >= todayDate
        );
        const endedEvents = events.filter(event =>
            Number(event.splneno) === 1 || (event.datum_do || event.datum_od) < todayDate
        );
        const appendEvent = event => {
            const item = document.createElement('article');
            item.className = `race-event race-event-${event.typ}`;
            item.tabIndex = 0;
            item.setAttribute('role', 'button');
            item.addEventListener('click', () => window.openRaceDetails?.(event));
            item.addEventListener('keydown', keyEvent => {
                if (keyEvent.key === 'Enter' || keyEvent.key === ' ') {
                    keyEvent.preventDefault();
                    window.openRaceDetails?.(event);
                }
            });
            if (event.barva) item.style.borderLeftColor = event.barva;

            const dates = document.createElement('div');
            dates.className = 'race-event-dates';
            const formatShortDate = value => {
                const [, month, day] = value.split('-');
                return `${Number(day)}.${Number(month)}.`;
            };
            const eventEndDate = event.datum_do || event.datum_od;
            const dateText = event.datum_od === eventEndDate
                ? formatShortDate(event.datum_od)
                : `${formatShortDate(event.datum_od)} – ${formatShortDate(eventEndDate)}`;
            const eventTypeNames = {
                zavod: 'Závod',
                medaile: 'Garmin',
                virtual: 'Virtual'
            };
            dates.textContent = dateText;

            const details = document.createElement('div');
            details.className = 'race-event-details';
            const name = document.createElement('div');
            name.className = 'race-event-name';
            name.textContent = event.nazev || '';
            const eventType = document.createElement('span');
            eventType.className = 'race-event-type';
            eventType.textContent = ` (${eventTypeNames[event.typ] || event.typ || 'Akce'})`;
            name.appendChild(eventType);
            details.appendChild(name);

            if (event.popis) {
                const description = document.createElement('div');
                description.className = 'race-event-description';
                description.textContent = event.popis;
                details.appendChild(description);
            }

            item.append(dates, details);
            container.appendChild(item);
        };
        activeEvents.forEach(appendEvent);
        if (endedEvents.length) {
            const endedTitle = document.createElement('div');
            endedTitle.className = 'races-group-title';
            endedTitle.textContent = 'Ukončené';
            container.appendChild(endedTitle);
            endedEvents.forEach(appendEvent);
        }
    } catch (error) {
        console.error('Seznam závodních akcí se nepodařilo načíst.', error);
        if (year === displayYear) {
            container.textContent = 'Akce se nepodařilo načíst.';
            nextEventInfo?.classList.add('hidden');
        }
    }
}
