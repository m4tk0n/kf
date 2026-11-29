(() => {
  const form = document.getElementById('seed-test-form');
  if (!form) return;
  const output = document.getElementById('seed-test-output');
  const submit = document.getElementById('seed-test-submit');
  const stop = document.getElementById('seed-test-stop');
  const status = document.getElementById('seed-test-status');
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
      output.value = ['Zdroj: ' + data.source, 'HTTP: ' + data.status, 'Adresa: ' + data.url, '', data.result].join('\n');
      status.textContent = 'Hotovo';
    } catch (error) {
      if (error.name === 'AbortError') { output.value += '\n\nBěh byl ukončen.'; status.textContent = 'Ukončeno'; }
      else { output.value = 'Chyba: ' + error.message; status.textContent = 'Chyba'; }
    } finally { controller = null; submit.disabled = false; stop.disabled = true; }
  });
  stop.addEventListener('click', () => { if (controller) controller.abort(); });
})();
