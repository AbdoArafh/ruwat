// ---- tafsir and translation ----
// shared/texts.json lists the texts. Each is cut in pieces of about 90 KB, so the ayah on the screen comes first
// and the rest follows behind it. Nothing is downloaded until the reader chooses it.
let TX=[],txWait=null,txStop='';const HAVE={},PIECES=new Map(),BUSY=new Map();
const textsReady=()=>txWait??=json('texts.json').then(async l=>{TX=[...l,LIVE];for(const b of TX)HAVE[b.id]=new Set();S.texts=S.texts.filter(bookT);await survey()}).catch(e=>{txWait=null;throw e});
const bookT=id=>TX.find(b=>b.id===id),urlT=(b,i)=>new URL(`texts/${b.id}-${b.key}/${i}.bin`,location.href).href,boxT=()=>self.caches?caches.open('texts').catch(()=>null):Promise.resolve(null);
const chosenT=()=>grouped().flatMap(([,l])=>l).filter(b=>S.texts.includes(b.id)),grouped=()=>(S.ar?['ar','qiraat','en']:['en','ar','qiraat']).map(l=>[l,TX.filter(b=>b.lang===l)]);
// a book that is read live: nothing of it is kept, see book.js
const LIVE={id:'abyari',lang:'qiraat',live:true,ar:'الأبياري',en:'Al-Abyari',byAr:'الموسوعة القرآنية، إبراهيم الأبياري',byEn:'Al-Mawsuah al-Quraniyyah, Ibrahim al-Abyari',pieces:[]};
const sizeT=b=>b.pieces.reduce((n,p)=>n+p[1],0),doneT=b=>b.pieces.reduce((n,p,i)=>n+(HAVE[b.id].has(i)?p[1]:0),0)/(sizeT(b)||1),fullT=b=>HAVE[b.id].size===b.pieces.length;
const mb=n=>{const x=(Math.max(n,5e4)/1e6).toFixed(1);return S.ar?`${num(x).replace('.','٫')} م.ب`:`${x} MB`};
// what is on the phone already; an older version of a text is removed
async function survey(){const c=await boxT();if(!c)return;const at=new Map(TX.flatMap(b=>b.pieces.map((_,i)=>[urlT(b,i),[b.id,i]])));for(const r of await c.keys()){const x=at.get(r.url);if(x&&S.texts.includes(x[0]))HAVE[x[0]].add(x[1]);else c.delete(r)}}
// one piece, from the phone or the internet; kept only if its fingerprint is right
function bytesT(b,i){const u=urlT(b,i);if(BUSY.has(u))return BUSY.get(u);const job=(async()=>{const c=await boxT(),hit=await c?.match(u);if(hit)return hit.arrayBuffer();
    const r=await fetch(u);if(!r.ok)throw Error(u);const body=await r.arrayBuffer(),d=new Uint8Array(await crypto.subtle.digest('SHA-256',body));if([...d.slice(0,16)].map(x=>x.toString(16).padStart(2,'0')).join('')!==b.pieces[i][2])throw Error('wrong content');
    if(c&&S.texts.includes(b.id))try{await c.put(u,new Response(body.slice(0)));if(S.texts.includes(b.id))HAVE[b.id].add(i);else c.delete(u)}catch{txStop='offFull'}return body})().finally(()=>BUSY.delete(u));BUSY.set(u,job);return job}
const pieceAt=(b,h)=>{let i=b.pieces.length-1;while(b.pieces[i][0]>h)i--;return i};
async function pieceT(b,i){const u=urlT(b,i);let p=PIECES.get(u);if(p)PIECES.delete(u);else{p=bytesT(b,i).then(unz).then(x=>JSON.parse(new TextDecoder().decode(x)));p.catch(()=>PIECES.delete(u))}PIECES.set(u,p);if(PIECES.size>10)PIECES.delete(PIECES.keys().next().value);return p}
// the rest of what the reader chose: the open text first, and in each the pieces nearest to the reading place
let pumping=0;const missing=()=>{const here=hafsNow();const w=bookT('words');for(const b of[wordy()?w:0,bookT(S.text),...chosenT(),w].filter(Boolean)){const l=b.pieces.map((_,i)=>i).filter(i=>!HAVE[b.id].has(i)&&!BUSY.has(urlT(b,i)));if(l.length&&S.texts.includes(b.id)){const n=pieceAt(b,here);return[b,l.reduce((a,i)=>Math.abs(i-n)<Math.abs(a-n)?i:a)]}}};
function pump(){txStop='';while(pumping<3){pumping++;(async()=>{for(let x;!txStop&&(x=missing());)try{await bytesT(...x);if(!self.caches)break;showT();if(fullT(x[0])){if(!panel())toast(t('textDone').replace('#',x[0][S.ar?'ar':'en']));protect()}}catch{txStop='offStop'}})().finally(()=>{pumping--;showT()})}}
function takeT(ids){S.texts.push(...ids.filter(i=>!S.texts.includes(i)));if(!S.texts.includes(S.text))S.text=ids.find(i=>i!=='words')||'';save();pump();showT()}
async function dropT(id){S.texts=S.texts.filter(i=>i!==id);if(S.text===id)S.text=chosenT()[0]?.id||'';save();const b=bookT(id),c=await boxT();HAVE[id].clear();await Promise.all(b.pieces.map((_,i)=>c?.delete(urlT(b,i))));showT()}
{const again=()=>{if(S.texts.length&&document.visibilityState==='visible')textsReady().then(pump).catch(()=>{})};addEventListener('online',again);document.addEventListener('visibilitychange',again);setTimeout(again,3000)}

// ---- the list of texts: in its own screen, and in the reading sheet while nothing is chosen ----
const rowT=b=>{const on=S.texts.includes(b.id),full=on&&fullT(b),n=Math.floor(doneT(b)*100),name=b[S.ar?'ar':'en'],say=b.live?t('live'):full?t('onDevice'):on?`${txStop?t(txStop):t('offRun1')} ${loc(n)}%`:'';
  return`<div class="set tb" data-b="${b.id}"><p>${name}<small>${b[S.ar?'byAr':'byEn']}</small><small class="st">${say||mb(sizeT(b))}</small></p>${on?`<button class="ic" data-del="${b.id}" aria-label="${t('delete')} ${name}">${svg(full?'trash':'x')}</button>`:`<button class="ic" data-get="${b.id}" aria-label="${t(b.live?'addText':'offGet')} ${name}">${svg(b.live?'plus':'get')}</button>`}<i style="transform:scaleX(${on&&!full?doneT(b):0})"></i></div>`};
const wordRow=()=>`<h3 class="grp">${t('in_word')}</h3>${rowT(bookT('words'))}`;
const restT=l=>TX.filter(b=>!b.live&&!S.texts.includes(b.id)&&(!l||b.lang===l));
const headT=l=>{const rest=restT(l);return`<div class="grp all" data-g="${l}"><h3>${t('in_'+l)}</h3>${rest.length?`<small>${mb(rest.reduce((n,b)=>n+sizeT(b),0))}</small><button class="ic" data-all="${l}" aria-label="${t('allGet')}: ${t('in_'+l)}">${svg('get')}</button>`:''}</div>`};
const listT=()=>grouped().map(([l,x])=>headT(l)+x.map(rowT).join('')).join('')+wordRow()+`<p class="say">${t('hafsNote')}</p>`;
const allT=()=>{const rest=restT();return`<div class="set tb1" id="txAll"><p>${t('allTexts')}<small>${rest.length?mb(rest.reduce((n,b)=>n+sizeT(b),0)):t('allChosen')}</small></p>${rest.length?`<button class="ic" data-all="" aria-label="${t('allGet')}">${svg('get')}</button>`:''}</div>`};
function textSheet(){$('sTexts').innerHTML=head('texts')+'<div class="body"></div>';textsReady().then(()=>{$('sTexts').lastChild.innerHTML=allT()+listT();pump()}).catch(()=>{$('sTexts').lastChild.innerHTML=`<p class="say">${t('fail1')}</p>`})}
// refreshes what is on the screen, row by row, so that nothing jumps under the finger
function showT(){document.querySelectorAll('.tb').forEach(e=>{const h=rowT(bookT(e.dataset.b));if(e.was!==h)e.outerHTML=h});document.querySelectorAll('.tb').forEach(e=>e.was=rowT(bookT(e.dataset.b)));if($('txAll'))$('txAll').outerHTML=allT();document.querySelectorAll('[data-g]').forEach(e=>{const h=headT(e.dataset.g);if(e.was!==h){e.outerHTML=h}});document.querySelectorAll('[data-g]').forEach(e=>e.was=headT(e.dataset.g));const r=$('txRow');if(r)r.outerHTML=textRow()}
const textRow=()=>`<button class="set go" id="txRow"><p>${t('texts')}<small>${S.texts.length&&TX.length?[...chosenT(),...S.texts.includes('words')?[bookT('words')]:[]].map(b=>b[S.ar?'ar':'en']).join(S.ar?'، ':', '):t('textsS')}</small></p>${svg('down')}</button>`;
app.addEventListener('click',e=>{const g=e.target.closest('[data-get]'),d=e.target.closest('[data-del]');if(g){const b=g.dataset.get;if(g.closest('#sRead')&&b!=='words')S.text=b;takeT([b]);if(READ.on)readAll(1)}else if(d)dropT(d.dataset.del);else{const a=e.target.closest('.sheet [data-all]');if(a&&TX.length&&!a.closest('#sFind'))askAll(a.dataset.all)}});
// one tap would start about 20 MB, so this one asks first
function askAll(g){const l=restT(g);askBox(t(g?'askAll_'+g:'askAll'),t('askAllS').replace('#',loc(l.length)).replace('#',mb(l.reduce((n,b)=>n+sizeT(b),0))),t('cancel'),t('offGet'),()=>takeT(chosenLast(g)))}
const chosenLast=g=>g?TX.filter(b=>b.lang===g&&!b.live).map(b=>b.id):[...grouped().flatMap(([,l])=>l).filter(b=>!b.live).map(b=>b.id),'words'];

// ---- the reading sheet ----
// From the bottom, so the page and its ayah stay in sight. On a wide screen it stands beside the ayah instead.
// READ.low is how much of the page it covers from below; the page may be scrolled that much further.
const READ={on:false,o:0,low:0,x:0,y:0,full:false,side:false},rd=$('sRead');let stopR=()=>{},stopLow=()=>{},stopP=()=>{},paneX=0;
rd.innerHTML=`<div class="grab"><header><h2 id="rdName" aria-live="polite"></h2><button class="ic" id="rdTo"></button><button class="ic" id="rdKeep"></button><button class="ic" id="rdShare"></button><button class="ic" data-x></button></header></div><div id="rdBody"><div class="rtabs" id="rdTabs"></div><div class="rd" id="rdView">${'<div class="pane"></div>'.repeat(3)}</div></div>`;
let panes=[...rd.querySelectorAll('.pane')];const view=$('rdView'); // the ayah before, this one, the one after
$('rdShare').innerHTML=svg('share');rd.querySelector('[data-x]').innerHTML=svg('x');
// the places of an ayah of this mushaf in the Hafs count, which the texts follow
const HF=[];const hafsOf=(b,o)=>{if(!HF.length){let n=0;INDEX.forEach((x,i)=>{HF[i+1]=n;n+=x[2]})}const a=ayatOf(b).all[o],from=Math.floor(startOf(b,o).v),to=Math.max(from+1,Math.ceil(a.v));return{s:a.s,from:from+1,to,h:Array.from({length:to-from},(_,i)=>HF[a.s]+from+i)}};
const hafsNow=()=>AYAT?hafsOf(book(),READ.on||SEL?selNow():ayatOf(book()).first[S.page]).h[0]:0,selNow=()=>SEL?selAyah():READ.o;

const escT=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]);
function textHtml(s,b){const notes=[],n=i=>b.lang==='ar'?num(i):i;let h=escT(s).replace(/\u0001([^\u0002]*)\u0002/g,(_,x)=>`\u0001${notes.push(x)}\u0002`);
  if(b.lang==='ar')h=h.replace(/\{([^{}\n]*)\}/g,'<q>﴿$1﴾</q>');h=h.replace(/\u0003([^\u0004]*)\u0004/g,'<b>$1</b>').replace(/\s*\u0001(\d+)\u0002/g,(_,i)=>`<button class="fn" aria-expanded="false" aria-label="${t('note')} ${n(i)}">${n(i)}</button><span class="note" hidden>${notes[i-1].trim().replace(/\n/g,'<br>')}</span>`);
  return h.split('\n').map(p=>`<p>${p}</p>`).join('')}
// the readings of an ayah: [place, [how, narrators]..., narrators the source leaves out]
const waysHtml=l=>l.map(([w,ways,miss])=>`<h4>${escT(w)}</h4>`+ways.map(([how,who])=>`<p><b>${escT(who)}</b><br>${escT(how).replace(/\d+/g,n=>num(n))}</p>`).join('')+(miss?`<p class="lab">لم يذكر المصدر هنا: ${escT(miss)}</p>`:'')).join('');
async function textOf(b,o){const at=hafsOf(book(),o),parts=[];if(b.live)return bookTab(at.h);const lg=b.lang==='en'?'en':'ar';for(const h of at.h){const i=pieceAt(b,h),list=await pieceT(b,i),k=h-b.pieces[i][0];let a=k,z=k;while(list[a]===null)a--;while(list[z+1]===null)z++;if(parts.at(-1)?.a!==a+b.pieces[i][0])parts.push({a:a+b.pieces[i][0],n:z-a+1,s:list[a]})}
  const d=lg==='ar'?num:String,by=b[lg==='ar'?'byAr':'byEn'];
  return`<div class="tx" lang="${lg}" dir="${lg==='ar'?'rtl':'ltr'}">`+parts.map(p=>{const v=p.a-HF[at.s]+1,label=p.n>1?`${T[lg].ayatOf} ${d(v)}–${d(v+p.n-1)}`:parts.length>1?`${T[lg].ayah} ${d(v)}`:'';return(label?`<p class="lab">${label}</p>`:'')+(Array.isArray(p.s)?waysHtml(p.s):p.s?textHtml(p.s,b):`<p class="lab">${T[lg][b.lang==='qiraat'?'noWays':'noTafsir']}</p>`)}).join('')+`<p class="by">${by}${b.version?`<br><a href="${b.url}" target="_blank" rel="noopener">${b.site||'QuranEnc.com'}</a> ${b.version}`:b.id==='muyassar'||b.id.startsWith('mukhtasar')?'':`<br>${T[lg].from}`}</p></div>`}
// puts an ayah in a pane; a slow download says so instead of leaving it empty
async function fillPane(p,o){p.wkey='';const b=bookT(S.text),all=ayatOf(book()).all,key=[S.text,b&&S.texts.includes(b.id),book(),o,S.ar].join();if(p.key===key)return;p.key=key;p.scrollTop=0;
  if(o<0||o>=all.length){p.innerHTML='';return}
  if(!TX.length||!b||!S.texts.includes(b.id)){p.innerHTML=TX.length?`<p class="say">${t('firstText')}</p>${listT()}`:'';if(TX.length)showT();return}
  const slow=setTimeout(()=>{if(p.key===key)p.innerHTML=`<p class="say in">${t('textWait')}</p>`},220);
  try{const h=await textOf(b,o);if(p.key===key)p.innerHTML=h}catch{if(p.key===key){p.innerHTML=`<p class="say">${t('fail1')} <button data-again>${t('again')}</button></p>`;p.key=''}}finally{clearTimeout(slow)}}
function readTabs(){const e=$('rdTabs'),word=wordy(),l=word?[]:chosenT();e.hidden=!word&&!l.length;const k=[word,l.map(b=>b.id),S.ar].join();if(e.k!==k){e.k=k;e.innerHTML=word?wordTabs():l.map(b=>`<button role="tab" data-tx="${b.id}">${b[S.ar?'ar':'en']}</button>`).join('')+`<button class="ic" data-more aria-label="${t('texts')}">${svg('plus')}</button><i></i>`;e.lastChild.style.transition='none'}
  e.querySelectorAll('[role=tab]').forEach(b=>b.setAttribute('aria-selected',word?b.dataset.wt===wt:b.dataset.tx===S.text));const on=e.querySelector('[aria-selected=true]');if(!on)return;const i=e.lastChild;i.style.width=on.offsetWidth+'px';i.style.transform=`translateX(${on.offsetLeft}px)`;requestAnimationFrame(()=>i.style.transition='');
  const r=on.getBoundingClientRect(),q=e.getBoundingClientRect();if(r.left<q.left+20||r.right>q.right-20)e.scrollBy({left:r.left+r.width/2-q.left-q.width/2,behavior:calm.matches?'auto':'smooth'})}
// new content comes in from the side it belongs to, while the old one fades; `change` puts it there
let swapN=0;const GLIDE='cubic-bezier(.2,.75,.25,1)';
function swap(el,change,dir=0){const n=++swapN;if(calm.matches||!el.animate)return change();const x=d=>`translateX(${d*22}px)`,out=el.animate([{},{opacity:0,transform:x(-dir)}],{duration:120,easing:'ease-in',fill:'forwards'});
  out.finished.then(async()=>{if(n===swapN)await Promise.race([change(),new Promise(r=>setTimeout(r,260))]);out.cancel();if(n===swapN)el.animate([{opacity:0,transform:x(dir)},{}],{duration:340,easing:GLIDE})}).catch(()=>{})}
function placePanes(){panes.forEach((p,i)=>{p.style.transform=`translateX(${(1-i)*view.clientWidth+paneX}px)`;p.inert=i!==1})}
function readName(){const word=wordy();wider($('rdTo'),word);rd.classList.toggle('word',word);const b=book(),o=READ.o,a=ayatOf(b).all[o],h=hafsOf(b,o),same=h.from===a.n&&h.to===a.n;$('rdName').innerHTML=nameOf(b,o)+(same?'':` <small>${t('inHafs')} ${loc(h.from)}${h.to>h.from?'–'+loc(h.to):''}</small>`)}
function readAll(dir){readTabs();if(wordy())return readWord(dir);const fillAll=()=>{const main=fillPane(panes[1],READ.o);fillPane(panes[0],READ.o-1);fillPane(panes[2],READ.o+1);return main};placePanes();dir===undefined?fillAll():swap(view,fillAll,dir)}
async function readWord(dir){const at=SEL,b=book(),ws=await hereW(b);if(SEL!==at||book()!==b||!READ.on)return;if(!ws.length){panes.forEach((p,i)=>{p.key='';p.wkey='';p.innerHTML=i===1?`<p class="say">${t('w_here')}</p>`:''});READ.near=null;return}
  const w={...at.w,b,o:ws[0].o,i:ws[0].i};READ.o=w.o;readName();const near=around(w),fillAll=()=>{near.then(n=>{if(READ.near===n&&wordy()){fillWord(panes[0],n[0]);fillWord(panes[2],n[2])}});return fillWord(panes[1],w)};placePanes();return dir===undefined?fillAll():swap(view,fillAll,dir)}
// the choice changed: from a swipe, a hold on the page, or another riwayah
function readSync(){if(!READ.on||!SEL||READ.moving)return;const o=selAyah(),w=READ.near?.[1],d=Math.sign(o-READ.o||(wordy()&&w?SEL.w.i-w.i:0)),turned=READ.word!==wordy();READ.o=o;READ.word=wordy();if(!READ.word)READ.near=null;if(turned)swap($('rdBody'),()=>{$('rdTabs').scrollLeft=0;readName();return readAll()});else{readName();readAll(d||undefined)}readPlace();pump()}

// where the sheet stands
const readSize=()=>{READ.side=W>H&&W>=560;const w=READ.side?Math.min(440,W/2):W;rd.classList.toggle('side',READ.side);rd.style.width=w+'px';rd.style.height=(READ.side?H:H-10)+'px';return w},half=()=>Math.round(clamp(H*.52,250,520));
function readGoal(){if(READ.side){const w=readSize(),left=pageOf(book(),READ.o)%2===1&&spread;return left?0:W-w}return READ.full?H-10:Math.min(half(),H-10)}
const readPut=v=>{READ.x=v;const w=rd.offsetWidth;if(READ.side)rd.style.transform=`translateX(${v}px)`;else{rd.style.transform=`translateY(${H-v}px)`;view.style.marginBottom=Math.max(0,H-10-Math.max(v,READ.to||0))+'px'}};
function readPlace(v=0){readSize();const to=readGoal();READ.to=to;stopR();if(READ.side)view.style.marginBottom='';stopR=spring(READ.x,to,v,readPut,{k:230,c:30},()=>placePanes());setLow(READ.side?0:Math.min(half(),H-10))}
function setLow(to){stopLow();if(to>=READ.low){READ.low=to;return}stopLow=spring(READ.low,to,0,x=>{READ.low=x;place()},{k:230,c:30})}
function readOpen(){if(READ.on||!SEL)return;delete SEL.e;READ.on=true;READ.word=wordy();READ.near=null;READ.full=false;READ.o=selAyah();app.classList.add('reading');rd.classList.add('on');const w=readSize();READ.x=READ.side?(readGoal()===0?-w-8:W+8):0;readPut(READ.x);panes.forEach(p=>p.key='');readName();readPlace();seek=true;glow();textsReady().then(()=>{if(READ.on){readAll();pump()}}).catch(()=>{panes[1].innerHTML=`<p class="say">${t('fail1')} <button data-again>${t('again')}</button></p>`})}
function readClose(){if(!READ.on)return;READ.on=false;app.classList.remove('reading');stopR();const w=rd.offsetWidth;READ.to=0;stopR=spring(READ.x,READ.side?(READ.x<W/4?-w-8:W+8):-8,0,readPut,{k:230,c:30});setLow(lowBar())}
function readResize(){if(!READ.on)return;const was=READ.side;readSize();if(was!==READ.side){READ.x=0;view.style.marginBottom=''}READ.x=readGoal();readPlace();readPut(READ.x);placePanes();readTabs()}

// is there one more on that side?
const canGo=d=>wordy()?!!READ.near?.[1+d]:READ.o+d>=0&&READ.o+d<ayatOf(book()).all.length,ready4=()=>wordy()?!!READ.near?.[1]:!!bookT(S.text);
// the page follows, and turns when it must
function follow(n,a){FIND.on=false;READ.moving=true;if(n<S.page||n>=S.page+step())Math.abs(n-S.page)<=step()+1?turn(Math.sign(n-S.page)):go(n);seek=true;pick(a);READ.moving=false}
function wordStep(d){const w=READ.near?.[1+d],b=book();if(!w)return false;const old=READ.near[1],n=READ.near;d>0?panes.push(panes.shift()):panes.unshift(panes.pop());READ.o=w.o;
  realOf(b,w.o).then(l=>{if(READ.near===next)follow(l[w.i].n,{...startOf(b,w.o),w})});const next=READ.near=d>0?[old,w,null]:[null,w,old];SEL={...startOf(b,w.o),w};readName();
  nextWord(w,d).then(x=>{next[1+d]=x;if(READ.near===next&&wordy())fillWord(panes[1+d],x)});fillWord(panes[1],w);readPlace();pump();return true}
// the ayah after or before
function readStep(d){if(wordy())return wordStep(d);const b=book(),o=clamp(READ.o+d,0,ayatOf(b).all.length-1);if(o===READ.o)return false;follow(pageOf(b,o),startOf(b,o));
  READ.o=o;
  if(d>0){panes.push(panes.shift())}else panes.unshift(panes.pop());readName();readAll();readPlace();pump();return true}
// the arrow keys: the text slides across as if pushed by a finger
function readKey(d){if(ready4()&&readStep(d)){stopP();paneX-=d*view.clientWidth;placePanes();slideP(0,0)}else if(ready4()){stopP();slideP(0,d*700)}}
let drag=null;const slideP=(to,v,done)=>{stopP();stopP=spring(paneX,to,v,x=>{paneX=x;placePanes()},{k:300,c:31},done)};
view.onpointerdown=e=>{if(e.pointerType==='mouse'||!e.isPrimary)return;stopP();drag={id:e.pointerId,x:e.clientX,y:e.clientY,from:paneX,ax:'',v:0,lx:e.clientX,lt:performance.now()}};
view.onpointermove=e=>{const g=drag;if(!g||e.pointerId!==g.id)return;const dx=e.clientX-g.x,dy=e.clientY-g.y;if(!g.ax){if(Math.hypot(dx,dy)<9)return;if(Math.abs(dx)<=Math.abs(dy)||getSelection()?.toString()||!ready4()){drag=null;if(paneX)slideP(0,0);return}g.ax='x';view.setPointerCapture(g.id)}
  const n=performance.now();g.v=.5*g.v+.5*(e.clientX-g.lx)/Math.max(1,n-g.lt);g.lx=e.clientX;g.lt=n;let x=g.from+dx;const d=x>0?1:-1;paneX=!canGo(d)?x*.25:x;placePanes()};
view.onpointerup=view.onpointercancel=e=>{const g=drag;drag=null;if(!g)return;const w=view.clientWidth,v=clamp(g.v,-4,4)*1000;if(g.ax&&e.type==='pointerup'){const to=paneX+v*.16,d=Math.sign(to);if(Math.abs(to)>w*.3&&d===Math.sign(paneX)&&readStep(d)){paneX-=d*w;placePanes();slideP(0,v);return}}if(paneX)slideP(0,g.ax?v:0)};
// the top of the sheet: up for more room, down to close
{const e=rd.firstChild;let g=null;// on a button it is still a tap, until the finger moves
  const take=v=>{e.setPointerCapture(v.pointerId);stopR();READ.to=H-10;g={y:v.clientY,x:READ.x,v:0,ly:v.clientY,lt:performance.now(),m:0}};
  e.onpointerdown=v=>{if(READ.side)return;if(v.target.closest('button'))g={tap:true,y:v.clientY};else take(v)};
  e.onpointermove=v=>{if(!g)return;if(g.tap){if(!v.buttons)g=null;else if(Math.abs(v.clientY-g.y)>8)take(v);return}const n=performance.now();g.v=.5*g.v+.5*(g.ly-v.clientY)/Math.max(1,n-g.lt);g.ly=v.clientY;g.lt=n;g.m=Math.max(g.m,Math.abs(v.clientY-g.y));readPut(clamp(g.x+g.y-v.clientY,0,H-10))};
  e.onpointerup=e.onpointercancel=()=>{const q=g;g=null;if(!q||q.tap)return;const v=clamp(q.v,-4,4)*1000,to=READ.x+v*.16,h=half();if(q.m<6)READ.full=!READ.full;else if(to<h*.62)return leaveRead();else READ.full=to>(h+H)/2;readPlace(v)}}
// closing it also lets go of the ayah, unless it came from the search results
function leaveRead(){sheet('');if(!FIND.on)pick(null)}
rd.onclick=e=>{const k=e.target.closest('[data-wt]'),r=e.target.closest('[data-r]');if(k){if(k.dataset.wt!==wt){const d=WT.indexOf(k.dataset.wt)-WT.indexOf(wt);wt=k.dataset.wt;readTabs();const l=panes.map(p=>p.querySelector('.wc'));if(READ.near){const n=READ.near;fillWord(panes[0],n[0]);fillWord(panes[2],n[2]);swap(l[1]||view,()=>fillWord(panes[1],n[1]),d*(S.ar?-1:1))}}return}
  if(r){if(+r.dataset.r!==S.riw){S.riw=sel=+r.dataset.r;show();readAll()}return}
  const x=e.target.closest('[data-tx]'),n=e.target.closest('.fn');if(x&&x.dataset.tx!==S.text){const l=chosenT().map(b=>b.id),d=l.indexOf(x.dataset.tx)-l.indexOf(S.text);S.text=x.dataset.tx;save();readAll(Math.sign(d)*(S.ar?-1:1));pump()}
  else if(e.target.closest('[data-more]'))sheet('sTexts');else if(e.target.closest('[data-again]')){panes.forEach(p=>p.key='');textsReady().then(()=>{readAll();pump()}).catch(()=>{})}
  else if(n){const s=n.nextSibling,on=s.hidden;s.hidden=false;n.setAttribute('aria-expanded',on);const h=s.offsetHeight;if(calm.matches)s.hidden=!on;else{const a=s.animate([{height:0,opacity:0},{height:h+'px',opacity:1}],{duration:260,easing:GLIDE,direction:on?'normal':'reverse'});s.style.overflow='hidden';a.onfinish=()=>{s.hidden=!on;s.style.overflow=''}}}};
$('rdTo').onclick=()=>turnTo(wordy());$('rdKeep').onclick=keepAyah;$('rdShare').onclick=shareAyah;
$('ayRead').onclick=()=>sheet('sRead');
