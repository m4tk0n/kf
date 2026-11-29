(() => {
  const form = document.getElementById('seed-test-form');
  if (!form) return;
  const output = document.getElementById('seed-test-output');
  const submit = document.getElementById('seed-test-submit');
  const stop = document.getElementById('seed-test-stop');
  const status = document.getElementById('seed-test-status');
  const copy = document.getElementById('seed-test-copy');
  let controller = null;

  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    if (controller) controller.abort();
    controller = new AbortController();
    output.value = 'Odesílám dotaz…';
    status.textContent = 'Probíhá vyhledávání';
    submit.disabled = true;
    stop.disabled = false;
    const body = new URLSearchParams(new FormData(form));
    try {
      const response = await fetch(form.action, {method: 'POST', body, credentials: 'same-origin', headers: {'Accept': 'application/json'}, signal: controller.signal});
      const data = await response.json();
      if (!response.ok) throw new Error(data.error || 'Vyhledávání selhalo.');
      output.value = ['Zdroj: ' + data.source, 'HTTP: ' + data.status, 'Adresa: ' + data.url, data.content_type ? 'Content-Type: ' + data.content_type : '', Number.isFinite(data.bytes) ? 'Staženo: ' + data.bytes + ' B' : '', data.title ? 'Název: ' + data.title : '', '', data.result].filter(Boolean).join('\n');
      status.textContent = 'Hotovo';
    } catch (error) {
      if (error.name === 'AbortError') { output.value += '\n\nBěh byl ukončen.'; status.textContent = 'Ukončeno'; }
      else { output.value = 'Chyba: ' + error.message; status.textContent = 'Chyba'; }
    } finally { controller = null; submit.disabled = false; stop.disabled = true; }
  });
  stop.addEventListener('click', () => { if (controller) controller.abort(); });
  copy.addEventListener('click', async () => {
    const value = output.value;
    if (!value) { status.textContent = 'Není co kopírovat'; return; }
    try {
      if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(value);
      } else {
        output.focus();
        output.select();
        if (!document.execCommand('copy')) throw new Error('Kopírování se nepodařilo.');
        output.setSelectionRange(0, 0);
      }
      status.textContent = 'Obsah zkopírován';
    } catch (error) {
      status.textContent = 'Kopírování se nepodařilo';
    }
  });
})();
