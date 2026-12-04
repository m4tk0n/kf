(() => {
  const form = document.querySelector('[data-seed-run-form]');
  if (!form) return;
  const input = form.querySelector('[data-seed-band-input]');
  const results = form.querySelector('[data-seed-band-results]');
  const idField = form.querySelector('[data-seed-band-id]');
  const sourceField = form.querySelector('[data-seed-band-source]');
  const selected = form.querySelector('[data-seed-band-selected]');
  const submit = form.querySelector('[data-seed-run-submit]');
  let controller = null;
  let timer = null;

  const sourceNames = {
    production: 'PRODUKCE',
    pending: 'PENDING',
    seed: 'SEED'
  };

  function clearSelection() {
    idField.value = '';
    sourceField.value = '';
    selected.textContent = '';
    submit.disabled = true;
  }

  function closeResults() {
    results.hidden = true;
    results.replaceChildren();
  }

  function choose(item) {
    input.value = item.name;
    idField.value = String(item.id);
    sourceField.value = item.source;
    const sources = [...new Set(item.sources || [item.source])].map(s => sourceNames[s] || s).join(' · ');
    selected.textContent = sources + (item.country ? ' · ' + item.country : '');
    submit.disabled = false;
    closeResults();
  }

  function render(items) {
    results.replaceChildren();
    if (!items.length) {
      closeResults();
      return;
    }
    for (const item of items) {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'seed-suggest-item';
      button.setAttribute('role', 'option');
      const name = document.createElement('span');
      name.textContent = item.name;
      const meta = document.createElement('span');
      meta.className = 'seed-suggest-meta';
      meta.textContent = [...new Set(item.sources || [item.source])].map(s => sourceNames[s] || s).join(' · ') + (item.country ? ' · ' + item.country : '');
      button.append(name, meta);
      button.addEventListener('click', () => choose(item));
      results.append(button);
    }
    results.hidden = false;
  }

  input.addEventListener('input', () => {
    clearSelection();
    closeResults();
    const query = input.value.trim();
    if (query.length < 2) return;
    clearTimeout(timer);
    timer = setTimeout(async () => {
      if (controller) controller.abort();
      controller = new AbortController();
      try {
        const url = new URL(input.dataset.suggestUrl, window.location.href);
        url.searchParams.set('q', query);
        const response = await fetch(url, {headers: {'Accept': 'application/json'}, signal: controller.signal, cache: 'no-store'});
        if (!response.ok) return;
        const data = await response.json();
        if (input.value.trim() === query) render(Array.isArray(data.items) ? data.items : []);
      } catch (error) {
        if (error.name !== 'AbortError') closeResults();
      }
    }, 180);
  });

  input.addEventListener('keydown', event => {
    if (event.key === 'Escape') closeResults();
  });

  form.addEventListener('submit', event => {
    const yearFrom = Number(form.elements.year_from.value);
    const yearTo = Number(form.elements.year_to.value);
    if (!idField.value || !sourceField.value || yearFrom < 1900 || yearTo < yearFrom) {
      event.preventDefault();
      submit.disabled = !idField.value;
    }
  });
})();
