(() => {
  const root=document.querySelector('[data-seed-live-log]'); if(!root)return;
  const endpoint=root.dataset.endpoint,id=root.dataset.jobId;
  const status=root.querySelector('[data-seed-live-status]'),log=root.querySelector('[data-seed-live-entries]'),stats=root.querySelector('[data-seed-live-stats]');
  let stopped=false,timer=null,lastId=0;
  function append(rows){for(const x of rows||[]){if(Number(x.id)<=lastId)continue;lastId=Math.max(lastId,Number(x.id));const row=document.createElement('div');row.className='seed-live-line seed-live-'+String(x.level||'info');const tm=document.createElement('time');tm.textContent=new Date(Number(x.created_at)*1000).toLocaleTimeString();const msg=document.createElement('span');msg.textContent=String(x.message||'').replace(/^\[JOB #\d+\]\s*/,'');row.append(tm,msg);log.append(row);}log.scrollTop=log.scrollHeight;}
  async function tick(){if(stopped)return;try{const u=new URL(endpoint,location.href);u.searchParams.set('id',id);u.searchParams.set('_',Date.now());const r=await fetch(u,{credentials:'same-origin',cache:'no-store',headers:{Accept:'application/json'}});const d=await r.json();if(!r.ok)throw new Error(d.error||'Chyba seed procesu');append(d.logs);if(stats)stats.textContent='Hledání '+(d.queries_done||0)+'/'+(d.queries_total||0)+' · stránky '+(d.pages||0)+' · akce '+(d.events||0);if(d.done){status.textContent=d.status==='cancelled'?'Ukončeno správcem':(d.status==='error'?'Chyba':'Dokončeno');status.dataset.state=d.status||'completed';stopped=true;const stopForm=root.querySelector('[data-seed-stop-form]');if(stopForm)stopForm.remove();return;}status.textContent=d.busy?'Zpracovává se…':(d.message||'Probíhá procházení…');}catch(e){status.textContent=e.message||'Chyba spojení';status.dataset.state='error';}if(!stopped)timer=setTimeout(tick,900);}
  const stopForm=root.querySelector('[data-seed-stop-form]');
  if(stopForm)stopForm.addEventListener('submit',()=>{const button=stopForm.querySelector('button');if(button){button.disabled=true;button.textContent='Ukončuji…';}});
  window.addEventListener('beforeunload',()=>{stopped=true;if(timer)clearTimeout(timer);});tick();
})();
// A cancelled job stops polling and removes its stop control.
