/* rules.js – run(): parsování souborů a všechny kontroly (README kap. 9). Pouze čtení. */
function run(){
FI=[];RECS=[];R=[];
const add=(r,sev,code,jp,msg,hint='')=>FI.push({sev,code,file:r?r.path:'(server)',jp,msg,hint,et:r?r.et:'other'});
const chk=(r,o,sp,b='')=>{const J=k=>b?b+'.'+k:k;
for(const k in sp){if(!(k in o)){add(r,'ERROR','MISSING_REQUIRED_FIELD',J(k),'Chybí povinný klíč '+k+' (typ: '+D[sp[k]]+')','Doplň klíč, neznámá hodnota je null');continue}
if(!T[sp[k]](o[k]))add(r,'ERROR','WRONG_TYPE',J(k),'Očekáváno: '+D[sp[k]]+', nalezeno: '+String(JSON.stringify(o[k])).slice(0,50))}
for(const k in o)if(!(k in sp))add(r,'ERROR',k=='members'?'FORBIDDEN_KEY':'UNKNOWN_KEY',J(k),'Nepovolený klíč '+k,k=='members'?'Členy patří do description.text':'Odstraň klíč nebo uprav datové schéma')};
const forb=(r,o,b='')=>{if(o&&typeof o=='object')for(const k in o){const j=b?b+'.'+k:k;if(FORB.test(k))add(r,'ERROR','FORBIDDEN_KEY',j,'Zakázaný klíč '+k,'Vazby se vyjadřují jen ID');forb(r,o[k],j)}};
const ents={band:{},venue:{},event:{}},srcs=[],idx=[],tours=[],byP={},cnt={},tmap={};
for(const w of RAW){const s=w.rp.split('/');
const r={path:norm(s),et:'other',data:undefined,k:null};r.k=kind(r.path);if(r.k&&r.k[0]=='profile')r.et=r.k[1];else if(r.k&&r.k[0]=='tours')r.et='tour';RECS.push(r);byP[r.path]=r;
try{r.data=JSON.parse(w.text.replace(/^\uFEFF/,''))}catch(e){add(r,'ERROR','INVALID_JSON','$',String(e.message).slice(0,160),'Oprav syntaxi (čárky, uvozovky, komentáře)');continue}
const d=r.data;if(!r.k&&T.o(d)){r.k=d.links?['source']:['band','venue','event'].includes(d.type)?['profile',d.type]:null;if(r.k&&r.k[0]=='profile')r.et=d.type}
if(!r.k){add(r,'INFO','UNKNOWN_FILE','$','Soubor se nepodařilo zařadit podle cesty ani obsahu');continue}
forb(r,d);const dir=r.path.includes('/'),k=r.k[0];
if(k=='profile'){const t=r.k[1];if(!T.o(d)){add(r,'ERROR','ROOT_NOT_OBJECT','$','Kořen musí být objekt');continue}
chk(r,d,SP[t]);if(d.type&&d.type!=t)add(r,'ERROR','TYPE_MISMATCH','type','Typ '+d.type+' neodpovídá složce '+t);
if(T.id(d.id)){if(d.id=='000000')add(r,'ERROR','RESERVED_ID','id','ID 000000 je vyhrazeno a nelze ho použít v pracovních datech');if(ents[t][d.id])add(r,'ERROR','DUPLICATE_ID','id','ID '+d.id+' už má '+ents[t][d.id].path);else ents[t][d.id]=r}
const pm=(re,fn)=>{if(!dir)return;const m=r.path.match(re);if(!m)add(r,'ERROR','BAD_PATH','path','Cesta neodpovídá vzoru pro '+t);else fn(m)};
if(t=='band'){pm(/^band\/([a-z]{2})\/([a-z#])\/(\d{6})_[a-z0-9-]+\.json$/,m=>{if(m[3]!=d.id)add(r,'ERROR','PATH_ID_MISMATCH','id','ID v názvu '+m[3]+' ≠ '+d.id);
if(d.country&&m[1]!=d.country.toLowerCase())add(r,'ERROR','PATH_COUNTRY_MISMATCH','country','Složka '+m[1]+' ≠ země '+d.country);if(T.ns(d.name)&&m[2]!=L1(d.name))add(r,'ERROR','PATH_LETTER_MISMATCH','name','Složka '+m[2]+' ≠ '+L1(d.name))});
if(T.ns(d.status)&&!['active','inactive','hiatus','disbanded'].includes(d.status))add(r,'ERROR','INVALID_ENUM','status','Povoleno: active, inactive, hiatus, disbanded');
for(const y of['formed_year','active_since','end_year'])if(Number.isInteger(d[y])&&(d[y]<1000||d[y]>9999))add(r,'ERROR','INVALID_YEAR',y,'Rok musí být čtyřmístný');
if(Number.isInteger(d.end_year)&&[d.formed_year,d.active_since].some(y=>Number.isInteger(y)&&d.end_year<y))add(r,'ERROR','YEAR_ORDER','end_year','end_year je dřív než začátek');
if(T.o(d.description)){chk(r,d.description,{text:'ns'},'description')}
if(T.a(d.discography)){const seen=new Set();d.discography.forEach((x,i)=>{if(!T.o(x))return add(r,'ERROR','WRONG_TYPE','discography['+i+']','Očekáván objekt');chk(r,x,{year:'i',title:'ns',format:'s',reissue:'b'},'discography['+i+']');const kk=[x.year,x.title,x.format,x.reissue].join('|');if(seen.has(kk))add(r,'WARNING','DUPLICATE_RELEASE','discography['+i+']','Duplicitní vydání');seen.add(kk)})}
if(T.a(d.aliases)&&new Set(d.aliases).size<d.aliases.length)add(r,'WARNING','DUPLICATE_ALIAS','aliases','Duplicitní aliasy');
if(T.ns(d.country)&&!/^[A-Z]{2}$/.test(d.country))add(r,'ERROR','INVALID_COUNTRY','country','Očekáván ISO2 velkými písmeny')}
if(t=='venue'){pm(/^venue\/([a-z]{2})\/(\d{6})_[a-z0-9-]+\.json$/,m=>{if(m[2]!=d.id)add(r,'ERROR','PATH_ID_MISMATCH','id','ID v názvu '+m[2]+' ≠ '+d.id);if(d.country&&m[1]!=d.country.toLowerCase())add(r,'ERROR','PATH_COUNTRY_MISMATCH','country','Složka '+m[1]+' ≠ země '+d.country)});
if(T.o(d.gps)){chk(r,d.gps,{latitude:'n',longitude:'n'},'gps');for(const[a,m]of[['latitude',90],['longitude',180]]){const v=d.gps[a];if(typeof v!='number')add(r,'ERROR','WRONG_TYPE','gps.'+a,'Souřadnice musí být číslo');else if(Math.abs(v)>m)add(r,'ERROR','GPS_RANGE','gps.'+a,'Mimo rozsah ±'+m)}}}
if(t=='event'){pm(/^event\/([a-z]{2})\/(?:(\d{4})\/(\d{2}|#)|#)\/([\dx-]{10})_(\d{6})_([a-z0-9-]+)\.json$/,m=>{const e=d.date||d.start_date;if(m[5]!=d.id)add(r,'ERROR','PATH_ID_MISMATCH','id','ID v názvu '+m[5]+' ≠ '+d.id);const cs=(d.city||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');if(cs&&m[6].endsWith('-'+cs))add(r,'ERROR','CITY_IN_FILENAME','path','Město nesmí být součástí názvu event souboru; patří do city');if(T.ns(d.title)&&T.ns(d.city)){const tt=d.title.trim().toLocaleLowerCase('cs-CZ'),cc=d.city.trim().toLocaleLowerCase('cs-CZ');if([' – ',' - ', ', '].some(sep=>tt.endsWith(sep+cc)))add(r,'ERROR','CITY_IN_TITLE','title','Město nesmí být připojeno k title; patří do city')}
if(e&&m[4]!=e)add(r,'ERROR','PATH_DATE_MISMATCH','date','Datum v názvu '+m[4]+' ≠ '+e);if(e&&vd(e)&&(m[2]!=e.slice(0,4)||m[3]!=e.slice(5,7)))add(r,'ERROR','PATH_DIR_MISMATCH','path','Složka roku/měsíce neodpovídá datu');
if(d.country&&m[1]!=d.country.toLowerCase())add(r,'ERROR','PATH_COUNTRY_MISMATCH','country','Složka '+m[1]+' ≠ země '+d.country)});
for(const f of['date','start_date','end_date'])if(d[f]!=null&&!vd(d[f]))add(r,'ERROR','INVALID_DATE',f,'Neplatné datum '+d[f],'Formát YYYY-MM-DD');
if(d.date&&d.start_date&&d.date!=d.start_date)add(r,'ERROR','DATE_MISMATCH','date','date ≠ start_date');if(vd(d.start_date)&&vd(d.end_date)&&d.end_date<d.start_date)add(r,'ERROR','DATE_ORDER','end_date','Konec je před začátkem');
for(const f of['start_time','end_time'])if(d[f]!=null&&!tm(d[f]))add(r,'ERROR','INVALID_TIME',f,'Očekáván formát HH:MM');
if(T.a(d.lineup)){const bi=new Set,bl=new Set;d.lineup.forEach((x,i)=>{const j='lineup['+i+']';if(!T.o(x))return add(r,'ERROR','WRONG_TYPE',j,'Očekáván objekt');chk(r,x,{band_id:'idN',name:'ns',participation_status:'ns',billing:'piN'},j);
if(x.band_id){if(bi.has(x.band_id))add(r,'WARNING','DUPLICATE_LINEUP_BAND',j+'.band_id','Kapela '+x.band_id+' je v line-upu víckrát');bi.add(x.band_id)}else if(x.band_id===null)add(r,'INFO','LINEUP_UNLINKED',j+'.band_id','Bez profilu: '+x.name);
if(x.billing){if(bl.has(x.billing))add(r,'ERROR','DUPLICATE_BILLING',j+'.billing','Duplicitní billing '+x.billing);bl.add(x.billing)}})}}
if(T.a(d.sources))d.sources.forEach((x,i)=>{if(T.o(x))chk(r,x,{url:'ns',note:'ns'},'sources['+i+']');else add(r,'ERROR','WRONG_TYPE','sources['+i+']','Očekáván objekt')})}
else if(k=='source'){srcs.push(r);if(!T.o(d)){add(r,'ERROR','ROOT_NOT_OBJECT','$','Kořen musí být objekt');continue}chk(r,d,SP.source);if('id'in d)add(r,'ERROR','UNKNOWN_KEY','id','Source nemá mít ID');
const m=r.path.match(/^source\/(venue|event)\/source-[a-z0-9-]+\.json$/);if(dir&&!m)add(r,'ERROR','BAD_PATH','path','Očekáváno source/<event|venue>/source-<slug>.json; source/band není povolen');else if(m&&d.type!=m[1])add(r,'ERROR','TYPE_MISMATCH','type','Typ ≠ složka '+m[1]);
if(T.ns(d.url)&&!/^https?:\/\/[^\s/]+/i.test(d.url))add(r,'ERROR','INVALID_URL','url','Očekávána absolutní HTTP(S) URL');else if(T.ns(d.url)&&T.ns(d.domain)){const h=new URL(d.url).hostname.replace(/^www\./,'');if(!(h==d.domain.replace(/^www\./,'')||h.endsWith('.'+d.domain)))add(r,'WARNING','DOMAIN_MISMATCH','domain','Doména '+d.domain+' ≠ '+h)}
if(T.ns(d.reliability)&&!['primary','secondary'].includes(d.reliability))add(r,'ERROR','INVALID_ENUM','reliability','Povoleno: primary, secondary');
if(T.a(d.links)){if(!d.links.length)add(r,'ERROR','EMPTY_LINKS','links','links[] je prázdné');d.links.forEach((l,i)=>{const j='links['+i+']';if(!T.o(l))return add(r,'ERROR','WRONG_TYPE',j,'Očekáván objekt');chk(r,l,{entity_type:'ns',id:'id',fields:'as'},j);if(T.a(l.fields)&&!l.fields.length)add(r,'ERROR','EMPTY_FIELDS',j+'.fields','fields[] je prázdné');if(l.entity_type&&!ents[l.entity_type]&&!['band','venue','event'].includes(l.entity_type))add(r,'ERROR','INVALID_ENUM',j+'.entity_type','Povoleno: band, venue, event')})}}
else if(k=='index'){idx.push(r);const t=r.k[1],b=r.path.split('/').pop(),sp=IX[t];if(!T.o(d)){add(r,'ERROR','ROOT_NOT_OBJECT','$','Kořen musí být objekt');continue}chk(r,d,sp);
if(d.type!=t+'_index')add(r,'ERROR','TYPE_MISMATCH','type','Očekáváno '+t+'_index');if(T.ns(d.country_code)&&!/^[A-Z]{2}$/.test(d.country_code))add(r,'ERROR','INVALID_COUNTRY','country_code','Dvě velká písmena');
const m=b.match(t=='band'?/^indexb_([a-z]{2})_([a-z#])/:t=='venue'?/^indexv_([a-z]{2})\b/:/^indexe_([a-z]{2})_(\d{4})/);
if(m){if(T.ns(d.country_code)&&d.country_code.toLowerCase()!=m[1])add(r,'ERROR','INDEX_NAME_MISMATCH','country_code','Název souboru říká '+m[1]);if(t=='band'&&d.letter!=m[2])add(r,'ERROR','INDEX_NAME_MISMATCH','letter','Název říká '+m[2]);if(t=='event'&&d.year!=+m[2])add(r,'ERROR','INDEX_NAME_MISMATCH','year','Název říká '+m[2])}else add(r,'WARNING','BAD_FILENAME','path','Neobvyklý název indexu');
if(T.a(d.items))d.items.forEach((x,i)=>{const j='items['+i+']';if(!T.o(x))return add(r,'ERROR','WRONG_TYPE',j,'Očekáván objekt');chk(r,x,{id:'id',file:'ns'},j);
if(T.ns(x.file)&&(/^([a-zA-Z]:|\/)/.test(x.file)||x.file.includes('..')))add(r,'ERROR','BAD_INDEX_PATH',j+'.file','Cesta musí být relativní bez ..');
if(T.ns(x.file)){const g=byP[x.file]||(!r.path.includes('/')?RECS.find(q=>q.path.split('/').pop()==x.file.split('/').pop()):null);
if(!g||!g.data)add(r,'ERROR','INDEX_TARGET_MISSING',j+'.file','Soubor '+x.file+' nebyl nalezen','Oprav cestu nebo ID, případně soubor chybí v načtené složce');
else{cnt[g.path]=(cnt[g.path]||0)+1;if(!g.k||g.k[0]!='profile'||g.k[1]!=t)add(r,'ERROR','INDEX_TARGET_TYPE',j+'.file','Cíl není profil typu '+t);else if(g.data.id!=x.id)add(r,'ERROR','INDEX_ID_MISMATCH',j+'.id','Index '+x.id+' ≠ ID v souboru '+g.data.id);
else if(t=='event'&&vd(g.data.date)&&+g.data.date.slice(0,4)!=d.year)add(r,'ERROR','INDEX_YEAR_MISMATCH',j,'Rok akce ≠ year indexu')}}})}
else if(k=='tours'){tours.push(r);if(!Array.isArray(d)){add(r,'ERROR','ROOT_NOT_ARRAY','$','Registr turné musí být pole');continue}
d.forEach((t,i)=>{const j='['+i+']';if(!T.o(t))return add(r,'ERROR','WRONG_TYPE',j,'Očekáván objekt');chk(r,t,{id:'id',name:'ns',stops:'as'},j);if(T.id(t.id)){if(tmap[t.id])add(r,'ERROR','DUPLICATE_ID',j+'.id','Turné '+t.id+' je duplicitní');else tmap[t.id]={t,r,j}}
if(T.as(t.stops)){if(new Set(t.stops).size<t.stops.length)add(r,'ERROR','DUPLICATE_STOP',j+'.stops','Zastávka se opakuje');t.stops.forEach((s,n)=>{if(!T.id(s))add(r,'ERROR','INVALID_ID',j+'.stops['+n+']','Neplatné ID '+s)})}})}
else if(k=='counters'){chk(r,d,{band:'i',venue:'i',event:'i',tour:'i'});for(const x in d)if(Number.isInteger(d[x])&&d[x]<0)add(r,'ERROR','NEGATIVE_COUNTER',x,'Čítač nesmí být záporný');R.counters=d}
else if(k=='status'){chk(r,d,{schema_version:'pi',updated_at:'ns',workspace:'ns',active_branch:'ns',last_completed:'ns',next_step:'ns',counts:'o',next_ids:'o',production_import:'b',notes:'as',branches:'a',open_questions:'as'});
if(T.ns(d.updated_at)&&!vd(d.updated_at))add(r,'ERROR','INVALID_DATE','updated_at','Formát YYYY-MM-DD');if(d.production_import===true)add(r,'ERROR','PRODUCTION_IMPORT','production_import','Musí být false');
if(T.o(d.counts))chk(r,d.counts,{bands:'i',venues:'i',events:'i',tours:'i',sources:'i'},'counts');if(T.o(d.next_ids))chk(r,d.next_ids,{band:'id',venue:'id',event:'id',tour:'id'},'next_ids');
if(T.a(d.branches))d.branches.forEach((b,i)=>{const j='branches['+i+']';if(T.o(b))chk(r,b,{id:'ns',root:'o',tour_id:'sn',status:'ns',requested_depth:'pi',last_checkpoint:'ns',next_step:'ns',open_questions:'as'},j);if(b&&T.o(b.root))chk(r,b.root,{type:'ns',id:'id',name:'ns'},j+'.root')})}}
{
for(const t in ents)for(const id in ents[t]){const r=ents[t][id],d=r.data,n=cnt[r.path]||0;if(!n)add(r,'ERROR','NOT_INDEXED','id','Profil není v žádném indexu');else if(n>1)add(r,'ERROR','MULTI_INDEXED','id','Profil je v indexech '+n+'×')}
const used=new Set,tourOf={};Object.values(tmap).forEach(({t})=>T.as(t.stops)&&t.stops.forEach(s=>(tourOf[s]=tourOf[s]||[]).push(t.id)));
for(const id in ents.event){const r=ents.event[id],d=r.data;
if(T.id(d.venue_id)){const v=ents.venue[d.venue_id];if(!v)add(r,'ERROR','BROKEN_EVENT_VENUE_LINK','venue_id','Venue '+d.venue_id+' neexistuje');else if(d.venue_name&&d.venue_name!=v.data.name)add(r,'WARNING','VENUE_NAME_MISMATCH','venue_name','„'+d.venue_name+'“ ≠ „'+v.data.name+'“ v profilu venue')}
if(T.a(d.lineup))d.lineup.forEach((x,i)=>{if(x&&T.id(x.band_id)){used.add(x.band_id);if(!ents.band[x.band_id])add(r,'ERROR','BROKEN_EVENT_BAND_LINK','lineup['+i+'].band_id','Kapela '+x.band_id+' neexistuje')}});
if(T.id(d.tour_id)){const t=tmap[d.tour_id];if(!t)add(r,'ERROR','BROKEN_EVENT_TOUR_LINK','tour_id','Turné '+d.tour_id+' neexistuje');else if(T.as(t.t.stops)&&!t.t.stops.includes(id))add(r,'ERROR','EVENT_NOT_IN_STOPS','tour_id','Event chybí v stops[] turné '+d.tour_id)}
if((tourOf[id]||[]).length>1)add(r,'ERROR','EVENT_IN_MULTIPLE_TOURS','tour_id','Event je ve více turné: '+tourOf[id].join(', '))}
for(const id in tmap){const{t,r,j}=tmap[id];if(!T.as(t.stops))continue;let prev='';t.stops.forEach((s,n)=>{const e=ents.event[s];if(!e)return add(r,'ERROR','BROKEN_TOUR_STOP',j+'.stops['+n+']','Event '+s+' neexistuje');
if(e.data.tour_id!=id)add(r,'ERROR','TOUR_BACKLINK_MISSING',j+'.stops['+n+']','Event '+s+' má tour_id '+e.data.tour_id);const dt=e.data.date;if(dt){if(prev&&dt<prev)add(r,'WARNING','STOPS_NOT_CHRONOLOGICAL',j+'.stops['+n+']','Zastávka '+s+' ('+dt+') je před '+prev);prev=dt}})}
for(const id in ents.band)if(!used.has(id))add(ents.band[id],'INFO','BAND_NO_EVENT','id','Kapela není v žádném line-upu');
// Profilové sources[] jsou bibliografické reference; nevyžadují duplicitní source soubor pro každou URL. Samostatný source záznam se validuje vlastním links[] a kontrolou zpětné reference níže.
for(const s of srcs){if(!T.o(s.data)||!T.a(s.data.links))continue;s.data.links.forEach((l,i)=>{if(!T.o(l)||!ents[l.entity_type])return;const e=ents[l.entity_type][l.id];if(!e)add(s,'ERROR','BROKEN_SOURCE_LINK','links['+i+']',l.entity_type+' '+l.id+' neexistuje');else if(!(T.a(e.data.sources)&&e.data.sources.some(x=>x&&x.url==s.data.url)))add(s,'WARNING','SOURCE_NOT_IN_PROFILE','links['+i+']','Profil '+l.entity_type+' '+l.id+' tuto URL nemá v sources[]')})}
const c=R.counters;if(c)for(const t of['band','venue','event','tour']){const m=Math.max(0,...Object.keys(t=='tour'?tmap:ents[t]).map(Number));if(Number.isInteger(c[t])&&c[t]<m)add(RECS.find(q=>q.k&&q.k[0]=='counters'),'ERROR','COUNTER_TOO_LOW',t,'Čítač '+c[t]+' < nejvyšší ID '+m)}
const sg={};for(const id in ents.venue){const d=ents.venue[id].data,k='v|'+(d.name||'').toLowerCase()+'|'+(d.city||'').toLowerCase();(sg[k]=sg[k]||[]).push(ents.venue[id])}
for(const id in ents.event){const d=ents.event[id].data,k='e|'+(d.title||'').toLowerCase()+'|'+d.date;(sg[k]=sg[k]||[]).push(ents.event[id])}
for(const k in sg)if(sg[k].length>1)sg[k].forEach(r=>add(r,'WARNING','POSSIBLE_DUPLICATE','name',sg[k].map(x=>x.data.id).join(', ')+' vypadají jako duplicita','Posuď ručně, neslučovat automaticky'))}
RECS.forEach(r=>{if(r.k&&r.k[0]=='profile'&&T.o(r.data)){const d=r.data;R.push({et:r.et,name:d.name||d.title||'(bez názvu)',id:d.id||'',city:d.city,date:d.date,path:r.path})}});
draw()}
