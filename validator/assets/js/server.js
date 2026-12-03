/* server.js – volitelné načtení seed dat ze serveru přes api.php (jen čtení). */
(()=>{const root=document.querySelector('[data-validator-api]');if(!root)return;const api=root.dataset.validatorApi;if(!api)return;const b=$('#srv');b.hidden=false;
b.onclick=async()=>{b.disabled=true;b.textContent='Načítám…';
try{const r=await fetch(api,{headers:{Accept:'application/json'}}),j=await r.json();if(!r.ok)throw new Error(j.error||('HTTP '+r.status));
RAW=j.files;ST.lim=300;ST.file='';run();
if(j.skipped&&j.skipped.length)$('#ov').insertAdjacentHTML('afterbegin','<p class=empty>Přeskočeno '+j.skipped.length+' souborů: '+E(j.skipped.slice(0,5).map(s=>s.rp+' ('+s.reason+')').join(', '))+'</p>')}
catch(e){$('#ov').innerHTML='<p class=empty>Načtení ze serveru selhalo: '+E(e.message)+'</p>'}
b.disabled=false;b.textContent='Server'}})();
