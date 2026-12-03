/* server.js – automatické načtení jediného zdroje: serverová data/seed-priprava/. */
(async()=>{const root=document.querySelector('[data-validator-api]');if(!root)return;const api=root.dataset.validatorApi;if(!api)return;
const status=$('#ov');status.innerHTML='<p class=empty>Načítám pracovní data ze serveru…</p>';
try{const r=await fetch(api,{headers:{Accept:'application/json'},cache:'no-store'});let j;try{j=await r.json()}catch(_){throw new Error('Server nevrátil platná JSON data')}
if(!r.ok)throw new Error(j.error||('HTTP '+r.status));
if(!Array.isArray(j.files))throw new Error('Odpověď serveru nemá očekávaný seznam souborů');
RAW=j.files;ST.lim=300;ST.file='';run();
if(j.skipped&&j.skipped.length)status.insertAdjacentHTML('afterbegin','<p class=empty>Přeskočeno '+j.skipped.length+' souborů: '+E(j.skipped.slice(0,5).map(s=>s.rp+' ('+s.reason+')').join(', '))+'</p>');
}catch(e){$('#sum').innerHTML='';status.innerHTML='<p class=empty>Načtení serverových dat selhalo: '+E(e.message)+'</p>'}
})();
