/* core.js – pomocné funkce, stav, schémata typů a normalizace cest. Načítá se první. */
const $=s=>document.querySelector(s),E=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const TL={band:'Kapely',event:'Akce',venue:'Místa',other:'Ostatní'},SV={ERROR:'Chyby',WARNING:'Varování',INFO:'Info'};
const ST={file:'',types:new Set(Object.keys(TL)),sev:new Set(Object.keys(SV)),code:'',q:'',only:false,grp:'file',lim:300};
let RAW=[],RECS=[],R=[],FI=[];
const D={n:'číslo',s:'text',ns:'neprázdný text',sn:'text nebo null',i:'celé číslo',iN:'celé číslo nebo null',pi:'kladné celé číslo',piN:'kladné celé číslo nebo null',a:'pole',as:'pole textů',o:'objekt',oN:'objekt nebo null',b:'true/false',id:'šestimístné ID (text)',idN:'šestimístné ID nebo null'};
const T={n:v=>typeof v=='number'&&Number.isFinite(v),s:v=>typeof v=='string',ns:v=>typeof v=='string'&&v.trim()!='',sn:v=>v===null||typeof v=='string',i:Number.isInteger,iN:v=>v===null||Number.isInteger(v),pi:v=>Number.isInteger(v)&&v>0,piN:v=>v===null||(Number.isInteger(v)&&v>0),a:Array.isArray,as:v=>Array.isArray(v)&&v.every(x=>typeof x=='string'),o:v=>!!v&&typeof v=='object'&&!Array.isArray(v),oN:v=>v===null||T.o(v),b:v=>typeof v=='boolean',id:v=>typeof v=='string'&&/^\d{6}$/.test(v),idN:v=>v===null||T.id(v)};
const U=['web_url','bandzone_url','spotify_url','instagram_url','youtube_url','bandcamp_url','discogs_url','facebook_url','email','phone','logo_url'];
const SP={band:{type:'ns',id:'id',identity_id:'id',name:'ns',short_name:'sn',full_name:'sn',aliases:'as',country:'sn',city:'sn',formed_year:'iN',active_since:'iN',end_year:'iN',status:'ns',genres:'as',description:'o',discography:'a',sources:'a'},
venue:{type:'ns',id:'id',name:'ns',city:'sn',country:'sn',address:'sn',gps:'oN',phone:'sn',website_url:'sn',email:'sn',description:'sn',sources:'a'},
event:{type:'ns',id:'id',title:'ns',date:'sn',start_date:'sn',end_date:'sn',country:'sn',city:'sn',venue_id:'idN',venue_name:'sn',tour_id:'idN',event_type:'ns',status:'ns',start_time:'sn',end_time:'sn',price:'sn',lineup:'a',lineup_note:'sn',website_url:'sn',facebook_url:'sn',email:'sn',phone:'sn',poster_url:'sn',sources:'a'},
source:{type:'ns',title:'ns',url:'ns',domain:'ns',reliability:'ns',note:'ns',links:'a'}};
U.forEach(k=>SP.band[k]='sn');
const IX={band:{type:'ns',country_code:'ns',letter:'ns',items:'a'},venue:{type:'ns',country_code:'ns',items:'a'},event:{type:'ns',country_code:'ns',year:'i',items:'a'}};
const FORB=/^(key|band_key|venue_key|event_key|tour_key|entity_key|field_name|evidence)$/;
const L1=n=>{const c=n.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase()[0]||'#';return/[a-z]/.test(c)?c:'#'};
const vd=s=>{if(typeof s!='string'||!/^\d{4}-\d{2}-\d{2}$/.test(s))return false;const d=new Date(s+'T00:00:00Z');return!isNaN(d)&&d.toISOString().slice(0,10)==s};
const tm=s=>/^([01]\d|2[0-3]):[0-5]\d$/.test(s);
function kind(p){const b=p.split('/').pop();if(b=='counters.json')return['counters'];if(b=='status.json')return['status'];if(/^indext/.test(b))return['tours'];
let m=b.match(/^index([bve])_/);if(m)return['index',{b:'band',v:'venue',e:'event'}[m[1]]];if(/^source-/.test(b))return['source'];
const d=p.split('/')[0];return['band','venue','event'].includes(d)?['profile',d]:null}
function norm(s){let i=s.indexOf('json');if(i<0)i=s.indexOf('seed-priprava');let p=i>=0?s.slice(i+1):s.length>1?s.slice(1):s;return p.join('/').replace(/^_examples\//,'')}
