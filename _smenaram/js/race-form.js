// js/race-form.js – načítá se až při aktivaci režimu Závody.
function initRaceForm() {
// Inicializace formuláře závodní akce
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
}
