// validator/validator.js – okamžité filtrování již načtených nálezů; no network or writes.
(() => {
  const root = document.querySelector('[data-seed-validator]');
  if (!root) return;

  const checks = [...root.querySelectorAll('[data-validator-category]')];
  const rows = [...root.querySelectorAll('[data-validator-row]')];
  const search = root.querySelector('[data-validator-search]');
  const visible = root.querySelector('[data-validator-visible]');
  const empty = root.querySelector('[data-validator-empty]');

  const apply = () => {
    const active = new Set(checks.filter(input => input.checked).map(input => input.value));
    const query = (search?.value || '').trim().toLocaleLowerCase('cs');
    let count = 0;
    rows.forEach(row => {
      const match = active.has(row.dataset.category)
        && (!query || (row.dataset.search || '').includes(query));
      row.hidden = !match;
      if (match) count++;
    });
    if (visible) visible.textContent = String(count);
    if (empty) empty.hidden = count !== 0;
  };

  checks.forEach(input => input.addEventListener('change', apply));
  root.querySelector('[data-validator-all]')?.addEventListener('click', () => {
    checks.forEach(input => { input.checked = true; });
    apply();
  });
  root.querySelector('[data-validator-none]')?.addEventListener('click', () => {
    checks.forEach(input => { input.checked = false; });
    apply();
  });
  search?.addEventListener('input', apply);
  apply();
})();
