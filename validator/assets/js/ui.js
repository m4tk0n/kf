/* ui.js – vykreslení (draw), načítání souborů a složek, filtry a události. */
function draw(){const q=ST.q.toLowerCase(),O=['band','event','venue','other'],ok=f=>ST.sev.has(f.sev)&&(!ST.code||f.code==ST.code),st={},bt={};
FI.filter(ok).forEach(f=>{const s=st[f.file]=st[f.file]||{ERROR:0,WARNING:0,INFO:0};s[f.sev]++});
const wt=r=>{const s=st[r.path];return s?s.ERROR?'ERROR':s.WARNING?'WARNING':'INFO':'ok'};
const all=RECS.slice();if(FI.some(f=>f.file=='(katalog)'))all.push({path:'(katalog)',et:'other',data:null});
all.forEach(r=>{const b=bt[r.et]=bt[r.et]||{n:0,e:0};b.n++;if(wt(r)=='ERROR')b.e++});
$('#tc').innerHTML=O.map(t=>{const b=bt[t]||{n:0,e:0};return`<label class=ch><input type=checkbox data-t=${t} ${ST.types.has(t)?'checked':''}><span>${TL[t]} ${b.n}${b.e?` <i class=ERROR>${b.e}</i>`:''}</span></label>`}).join('');
const sc={};FI.forEach(f=>sc[f.sev]=(sc[f.sev]||0)+1);
$('#sc').innerHTML=Object.keys(SV).map(s=>`<label class=pill><input type=checkbox data-s=${s} ${ST.sev.has(s)?'checked':''}><span class=${s}>${s[0]=='E'?'Ch':s[0]=='W'?'Var':'Inf'} ${sc[s]||0}</span></label>`).join('');
const cc={};FI.forEach(f=>cc[f.code]=(cc[f.code]||0)+1);
$('#code').innerHTML='<option value="">Všechny kódy</option>'+Object.keys(cc).sort().map(c=>`<option value="${c}" ${ST.code==c?'selected':''}>${c} (${cc[c]})</option>`).join('');
const lb=r=>r.et!='other'&&T.o(r.data)?(r.data.name||r.data.title||'(bez názvu)')+' #'+(r.data.id||''):r.path.split('/').pop();
const fs=all.filter(r=>ST.types.has(r.et)&&(!ST.only||st[r.path])&&(!q||(lb(r)+r.path).toLowerCase().includes(q))).sort((a,b)=>O.indexOf(a.et)-O.indexOf(b.et)||a.path.localeCompare(b.path));
let last='';
$('#ov').innerHTML=!RAW.length?'<p class=empty>Načti složku seed-priprava (nebo json) tlačítkem Složka, případně ji přetáhni sem.</p>':fs.slice(0,ST.lim).map(r=>{const s=st[r.path]||{ERROR:0,WARNING:0,INFO:0},h=r.et!=last?`<div class=fh>${TL[r.et]}</div>`:'',open=ST.file==r.path;last=r.et;let x='';
if(open){const fl=FI.filter(f=>f.file==r.path&&ok(f));x=`<div class=x><div class=p><code>${E(r.path)}</code></div>`+(fl.length?fl.map(f=>`<div class="f ${f.sev}"><div><code class=cd>${f.code}</code> ${E(f.msg)}</div><div class=p><span class=jp>${E(f.jp)}</span></div>${f.hint?`<div class=rh>→ ${E(f.hint)}</div>`:''}</div>`).join(''):'<div class=p>Bez nálezů</div>')+'</div>'}
return h+`<button class="r fi" data-p="${E(r.path)}"><i class="dot ${wt(r)}"></i><span class=fn>${E(lb(r))}</span>${['ERROR','WARNING','INFO'].map(k=>s[k]?`<span class="n ${k}">${s[k]}</span>`:'').join('')}<span class=mut>${open?'▾':'▸'}</span></button>`+x}).join('')+(fs.length>ST.lim?`<p style="padding:8px 10px"><button class=btn id=more>Zobrazit další (${fs.length-ST.lim})</button></p>`:'');
const E1=sc.ERROR||0;$('#sum').innerHTML=RAW.length?`<span class=mut>${RECS.length} souborů</span><span class="vd ${E1?'ERROR':''}">${E1?E1+' chyb':'OK'}</span>`:''}
async function load(l){RAW=[];for(const{f,rp}of l)if(/\.json$/i.test(rp))RAW.push({rp,text:await f.text()});ST.lim=300;run()}
const walk=async(en,out,pre)=>{if(en.isFile){out.push({f:await new Promise(r=>en.file(r)),rp:pre+en.name})}else{const rd=en.createReader(),all=[];for(;;){const b=await new Promise(r=>rd.readEntries(r));if(!b.length)break;all.push(...b)}for(const c of all)await walk(c,out,pre+en.name+'/')}};
for(const id of['pf','pl'])$('#'+id).onchange=e=>load([...e.target.files].map(f=>({f,rp:f.webkitRelativePath||f.name})));
const dz=$('#drop');dz.ondragover=e=>{e.preventDefault();dz.classList.add('on')};dz.ondragleave=()=>dz.classList.remove('on');
dz.ondrop=async e=>{e.preventDefault();dz.classList.remove('on');const en=[...e.dataTransfer.items].map(i=>i.webkitGetAsEntry&&i.webkitGetAsEntry()).filter(Boolean),out=[];for(const x of en)await walk(x,out,'');load(out)};
document.querySelectorAll('[name=mode]').forEach(m=>m.onchange=()=>RAW.length&&run());
document.addEventListener('change',e=>{const t=e.target;if(t.dataset.t){t.checked?ST.types.add(t.dataset.t):ST.types.delete(t.dataset.t);draw()}if(t.dataset.s){t.checked?ST.sev.add(t.dataset.s):ST.sev.delete(t.dataset.s);draw()}});
$('#filters-toggle').onclick=()=>{$('#fp').hidden=!$('#fp').hidden};
$('#code').onchange=e=>{ST.code=e.target.value;draw()};$('#only').onchange=e=>{ST.only=e.target.checked;draw()};
$('#q').oninput=e=>{ST.q=e.target.value;draw()};
document.addEventListener('click',e=>{const a=e.target.closest('.fi');if(a){ST.file=ST.file==a.dataset.p?'':a.dataset.p;draw()}if(e.target.id=='more'){ST.lim+=300;draw()}});
$('#copy').onclick=async()=>{const q=ST.q.toLowerCase(),rows=FI.filter(f=>ST.types.has(f.et)&&ST.sev.has(f.sev)&&(!ST.code||f.code==ST.code)&&(!q||(f.file+f.jp+f.msg+f.code).toLowerCase().includes(q)));
const csv=['level;file;path;code;message;hint',...rows.map(f=>[f.sev,f.file,f.jp,f.code,f.msg,f.hint].map(v=>'"'+String(v).replace(/"/g,'""')+'"').join(';'))].join('\n');
try{await navigator.clipboard.writeText(csv);$('#copy').textContent='Zkopírováno ('+rows.length+')'}catch(_){$('#copy').textContent='Kopírování se nepovedlo'}};
draw();
