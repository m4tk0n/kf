// js/year-calendar.js
function changeYear(delta) {
    displayYear += delta;
    renderYearlyOverview();
}

function turnOffEditMode() {
    const pencilBtn = document.getElementById('pencil-btn');
    isEditMode = false;
    activePreset = { osoba1: undefined, osoba2: undefined, osoba3: undefined, clear: false };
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
    const racesBtn = document.getElementById('races-btn');

    const opening = yearlyView?.classList.contains('hidden');

    if (opening) {
        isYearlyView = true;
        displayYear = currentDate.getFullYear();
        turnOffEditMode();
        isFilterMode = false;
        document.body.classList.remove('filter-mode');
        checkBtn?.classList.remove('active');
        checkBtn?.classList.add('disabled');
        pencilBtn?.classList.add('disabled');

        monthlyView?.classList.add('hidden');
        racesView?.classList.add('hidden');
        yearlyView?.classList.remove('hidden');
        menuBtn?.classList.add('active');
        racesBtn?.classList.remove('active');
        renderYearlyOverview();
        return;
    }

    isYearlyView = false;
    checkBtn?.classList.remove('disabled');
    pencilBtn?.classList.remove('disabled');
    yearlyView?.classList.add('hidden');
    racesView?.classList.add('hidden');
    monthlyView?.classList.remove('hidden');
    menuBtn?.classList.remove('active');
    racesBtn?.classList.remove('active');
    renderCalendar();
}



async function renderYearlyOverview() {
    const yearDisplay = document.getElementById('year-display');
    if (yearDisplay) yearDisplay.innerText = displayYear;

    const container = document.getElementById('yearly-container');
    if (!container) return;
    container.innerHTML = '';

    // Dnešný dátum vo formáte YYYY-MM-DD
    const todayStr = formatDate(new Date());

    // Načítanie všetkých zmien pre vybraný rok
    const year = displayYear;
    const startStr = `${year}-01-01`;
    const endStr = `${year}-12-31`;

    if (isRacesMode) {
        let raceEvents;
        try {
            raceEvents = await loadRaceEvents(startStr, endStr);
        } catch (error) {
            console.error('Roční přehled závodních akcí se nepodařilo načíst.', error);
            if (isRacesMode && isYearlyView && displayYear === year) {
                container.textContent = 'Závodní akce se nepodařilo načíst.';
            }
            return;
        }

        if (!isRacesMode || !isYearlyView || displayYear !== year) return;

        const shortWeekdays = ['Ne', 'Po', 'Út', 'St', 'Čt', 'Pá', 'So'];
        for (let m = 0; m < 12; m++) {
            const monthBlock = document.createElement('div');
            monthBlock.className = 'year-month-block';
            monthBlock.id = `year-month-${m}`;

            const table = document.createElement('table');
            table.className = 'year-month-table';
            const daysInMonth = new Date(displayYear, m + 1, 0).getDate();
            let rowMonthTitle = `<tr class="month-title-row"><th colspan="31">${monthNames[m]}</th></tr>`;
            let rowDayNames = '<tr class="weekday-row">';
            let rowDayNums = '<tr class="day-num-row">';
            let rowVirtual = '<tr class="shift-row">';

            const eventCell = (events, fallbackColor, content) => {
                if (!events.length) return content;
                const names = events.map(event => event.nazev || 'Akce').join(', ');
                const safeTitle = names.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
                const color = events[0].barva || fallbackColor;
                return content.replace('<CELL>', `title="${safeTitle}" style="background-color:${color}"`);
            };

            for (let d = 1; d <= 31; d++) {
                if (d <= daysInMonth) {
                    const dateObj = new Date(displayYear, m, d);
                    const dateStr = formatDate(dateObj);
                    const eventsForDay = raceEvents.filter(event =>
                        event.datum_od <= dateStr && (event.datum_do || event.datum_od) >= dateStr
                    );
                    const races = eventsForDay.filter(event => event.typ === 'zavod');
                    const garmin = eventsForDay.filter(event => event.typ === 'medaile');
                    const virtual = eventsForDay.filter(event => event.typ === 'virtual');

                    let weekdayCell = `<th>${shortWeekdays[dateObj.getDay()]}</th>`;
                    let dayNumberCell = `<td>${d}</td>`;
                    let virtualCell = '<td></td>';

                    if (races.length) {
                        const title = races.map(event => event.nazev || 'Akce').join(', ');
                        const safeTitle = title.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
                        weekdayCell = `<th title="${safeTitle}" style="background-color:${races[0].barva || '#28a745'}">${shortWeekdays[dateObj.getDay()]}</th>`;
                    }
                    if (garmin.length) {
                        const title = garmin.map(event => event.nazev || 'Akce').join(', ');
                        const safeTitle = title.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&gt;').replace(/>/g, '&gt;');
                        dayNumberCell = `<td title="${safeTitle}" style="background-color:${garmin[0].barva || '#d6a400'}">${d}</td>`;
                    }
                    if (virtual.length) {
                        const title = virtual.map(event => event.nazev || 'Akce').join(', ');
                        const safeTitle = title.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&gt;').replace(/>/g, '&gt;');
                        virtualCell = `<td class="shift-person3" title="${safeTitle}" style="background-color:${virtual[0].barva || '#4090ff'}">•</td>`;
                    }

                    rowDayNames += weekdayCell;
                    rowDayNums += dayNumberCell;
                    rowVirtual += virtualCell;
                } else {
                    rowDayNames += '<th class="empty-cell"></th>';
                    rowDayNums += '<td class="empty-cell"></td>';
                    rowVirtual += '<td class="empty-cell"></td>';
                }
            }

            rowDayNames += '</tr>';
            rowDayNums += '</tr>';
            rowVirtual += '</tr>';
            table.innerHTML = `<thead>${rowMonthTitle}${rowDayNames}</thead><tbody>${rowDayNums}${rowVirtual}</tbody>`;
            monthBlock.appendChild(table);
            container.appendChild(monthBlock);
        }
        scrollToCurrentMonth();
        return;
    }

    await loadShifts(startStr, endStr);

    const shortWeekdays = ['Ne', 'Po', 'Út', 'St', 'Čt', 'Pá', 'So'];

    // Vykreslenie 12 mesiacov
    for (let m = 0; m < 12; m++) {
        const monthBlock = document.createElement('div');
        monthBlock.className = 'year-month-block';
        monthBlock.id = `year-month-${m}`; // ID pre automatické odscrolovanie

        const table = document.createElement('table');
        table.className = 'year-month-table';

        let daysInMonth = new Date(displayYear, m + 1, 0).getDate();

        // 1. ŘÁDEK: Název měsíce (vždy přes 31 sloupců)
        let rowMonthTitle = `<tr class="month-title-row"><th colspan="31">${monthNames[m]}</th></tr>`;

        // 2. ŘÁDEK: Dny v týdnu
        let rowDayNames = '<tr class="weekday-row">';
        // 3. ŘÁDEK: Číslo dne v měsíci
        let rowDayNums = '<tr class="day-num-row">';
        // 4. ŘÁDEK: Záznam směn
        let rowShifts = '<tr class="shift-row">';

        // Cyklus vždy přes 31 dnů pro roční kalendář
        for (let d = 1; d <= 31; d++) {
            if (d <= daysInMonth) {
                const dateObj = new Date(displayYear, m, d);
                const dayOfWeek = shortWeekdays[dateObj.getDay()];
                const dateStr = formatDate(dateObj);

                // Kontrola dnešního dne pro zelené zvýraznění
                const isToday = (dateStr === todayStr);

                const shift1 = shiftsData[dateStr]?.['Osoba1'] || '';
                const shift2 = shiftsData[dateStr]?.['Osoba2'] || '';
                const shift3 = shiftsData[dateStr]?.['Osoba3'] || '';

                let shiftClass = '';
                let shiftText = '';

                // Person3 se zobrazuje v řádku názvů dnů místo zkratky dne.
                if (shift1 && shift2) {
                    shiftClass = 'shift-both';
                    shiftText = '';
                } else if (shift1) {
                    shiftClass = 'shift-person1';
                    shiftText = shift1;
                } else if (shift2) {
                    shiftClass = 'shift-person2';
                    shiftText = shift2;
                }

                const weekdayClass = shift3 ? ' class="shift-person3"' : '';
                const weekdayText = shift3 || dayOfWeek;
                rowDayNames += `<th${weekdayClass}>${weekdayText}</th>`;
                
                // 3. ŘÁDEK: Přidání třídy is-today pro dnešní den
                const todayClass = isToday ? ' class="is-today"' : '';
                rowDayNums += `<td${todayClass}>${d}</td>`;

                const classAttr = shiftClass ? ` class="${shiftClass}"` : '';
                rowShifts += `<td${classAttr}>${shiftText}</td>`;
            } else {
                // Doplnění prázdných buněk pro kratší měsíce (28, 29, 30 dnů)
                rowDayNames += `<th class="empty-cell"></th>`;
                rowDayNums += `<td class="empty-cell"></td>`;
                rowShifts += `<td class="empty-cell"></td>`;
            }
        }
        rowDayNames += '</tr>';
        rowDayNums += '</tr>';
        rowShifts += '</tr>';

        table.innerHTML = `
            <thead>
                ${rowMonthTitle}
                ${rowDayNames}
            </thead>
            <tbody>
                ${rowDayNums}
                ${rowShifts}
            </tbody>
        `;

        monthBlock.appendChild(table);
        container.appendChild(monthBlock);
    }

    // Automatické odscrollování na aktuální měsíc
    scrollToCurrentMonth();
}

function scrollToCurrentMonth() {
    const today = new Date();
    
    // Odscrollovaní proběhne pouze v případě, že si prohlížíme aktuální rok
    if (displayYear === today.getFullYear()) {
        const currentMonthIndex = today.getMonth(); // 0 = Leden, 5 = Červen, 6 = Červenec, 11 = Prosinec
        
        // Podmínka: scrolovat POUZE pro měsíce 6 až 11 (Červenec až Prosinec)
        if (currentMonthIndex >= 6 && currentMonthIndex <= 11) {
            const targetElement = document.getElementById(`year-month-${currentMonthIndex}`);
            
            if (targetElement) {
                setTimeout(() => {
                    targetElement.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }, 50);
            }
        }
    }
}
