{
const $=i=>document.getElementById(i),clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),app=$('app'),stage=app;
// Phosphor Icons, MIT licence, see licences.txt; the mushaf button is our own, drawn on the same grid
const ICON={noted:'<path d="M224,128v80a16,16,0,0,1-16,16H48a16,16,0,0,1-16-16V48A16,16,0,0,1,48,32h80a8,8,0,0,1,0,16H48V208H208V128a8,8,0,0,1,16,0Zm5.66-58.34-96,96A8,8,0,0,1,128,168H96a8,8,0,0,1-8-8V128a8,8,0,0,1,2.34-5.66l96-96a8,8,0,0,1,11.32,0l32,32A8,8,0,0,1,229.66,69.66Zm-17-5.66L192,43.31,179.31,56,200,76.69Z"/>',note:'<path d="M229.66,58.34l-32-32a8,8,0,0,0-11.32,0l-96,96A8,8,0,0,0,88,128v32a8,8,0,0,0,8,8h32a8,8,0,0,0,5.66-2.34l96-96A8,8,0,0,0,229.66,58.34ZM124.69,152H104V131.31l64-64L188.69,88ZM200,76.69,179.31,56,192,43.31,212.69,64ZM224,128v80a16,16,0,0,1-16,16H48a16,16,0,0,1-16-16V48A16,16,0,0,1,48,32h80a8,8,0,0,1,0,16H48V208H208V128a8,8,0,0,1,16,0Z"/>',play:'<path d="M240,128a15.74,15.74,0,0,1-7.6,13.51L88.32,229.65a16,16,0,0,1-16.2.3A15.86,15.86,0,0,1,64,216.13V39.87a15.86,15.86,0,0,1,8.12-13.82,16,16,0,0,1,16.2.3L232.4,114.49A15.74,15.74,0,0,1,240,128Z"/>',pause:'<path d="M216,48V208a16,16,0,0,1-16,16H160a16,16,0,0,1-16-16V48a16,16,0,0,1,16-16h40A16,16,0,0,1,216,48ZM96,32H56A16,16,0,0,0,40,48V208a16,16,0,0,0,16,16H96a16,16,0,0,0,16-16V48A16,16,0,0,0,96,32Z"/>',skipB:'<path d="M208,47.88V208.12a16,16,0,0,1-24.43,13.43L64,146.77V216a8,8,0,0,1-16,0V40a8,8,0,0,1,16,0v69.23L183.57,34.45A15.95,15.95,0,0,1,208,47.88Z"/>',skipF:'<path d="M208,40V216a8,8,0,0,1-16,0V146.77L72.43,221.55A15.95,15.95,0,0,1,48,208.12V47.88A15.95,15.95,0,0,1,72.43,34.45L192,109.23V40a8,8,0,0,1,16,0Z"/>',check:'<path d="M229.66,77.66l-128,128a8,8,0,0,1-11.32,0l-56-56a8,8,0,0,1,11.32-11.32L96,188.69,218.34,66.34a8,8,0,0,1,11.32,11.32Z"/>',wide:'<path d="M136,40V216a8,8,0,0,1-16,0V40a8,8,0,0,1,16,0ZM96,120H35.31l18.35-18.34A8,8,0,0,0,42.34,90.34l-32,32a8,8,0,0,0,0,11.32l32,32a8,8,0,0,0,11.32-11.32L35.31,136H96a8,8,0,0,0,0-16Zm149.66,2.34-32-32a8,8,0,0,0-11.32,11.32L220.69,120H160a8,8,0,0,0,0,16h60.69l-18.35,18.34a8,8,0,0,0,11.32,11.32l32-32A8,8,0,0,0,245.66,122.34Z"/>',narrow:'<path d="M136,40V216a8,8,0,0,1-16,0V40a8,8,0,0,1,16,0ZM69.66,90.34a8,8,0,0,0-11.32,11.32L76.69,120H16a8,8,0,0,0,0,16H76.69L58.34,154.34a8,8,0,0,0,11.32,11.32l32-32a8,8,0,0,0,0-11.32ZM240,120H179.31l18.35-18.34a8,8,0,0,0-11.32-11.32l-32,32a8,8,0,0,0,0,11.32l32,32a8,8,0,0,0,11.32-11.32L179.31,136H240a8,8,0,0,0,0-16Z"/>',get:'<path d="M248,128a87.34,87.34,0,0,1-17.6,52.81,8,8,0,1,1-12.8-9.62A71.34,71.34,0,0,0,232,128a72,72,0,0,0-144,0,8,8,0,0,1-16,0,88,88,0,0,1,3.29-23.88C74.2,104,73.1,104,72,104a48,48,0,0,0,0,96H96a8,8,0,0,1,0,16H72A64,64,0,1,1,81.29,88.68,88,88,0,0,1,248,128Zm-69.66,42.34L160,188.69V128a8,8,0,0,0-16,0v60.69l-18.34-18.35a8,8,0,0,0-11.32,11.32l32,32a8,8,0,0,0,11.32,0l32-32a8,8,0,0,0-11.32-11.32Z"/>',read:'<path d="M232,48H160a40,40,0,0,0-32,16A40,40,0,0,0,96,48H24a8,8,0,0,0-8,8V200a8,8,0,0,0,8,8H96a24,24,0,0,1,24,24,8,8,0,0,0,16,0,24,24,0,0,1,24-24h72a8,8,0,0,0,8-8V56A8,8,0,0,0,232,48ZM96,192H32V64H96a24,24,0,0,1,24,24V200A39.81,39.81,0,0,0,96,192Zm128,0H160a39.81,39.81,0,0,0-24,8V88a24,24,0,0,1,24-24h64ZM160,88h40a8,8,0,0,1,0,16H160a8,8,0,0,1,0-16Zm48,40a8,8,0,0,1-8,8H160a8,8,0,0,1,0-16h40A8,8,0,0,1,208,128Zm0,32a8,8,0,0,1-8,8H160a8,8,0,0,1,0-16h40A8,8,0,0,1,208,160Z"/>',plus:'<path d="M224,128a8,8,0,0,1-8,8H136v80a8,8,0,0,1-16,0V136H40a8,8,0,0,1,0-16h80V40a8,8,0,0,1,16,0v80h80A8,8,0,0,1,224,128Z"/>',trash:'<path d="M216,48H176V40a24,24,0,0,0-24-24H104A24,24,0,0,0,80,40v8H40a8,8,0,0,0,0,16h8V208a16,16,0,0,0,16,16H192a16,16,0,0,0,16-16V64h8a8,8,0,0,0,0-16ZM96,40a8,8,0,0,1,8-8h48a8,8,0,0,1,8,8v8H96Zm96,168H64V64H192ZM112,104v64a8,8,0,0,1-16,0V104a8,8,0,0,1,16,0Zm48,0v64a8,8,0,0,1-16,0V104a8,8,0,0,1,16,0Z"/>',find:'<path d="M229.66,218.34l-50.07-50.06a88.11,88.11,0,1,0-11.31,11.31l50.06,50.07a8,8,0,0,0,11.32-11.32ZM40,112a72,72,0,1,1,72,72A72.08,72.08,0,0,1,40,112Z"/>',down:'<path d="M213.66,101.66l-80,80a8,8,0,0,1-11.32,0l-80-80A8,8,0,0,1,53.66,90.34L128,164.69l74.34-74.35a8,8,0,0,1,11.32,11.32Z"/>',up:'<path d="M213.66,165.66a8,8,0,0,1-11.32,0L128,91.31,53.66,165.66a8,8,0,0,1-11.32-11.32l80-80a8,8,0,0,1,11.32,0l80,80A8,8,0,0,1,213.66,165.66Z"/>',clock:'<path d="M136,80v43.47l36.12,21.67a8,8,0,0,1-8.24,13.72l-40-24A8,8,0,0,1,120,128V80a8,8,0,0,1,16,0Zm-8-48A95.44,95.44,0,0,0,60.08,60.15C52.81,67.51,46.35,74.59,40,82V64a8,8,0,0,0-16,0v40a8,8,0,0,0,8,8H72a8,8,0,0,0,0-16H49c7.15-8.42,14.27-16.35,22.39-24.57a80,80,0,1,1,1.66,114.75,8,8,0,1,0-11,11.64A96,96,0,1,0,128,32Z"/>',right:'<path d="M221.66,133.66l-72,72a8,8,0,0,1-11.32-11.32L196.69,136H40a8,8,0,0,1,0-16H196.69L138.34,61.66a8,8,0,0,1,11.32-11.32l72,72A8,8,0,0,1,221.66,133.66Z"/>',arrowL:'<path d="M224,128a8,8,0,0,1-8,8H59.31l58.35,58.34a8,8,0,0,1-11.32,11.32l-72-72a8,8,0,0,1,0-11.32l72-72a8,8,0,0,1,11.32,11.32L59.31,120H216A8,8,0,0,1,224,128Z"/>',share:'<path d="M176,160a39.89,39.89,0,0,0-28.62,12.09l-46.1-29.63a39.8,39.8,0,0,0,0-28.92l46.1-29.63a40,40,0,1,0-8.66-13.45l-46.1,29.63a40,40,0,1,0,0,55.82l46.1,29.63A40,40,0,1,0,176,160Zm0-128a24,24,0,1,1-24,24A24,24,0,0,1,176,32ZM64,152a24,24,0,1,1,24-24A24,24,0,0,1,64,152Zm112,72a24,24,0,1,1,24-24A24,24,0,0,1,176,224Z"/>',github:'<path d="M208.31,75.68A59.78,59.78,0,0,0,202.93,28,8,8,0,0,0,196,24a59.75,59.75,0,0,0-48,24H124A59.75,59.75,0,0,0,76,24a8,8,0,0,0-6.93,4,59.78,59.78,0,0,0-5.38,47.68A58.14,58.14,0,0,0,56,104v8a56.06,56.06,0,0,0,48.44,55.47A39.8,39.8,0,0,0,96,192v8H72a24,24,0,0,1-24-24A40,40,0,0,0,8,136a8,8,0,0,0,0,16,24,24,0,0,1,24,24,40,40,0,0,0,40,40H96v16a8,8,0,0,0,16,0V192a24,24,0,0,1,48,0v40a8,8,0,0,0,16,0V192a39.8,39.8,0,0,0-8.44-24.53A56.06,56.06,0,0,0,216,112v-8A58.14,58.14,0,0,0,208.31,75.68ZM200,112a40,40,0,0,1-40,40H112a40,40,0,0,1-40-40v-8a41.74,41.74,0,0,1,6.9-22.48A8,8,0,0,0,80,73.83a43.81,43.81,0,0,1,.79-33.58,43.88,43.88,0,0,1,32.32,20.06A8,8,0,0,0,119.82,64h32.35a8,8,0,0,0,6.74-3.69,43.87,43.87,0,0,1,32.32-20.06A43.81,43.81,0,0,1,192,73.83a8.09,8.09,0,0,0,1,7.65A41.72,41.72,0,0,1,200,104Z"/>',list:'<path d="M80,64a8,8,0,0,1,8-8H216a8,8,0,0,1,0,16H88A8,8,0,0,1,80,64Zm136,56H88a8,8,0,0,0,0,16H216a8,8,0,0,0,0-16Zm0,64H88a8,8,0,0,0,0,16H216a8,8,0,0,0,0-16ZM44,52A12,12,0,1,0,56,64,12,12,0,0,0,44,52Zm0,64a12,12,0,1,0,12,12A12,12,0,0,0,44,116Zm0,64a12,12,0,1,0,12,12A12,12,0,0,0,44,180Z"/>',mark:'<path d="M184,32H72A16,16,0,0,0,56,48V224a8,8,0,0,0,12.24,6.78L128,193.43l59.77,37.35A8,8,0,0,0,200,224V48A16,16,0,0,0,184,32Zm0,177.57-51.77-32.35a8,8,0,0,0-8.48,0L72,209.57V48H184Z"/>',marked:'<path d="M184,32H72A16,16,0,0,0,56,48V224a8,8,0,0,0,12.24,6.78L128,193.43l59.77,37.35A8,8,0,0,0,200,224V48A16,16,0,0,0,184,32Z"/>',set:'<path d="M40,88H73a32,32,0,0,0,62,0h81a8,8,0,0,0,0-16H135a32,32,0,0,0-62,0H40a8,8,0,0,0,0,16Zm64-24A16,16,0,1,1,88,80,16,16,0,0,1,104,64ZM216,168H199a32,32,0,0,0-62,0H40a8,8,0,0,0,0,16h97a32,32,0,0,0,62,0h17a8,8,0,0,0,0-16Zm-48,24a16,16,0,1,1,16-16A16,16,0,0,1,168,192Z"/>',x:'<path d="M205.66,194.34a8,8,0,0,1-11.32,11.32L128,139.31,61.66,205.66a8,8,0,0,1-11.32-11.32L116.69,128,50.34,61.66A8,8,0,0,1,61.66,50.34L128,116.69l66.34-66.35a8,8,0,0,1,11.32,11.32L139.31,128Z"/>'},svg=n=>`<svg viewBox="0 0 256 256">${ICON[n]}</svg>`;
// [book in the file, name, reader]
const LOGO=/*shared:logo*/;
const RIWAYAT=/*shared:riwayat*/,R=RIWAYAT.map(r=>[r.book,r.ar,r.arFrom]);
const who=i=>{const r=RIWAYAT[i];return S.ar?[r.ar,'عن '+r.arFrom]:[r.en,'from '+r.enFrom]};
const T=/*shared:strings*/;
const S=Object.assign({riw:10,page:1,theme:'white',deco:'none',ownDeco:'firuzi',colour:true,keep:false,pick:true,left:false,hand:'print',thick:false,ar:true,marks:[],ayat:[],khatm:{},notes:[],past:[],texts:[],text:'',tip:true},(()=>{try{return JSON.parse(localStorage.tqm2)}catch{}})());
// The browser writes localStorage to the phone seconds later, so a sudden stop would lose the page.
// IndexedDB is written at once. At opening, the newer of the two counts.
const disk=new Promise(ok=>{try{const r=indexedDB.open('ruwat',1);r.onupgradeneeded=()=>r.result.createObjectStore('state');r.onsuccess=()=>ok(r.result);r.onerror=r.onblocked=()=>ok(null)}catch{ok(null)}});
const restore=()=>Promise.race([disk.then(d=>d&&new Promise(ok=>{const q=d.transaction('state').objectStore('state').get('S');q.onsuccess=()=>{if(q.result?.at>(S.at||0))Object.assign(S,q.result);ok()};q.onerror=ok})).catch(()=>{}),new Promise(ok=>setTimeout(ok,1500))]);
if(!S.picked)S.ar=!/^en/i.test(navigator.language); // English phones start in English, all others in Arabic, until a language is picked in settings
const save=()=>{S.at=Date.now();try{localStorage.tqm2=JSON.stringify(S)}catch{}const s=structuredClone(S);disk.then(d=>d?.transaction('state','readwrite',{durability:'strict'}).objectStore('state').put(s,'S')).catch(()=>{})},t=k=>T[S.ar?'ar':'en'][k],loc=n=>S.ar?num(n):n,num=n=>String(n).replace(/\d/g,d=>'٠١٢٣٤٥٦٧٨٩'[d]);

// ---- the mushaf file ----
let shapes=[],styles=[],INDEX=[],JUZ=[],AYAT;const chunks={},pages={};
const unz=async b=>new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer());
const reader=(b,at=0)=>{const r={at,int(){let n=0,m=1,c;do{c=b[r.at++];n+=(c&127)*m;m*=128}while(c>127);return n},sig(){const n=r.int();return n%2?-(n+1)/2:n/2}};return r};
// a file of blocks: how many, the length of each, then the blocks
const blocks=u=>fetch(u).then(async r=>{if(!r.ok)throw Error(u);const b=await r.arrayBuffer(),v=new DataView(b),n=v.getUint32(0,true);let at=4+n*4;return Array.from({length:n},(_,i)=>{const l=v.getUint32(4+i*4,true);return new Uint8Array(b,(at+=l)-l,l)})});
const json=u=>fetch(u).then(r=>{if(!r.ok)throw Error(u);return r.json()});
// the files of the mushaf in this version, put in by build.py: the shapes, then 8 pages in each
const MUSHAF=/*mushaf*/[];
async function boot(){const [s,ix,ay]=await Promise.all([blocks(MUSHAF[0]),json('index.json'),json('ayat.json'),restore()]);AYAT=ay;JUZ=ix.pop();INDEX=ix;const b=await unz(s[0]),r=reader(b);
  for(let n=r.int();n--;){const u=r.int(),adv=r.sig(),c=r.int(),ops=b.subarray(r.at,r.at+c);r.at+=c;let x=0,y=0,d='';for(const o of ops){d+=String.fromCharCode(o);for(let i={77:1,76:1,81:2,67:3,90:0}[o];i--;){x+=r.sig();y+=r.sig();d+=x+' '+y+' '}}shapes.push({u:u*2,adv,d})}
  for(let n=r.int();n--;){const size=r.int(),st=r.int();styles.push([size,st,b[r.at],b[r.at+1],b[r.at+2]]);r.at+=3}}
const BOOKS=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21];
function printed(n){return pages[n]??=(async()=>{const c=(n-1)>>3;chunks[c]??=blocks(MUSHAF[c+1]);const b=await unz((await chunks[c])[(n-1)&7]),r=reader(b),len=[0,1,2,3,4].map(()=>BOOKS.map(()=>r.int()));let at=r.at;const start=len.map(k=>k.map(l=>(at+=l)-l)),done={};
  return book=>done[book]??=(()=>{const i=BOOKS.indexOf(book),q=k=>reader(b,start[k][i]),h=q(0);h.int();h.int();const box=[h.int(),h.int(),h.int(),h.int()],N=h.int(),X=q(2),Y=q(3),Z=q(4),L=new Int32Array(N*4);let x=0,y=0,adv=0,size=0,run=0,st=0;
    for(let j=0,o=start[1][i];j<N;j++,o+=2){const s=b[o]|b[o+1]<<8;if(!run){run=Z.int();st=Z.int()}run--;x+=Math.floor((adv*size*50+50000)/1e5)+X.sig();y+=Y.sig();adv=shapes[s].adv;size=styles[st][0];L.set([s,x,y,st],j*4)}return{box,L}})()})().catch(e=>{delete pages[n];delete chunks[(n-1)>>3];throw e})}
// ---- our mushaf ----
// Written for this app, see docs/journey.md. Hafs only for now; the other riwayat keep their printed pages.
// A page gives the same {box,L} as a printed one, but each letter of L is a whole word, pause sign or ayah number.
const[OURS,OUR_ENDS,OUR_TREES,OUR_PEN]=/*ours*/[[],[],'',''],ourHand=b=>S.hand==='ours'&&b===10&&OURS.length>0,hand={chunks:{},pages:{},style:-1},OWN={size:100,u:12.5};
const markEnds=new Set(),isEnd=s=>s===AYAT?.marker||markEnds.has(s);
function load(n,b,print){return ourHand(b)&&!print?hand.pages[n]??=ourPage(n).catch(e=>{delete hand.pages[n];delete hand.chunks[(n-1)>>3];throw e}):printed(n).then(f=>f(b))}
// The pages are unpacked beside the app, by pen.js
function pen(){const w=new Worker(OUR_PEN),wait={};let id=0;const fail=e=>{for(const k in wait)wait[k][1](e);hand.pen=null;w.terminate()};w.onerror=fail;w.onmessage=({data:{id,p,e}})=>{const[ok,no]=wait[id];delete wait[id];p?ok(p):no(Error(e))};
  const ready=blocks(OUR_TREES).then(b=>w.postMessage({model:b[0],shapes:b[1]}));ready.catch(fail);return page=>new Promise((ok,no)=>{const i=id++;wait[i]=[ok,no];ready.then(()=>w.postMessage({id:i,page}),no)})}
async function ourPage(n){const c=(n-1)>>3;hand.chunks[c]??=blocks(OURS[c]);hand.pen??=pen();if(hand.style<0)hand.style=styles.push([OWN.size,0,20,20,20])-1;
  const{lines:at,frames,box,items}=await hand.pen((await hand.chunks[c])[(n-1)&7]),lines=at.map(([y,t])=>({y,title:!!t})),L=new Int32Array(items.length*4);
  items.forEach(({t,l,x,w,d},j)=>{const h={u:OWN.u,adv:w*2000/OWN.size,d,own:t},s=shapes.push(h)-1;if(t==='n'){const[x,y]=d.slice(1).split(' ',2);h.ring=[x-RING[0],+y];h.num=d.split('Z').slice(4).join('Z');markEnds.add(s)}if(t==='p')PAUSE.add(s);if(t==='s'||t==='j')ALONE.add(s);L.set([s,x,lines[l].y,hand.style],j*4)});
  return{box,L,lines,frames,own:true}}
// the words of one line of ours: each is one shape already, in reading order
function ourWords(L){const words=[];for(let i=0;i<L.length;i+=4){const h=shapes[L[i]],x0=L[i+1],x1=x0+h.adv*OWN.size/2000,w=words.at(-1);if(h.own==='l')continue;if(h.own==='p'&&w){w.L.push(...L.slice(i,i+4));w.end=Math.min(w.end,x0);continue}words.push({x0,x1,end:x0,L:[...L.slice(i,i+4)],mark:h.own==='n'})}
  words.forEach((w,i)=>{w.gap=i?Math.max(60,words[i-1].x0-w.x1):0;w.tight=i>0&&w.mark});return words}
// the frames of the surah names, where the page is plain
function ourFrames(g,p,n,s,ox,oy){const st=INDEX.map((r,i)=>[r[3],i+1]).filter(r=>r[0]===n);p.frames.forEach((f,i)=>{const[x0,y0,x1,y1]=f,X=ox+(x0-p.box[0])*s,Y=oy+(y0-p.box[1])*s,w=(x1-x0)*s,h=(y1-y0)*s;g.strokeStyle=C.ink;for(const[d,l]of[[0,28],[90,11]]){g.lineWidth=l*s;g.strokeRect(X+d*s,Y+d*s,w-2*d*s,h-2*d*s)}title(g,st[i][1],X+w/2,Y+h/2,h*.62,w*.5,C.ink)})}
const RING=[116.4,130];// how far the first point of the ring is from its middle, and its outer edge
const THICK=.13; // medium is the light pen with this much more around it, in our own units
const INK={white:'#141414',sepia:'#2a2116',dark:'#e6e6e4',black:'#dcdcda'};
function ink(s,th=S.theme){const [,,r,g,b]=s;if(r+g+b<90||!S.colour)return INK[th];return th==='dark'||th==='black'?`color-mix(in srgb,rgb(${r} ${g} ${b}) 70%,white)`:`rgb(${r} ${g} ${b})`}
// `p.tall` makes letters a little taller and as much heavier, see layOut
function paint(g,p,s,ox,oy,th,mark){const {box,L,tall=1}=p,col=styles.length&&{};g.save();g.beginPath();g.rect(ox,oy,(box[2]-box[0])*s,(box[3]-box[1])*s);g.clip();
  for(let i=0;i<L.length;i+=4){const h=shapes[L[i]],st=styles[L[i+3]],k=st[0]/100*50/h.u*s,c=mark&&isEnd(L[i])&&st[2]+st[3]+st[4]<90?mark:col[L[i+3]]??=ink(st,th);h.p??=new Path2D(h.d);g.setTransform(k,0,0,-k*tall,ox+(L[i+1]-box[0])*s,oy+(L[i+2]-box[1])*s);if(mark&&h.ring&&deco()?.ayah){deco().ayah(g,...h.ring,RING[1]);g.fillStyle=ink(st,th);g.fill(h.n??=new Path2D(h.num));continue}if(st[1]){g.strokeStyle=c;g.lineWidth=st[1]/100*50*s/k;g.stroke(h.p)}else{g.fillStyle=c;g.fill(h.p);if(h.own){if(S.thick){g.strokeStyle=c;g.lineWidth=THICK*h.u/50*100;g.stroke(h.p)}}else if(tall>1){g.strokeStyle=c;g.lineWidth=60*(tall-1)*s/k;g.stroke(h.p)}}}g.restore()}

// ---- window size: text never shrinks because a window is short ----
let W=400,H=700,K=1,spread=false,short=false,back=0;
function resize(){const w=app.clientWidth,h=app.clientHeight;if(!w||!h)return;W=w;H=h;short=H<430;spread=W>=700&&W/H>1.05;
  for(const [c,v] of [['short',short],['wide',W>=700],['pair',spread]])app.classList.toggle(c,v);
  if(spread&&S.page%2===0){back=S.page;S.page--}else if(!spread&&back){if(S.page===back-1)S.page=back;back=0}
  z=1;ty=0;tx=0;show();if(mode)close(false);readResize()}
const pt=e=>{const r=app.getBoundingClientRect();return[(e.clientX-r.left)/K,(e.clientY-r.top)/K]};
// scale for a page: whole page if it stays as large as on a phone, otherwise full width and scroll
function fit(box,colW,h,least=17100){const bw=Math.max(box[2]-box[0],least),bh=box[3]-box[1],s=Math.min(colW-20,760)/bw;if(bh*s<=h)return s;const f=h/bh;return bw*f>=340||f>=s*.86?f:s}

// Where a page has room to spare, letters grow up to a tenth taller and the lines spread to fill it. A line keeps its
// letters and marks together. Pages that only just fit, or scroll, stay as printed. Short pages open as much as full ones.
const TALL=1.1,OPEN=1.4;
function layOut(n,book,p,s,h,wide){const{box,L}=p,bh=box[3]-box[1],room0=h/s/bh,tall=p.own?1:wide?TALL:Math.min(TALL,room0);if(p.own?!wide&&room0<1.005:tall<1.005)return p;const{ys,pitch,list}=ayatOn({n,book,p}),at=[...ys];
  for(let i=0;i<L.length;i+=4)if(!at.some(y=>Math.abs(y-L[i+2])<900))at.push(L[i+2]);const rows=[...at];p.heads?.forEach(d=>at.push(d.y-d.d));at.sort((a,b)=>a-b);
  const edge=bh-(at.at(-1)-at[0]),room=(h/s-edge*tall)/(Math.max(bh,23000)-edge),open=wide||clamp(room,tall,OPEN),top=box[1]+(at[0]-box[1])*tall,line=y=>rows.reduce((a,v)=>Math.abs(v-y)<Math.abs(a-y)?v:a),to=y=>top+(line(y)-at[0])*open+(y-line(y))*tall,M=Int32Array.from(L);
  for(let i=2;i<M.length;i+=4)M[i]=Math.round(to(L[i]));const Y=ys.map(to);return{...p.own&&{own:true,lines:p.lines,frames:p.frames.map(f=>{const d=to(f[3])-f[3];return[f[0],f[1]+d,f[2],f[3]+d]})},box:[box[0],box[1],box[2],top+(at.at(-1)-at[0])*open+(box[3]-at.at(-1))*tall],L:M,tall,heads:p.heads?.map(d=>({...d,y:to(d.y),d:d.d*open,h:d.h*open})),ys:Y,ay:{ys:Y,pitch:pitch*open,list}}}

// ---- springs: k is stiffness, c is friction; motion can be caught by a finger at any moment ----
const calm=matchMedia('(prefers-reduced-motion:reduce)');
function step1(s,to,k,c,dt){for(let n=Math.max(1,Math.ceil(dt/4)),h=dt/n/1000;n--;){s.v+=(k*(to-s.x)-c*s.v)*h;s.x+=s.v*h}}
function spring(from,to,v,set,{k=420,c=33,eps=.4}={},done){if(calm.matches){set(to);done?.();return()=>{}}const s={x:from,v};let l=performance.now(),id,go=n=>{step1(s,to,k,c,Math.min(40,Math.max(1,n-l)));l=n;if(Math.abs(s.x-to)<eps&&Math.abs(s.v)<eps*20){set(to);done?.()}else{set(s.x);id=requestAnimationFrame(go)}};id=requestAnimationFrame(go);return()=>cancelAnimationFrame(id)}

// ---- pages ----
const wrap=$('pages'),slots=[-1,0,1].map(d=>{const e=document.createElement('div');e.className='slot';e.innerHTML='<svg class="glow"><path></path></svg><svg class="kept"></svg><canvas></canvas>';wrap.append(e);return{e,c:e.lastChild,l:e.firstChild,k:e.children[1],d,key:'',h:0}});
let z=1,tx=0,ty=0,rz=1;const step=()=>spread?2:1,strip=()=>short?6:32,cur=()=>slots.find(s=>s.d===0);
async function fill(sl,zoom=1){const n=S.page+sl.d*step(),riw=shown(),book=R[riw][0],dk=deco(),key=[n,book,W,H,zoom,S.theme,S.colour,S.pick,spread,S[styled()],ourHand(book)&&'o'+S.thick,dk&&[S.ar,S.left]].join(),bars=framed(n)?dk:null;if(sl.key===key)return;
  if(n<1||n>604){sl.key=key;sl.c.width=0;return}
  sl.want=key;sl.e.classList.toggle('wait',!sl.key||sl.key.split(',')[0]!==String(n));const list=spread?[n,n+1]:[n];let P;try{P=await Promise.all(list.map(async i=>{if(i>604)return null;const p=await load(i,book);if(!dk&&p.frames?.length)await decoFonts();if(!dk||!AYAT)return p;await decoFonts();return withHeads(p,i,book)}))}catch{if(sl.d===0)toast(t('fail'));return}
  if(sl.want!==key)return;const mg=spread&&S.pick&&!short?68:0,col=(W-mg*2)/list.length,u=clamp(col/400,.8,1.5),rim=bars?(bars.side?5+bars.side*u+4:0):0,top=bars?BAND*u+13:strip(),end=bars?BAND*u+16:top,low=bars?Math.max(end,S.pick&&!spread?54:0):top+(spread||!S.pick||short?0:54),av=H-top-low,ss=P.map((p,i)=>p?fit(p.box,col-rim*2+(rim?8:0),av,p.own&&list[i]<3?13500:17100):0),ws=P.map((p,i)=>p?Math.min(col,Math.max(17100,p.box[2]-p.box[0])*ss[i]+rim*2+(rim?2:20)):0),op=P.map((p,i)=>dk&&AYAT&&p&&list[i]<3?opening(p,list[i],book,ws[i]=Math.min(col,Math.max(400,H*.7)),H):null),hh=Math.max(...P.map((p,i)=>p?op[i]?op[i].h-top-end:(p.box[3]-p.box[1])*ss[i]:0)),full=Math.max(H,hh+top+end);sl.tight=short||(op.some(o=>o)?full>H+1:hh>av+1);
  let dpr=Math.min(3,(devicePixelRatio||1)*Math.max(K,.6));dpr=Math.min(dpr,Math.sqrt(11e6/(W*full*zoom*zoom)));const q=dpr*zoom,c=sl.c;c.width=W*q;c.height=full*q;c.style.width=W*zoom+'px';c.style.height=full*zoom+'px';const g=c.getContext('2d');C=tones(S.theme);
  sl.geo=[];P.forEach((raw,i)=>{if(!raw)return;const o=op[i],s=o?.s||ss[i],p=o?.p||layOut(list[i],book,raw,s,av),pw=(p.box[2]-p.box[0])*s,ph=(p.box[3]-p.box[1])*s,x=mg+(spread&&!i?col:0)+(col-pw)/2,y=o?o.y:ph<av?top+(av-ph)*(n<3?.45:.3):top,w=ws[i],X=mg+(spread&&!i?col:0)+(col-w)/2;if(o){g.save();g.setTransform(q,0,0,q,0,0);drawOpening(g,list[i],Math.round(X*q)/q,o,riw,q);g.restore()}sl.geo.push({n:list[i],book,p,s,x,y});paint(g,p,s*q,x*q,y*q,S.theme,dk&&dk.mark());if(p.frames?.length&&!dk){g.save();ourFrames(g,p,list[i],s*q,x*q,y*q);g.restore()}
    if(dk&&!o){const hw=w-rim*2-2;g.save();g.setTransform(q,0,0,q,0,0);if(bars)frame(g,X,w,full,u,list[i],riw,ayatOf(book).all[(p.ay||ayatOn({n:list[i],book,p})).list[0].o].s);for(const d of p.heads||[]){const h=Math.min(d.h*s,46*u);drawHead(g,d.s,X+(w-hw)/2+(rim?0:6),y+(d.y-d.d-p.box[1])*s-h/2,hw-(rim?0:12),h,book)}g.restore()}});
  if(spread){const m=c.width/2,w=26*q,l=g.createLinearGradient(m-w,0,m+w,0),a=S.theme==='dark'||S.theme==='black'?'#000000':'#141414';g.setTransform(1,0,0,1,0,0);l.addColorStop(0,a+'00');l.addColorStop(.5,a+'2a');l.addColorStop(1,a+'00');g.fillStyle=l;g.fillRect(m-w,0,w*2,c.height)}
  sl.key=key;sl.e.classList.remove('wait');sl.h=full;if(sl.d===0)rz=zoom;place();keptOn(sl);if(sl.d===0)glow()}
let px=0,stopX=()=>{},stopZ=()=>{},later=0;
function place(){const c=cur();app.classList.toggle('tight',short||!!c.tight);ty=clamp(ty,Math.min(0,H-READ.low-(c.h||H)*z),0);tx=clamp(tx,W-W*z,0);app.classList.toggle('zoomed',z>1.02||ty<-6);
  for(const s of slots){s.e.style.transform=`translateX(${-s.d*W+px}px)`;s.c.style.transform=s.d?'':`translate(${tx}px,${ty}px) scale(${z/rz})`;s.k.style.transform=s.l.style.transform=s.d?'':`translate(${tx}px,${ty}px) scale(${z})`}popAt()}
const settle=v=>{stopX();stopX=spring(px,0,v,x=>{px=x;place()},{k:330,c:31})};
// moves a tall page up or down; false when it is already at that end
let stopY=()=>{};function slide(d){const to=clamp(ty+d,Math.min(0,H-READ.low-(cur().h||H)*z),0);if(Math.abs(to-ty)<1)return false;stopY();stopY=spring(ty,to,0,y=>{ty=y;place()});return true}
function zoomTo(Z,x,y){stopZ();const a=[z,tx,ty],b=Z===1?[1,0,0]:[Z,x-(x-tx)*Z/z,y-(y-ty)*Z/z];stopZ=spring(0,1,0,p=>{z=Math.max(1,a[0]+(b[0]-a[0])*p);tx=a[1]+(b[1]-a[1])*p;ty=a[2]+(b[2]-a[2])*p;place()},{k:380,c:30,eps:.002},()=>fill(cur(),z))}
let turns=0,wasOn=S.page;
function show(){glow();const m=S.page,su=surah(m);app.classList.toggle('deco',framed(m));$('head').children[0].textContent=su?(S.ar?'سورة '+su[0]:su[1]):'';$('head').children[1].textContent=JUZ.length?(S.ar?'الجزء '+ORD[juz(m)-1]:'Juz '+juz(m)):'';$('foot').innerHTML=(spread?[m+1,m]:[m]).map(n=>`<span style="font-size:19px">${loc(n)}</span>`).join('');offer();seen();
  $('title').innerHTML=`${who(shown())[0]} <small>${who(shown())[1]}</small>`;$('seek').value=m;where(m);$('bMark').innerHTML=svg(S.marks.includes(m)?'marked':'mark');$('bMark').style.color=S.marks.includes(m)?'var(--lapis)':'';
  fill(cur(),z);clearTimeout(later);later=setTimeout(()=>slots.forEach(s=>s.d&&fill(s)),mode?160:260);save();hearRiw()}
const ORD='الأول الثاني الثالث الرابع الخامس السادس السابع الثامن التاسع العاشر,الحادي عشر,الثاني عشر,الثالث عشر,الرابع عشر,الخامس عشر,السادس عشر,السابع عشر,الثامن عشر,التاسع عشر,العشرون,الحادي والعشرون,الثاني والعشرون,الثالث والعشرون,الرابع والعشرون,الخامس والعشرون,السادس والعشرون,السابع والعشرون,الثامن والعشرون,التاسع والعشرون,الثلاثون'.split(',').flatMap((s,i)=>i?s:s.split(' '));
const where=n=>{const s=surah(n)||['',''];$('where').innerHTML=S.ar?`<span>صفحة ${num(n)}، الجزء ${num(juz(n))}</span><span class="ar" style="font-size:24px">${s[0]}</span>`:`<span>Page ${n}, Juz ${juz(n)}</span><span style="font-size:22px">${s[1]}</span>`};
const surah=n=>{let r;for(const s of INDEX)if(s[3]<=n)r=s;return r},juz=n=>JUZ.filter(p=>p<=n).length;
function go(n){pick(null);n=clamp(n,1,604);if(spread&&n%2===0)n--;S.page=n;if(!S.keep)z=1;ty=0;if(!S.keep)tx=0;place();show()}
function turn(d,v=0){if(d>0)readOn();const n=S.page+d*step(),on=READ.on&&!READ.moving;if(n<1||n>604)return settle(v);if(on)READ.moving=true;pick(null);S.page=n;for(const s of slots){s.d-=d;if(s.d<-1)s.d=1;if(s.d>1)s.d=-1}if(!S.keep){z=1;tx=0}ty=0;rz=1;px-=d*W;place();show();settle(v);if(on){READ.moving=false;seek=true;pick(startOf(book(),ayatOf(book()).first[n]))}}

// ---- ayat: found from the markers drawn on the page ----
const ENDS={};
// every ayah of a mushaf in order. v is the place where it ends, counted in Hafs ayat, so the same place has the same v in every riwayah
// our mushaf turns the page at another ayah in a few places
function ayatOf(book,print){const own=ourHand(book)&&!print;return ENDS[book+(own?'o':'')]??=(()=>{const b=AYAT.books[book],all=[],from=[],first=[];INDEX.forEach((x,i)=>{const s=i+1,d=b.ends[s]||{};from[s]=all.length;let n=0;for(let a=1;a<=x[2];a++){const[inner,end]=d[a]||[[],1];for(const k of inner)all.push({s,n:++n,v:a-1+k});if(end)all.push({s,n:++n,v:a})}});let o=0;const pages=own?OUR_ENDS:b.pages;pages.forEach((c,i)=>{first[i+1]=o;o+=c});return{all,from,first,pages}})()}
// the ayat of one page: for each, the lines it covers as [line, left, right]. The basmala above a surah is three shapes on a line of its own
function ayatOn(g){return g.p.ay??=(()=>{const{L,box}=g.p,A=ayatOf(g.book,!g.p.own),rows={};for(let i=0;i<L.length;i+=4)rows[L[i+2]]=(rows[L[i+2]]||0)+1;
  const sets=[];for(const y of Object.keys(rows).map(Number).sort((a,b)=>a-b)){const l=sets.at(-1);if(l&&y-l.last<=260){l.last=y;l.n+=rows[y];if(rows[y]>l.top){l.top=rows[y];l.y=y}}else sets.push({y,last:y,n:rows[y],top:rows[y]})}
  const own=g.p.lines||sets.filter(l=>l.n>2),title=own.map(l=>g.p.lines?l.title:l.n<6),ys=g.p.ys=own.map(l=>l.y),near=y=>ys.reduce((b,v,i)=>Math.abs(v-y)<Math.abs(ys[b]-y)?i:b,0),marks=[];
  for(let i=0;i<L.length;i+=4)if(isEnd(L[i])){const x=L[i+1],y=L[i+2];if(!marks.some(m=>Math.abs(m.x-x)<100&&Math.abs(m.y-y)<100))marks.push({x,y,l:near(y)})}
  marks.sort((a,b)=>a.l-b.l||b.x-a.x);const gaps=ys.slice(1).map((y,i)=>y-ys[i]).sort((a,b)=>a-b),pitch=gaps[gaps.length>>1]||1800,left=box[0],right=box[2],list=[];let l=0,x=right;
  const add=(o,l2,x2)=>{const parts=[];for(let i=l;i<=l2;i++){const q=[i,i===l2?x2:left,i===l?x:right];if(letters(g,...q).length)parts.push(q)}if(parts.length)list.push({o,parts})};
  marks.forEach((m,i)=>{const o=A.first[g.n]+i,a=A.all[o];if(a.n===1){l=i?marks[i-1].l+1:0;x=right;if(title[l]||a.s===1&&a.v>1)l++}add(o,m.l,m.x);l=m.l;x=m.x});
  add(A.first[g.n]+marks.length,ys.length-1,left);return{ys,pitch,list,title}})()}
let SEL=null;const book=()=>R[shown()][0];
// the ayah of this mushaf that holds the chosen place
const selAyah=(b=book())=>{const A=ayatOf(b);for(let o=A.from[SEL.s];;o++)if(A.all[o].v>SEL.v||A.all[o+1]?.s!==SEL.s)return o};
const pageOf=(b,o,print)=>{const f=ayatOf(b,print).first;let n=1;while(n<604&&f[n+1]<=o)n++;return n};
const startOf=(b,o)=>{const a=ayatOf(b).all[o];return{s:a.s,v:a.n>1?ayatOf(b).all[o-1].v:a.s===1&&a.v>1?1:0}};
const lastSel=(b,o)=>{const A=ayatOf(b).all;while(SEL.e&&A[o].v<SEL.e&&A[o+1]?.s===SEL.s)o++;return o},nameOf=(b,o)=>span(b,o,lastSel(b,o));
const kept=()=>S.ayat.findIndex(a=>a.s===SEL.s&&a.v===SEL.v);
function glow(){const c=slots.find(s=>s.d===0),token=glow.n=(glow.n||0)+1;for(const s of slots)if(s!==c||!SEL)s.l.classList.remove('on');if(!SEL||!AYAT)return;const o=selAyah(),oE=lastSel(book(),o),word=wordy();$('ay').setAttribute('aria-label',nameOf(book(),o));$('ay').classList.toggle('word',word);wider($('ayTo'),word);clearTimeout(picT);if(!word&&!SEL.play)picT=setTimeout(()=>SEL&&!mode&&ready(),150);for(const k of['ayKeep','rdKeep']){$(k).innerHTML=svg(kept()<0?'mark':'marked');$(k).style.color=kept()<0?'':'var(--lapis)'}{const n=!word&&noteAt();$('ayNote').innerHTML=svg(n?'noted':'note');$('ayNote').style.color=n?'var(--lapis)':''}
  if(!c.geo||c.geo[0]?.book!==book())return;
  if(word){const at=SEL,b=book();hereW(b).then(ws=>{if(SEL!==at||token!==glow.n||c.geo?.[0]?.book!==b)return;if(ws.length&&ws[0].o!==selAyah()){Object.assign(SEL,startOf(b,ws[0].o));if(READ.on&&!READ.moving)readName()}
    const boxes=g=>ws.filter(w=>w.n===g.n).flatMap(w=>{const j=w.i-w.first,q=wordsOn(g).filter(v=>v.o===w.o&&v.real)[j];return q?[[q.l,q.x0-70,q.x1+70]]:[]});glowOn(c,ws.length?boxes:g=>ayatOn(g).list.filter(a=>a.o===selAyah()).flatMap(a=>a.parts),ws.length?'w':'a')}).catch(()=>{});return}
  glowOn(c,g=>ayatOn(g).list.filter(a=>a.o>=o&&a.o<=oE).flatMap(a=>a.parts),'a')}
// where a part of a line stands on the screen: left, right, top, bottom, and the line the letters stand on
function boxOf(g,[l,x1,x2]){const{ys,pitch}=ayatOn(g),X=x=>(g.x+(x-g.p.box[0])*g.s).toFixed(1),Y=y=>(g.y+(y-g.p.box[1])*g.s).toFixed(1),t=l?Math.max(ys[l-1]+(ys[l]-ys[l-1])*.36,ys[l]-pitch*.8):ys[l]-pitch*.64,b=l<ys.length-1?Math.min(ys[l]+(ys[l+1]-ys[l])*.36,ys[l]+pitch*.5):ys[l]+pitch*.36;return[X(x1),X(x2),Y(t),Y(b)]}
// marks parts of the page: from word to word the mark glides, between a word and an ayah it fades over
function glowOn(c,partsOf,kind){let d='';AT=null;for(const g of c.geo)for(const q of partsOf(g)){const[l,r,t,b]=boxOf(g,q);AT??={t:+t,first:[+l,+r]};AT.b=+b;AT.last=[+l,+r];d+=`M${l} ${t}H${r}V${b}H${l}Z`}
  if(AT&&seek){seek=false;const a=AT.t*z+ty,b=AT.b*z+ty;top=READ.on||READ.low&&!app.classList.contains('ctl')?14:70,V=H-READ.low;if(b>V-12||a<top)slide(a<top||b-a>V-top-20?top-a:V-12-b)}
  const e=c.l.firstChild,was=c.l.classList.contains('on');if(was&&d&&e.getAttribute('d')!==d&&!calm.matches){$('ay').classList.add('mv');clearTimeout(glowOn.t);glowOn.t=setTimeout(()=>$('ay').classList.remove('mv'),380);if(c.l.kind!==kind||kind==='a')e.animate([{opacity:.15},{opacity:1}],{duration:300,easing:'ease-out'})}
  c.l.classList.toggle('glide',was&&kind==='w'&&c.l.kind==='w');c.l.kind=kind;e.setAttribute('d',d);c.l.classList.toggle('on',!!d);popAt()}
function pick(a){pick.n=(pick.n||0)+1;if(!a&&!SEL)return;SEL=a;if(a&&!a.play)app.classList.remove('ctl');else if(!a)AT=null;app.classList.toggle('sel',!!a&&!a.play);app.classList.toggle('along',!!a?.play);if(!a)setTimeout(keepUp);place();glow();stepper();a?readSync():READ.moving||sheet_()}
// keyboard: the ayah after or before the chosen one, or the first one on the page
let seek=false;function stepAyah(d){const b=book(),A=ayatOf(b),o=SEL?clamp(selAyah()+d,0,A.all.length-1):A.first[S.page],n=pageOf(b,o);if(n<S.page||n>=S.page+step())go(n);seek=true;pick(startOf(b,o))}
// the pop-up stands above the chosen ayah, or below it when there is no room, and moves with the page
let AT=null;function popAt(){const e=$('ay');if(!SEL||!AT)return e.classList.remove('on');const X=x=>x*z+tx+px,Y=y=>y*z+ty,w=e.offsetWidth,h=e.offsetHeight,t=Y(AT.t),b=Y(AT.b),up=t>=h+16,down=!up&&b+h+16<=H,part=down?AT.last:AT.first;
  const x=(X(part[0])+X(part[1]))/2,y=up?t-h-8:down?b+8:clamp((Math.max(t,0)+Math.min(b,H)-h)/2,8,H-h-8);let l=clamp(x-w/2,8,W-w-8);
  if(S.pick&&y+h>btn.offsetTop-8&&y<btn.offsetTop+56)l=S.left?Math.max(l,btn.offsetLeft+60):Math.min(l,btn.offsetLeft-w-12);
  e.style.left=l+'px';e.style.top=y+'px';e.style.transformOrigin=`${clamp(x-l,14,w-14)}px ${down?0:100}%`;e.classList.toggle('on',b>0&&t<H)}
function spotAt(x,y){const c=cur();if(!c.geo||!AYAT)return null;const X=(x-tx)/z,Y=(y-ty)/z,g=c.geo.length>1&&X<W/2?c.geo[1]:c.geo[0];if(!g)return null;const{ys,pitch,list}=ayatOn(g),px=g.p.box[0]+(X-g.x)/g.s,py=g.p.box[1]+(Y-g.y)/g.s+pitch*.14;let l=0;ys.forEach((v,i)=>{if(Math.abs(v-py)<Math.abs(ys[l]-py))l=i});return Math.abs(ys[l]-py)>pitch?null:{g,l,px,list}}
function ayahAt(x,y){const p=spotAt(x,y);if(!p)return null;const{g,l,px,list}=p;
  let best=null,far=1e9;for(const a of list)for(const[i,x1,x2]of a.parts)if(i===l){const d=px<x1?x1-px:px>x2?px-x2:0;if(d<far){far=d;best=a}}return best&&startOf(g.book,best.o)}
function keepAyah(){const i=kept();if(i<0)S.ayat.push({s:SEL.s,v:SEL.v});else S.ayat.splice(i,1);S.ayat.sort((a,b)=>a.s-b.s||a.v-b.v);save();toast(t(i<0?'aySaved':'ayGone'));slots.forEach(keptOn);glow()}
// the letters of one line between two places; the middle of the ink decides, and the page edges leave nothing out
function letters(g,l,x1,x2){const{L,box,ys}=g.p,out=[];for(let i=0;i<L.length;i+=4){const y=L[i+2];if(Math.abs(ys[l]-y)>900||ys.some((v,k)=>k!==l&&Math.abs(v-y)<Math.abs(ys[l]-y)))continue;const h=shapes[L[i]],m=h.m??=(()=>{const v=(h.d.match(/-?\d+ -?\d+/g)||['0 0']).map(q=>+q.split(' ')[0]);return(Math.min(...v)+Math.max(...v))/2/h.u})(),x=L[i+1]+m*styles[L[i+3]][0]/2;if((x>=x1||x1<=box[0])&&(x<x2||x2>=box[2]))out.push(...L.subarray(i,i+4))}return out}
// a picture of the ayah, with its lines as they stand in the mushaf
// the printed lines of some ayat; ayat that share a printed line stay on it together
async function linesOf(b,o,e,print){const A=ayatOf(b,print),lines=[];for(let n=pageOf(b,o,print)-(o===A.first[pageOf(b,o,print)]&&o?1:0),to=pageOf(b,e,print);n<=to;n++){const g={n,book:b,p:await load(n,b,print)},{ys,pitch,list}=ayatOn(g);
    for(const a of list)if(a.o>=o&&a.o<=e)for(const[l,x1,x2]of a.parts){const L=letters(g,l,x1,x2),was=lines.at(-1);if(!L.length)continue;if(was?.n===n&&was.i===l){was.L.push(...L);was.x1=Math.min(was.x1,x1)}else lines.push({n,i:l,L,y:ys[l],pitch,x1,x2,w:g.p.box[2]-g.p.box[0],l:g.p.box[0]})}}return lines}
// Words on a printed line, right to left: [{x0,x1,L,gap}]. The mushaf draws a word in one go: its letters meet,
// and between words the pen jumps. `gap` is the space before a word, and `tight` means a line may not break there.
// An ayah number is a piece of its own, also where a word touches it.
const CLOSE=20; // the shape that ends an ayah number
const bounds=h=>h.b??=(()=>{const v=h.d.match(/-?\d+/g)||[0,0],b=[1e9,1e9,-1e9,-1e9];for(let i=0;i<v.length;i+=2){b[0]=Math.min(b[0],v[i]);b[2]=Math.max(b[2],v[i]);b[1]=Math.min(b[1],v[i+1]);b[3]=Math.max(b[3],v[i+1])}return b})();
function wordsOf({L}){if(shapes[L[0]]?.own)return ourWords(L);const runs=[],loose=[];let run=null,end=null,mark=false;
  for(let i=0;i<L.length;i+=4){const h=shapes[L[i]],x=L[i+1],size=styles[L[i+3]][0],adv=h.adv*size/2000,k=size/2/h.u,b=bounds(h),l=x+b[0]*k,r=x+b[2]*k;const opens=L[i]===AYAT?.marker;if(end===null||Math.abs(x-end)>40||opens||run.mark&&!mark)runs.push(run={x0:1e9,x1:-1e9,L:[],mark:opens});if(opens)mark=true;else if(L[i]===CLOSE)mark=false;run.L.push(L[i],x,L[i+2],L[i+3]);
    if(b[1]*k>420&&r-l<420)run.up=(run.up??true);else if(adv)run.up=false;
    if(adv>0){run.x0=Math.min(run.x0,x);run.x1=Math.max(run.x1,x+adv)}else if(adv<0){run.x0=Math.min(run.x0,l);run.x1=Math.max(run.x1,r)}
    run.l=Math.min(run.l??1e9,l);run.r=Math.max(run.r??-1e9,r);end=adv<0?null:x+adv}
  const words=[];for(const r of runs.sort((a,b)=>b.x1-a.x1)){const w=words.at(-1);if(r.x1-r.x0<30||r.up||r.L.every((v,i)=>i%4||PAUSE.has(v)))loose.push(r);else if(w&&!w.mark&&!r.mark&&w.x0-r.x1<100){w.x0=Math.min(w.x0,r.x0);w.L.push(...r.L)}else words.push(r)}
  // Signs drawn on their own. A pause sign belongs to the word it follows, another mark to the word it is on or nearest to,
  // and a wide one, such as the star of a quarter, stands as a word.
  // Marks trail behind their letter, so the word on the right is preferred when both are near.
  const far=(w,m)=>m<w.x0?Math.max(0,w.x0-m-180):Math.max(0,m-w.x1),least=f=>words.reduce((a,w)=>!a||f(w)<f(a)?w:a,null);
  for(const w of words)w.end=w.x0;for(const r of loose){const stop=r.L.some((v,i)=>i%4===0&&PAUSE.has(v));const m=(r.l+r.r)/2,on=stop?least(w=>Math.abs(w.end-r.r)):least(w=>far(w,m));if(on&&(r.r-r.l<500||!far(on,m))){on.L.push(...r.L);if(stop)on.x0=Math.min(on.x0,r.l)}else{r.x0=r.end=r.l;r.x1=r.r;words.push(r);words.sort((a,b)=>b.x1-a.x1)}}
  const gaps=words.map((w,i)=>i?words[i-1].end-w.x1:0),usual=[...gaps.slice(1)].sort((a,b)=>a-b)[gaps.length>>1]||0;words.forEach((w,i)=>{w.gap=i?Math.max(60,words[i-1].x0-w.x1):0;w.tight=i>0&&gaps[i]<Math.min(190,usual*.62)||w.L.includes(AYAT.marker)&&w.L.indexOf(AYAT.marker)%4===0});return words}
// The words of some ayat, set one after another from the right in lines of the usual width. Nothing is typed or reshaped.
const WIDE=17000,SPACE=290,PAUSE=new Set([82,87,167,389,475,490,514,527,556,589,737,829]);
async function rowsFrom(b,o,e){const lines=await linesOf(b,o,e),rows=[],chain=[];
  for(const l of lines)wordsOf(l).forEach((w,i)=>{const x={...w,y:l.y,gap:i?Math.min(w.gap,SPACE):SPACE};if(w.tight&&chain.length)chain.at(-1).push(x);else chain.push([x])});
  let row=null;const wide=c=>c.reduce((n,x,i)=>n+x.x1-x.x0+(i?x.gap:0),0);
  for(const c of chain){const n=wide(c);if(row&&row.n+c[0].gap+n<=WIDE){row.n+=c[0].gap+n;row.w.push(...c)}else rows.push(row={n,w:[...c]})}
  return{rows,pitch:Math.max(...lines.map(l=>l.pitch))}}
// Draws the rows and says how high they are; without `g` it only measures. Full lines reach both edges, as in a mushaf.
function drawRows(g,{rows,pitch},w,pad,th,middle){const s=(w-pad*2)/WIDE,lh=pitch*s*TALL;
  if(g)rows.forEach((r,i)=>{const last=i===rows.length-1,free=r.w.filter((q,j)=>j&&!q.tight).length,more=last||!free?0:Math.min(420,(WIDE-r.n)/free),up=pitch*1.05*TALL;let x=last&&middle&&rows.length===1?(WIDE+r.n)/2:WIDE;const L=[];
    r.w.forEach((q,j)=>{if(j)x-=q.gap+(q.tight?0:more);const d=Math.round(x-q.x1);for(let k=0;k<q.L.length;k+=4)L.push(q.L[k],q.L[k+1]+d,(q.L[k+2]-q.y)*TALL,q.L[k+3]);x-=q.x1-q.x0});
    paint(g,{box:[-300,-up,WIDE+300,pitch*.8*TALL],L,tall:TALL},s,pad-300*s,pad+lh*(i+.68)-up*s,th)});return pad+rows.length*lh}
async function picture(){const b=book(),o=selAyah();await document.fonts.ready;const text=await rowsFrom(b,o,lastSel(b,o)),w=1080,pad=56,h=Math.ceil(drawRows(null,text,w,pad)+150),c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');g.fillStyle=PAPER[S.theme];g.fillRect(0,0,w,h);drawRows(g,text,w,pad,S.theme,true);
  const css=getComputedStyle(app);g.fillStyle=css.getPropertyValue('--line').trim();g.fillRect(pad,h-112,w-pad*2,2);g.fillStyle=css.getPropertyValue('--soft').trim();g.direction=S.ar?'rtl':'ltr';g.textBaseline='middle';g.font='36px Mushaf,Marker,Ui,serif';if(!S.ar)g.font='36px Ui,serif';
  const[q,f]=who(shown());g.textAlign=S.ar?'right':'left';g.fillText(nameOf(b,o),S.ar?w-pad:pad,h-58);g.textAlign=S.ar?'left':'right';g.fillText(`${q} ${f}`,S.ar?pad:w-pad,h-58);return c}
// the picture is made as soon as an ayah is chosen, so that sharing opens at once
let PIC=null,picT;const picKey=()=>[book(),selAyah(),S.theme,S.ar].join();
function ready(){const k=picKey();if(PIC?.k!==k)PIC={k,made:(async()=>{const name=`ruwat-${SEL.s}-${ayatOf(book()).all[selAyah()].n}.png`,c=await picture(),blob=await new Promise(r=>c.toBlob(r));return PIC.k===k?PIC.done={c,file:new File([blob],name,{type:'image/png'})}:{c,file:new File([blob],name,{type:'image/png'})}})()};PIC.made.catch(()=>{if(PIC?.k===k)PIC=null});return PIC}
async function shareAyah(){const p=ready(),{c,file}=p.done||await p.made;
  if(navigator.canShare?.({files:[file]}))try{await navigator.share({files:[file]});return}catch(e){if(e.name==='AbortError')return}
  $('sPic').innerHTML=head('picture')+`<div class="body"><p>${t('pictureS')}</p><img alt="${nameOf(book(),selAyah())}" src="${c.toDataURL()}"></div>`;sheet('sPic')}

// ---- touch: swipe turns, drag scrolls, pinch zooms, tap shows controls, hold chooses a word, or an ayah on its number ----
let held=0;
const P=new Map();let g0=null,tapT=0,tapAt=null,fling=0;
wrap.onpointerdown=e=>{wrap.setPointerCapture(e.pointerId);cancelAnimationFrame(fling);stopX();stopZ();P.set(e.pointerId,pt(e));start();clearTimeout(held);if(P.size===1&&!e.button)held=setTimeout(()=>{const g=g0;if(!g||g.n!==1||g.ax)return;const a=ayahAt(g.x,g.y);if(!a)return;g0=null;if(px)settle(0);try{navigator.vibrate?.(12)}catch{}const n=pick.n=(pick.n||0)+1;spotWord(g.x,g.y).catch(()=>null).then(w=>{if(n===pick.n)w?pickWord(w):pick(a)})},380)};
function start(){const a=[...P.values()];if(a.length===2){const[p,q]=a;g0={n:2,d:Math.hypot(p[0]-q[0],p[1]-q[1]),z,cx:(p[0]+q[0])/2,cy:(p[1]+q[1])/2,tx,ty}}else if(a.length===1)g0={n:1,x:a[0][0],y:a[0][1],tx,ty,px,vx:0,lx:a[0][0],t:performance.now(),ax:'',dx:0,vy:0,ly:a[0][1],lt:performance.now(),after:g0?.n===2}}
wrap.onpointermove=e=>{if(!P.has(e.pointerId)||!g0)return;P.set(e.pointerId,pt(e));const a=[...P.values()];
  if(g0.n===2&&a.length>1){const[p,q]=a,cx=(p[0]+q[0])/2,cy=(p[1]+q[1])/2;z=clamp(g0.z*Math.hypot(p[0]-q[0],p[1]-q[1])/g0.d,1,4);tx=cx-(g0.cx-g0.tx)*z/g0.z;ty=cy-(g0.cy-g0.ty)*z/g0.z;return place()}
  const dx=a[0][0]-g0.x,dy=a[0][1]-g0.y;if(!g0.ax&&Math.hypot(dx,dy)>9)g0.ax=z>1.02?'pan':Math.abs(dx)>Math.abs(dy)?'x':'y';if(!g0.ax)return;clearTimeout(held);
  const n=performance.now();g0.vy=.6*g0.vy+.4*(a[0][1]-g0.ly)/Math.max(1,n-g0.lt);g0.vx=.5*g0.vx+.5*(a[0][0]-g0.lx)/Math.max(1,n-g0.lt);g0.lx=a[0][0];g0.ly=a[0][1];g0.lt=n;g0.dx=dx;
  if(g0.ax==='x'){px=g0.px+dx;place()}else{ty=g0.ty+dy;if(g0.ax==='pan')tx=g0.tx+dx;place()}};
wrap.onpointerup=wrap.onpointercancel=e=>{clearTimeout(held);if(!P.delete(e.pointerId))return;const g=g0;if(P.size){start();return}g0=null;if(!g)return;
  if(g.n===2||g.after&&!g.ax){if(z<1.05)z=1;place();fill(cur(),+z.toFixed(2));return}
  if(e.type==='pointercancel')return settle(0);
  if(g.ax==='x'){const v=clamp(g.vx,-4,4)*1000,go=g.dx+v*.16;if(Math.abs(go)>W*.3&&Math.sign(go)===Math.sign(g.dx))turn(go>0?1:-1,v);else settle(v);return}
  if(px)settle(0);
  if(g.ax==='pan'){const over=g.dx>0?g.tx+g.dx:W-W*z-(g.tx+g.dx);if(over>W*.25&&(g.dx>0?g.tx>-2:g.tx<W-W*z+2))return turn(g.dx>0?1:-1)}
  if(g.ax){let v=g.vy*16,f=()=>{v*=.94;ty+=v;place();if(Math.abs(v)>.3)fling=requestAnimationFrame(f)};if(performance.now()-g.lt<60)f();return}
  const now=performance.now();if(now-tapT<280&&tapAt&&Math.hypot(tapAt[0]-g.x,tapAt[1]-g.y)<40){clearTimeout(tapAt.id);tapT=0;zoomTo(z>1.02?1:2.2,g.x,g.y);return}
  tapT=now;tapAt=[g.x,g.y];tapAt.id=setTimeout(()=>{if(!SEL||SEL.play)return app.classList.toggle('ctl');const at=SEL;if(!wordy())return pick(null);spotWord(g.x,g.y).then(async w=>{const l=w?await hereW():[];return l.some(x=>x.o===w.o&&x.i===w.i)}).catch(()=>false).then(same=>{if(SEL===at)same?turnTo(true):pick(null)})},250)};
wrap.onwheel=e=>{e.preventDefault();ty-=e.deltaY/K;place()};

// ---- slide switcher ----
const btn=$('pick'),list=$('list'),veil=$('veil');let sel=S.riw,off=0,fy=0,mode='',raf=0,last=0,t0=0,moved=0,ROW=54,grab=null;
const shown=()=>mode?sel:S.riw,EDGE=()=>Math.min(68,H*.18),spot=()=>clamp(fy,ROW*.9,H-ROW*.9);
btn.innerHTML='<svg viewBox="0 0 256 256"><path d="M128 88a32 32 0 0 0-32-32H32a8 8 0 0 0-8 8v128a8 8 0 0 0 8 8h64a32 32 0 0 1 32 32V88a32 32 0 0 1 32-32h64M128 232a32 32 0 0 1 32-32h64M160 108h30M160 150h30"/><path stroke-width="22" d="M228 108h.1M228 150h.1"/></svg>';
list.innerHTML=R.map(()=>'<div><b></b><i></i></div>').join('');const nameRows=()=>rows.forEach((e,i)=>{[e.children[0].textContent,e.children[1].textContent]=who(i)});const rows=[...list.children];
const rs=R.map(()=>({s:{x:.6,v:0},o:{x:0,v:0}})),grow={x:0,v:0};
function layout(dt){const f=spot(),p=(f-off)/ROW,side=S.left?1:-1,u=ROW/46;calm.matches?grow.x=1:step1(grow,1,300,23,dt);
  rows.forEach((e,i)=>{const d=i-p,a=Math.abs(d),m=rs[i],near=Math.max(0,1-a),ts=u*(a<.5?1.12:clamp(.86-(a-.5)*.075,.46,1)),to=a<.5?1:clamp(.72-(a-.5)*.12,.1,1);if(calm.matches){m.s.x=ts;m.o.x=to}else{step1(m.s,ts,620,27,dt);step1(m.o,to,500,40,dt)}
    const y=off+i*ROW+Math.sign(d)*Math.min(1,a)*9*u;e.style.transform=`translate(${side*near*12}px,${f+(y-f)*grow.x}px) scale(${m.s.x})`;e.style.opacity=clamp(m.o.x*Math.min(1,grow.x*1.3),0,1);e.style.zIndex=a<.5?1:0});
  const n=clamp(Math.round(p),0,R.length-1);if(n!==sel){sel=n;try{navigator.vibrate?.(8)}catch{}show()}}
function tick(n){const dt=Math.min(40,Math.max(1,n-last));last=n;const E=EDGE();let v=fy<E?1-fy/E:fy>H-E?-(1-(H-fy)/E):0;if(v&&mode==='slide'&&moved>12)off+=Math.sign(v)*(.14+.6*Math.min(1,Math.abs(v))**1.6)*dt;off=clamp(off,spot()-(R.length-1)*ROW,spot());layout(dt);if(mode)raf=requestAnimationFrame(tick)}
function open(at){ROW=clamp(H/16,32,46);fy=at;sel=S.riw;off=spot()-sel*ROW;grow.x=.25;grow.v=0;rs.forEach(m=>{m.s.x=.5;m.s.v=0;m.o.x=0});mode='slide';app.classList.add('open');last=performance.now();cancelAnimationFrame(raf);raf=requestAnimationFrame(tick)}
function close(ok){glideL();if(ok){if(S.riw!==sel&&R[S.riw][0]===R[sel][0])toast(`${t('same')} ${who(S.riw)[0]}`);S.riw=sel}mode='';cancelAnimationFrame(raf);app.classList.remove('open','stay','up');show()}
let holdT=0,downY=0,lastY=0,glideL=()=>{};
// after a tap the same list stays open and scrolls like any list, then settles on a name
function browse(){used();app.classList.toggle('up',app.classList.contains('ctl'));app.classList.remove('ctl');open(H*.5);mode='stay';app.classList.add('stay')}
const at=y=>clamp(Math.round((y-off)/ROW),0,R.length-1),settleL=(i,v=0,done)=>{glideL();glideL=spring(off,spot()-i*ROW,v,x=>{off=x},{k:210,c:27},done)};
veil.onpointerdown=e=>{veil.setPointerCapture(e.pointerId);glideL();const[x,y]=pt(e);grab={x,y,off,m:0,ly:y,lt:performance.now(),v:0}};
veil.onpointermove=e=>{if(!grab)return;const y=pt(e)[1],n=performance.now();grab.m=Math.max(grab.m,Math.abs(y-grab.y));grab.v=.5*grab.v+.5*(y-grab.ly)/Math.max(1,n-grab.lt);grab.ly=y;grab.lt=n;off=grab.off+y-grab.y};
veil.onpointerup=()=>{const g=grab;grab=null;if(!g||mode!=='stay')return;if(g.m>8){const v=performance.now()-g.lt>80?0:clamp(g.v,-4,4)*1000;return settleL(clamp(Math.round((spot()-off-v*.22)/ROW),0,R.length-1),v)}
  const x=S.left?W-g.x:g.x;if(x<W-430||x<W*.25)return close(true);const i=at(g.y);if(i===sel)close(true);else settleL(i,0,()=>{if(mode==='stay')close(true)})};
veil.onpointercancel=()=>grab=null;veil.onwheel=e=>{e.preventDefault();if(mode==='stay'){glideL();off-=e.deltaY*.5;clearTimeout(holdT);holdT=setTimeout(()=>mode==='stay'&&settleL(sel),140)}};
const used=()=>{if(S.tip){S.tip=false;$('tip').hidden=true;save()}};
btn.onpointerdown=e=>{if(e.button)return;e.preventDefault();btn.setPointerCapture(e.pointerId);moved=0;lastY=downY=pt(e)[1];clearTimeout(holdT);if(mode)return;/* a tap on the open list only closes it */fy=downY;holdT=setTimeout(()=>{used();open(fy)},140)};
btn.onpointermove=e=>{if(!btn.hasPointerCapture(e.pointerId))return;const n=clamp(pt(e)[1],0,H);moved+=Math.abs(n-lastY);lastY=n;if(mode==='slide')fy=n;else if(moved>8){clearTimeout(holdT);used();if(mode){glideL();S.riw=sel;app.classList.remove('stay')}open(downY);fy=n}};
btn.onpointerup=()=>{clearTimeout(holdT);if(mode)close(true);else if(app.classList.contains('tight')&&!app.classList.contains('ctl')&&!SEL&&!mode)app.classList.add('ctl');else browse()};btn.onpointercancel=()=>{clearTimeout(holdT);if(mode)close(false)};
btn.onkeydown=e=>{const d={ArrowDown:1,ArrowUp:-1}[e.key];if(d){e.preventDefault();S.riw=sel=clamp(S.riw+d,0,R.length-1);show()}else if(e.key==='Escape'&&mode)close(false);else if(e.key==='Enter'){e.preventDefault();if(mode)close(true);else browse()}};

/*deco.js*/
/*search.js*/
/*words.js*/
/*read.js*/
/*book.js*/
/*listen.js*/
/*daily.js*/
// ---- sheets ----
let tab='surahs';const head=k=>`<header><h2>${t(k)}</h2><button class="ic" data-x aria-label="${t('close')}">${svg('x')}</button></header>`;
// the list of texts opens on top of the settings or the reading sheet, and closing it returns there
let trail=[],from='';const sheet_=()=>{if(READ.on)sheet('')};
function sheet(id,on){const was=panel()?.id;if(was==='sNote')noteKeep();if(id&&id===from)trail.pop();else if(was&&was!==id&&(on||id==='sTexts'||id==='sPic'&&READ.on))trail.push(was);else trail=[];from=trail.at(-1)||'';document.activeElement?.closest('.sheet')&&document.activeElement.blur();document.querySelectorAll('.sheet').forEach(s=>s.classList.toggle('on',s.id===id));if(id==='sNote')noteSheet();if(id==='sIndex')indexSheet();if(id==='sSet')setSheet();if(id==='sFind')findSheet();if(id==='sTexts')textSheet();if(id==='sHear')hearSheet();if(id==='sQari')qariSheet();if(id==='sGet')getSheet();id==='sRead'?readOpen():readClose()}
app.addEventListener('click',e=>{if(e.target.closest('[data-x]'))READ.on?leaveRead():sheet(from)});
const plain=s=>s.replace(/[\u064b-\u0670]/g,'').replace(/[أإآٱ]/g,'ا').replace(/ة/g,'ه').normalize('NFD').replace(/[\u0300-\u036f‘’'ʿʾ-]/g,'').toLowerCase();
function indexSheet(){form=null;$('sIndex').innerHTML=head('index').replace('<button','<button class="ic" data-find aria-label="'+t('find')+'">'+svg('find')+'</button><button')+`<div class="tabs">${['surahs','juz','marks','khatm'].map(k=>`<button data-t="${k}" class="${tab===k?'on':''}">${t(k)}</button>`).join('')}</div><div class="body" id="rows"></div>`;rowsOf();const o=document.querySelector('#rows .on');if(o)$('rows').scrollTop=o.offsetTop-$('rows').offsetTop-$('rows').clientHeight/2+30}
function rowsOf(){const now=surah(S.page),row=(p,n,a,b,ar,on)=>`<button class="row${n?'':' nn'} ${on?'on':''}" data-p="${p}"><b class="no" style="font-weight:400">${n?(S.ar?'\u06dd'+num(n):n):''}</b><span>${a}${b?`<small>${b}</small>`:''}</span><i class="${/[\u0600-\u06ff]/.test(ar)?'ar':''}" style="font-style:normal">${ar}</i></button>`;let h='';
  if(tab==='surahs')h+=INDEX.map((s,i)=>[s,i]).map(([s,i])=>{const d=`${t('page')} ${loc(s[3])}${S.ar?'،':','} ${loc(s[2])} ${S.ar&&s[2]%100>2&&s[2]%100<11?'آيات':t('ayat')}`;return S.ar?row(s[3],i+1,`<i class="ar" style="font-style:normal">${s[0]}</i>`,'',`<small>${d}</small>`,s===now):row(s[3],i+1,s[1],d,s[0],s===now)}).join('');
  else if(tab==='juz')h+=JUZ.map((p,i)=>row(p,i+1,S.ar?'الجزء '+ORD[i]:'Juz '+(i+1),`${t('page')} ${loc(p)}`,surah(p)[S.ar?0:1],juz(S.page)===i+1)).join('');
  else if(tab==='khatm')h=khatmHtml();
  else h=keptHtml(row);$('rows').innerHTML=h}
$('sIndex').onclick=e=>{const a=e.target.closest('[data-t]'),b=e.target.closest('[data-p]');if(e.target.closest('[data-find]'))return sheet('sFind');if(tab==='khatm'&&khatmTap(e))return;if(a){tab=a.dataset.t;form=null;document.querySelectorAll('.tabs button').forEach(x=>x.classList.toggle('on',x===a));rowsOf()}if(b){sheet('');app.classList.remove('ctl');keptOpen(b.dataset)}};
// ---- offline: the whole mushaf on the phone ----
const off$={ready:false,state:'offWait',done:0},home=matchMedia('(display-mode:standalone)').matches||navigator.standalone===true,ios=/iP(hone|ad|od)/.test(navigator.userAgent)||navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1;let addAsk=null,offerT,getting=false;
const offShow=()=>{$('got').style.transform=`scaleX(${off$.done})`;$('got').hidden=off$.state!=='offRun';const e=$('offRow');if(e)e.outerHTML=offRow()};
const offRow=()=>!off$.ready?'':`<div class="set" id="offRow"><p>${t('off')}<small>${t(off$.state)}${off$.state==='offRun'?`، ${loc(Math.floor(off$.done*100))}%`.replace('،',S.ar?'،':','):''}</small></p>${off$.state==='offWait'||off$.state==='offFull'?`<button class="act" id="offGet">${t('offGet')}</button>`:''}</div>`;
// ---- installing the app ----
// addAsk is the browser's own offer to install. Without it, only the reader can do it, from the browser's menu.
const addHow=()=>t(ios?'addIos':'addMenu'),addRow=()=>`<div class="set" id="addRow"${home||S.added&&!addAsk?' hidden':''}><p>${t('add')}<small>${addAsk?t('addS'):addHow()}</small></p>${addAsk?`<button class="act" id="addGo">${t('addGo')}</button>`:''}</div>`;
const addShow=()=>{const e=$('addRow');if(e)e.outerHTML=addRow()};
async function install(){const a=addAsk;if(!a)return;addAsk=null;try{await a.prompt();await a.userChoice}catch{}addShow()}
// asked once, when the reader rests on a page after turning three; it waits for an open panel to close
function offer(){if(S.page===wasOn)return;wasOn=S.page;turns++;rest()}
function rest(){clearTimeout(offerT);if(turns<3||S.offered||S.added||home||!(addAsk||ios))return;
  offerT=setTimeout(()=>{if(steps()>+app.classList.contains('ctl')||document.hidden)return rest();S.offered=true;save();askBox(t('add'),t('addS')+(addAsk?'':'<br><br>'+addHow()),t(addAsk?'later':'ok'),addAsk&&t('addGo'),install)},1200)}
// a question over everything, with one or two answers
const ask=$('ask');let askYes;function askBox(title,text,no,yes,then){askYes=then;ask.dir=S.ar?'rtl':'ltr';ask.innerHTML=`<h2 id="askH">${title}</h2><p>${text}</p><div><button value="no">${no}</button>${yes?`<button class="act" value="yes" autofocus>${yes}</button>`:''}</div>`;ask.showModal()}
ask.onclick=e=>{const b=e.target.closest('button');if(b||e.target===ask){ask.close();if(b?.value==='yes')askYes()}};
// asks the browser not to delete our files when space runs low
const protect=()=>navigator.storage?.persist?.().catch(()=>{});
async function getAll(asked){if(getting||!navigator.serviceWorker?.controller)return;getting=true;try{
    const files=await(await fetch('files.json')).json(),c=await caches.open('mushaf'),root=new URL('./',location).href,key=p=>root+p+'?h='+files[p][0],have=new Set((await c.keys()).map(r=>r.url)),ours=S.hand==='ours',all=Object.keys(files).filter(p=>ours||!p.startsWith('ours/')),sum=l=>l.reduce((a,p)=>a+files[p][1],0),total=sum(all),near=p=>{const m=p.match(/p\/(\d+)/);return m?Math.abs(m[1]-((S.page-1)>>3)):-1};
    const todo=all.filter(p=>!have.has(key(p))).sort((a,b)=>near(a)-near(b));let left=sum(todo);off$.ready=true;off$.done=1-left/total;
    if(!todo.length){off$.state='offDone';await c.put(root+'complete',new Response('1'));if(ours)await c.put(root+'complete-ours',new Response('1'));offShow();if(home)protect();return}
    const n=navigator.connection;if(!asked&&!S.offline&&(n?.saveData||n?.type==='cellular')){off$.state='offWait';offShow();return}
    off$.state='offRun';offShow();let stop='';
    const work=async()=>{while(todo.length&&!stop){const p=todo.shift();try{const r=await fetch(p);if(!r.ok)throw 0;await r.arrayBuffer()}catch{stop='offStop';break}if(!await c.match(key(p))){stop='offFull';break}left-=files[p][1];off$.done=1-left/total;offShow()}};
    await Promise.all([work(),work(),work()]);
    if(stop){off$.state=stop;offShow();return}
    off$.state='offDone';await c.put(root+'complete',new Response('1'));if(ours)await c.put(root+'complete-ours',new Response('1'));offShow();toast(t('offDone'));protect()
  }catch{if(off$.ready){off$.state='offStop';offShow()}}finally{getting=false}}
if('serviceWorker' in navigator&&document.querySelector('link[rel=manifest]')){
  addEventListener('beforeinstallprompt',e=>{e.preventDefault();addAsk=e;S.added=false;addShow();rest()});addEventListener('appinstalled',()=>{addAsk=null;S.added=true;save();addShow();protect()});
  navigator.serviceWorker.addEventListener('controllerchange',()=>getAll());addEventListener('online',()=>getAll());document.addEventListener('visibilitychange',()=>{if(document.visibilityState!=='visible')return;getAll();navigator.serviceWorker.getRegistration().then(r=>r?.update()).catch(()=>{})});
  navigator.serviceWorker.register('sw.js',{updateViaCache:'none'}).then(()=>setTimeout(getAll,1500)).catch(()=>{});
}

// Everyone whose work is in the app: name of the text, and where to find them
const CREDITS=[['cPages','https://www.islamweb.net'],['cHand','https://github.com/AbdoArafh/ruwat'],['cFonts','https://qurancomplex.gov.sa'],['cTafsir','https://tafsir.net'],['cTrans','https://quranenc.com'],['cBook','https://quranpedia.net'],['cSound','https://mp3quran.net'],['cTimes','https://huggingface.co/mrmuminov/quran-fastconformer-ctc-ar'],['cIcons','https://phosphoricons.com']];
const PAPER={white:'#fdfdfb',sepia:'#f4e9d2',dark:'#1a1b1d',black:'#000'};
const oneOf=(k,s,d,list,now)=>`<div class="set"><p>${t(k)}${s?`<small>${t(s)}</small>`:''}</p><div class="pickone" role="radiogroup" aria-label="${t(k)}">${list.map(([v,n])=>`<button role="radio" data-${d}="${v}" aria-checked="${now===v}">${n}</button>`).join('')}</div></div>`;
function setSheet(){const sw=(k,s)=>`<div class="set"><p>${t(k)}${s?`<small>${t(s)}</small>`:''}</p><button class="sw" role="switch" data-s="${k}" aria-checked="${S[k]}" aria-label="${t(k)}"></button></div>`;
  $('sSet').innerHTML=head('settings')+`<div class="body"><div class="themes">${Object.keys(PAPER).map(k=>`<button data-c="${k}" class="${S.theme===k?'on':''}"><canvas width="180" height="240" style="background:${PAPER[k]}"></canvas>${t(k)}</button>`).join('')}</div><div class="themes looks">${['none',...Object.keys(DECO)].map(k=>`<button data-d="${k}" class="${S[styled()]===k?'on':''}"><canvas width="330" height="190"></canvas>${t('deco_'+k)}</button>`).join('')}</div>${oneOf('hand','handS','h',[['print',t('handPrint')],['ours',t('handOurs')]],S.hand)}${S.hand==='ours'?oneOf('thick','','w',[[false,t('light')],[true,t('medium')]],S.thick):''}${sw('colour','colourS')}${sw('keep')}${sw('pick','pickS')}${sw('left','leftS')+sw('alike','alikeS')}${textRow()}<button class="set go" id="heRow"><p>${t('listen')}<small>${t('listenS')}</small></p>${svg('down')}</button>${addRow()}${offRow()}${copyRow()}${oneOf('lang','','l',[[true,'العربية'],[false,'English']],S.ar)}<section class="about"><h3>${t('about')}</h3><div class="logo" aria-hidden="true">${LOGO}</div><p><b>${t('aboutName')}</b><br>${t('aboutText')}</p><a href="https://github.com/AbdoArafh" target="_blank" rel="noopener">${svg('github')}<span>${t('by')} <bdi>AbdoArafh</bdi><small><bdi>github.com/AbdoArafh</bdi></small></span></a><details class="credits"><summary>${t('credits')}${svg('down')}</summary>${CREDITS.map(([k,u])=>`<a href="${u}" target="_blank" rel="noopener"><span>${t(k)}<small>${t(k+'S')}</small></span></a>`).join('')}</details></section></div>`;
  load(S.page,R[S.riw][0]).then(p=>{document.querySelectorAll('[data-c] canvas').forEach((c,i)=>{const s=520/Math.max(17100,p.box[2]-p.box[0]);paint(c.getContext('2d'),p,s,180-(p.box[2]-p.box[0])*s-12,S.page<3?-60:14,Object.keys(PAPER)[i])})}).catch(()=>{});
  decoFonts().then(()=>document.querySelectorAll('[data-d]').forEach(b=>looks(b.firstChild.getContext('2d'),DECO[b.dataset.d])))}
$('sSet').onclick=e=>{if(e.target.closest('#txRow'))return sheet('sTexts');if(e.target.closest('#heRow'))return sheet('sHear',true);if(e.target.id==='offGet'){S.offline=true;save();getAll(true);return}if(e.target.id==='addGo')return install();if(e.target.id==='cpOut')return copyOut();if(e.target.id==='cpIn'){const f=$('cpFile');f.onchange=()=>{if(f.files[0])copyIn(f.files[0]);f.value=''};return f.click()}const c=e.target.closest('[data-c]'),d=e.target.closest('[data-d]'),s=e.target.closest('[data-s]'),l=e.target.closest('[data-l]'),hd=e.target.closest('[data-h]'),w=e.target.closest('[data-w]');if(hd){S.hand=hd.dataset.h;if(S.hand==='ours')setTimeout(getAll,600)}else if(w)S.thick=w.dataset.w==='true';else if(c)S.theme=c.dataset.c;else if(d)S[styled()]=d.dataset.d;else if(l){S.ar=l.dataset.l==='true';S.picked=true}else if(s)S[s.dataset.s]=!S[s.dataset.s];else return;apply();setSheet()};
function apply(){$('sFind').innerHTML='';FIND.last='';$('bar').content=PAPER[S.theme];const dk=deco();app.classList.toggle('deco',framed(S.page));C=tones(S.theme);['--pb','--pi','--pr'].forEach((k,i)=>app.style.setProperty(k,dk?dk.pick()[i]:''));document.documentElement.lang=S.ar?'ar':'en';for(const k of ['sepia','dark','black'])app.classList.toggle(k,S.theme===k);app.classList.toggle('nopick',!S.pick);app.classList.toggle('left',S.left);$('tip').textContent=t('tip');$('tip').hidden=!S.tip;app.classList.toggle('en',!S.ar);$('head').dir=S.ar?'rtl':'ltr';nameRows();$('tip').dir=$('bot').dir=S.ar?'rtl':'ltr';for(const [b,k] of [['bIndex','index'],['bMark','marks'],['bSet','settings'],['bFind','find'],['stP','prev'],['stN2','next'],['stL','find'],['stX','close'],['ayKeep','keepAyah'],['ayShare','share'],['ayNote','noteA'],['ayRead','read'],['ayPlay','listen'],['hPrev','prevA'],['hNext','nextA'],['hStop','stop'],['hName','listen'],['rdKeep','keepAyah'],['rdShare','share'],['pick','riw']])$(b).setAttribute('aria-label',t(k));document.querySelectorAll('.sheet').forEach(s=>s.dir=S.ar?'rtl':'ltr');document.documentElement.lang=S.ar?'ar':'en';panes.forEach(p=>p.key='');$('hear').dir=S.ar?'rtl':'ltr';bar();show();}
let tt;function toast(m){$('toast').textContent=m;$('toast').classList.add('on');clearTimeout(tt);tt=setTimeout(()=>$('toast').classList.remove('on'),1900)}

for(const [b,i] of [['bIndex','list'],['bMark','mark'],['bSet','set'],['ayShare','share'],['ayNote','note'],['ayRead','read'],['ayPlay','play'],['bFind','find'],['stP','up'],['stN2','down'],['stL','find'],['stX','x']])$(b).innerHTML=svg(i);
$('ayTo').onclick=()=>turnTo(wordy());$('ayKeep').onclick=keepAyah;$('ayNote').onclick=()=>sheet('sNote');$('ayShare').onclick=shareAyah;$('bFind').onclick=()=>sheet('sFind');$('stL').onclick=()=>{pick(null);sheet('sFind')};$('stP').onclick=()=>step_(FIND.at-1);$('stN2').onclick=()=>step_(FIND.at+1);$('stX').onclick=()=>pick(null);$('bIndex').onclick=()=>sheet('sIndex');$('bSet').onclick=()=>sheet('sSet');$('title').onclick=()=>browse();
$('bMark').onclick=()=>{const p=S.page,i=S.marks.indexOf(p);i<0?S.marks.push(p):S.marks.splice(i,1);S.marks.sort((a,b)=>a-b);toast(t(i<0?'saved':'gone'));show()};
$('seek').oninput=e=>where(+e.target.value);$('seek').onchange=e=>go(+e.target.value);
addEventListener('keydown',e=>{const k=e.key,on=e.target;if(ask.open)return;if(k==='Escape'){if(from)return sheet(from);sheet('');pick(null);if(mode)close(false);return}
  if(e.defaultPrevented||e.ctrlKey||e.metaKey||e.altKey||on.matches('input,textarea')||mode)return;if(READ.on&&(k==='ArrowLeft'||k==='ArrowRight')){readKey(k==='ArrowLeft'?1:-1);return e.preventDefault()}if(READ.on&&!on.closest('button')&&['ArrowDown','ArrowUp','PageDown','PageUp',' '].includes(k)){panes[1].scrollBy({top:(k==='ArrowUp'||k==='PageUp'||k===' '&&e.shiftKey?-1:1)*(k.startsWith('Arrow')?90:view.clientHeight*.85),behavior:calm.matches?'auto':'smooth'});return e.preventDefault()}if(panel())return;const button=on.closest('button'),screen=H*.85;
  if(wordy()&&(k==='ArrowLeft'||k==='ArrowRight'))stepWord(k==='ArrowLeft'?1:-1);
  else if(k==='ArrowLeft'||k==='ArrowRight')turn(k==='ArrowLeft'?1:-1);
  else if(k==='Home')go(1);else if(k==='End')go(604);
  else if(k==='PageDown'||k===' '&&!button&&!e.shiftKey)slide(-screen)||turn(1);
  else if(k==='PageUp'||k===' '&&!button)slide(screen)||turn(-1);
  else if(k==='Enter'&&!button)stepAyah(0);
  else if(k==='/')sheet('sFind');
  else if(k==='ArrowDown'||k==='ArrowUp'){const d=k==='ArrowDown'?1:-1;SEL&&FIND.on?step_(FIND.at+d):SEL?stepAyah(d):slide(-d*H*.25)}
  else return;e.preventDefault()});

// ---- the back button ----
// Everything open on top of the page is one step of history, so back closes the last thing opened. From a search
// result, back goes to the results. On the bare page it leaves the app, as the phone expects.
const panel=()=>document.querySelector('.sheet.on'),steps=()=>ask.open+app.classList.contains('ctl')+(panel()?1+trail.length:0)+(mode==='stay')+(SEL&&!SEL.play?FIND.on?2:READ.on?0:1:0);
let going=false;
function closeTop(){if(ask.open)ask.close();else if(READ.on)leaveRead();else if(panel())sheet(from);else if(mode)close(false);else if(SEL&&!SEL.play){const found=FIND.on;pick(null);if(found)sheet('sFind')}else app.classList.remove('ctl')}
function sync(){if(going)return;let n=steps(),d=history.state?.d||0;if(d>n){going=true;history.go(n-d)}else while(d<n)history.pushState({d:++d},'')}
addEventListener('popstate',e=>{const d=e.state?.d||0;if(!going)for(let i=0;i<5&&steps()>d;i++)closeTop();going=false;sync()});
{const o=new MutationObserver(sync),w={attributes:true,attributeFilter:['class']};o.observe(app,w);document.querySelectorAll('.sheet').forEach(s=>o.observe(s,w));o.observe(ask,{attributes:true,attributeFilter:['open']})}

app.oncontextmenu=e=>{if(!e.target.matches('#sPic img,textarea'))e.preventDefault()};
boot().then(()=>{apply();resize();sync();const ro=new ResizeObserver(resize);ro.observe(app)}).catch(()=>toast(t('fail')));
}
