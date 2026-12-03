// validator/validator.js — immediately filter overview by selected entity type.
(() => {
  const root = document.querySelector('[data-seed-validator]');
  if (!root) return;

  const checks = [...root.querySelectorAll('[data-validator-type]')];
  const records = [...root.querySelectorAll('[data-validator-record]')];
  const visible = root.querySelector('[data-validator-visible]');
  const empty = root.querySelector('[data-validator-empty]');

  const apply = () => {
    const active = new Set(
      checks.filter(input => input.checked).map(input => input.value)
    );

    let count = 0;
    records.forEach(record => {
      const show = active.has(record.dataset.type);
      record.hidden = !show;
      if (show) count++;
    });

    if (visible) visible.textContent = String(count);
    if (empty) empty.hidden = count > 0;
  };

  // "input" reacts immediately; "change" remains as a compatibility fallback.
  root.addEventListener('input', event => {
    if (event.target.matches('[data-validator-type]')) apply();
  });
  root.addEventListener('change', event => {
    if (event.target.matches('[data-validator-type]')) apply();
  });

  apply();
})();
