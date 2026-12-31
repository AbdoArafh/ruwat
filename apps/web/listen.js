// ---- listening ----
// shared/reciters.json lists the recordings of every riwayah, made by mushaf/reciters.py. They are played from where they
// are published. Nothing is downloaded until the reader asks. Some have a file for each ayah, others one for each surah,
// with the times of the ayat, or without. A recording may count the ayat otherwise than our mushaf, so it is followed by the
// place in the Hafs count, as everywhere in this app.
S.qari??={};S.hear??={each:1,what:'on',loops:1,rate:1,a:1,b:1};S.sounds??={};
let QARI=[],qariWait=null;
const TIMES=new Map(),GOT={},FULL={},qariReady=()=>qariWait??=json('reciters.json').then(async l=>{QARI=l;await surveyS()}).catch(e=>{qariWait=null;throw e});
const recT=id=>QARI.find(q=>q.id===+id),qName=q=>q[S.ar?'ar':'en'],qariOf=i=>QARI.filter(q=>q.r===i);
// the one the reader chose for this riwayah; before that, Al-Husary where he recorded it
const chosenQ=i=>{const l=qariOf(i);return l.find(q=>q.id===S.qari[i])||l.find(q=>q.id===(i===10?35:0)||i!==10&&q.files==='ayah'&&/الحصري/.test(q.ar))||l[0]};
const has=(q,s)=>!q.only||q.only.includes(s),timed=(q,s)=>q.files==='ayah'||q.still!==true&&!q.still?.includes(s);
const d3=n=>String(n).padStart(3,0),urlS=(q,s,n)=>new URL(q.url.replace('{s}',d3(s)).replace('{a}',n===undefined?'':d3(n)),location.href).href,timesUrl=q=>q.times?new URL(q.times,location.href).href:`https://api.quranpedia.net/v2/recitations/${q.id}/surahs`;
// the ayat of a surah as the recording counts them: [{n, v}], v where it ends
function unitsOf(q,s){if(!timed(q,s))return[{n:0,v:INDEX[s-1][2]}];const c=q.count||{},A=ayatOf(c[s]??c.all??R[q.r][0]),from=A.from[s],out=[];for(let o=from;A.all[o]?.s===s;o++)out.push(A.all[o]);
  return q.upto?.[s]?out.slice(0,q.upto[s]):out}
// some recordings are of a few surahs, or stop inside one
const canAt=(q,at)=>has(q,at.s)&&(!q.upto?.[at.s]||unitsOf(q,at.s).some(u=>u.v>at.v+1e-6));
const gone=(q,s,n)=>!!q.gone?.[s]?.includes(n);
// the file with the basmala before a surah
const openS=(q,s)=>s===1||s===9||q.files!=='ayah'?'':q.r===10?urlS(q,1,1):!q.bare?.includes(s)?urlS(q,s,0):gone(q,1,1)?'':urlS(q,1,1);
async function timesOf(q,s){let p=TIMES.get(q.id);if(!p){const u=timesUrl(q);p=(async()=>{const c=await boxS(),r=await c?.match(u)||await fetch(u);if(!r.ok)throw Error(u);const out={};for(const x of(await r.json()).data)out[x.surah]=x.ayahs.map(k=>({n:+k.key.split(':')[1],a:k.start_ms,b:k.end_ms})).sort((x,y)=>x.a-y.a);return out})();p.catch(()=>TIMES.delete(q.id));TIMES.set(q.id,p);if(TIMES.size>3)TIMES.delete(TIMES.keys().next().value)}return(await p)[s]||[]}

// ---- what is kept on the phone ----
const boxS=()=>self.caches?caches.open('sound').catch(()=>null):Promise.resolve(null),doneUrl=(q,s)=>new URL(`sound/${q.id}/${s}`,location.href).href;
async function surveyS(){const c=await self.caches?.open('sound-done').catch(()=>null);for(const q of QARI)GOT[q.id]=new Set();if(c)for(const r of await c.keys()){const m=new URL(r.url).pathname.match(/sound\/(\d+)\/(\d+)$/);if(m)GOT[m[1]]?.add(+m[2])}}
const surahsOf=q=>q.only||INDEX.map((_,i)=>i+1);
// sizes: measured for files by ayah, shared out by length for the others
let SHARES;const sizeS=(q,s)=>{if(q.kb)return q.kb[s-1]*1e3;SHARES??=QARI.find(x=>x.kb&&!x.only).kb;const l=surahsOf(q);return q.mb*1e6*SHARES[s-1]/l.reduce((n,i)=>n+SHARES[i-1],0)},sizeQ=q=>surahsOf(q).reduce((n,s)=>n+sizeS(q,s),0);
const big=n=>n<1e9?mb(n):(x=>S.ar?`${num(x).replace('.','٫')} ج.ب`:`${x} GB`)((n/1e9).toFixed(1)),about=q=>q.kb?'':t('about1')+' ';
const wants=q=>S.sounds[q.id]||[];
const filesOf=(q,s)=>q.files==='surah'?[urlS(q,s)]:[...new Set([openS(q,s),...unitsOf(q,s).filter(u=>!gone(q,s,u.n)).map(u=>urlS(q,s,u.n))])].filter(Boolean);
let pumpingS=null,stopS='';const PART={};
const jobS=()=>{for(const id in S.sounds){const q=recT(id);for(const s of S.sounds[id])if(q&&!GOT[id].has(s))return[q,s]}};
function pumpS(){if(pumpingS||!self.caches||!QARI.length)return;stopS='';pumpingS=(async()=>{for(let j;!stopS&&(j=jobS());){const[q,s]=j;try{const c=await boxS(),list=filesOf(q,s),k=q.id+'/'+s,wanted=()=>wants(q).includes(s);let n=0,bytes=0;PART[k]=0;
      const work=async()=>{while(list.length&&wanted()&&!stopS){const u=list.shift();if(!await c.match(u)){const r=await fetch(u);if(r.status===404&&q.files==='ayah')continue;if(!r.ok)throw Error(u);const all=+r.headers.get('content-length')||sizeS(q,s),read=r.body.getReader(),parts=[],type=r.headers.get('content-type')||'audio/mpeg';let l=0;for(let x;!(x=await read.read()).done;){if(!wanted()){read.cancel();return}parts.push(x.value);l+=x.value.length;if(q.files==='surah'){PART[k]=Math.min(.99,l/all);showS()}}
            if(!l||r.headers.get('content-length')&&l<all)throw Error(u);bytes+=l;try{await c.put(u,new Response(new Blob(parts,{type})))}catch{stopS='offFull';return}}
          if(q.files==='ayah'){PART[k]=++n/(n+list.length);showS()}}};
      if(q.files==='surah'&&timed(q,s)&&!await c.match(timesUrl(q))){const r=await fetch(timesUrl(q));if(r.ok)await c.put(timesUrl(q),r)}
      await Promise.all(q.files==='surah'?[work()]:[work(),work(),work(),work()]);if(stopS)break;
      if(!wanted()){await wipeS(q,s);continue}
      await(await caches.open('sound-done')).put(doneUrl(q,s),new Response(String(bytes)));GOT[q.id].add(s);showS();if(!panel()&&!jobS())toast(t('soundDone'))}catch{stopS=stopS||(navigator.onLine?'soundFail':'offStop')}}})().finally(()=>{pumpingS=null;showS()})}
async function wipeS(q,s){const c=await boxS(),d=await caches.open('sound-done').catch(()=>null);GOT[q.id].delete(s);delete PART[q.id+'/'+s];await d?.delete(doneUrl(q,s));const keep=new Set(GOT[q.id].size?[...GOT[q.id]].flatMap(i=>filesOf(q,i)):[]);await Promise.all(filesOf(q,s).filter(u=>!keep.has(u)).map(u=>c?.delete(u)));if(!wants(q).length)await c?.delete(timesUrl(q))}
function takeS(q,l){S.sounds[q.id]=[...new Set([...wants(q),...l])];save();protect();stopS='';pumpS();showS()}
async function dropS(q,l){S.sounds[q.id]=wants(q).filter(s=>!l.includes(s));if(!S.sounds[q.id].length)delete S.sounds[q.id];save();showS();for(const s of l)await wipeS(q,s);showS()}
{const again=()=>{if(Object.keys(S.sounds).length&&document.visibilityState==='visible')qariReady().then(pumpS).catch(()=>{})};addEventListener('online',again);document.addEventListener('visibilitychange',again);setTimeout(again,4000)}

// ---- the player ----
// at: the surah, and the place of the ayah in the list of the recording. from and to: the part to stay in.
const HEAR={on:false,q:null,s:0,i:0,units:[],segs:null,done:0,round:0,from:null,to:null,run:0,busy:false,bare:false},el=[new Audio,new Audio];let on_=0,blobUrl=['',''],ready_=['',''];
el.forEach(a=>{a.preload='auto'});const mine=()=>el[on_];
// a phone lets a page play sound only after a tap, so both players are woken by it
const SILENT='data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQAAAAA=';let woken=false;const wake=()=>{if(woken)return;woken=true;el.forEach(a=>{a.src=SILENT;a.play().catch(()=>{})})};
async function loadS(k,u){if(ready_[k]===u)return;ready_[k]=u;let src=u;try{const c=await boxS(),r=GOT[HEAR.q.id]?.size?await c?.match(u):null;if(r)src=URL.createObjectURL(await r.blob())}catch{}if(ready_[k]!==u){if(src!==u)URL.revokeObjectURL(src);return}if(blobUrl[k])URL.revokeObjectURL(blobUrl[k]);blobUrl[k]=src!==u?src:'';el[k].src=src;el[k].load()}
const placeOf=(s,v)=>s*1000+v,unit=()=>HEAR.units[HEAR.i],before=i=>i?HEAR.units[i-1].v:0;
// our ayah that is being read
const hearO=()=>{const u=unit();if(!HEAR.on||!u||!u.n)return -1;const A=ayatOf(book()),v=before(HEAR.i);let o=A.from[HEAR.s];while(A.all[o].v<=v&&A.all[o+1]?.s===HEAR.s)o++;return o};
const atO=o=>{const a=ayatOf(book()).all[o];return{s:a.s,v:a.n===1?0:startOf(book(),o).v}};
// the part to stay in, from the settings and the ayah where it starts
function stretch(at){const h=S.hear,A=ayatOf(book()),all=A.all;if(h.what==='on')return[null,null];let o=A.from[at.s],z;while(all[o].v<=at.v&&all[o+1]?.s===at.s)o++;
  if(h.what==='page'){const n=pageOf(book(),o);z=(A.first[n+1]??all.length)-1;o=A.first[n]}else{const f=A.from[at.s],m=INDEX[at.s]?A.from[at.s+1]-f:all.length-f;if(h.what==='part'){o=f+Math.min(h.a,m)-1;z=f+clamp(h.b,Math.min(h.a,m),m)-1}else{o=f;z=f+m-1}}
  return[atO(o),{s:all[z].s,v:all[z].v}]}
// starts at a place: a surah, and what lies before it in the Hafs count
async function hear(at,{part=true,play=true}={}){wake();const run=++HEAR.run;HEAR.busy=true;HEAR.go=play;await qariReady().catch(()=>{});if(run!==HEAR.run)return;if(!QARI.length){HEAR.busy=false;return toast(t('fail1'))}
  const q=chosenQ(S.riw);HEAR.q=q;HEAR.riw=S.riw;if(part){[HEAR.from,HEAR.to]=stretch(at);HEAR.round=0;if(HEAR.from&&S.hear.what==='part')at=HEAR.from}
  if(!canAt(q,at)){HEAR.busy=false;hearStop();if(!part||!qariOf(S.riw).some(q=>canAt(q,at)))return toast(t('noSurah'));WANT=at;return sheet('sQari')}
  const units=unitsOf(q,at.s);let i=units.findIndex(u=>u.v>at.v+1e-6);i=Math.max(0,i);HEAR.done=0;if(part&&at.v&&!timed(q,at.s))toast(t('noTimes'));await play_(run,at.s,units,i,at.v===0,play)}
async function play_(run,s,units,i,opening,play=true){const q=HEAR.q,old=mine();while(gone(q,s,units[i]?.n)&&i<units.length-1)i++;Object.assign(HEAR,{s,units,i,go:play,busy:true,passed:false,bare:false});hearOn(true);
  let segs=null;if(q.files==='surah'&&timed(q,s))try{segs=await timesOf(q,s)}catch{segs=[]}if(run!==HEAR.run)return;HEAR.segs=segs;
  const first=opening&&openS(q,s),u=q.files==='ayah'?first||urlS(q,s,units[i].n):urlS(q,s);HEAR.bare=!!first;
  if(q.files==='ayah'){const k=ready_[1-on_]===u?1-on_:on_;if(k!==on_){old.pause();on_=k}else if(ready_[k]===u)el[k].currentTime=0}else old.pause();
  await loadS(on_,u);if(run!==HEAR.run)return;const a=mine();
  if(segs?.length&&!(i===0&&opening)){const g=segs.find(g=>g.n===units[i].n);if(g)await seekTo(a,g.a/1000)}else if(q.files==='surah')a.currentTime=0;if(run!==HEAR.run)return;
  a.playbackRate=a.defaultPlaybackRate=S.hear.rate;HEAR.busy=false;if(play)a.play().catch(e=>{if(e.name==='NotAllowedError')bar()});bar();keepUp(true);next_()}
const seekTo=(a,x)=>new Promise(ok=>{const go=()=>{a.currentTime=x;ok()};a.readyState>0?go():(a.addEventListener('loadedmetadata',go,{once:true}),a.addEventListener('error',ok,{once:true}))});
// the file after this one is made ready while this one plays
function next_(){const q=HEAR.q;if(q.files!=='ayah')return;const u=HEAR.bare?urlS(q,HEAR.s,unit().n):(n=>n&&(n.opening&&openS(q,n.s)||urlS(q,n.s,n.units[n.i].n)))(after());if(u&&u!==ready_[on_])loadS(1-on_,u)}
// what comes after this ayah in the mushaf
function after(){const q=HEAR.q;let i=HEAR.i+1,s=HEAR.s;while(i<HEAR.units.length&&gone(q,s,HEAR.units[i].n))i++;if(i<HEAR.units.length)return{s,units:HEAR.units,i};do s++;while(s<115&&!has(q,s));return s<115?{s,units:unitsOf(q,s),i:0,opening:true}:null}
// an ayah is over: once more, on to the next, back to the start of the part, or stop
function decide(){const h=S.hear;if(h.each===0||HEAR.done+1<h.each){HEAR.done++;return'again'}HEAR.done=0;const n=after(),to=HEAR.to;
  if(to&&(placeOf(HEAR.s,unit().v)>=placeOf(to.s,to.v)-1e-6||!n)){if(h.loops===0||HEAR.round+1<h.loops){HEAR.round++;return'loop'}return null}return n}
async function obey(d){const run=++HEAR.run;if(!d)return hearStop();if(d==='again')return play_(run,HEAR.s,HEAR.units,HEAR.i,false);if(d==='loop')return hear(HEAR.from,{part:false});await play_(run,d.s,d.units,d.i,d.opening)}
el.forEach((a,k)=>{a.onended=()=>{if(k!==on_||!HEAR.on||a.src.startsWith('data:'))return;if(HEAR.bare){const run=++HEAR.run;return play_(run,HEAR.s,HEAR.units,HEAR.i,false)}
    if(HEAR.passed){HEAR.passed=false;const n=after();return obey(n&&n.s===HEAR.s?(HEAR.i=HEAR.units.length-1,after()):n)}obey(decide())};
  a.onplay=a.onpause=()=>{if(k===on_)bar()};a.onwaiting=()=>k===on_&&$('hear').classList.add('wait');a.onplaying=()=>k===on_&&$('hear').classList.remove('wait');
  a.onerror=()=>{if(!a.getAttribute('src')||a.src.startsWith('data:'))return;ready_[k]='';if(k!==on_||!HEAR.on)return;const run=HEAR.run;
    fetch(urlNow(),{method:'HEAD'}).then(r=>{if(run!==HEAR.run)return;if(r.status===404&&HEAR.bare)return play_(++HEAR.run,HEAR.s,HEAR.units,HEAR.i,false);if(r.status===404&&HEAR.q.files==='ayah')return obey(after());throw 0}).catch(()=>{if(run===HEAR.run){toast(t('fail1'));bar()}})}});
const urlNow=()=>HEAR.q.files==='surah'?urlS(HEAR.q,HEAR.s):HEAR.bare?openS(HEAR.q,HEAR.s):urlS(HEAR.q,HEAR.s,unit().n);
// a file of a whole surah is followed by the times. A reciter may go back and say an ayah again, so an ayah is over after its last time
function watchS(){const g=HEAR.segs,a=mine();if(!HEAR.on||HEAR.busy||!g?.length||a.paused||a.seeking)return;const x=a.currentTime*1000,u=unit(),last=g.findLast(q=>q.n===u.n);
  if(last&&!HEAR.passed&&x>=last.b-30){const d=decide();if(d&&d.s===HEAR.s&&d.i===HEAR.i+1||d&&typeof d==='object'&&d.s!==HEAR.s)HEAR.passed=true;else return obey(d)}
  const j=g.findLast(q=>q.a<=x+20);if(j&&j.n!==u.n){const i=HEAR.units.findIndex(q=>q.n===j.n);if(i>=0&&(HEAR.passed||i<HEAR.i||last&&x<last.a)){HEAR.i=i;HEAR.passed=false;bar();keepUp(true)}}}
setInterval(watchS,60);el.forEach(a=>a.addEventListener('timeupdate',watchS));
function hearStop(){HEAR.run++;el.forEach(a=>a.pause());HEAR.on=false;hearOn(false);if(SEL?.play)pick(null);if('mediaSession'in navigator)navigator.mediaSession.playbackState='none'}
// nothing plays until the reader presses play, and the first time in each riwayah they choose a reciter before that
let WANT=null;const begin=at=>{if(S.qari[S.riw])return hear(at);WANT=at;sheet('sQari')};
const toggle=()=>{const a=mine();if(!HEAR.on)return begin(hereS());wake();if(!a.paused)a.pause();else if(ready_[on_])a.play().catch(()=>{});else play_(++HEAR.run,HEAR.s,HEAR.units,HEAR.i,false)};
function skip(d){if(!HEAR.on)return;HEAR.done=0;let n;if(d>0)n=after();else{let i=HEAR.i-1;while(i>0&&gone(HEAR.q,HEAR.s,HEAR.units[i].n))i--;if(i>=0)n={s:HEAR.s,units:HEAR.units,i};else{let s=HEAR.s-1;while(s>0&&!has(HEAR.q,s))s--;if(s){const u=unitsOf(HEAR.q,s);n={s,units:u,i:u.length-1}}}}
  if(!n)return;if(HEAR.to&&(placeOf(n.s,n.units[n.i].v)>placeOf(HEAR.to.s,HEAR.to.v)+1e-6||placeOf(n.s,n.i?n.units[n.i-1].v:0)<placeOf(HEAR.from.s,HEAR.from.v)-1e-6))HEAR.from=HEAR.to=null;play_(++HEAR.run,n.s,n.units,n.i,!!n.opening,HEAR.busy?HEAR.go:!mine().paused)}
// where to start: the chosen ayah, or the first of the page
const hereS=()=>atO(SEL?selAyah():ayatOf(book()).first[S.page]);
// the page follows the voice, unless the reader has gone to another page or chosen an ayah
const inSight=o=>{const n=pageOf(book(),o);return n>=S.page&&n<S.page+step()};
let wasO=-1;function keepUp(moved){const o=hearO();if(!HEAR.on||o<0||mode||FIND.on||SEL&&!SEL.play){wasO=o;return}const was=wasO;wasO=o;const pn=panel();if(pn&&!READ.on)return;
  if(!inSight(o)){if(!moved||was<0||!inSight(was)||P.size){if(SEL?.play)pick(null);return}const n=pageOf(book(),o),m=READ.moving;READ.moving=true;if(Math.abs(n-S.page)<=step()+1&&n!==S.page)turn(Math.sign(n-S.page));if(!inSight(o))go(n);READ.moving=m}
  if(SEL?.play&&selAyah()===o)return;seek=true;pick({...startOf(book(),o),play:true})}
// another riwayah: the voice stops. Its chosen reciter waits at the same ayah for the reader to press play
let riwT;function hearRiw(){if(!HEAR.on||mode)return;clearTimeout(riwT);if(S.riw===HEAR.riw)return setTimeout(keepUp);mine().pause();riwT=setTimeout(()=>{if(!HEAR.on||S.riw===HEAR.riw||mode)return;if(!S.qari[S.riw])return hearStop();hear({s:HEAR.s,v:before(HEAR.i)},{part:false,play:false})},500)}

// ---- the bar of the player ----
$('hear').innerHTML=`<button class="ic" id="hPlay"></button><button id="hName"><b></b><small></small></button><button class="ic" id="hPrev">${svg('skipB')}</button><button class="ic" id="hNext">${svg('skipF')}</button><button class="ic" id="hStop">${svg('x')}</button>`;
const lowBar=()=>HEAR.on?short?60:76:0;
function hearOn(v){HEAR.on=v;app.classList.toggle('hearing',v);if(!READ.on)setLow(lowBar());bar()}
function bar(){const a=mine(),run=HEAR.on&&(HEAR.busy?HEAR.go:!a.paused);for(const k of['hPlay','bPlay']){$(k).innerHTML=svg(run?'pause':'play');$(k).setAttribute('aria-label',t(run?'pause':'listen'))}
  if(!HEAR.on||!HEAR.q)return;const o=hearO(),name=o<0?INDEX[HEAR.s-1][S.ar?0:1]:nameHear(o);$('hName').firstChild.innerHTML=name;$('hName').lastChild.textContent=qName(HEAR.q);
  if('mediaSession'in navigator){const m=navigator.mediaSession,title=$('hName').firstChild.textContent;if(m.metadata?.title!==title||m.metadata?.artist!==qName(HEAR.q))m.metadata=new MediaMetadata({title,artist:qName(HEAR.q),album:who(S.riw).join(' '),artwork:[{src:'icon-512.png',sizes:'512x512',type:'image/png'}]});m.playbackState=run?'playing':'paused'}}
const nameHear=o=>span(book(),o,o);
if('mediaSession'in navigator)for(const[k,f]of[['play',toggle],['pause',toggle],['previoustrack',()=>skip(-1)],['nexttrack',()=>skip(1)],['stop',hearStop]])try{navigator.mediaSession.setActionHandler(k,f)}catch{}
$('hPlay').onclick=toggle;$('bPlay').onclick=()=>{app.classList.remove('ctl');toggle()};$('hPrev').onclick=()=>skip(-1);$('hNext').onclick=()=>skip(1);$('hStop').onclick=hearStop;// the name brings back the page that is being read, and opens the screen when it is already there
$('hName').onclick=()=>{const o=hearO();if(o<0||inSight(o))return sheet('sHear');go(pageOf(book(),o));keepUp()};
$('ayPlay').onclick=()=>{const at=hereS();pick(null);wasO=-1;begin(at)};

// ---- its screens: how to listen, the reciters, and what one of them has ----
const pills=(k,l)=>`<div class="pills" role="radiogroup" aria-label="${t('h_'+k)}">${l.map(([v,n])=>`<button role="radio" data-h="${k}" data-v="${v}" aria-checked="${String(S.hear[k])===String(v)}">${n}</button>`).join('')}</div>`,times=[1,2,3,5,10,0].map(n=>[n,n?loc(n):'∞']);
// recordings that would look the same in the list are numbered
const sameQ=q=>q.same??=(()=>{const l=QARI.filter(x=>['r','ar','style','way'].every(k=>x[k]===q[k])&&(x.still===true)===(q.still===true)&&x.only?.length===q.only?.length);return l.length>1?l.indexOf(q)+1:0})();
const styleQ=q=>[q.style==='murattal'?'':t('st_'+q.style),q.way||'',q.still===true?t('st_still'):'',sameQ(q)?`${t('take')} ${loc(sameQ(q))}`:'',q.only?`${loc(q.only.length)} ${t('surahsN')}`:''].filter(Boolean).join(S.ar?'، ':', ');
const partRow=()=>{const s=HEAR.on?HEAR.s:hereS().s,A=ayatOf(book()),n=(A.from[s+1]??A.all.length)-A.from[s],o=(k,from)=>`<label><span>${t('h_'+k)}</span><i><select data-p="${k}">${Array.from({length:n},(_,i)=>`<option value="${i+1}" ${Math.min(S.hear[k],n)===i+1?'selected':''} ${i+1<from?'disabled':''}>${loc(i+1)}</option>`).join('')}</select>${svg('down')}</i></label>`;return`<div class="part"><b>${INDEX[s-1][S.ar?0:1]}</b>${o('a',1)}${o('b',S.hear.a)}</div>`};
function hearSheet(){$('sHear').innerHTML=head('listen')+'<div class="body"></div>';qariReady().then(hearBody).catch(()=>{$('sHear').lastChild.innerHTML=`<p class="say">${t('fail1')}</p>`})}
function hearBody(){const q=chosenQ(S.riw),h=S.hear;$('sHear').lastChild.innerHTML=`<button class="set go" data-go="sQari"><p>${qName(q)}<small>${[t('reciter')+' '+who(S.riw).join(' '),styleQ(q)].filter(Boolean).join(S.ar?'، ':', ')}</small></p>${svg('down')}</button><button class="set go" data-go="sGet"><p>${t('soundGet')}<small>${GOT[q.id].size?`${loc(GOT[q.id].size)} ${t('of')} ${loc(surahsOf(q).length)}`:t('soundGetS')}</small></p>${svg('down')}</button>
  <h3 class="grp">${t('h_what')}</h3>${pills('what',['on','page','surah','part'].map(k=>[k,t('w_'+k)]))}${h.what==='part'?partRow():''}${h.what==='on'?'':`<h3 class="grp">${t('h_loops')}</h3>${pills('loops',times)}`}<h3 class="grp">${t('h_each')}</h3>${pills('each',times)}<h3 class="grp">${t('h_rate')}</h3>${pills('rate',[.75,1,1.25,1.5].map(n=>[n,(S.ar?num(n).replace('.','٫'):n)+'×']))}<p class="say">${t('soundFrom')}</p>`}
$('sHear').onclick=e=>{const g=e.target.closest('[data-go]'),b=e.target.closest('[data-h]');if(g){GETQ=chosenQ(S.riw);return sheet(g.dataset.go,true)}if(!b)return;const k=b.dataset.h,v=b.dataset.v;S.hear[k]=k==='what'?v:+v;save();
  if(k==='rate')el.forEach(a=>a.playbackRate=a.defaultPlaybackRate=S.hear.rate);if(k==='what'&&v==='part'){const o=HEAR.on&&hearO()>=0?hearO():SEL?selAyah():ayatOf(book()).first[S.page],a=ayatOf(book()).all[o];S.hear.a=S.hear.b=a.n;save()}if(k==='what')newPart();const y=$('sHear').lastChild.scrollTop;hearBody();$('sHear').lastChild.scrollTop=y;$('sHear').querySelector(`[data-h=${k}][data-v="${v}"]`)?.focus({preventScroll:true})};
$('sHear').onchange=e=>{const k=e.target.dataset.p;if(!k)return;S.hear[k]=+e.target.value;if(S.hear.b<S.hear.a)S.hear.b=S.hear.a;save();newPart();hearBody()};
// a new part while listening: go on if the voice is inside it, else start it
function newPart(){if(!HEAR.on)return;[HEAR.from,HEAR.to]=stretch({s:HEAR.s,v:before(HEAR.i)});HEAR.round=0;const u=unit(),x=placeOf(HEAR.s,u.v);if(HEAR.from&&(x<=placeOf(HEAR.from.s,HEAR.from.v)||placeOf(HEAR.s,before(HEAR.i))>=placeOf(HEAR.to.s,HEAR.to.v)))hear(HEAR.from,{part:false,play:!mine().paused})}
// the place a reciter is being chosen for: the one just asked for, or the one playing
const forAt=()=>!from?WANT:HEAR.on?{s:HEAR.s,v:before(HEAR.i)}:null;
const rowQ=(q,at)=>{const on=chosenQ(S.riw)===q,no=at&&!canAt(q,at),n=GOT[q.id].size;return`<div class="set tb qr${on?' on':''}${no?' not':''}" data-r1="${q.id}"><button data-q="${q.id}" aria-pressed="${on}"><p>${qName(q)}<small>${no?t('notHere'):[styleQ(q),n?`${loc(n)} ${t('of')} ${loc(surahsOf(q).length)} ${t('onDevice')}`:about(q)+big(sizeQ(q))].filter(Boolean).join(S.ar?'، ':', ')}</small></p>${on?svg('check'):''}</button><button class="ic" data-dl="${q.id}" aria-label="${t('soundGet')}: ${qName(q)}">${svg('get')}</button><i style="transform:scaleX(${shareG(q)})"></i></div>`};
function qariSheet(){if(!QARI.length){$('sQari').innerHTML=head('reciters')+'<div class="body"></div>';qariReady().then(()=>$('sQari').classList.contains('on')&&qariSheet()).catch(()=>{$('sQari').lastChild.innerHTML=`<p class="say">${t('fail1')}</p>`});return}const l=qariOf(S.riw);$('sQari').innerHTML=head('reciters')+`${l.length>20?`<div class="fld mini">${svg('find')}<input id="qq" type="search" autocomplete="off" placeholder="${t('findQ')}" aria-label="${t('findQ')}"></div>`:''}<div class="body"></div>`;$('sQari').querySelector('h2').innerHTML=`${t('reciters')} <small>${who(S.riw).join(' ')}</small>`;listQ();$('qq')?.addEventListener('input',listQ)}
function listQ(){const w=plain($('qq')?.value||'').trim(),l=qariOf(S.riw).filter(q=>!w||plain(q.ar).includes(w)||plain(q.en).includes(w));if(!w){const i=l.indexOf(chosenQ(S.riw));l.unshift(...l.splice(i,1))}const at=forAt(),can=q=>!at||canAt(q,at);l.sort((a,b)=>can(b)-can(a));$('sQari').lastChild.innerHTML=(!w&&S.qari[S.riw]&&!can(chosenQ(S.riw))?`<p class="say">${t('noSurah')}</p>`:'')+l.map(q=>rowQ(q,at)).join('')||`<p class="say">${t('nothing')}</p>`}
$('sQari').onclick=e=>{const q=e.target.closest('[data-q]'),d=e.target.closest('[data-dl]');if(d){GETQ=recT(d.dataset.dl);return sheet('sGet',true)}if(!q)return;const to=forAt();if(to&&!canAt(recT(q.dataset.q),to))return toast(t('noSurah'));S.qari[S.riw]=+q.dataset.q;save();const at=HEAR.on?{s:HEAR.s,v:before(HEAR.i)}:null,first=!from&&WANT;WANT=null;sheet(from);if(at)hear(at,{part:false,play:false});else if(first)hear(first,{play:false})};
let GETQ=null;const rowG=(q,s)=>{const want=wants(q).includes(s),full=GOT[q.id].has(s),k=PART[q.id+'/'+s]||0,name=INDEX[s-1][S.ar?0:1],say=full?t('onDevice'):want?(stopS?t(stopS):pumpingS&&PART[q.id+'/'+s]!==undefined?`${t('offRun1')} ${loc(Math.floor(k*100))}%`:t('soundWait')):about(q)+big(sizeS(q,s));
  return`<div class="set tb sg" data-g1="${s}"><p>${loc(s)}${S.ar?'،':','} ${name}<small class="st">${say}</small></p><button class="ic" data-${want?'no':'yes'}="${s}" aria-label="${t(want?'delete':'offGet')} ${name}">${svg(full?'trash':want?'x':'get')}</button><i style="transform:scaleX(${want&&!full?k:0})"></i></div>`};
// how much of what was asked for is here, by size; 0 when nothing is on its way
const shareG=q=>{const l=wants(q);if(l.every(s=>GOT[q.id].has(s)))return 0;return l.reduce((n,s)=>n+sizeS(q,s)*(GOT[q.id].has(s)?1:PART[q.id+'/'+s]||0),0)/l.reduce((n,s)=>n+sizeS(q,s),0)};
const topG=q=>{const all=surahsOf(q),n=GOT[q.id].size,left=all.filter(s=>!wants(q).includes(s)),size=left.reduce((a,s)=>a+sizeS(q,s),0),k=shareG(q);return`<div class="set tb tb1" id="gAll"><p>${t(all.length<114?'allSurahs':'wholeQuran')}<small>${n===all.length?t('onDevice'):left.length<all.length?`${loc(n)} ${t('of')} ${loc(all.length)}${k?`${S.ar?'،':','} ${loc(Math.floor(k*100))}%`:''}`:about(q)+big(size)}</small></p>${left.length?`<button class="ic" id="gYes" aria-label="${t('allGet')}">${svg('get')}</button>`:''}${left.length<all.length?`<button class="ic" id="gNo" aria-label="${t('allDrop')}">${svg('trash')}</button>`:''}<i style="transform:scaleX(${k})"></i></div>`};
function getSheet(){const q=GETQ??=chosenQ(S.riw);$('sGet').innerHTML=head('soundGet')+`<div class="body">${topG(q)}${surahsOf(q).map(s=>rowG(q,s)).join('')}</div>`;$('sGet').querySelector('h2').innerHTML=`${qName(q)} <small>${who(q.r).join(' ')}</small>`;pumpS()}
let drawS=0;function showS(){if(drawS)return;drawS=requestAnimationFrame(()=>{drawS=0;document.querySelectorAll('#sQari.on [data-r1]').forEach(e=>e.lastChild.style.transform=`scaleX(${shareG(recT(e.dataset.r1))})`);if(!$('sGet').classList.contains('on')||!GETQ)return;const q=GETQ,a=topG(q),e=$('gAll');if(e&&e.was!==a){e.outerHTML=a;$('gAll').was=a}document.querySelectorAll('#sGet [data-g1]').forEach(e=>{const h=rowG(q,+e.dataset.g1);if(e.was!==h){if(e.was===undefined&&!wants(q).includes(+e.dataset.g1)&&!e.querySelector('[data-no]')){e.was=h;return}const n=document.createElement('div');n.innerHTML=h;n.firstChild.was=h;e.replaceWith(n.firstChild)}})})}
$('sGet').onclick=e=>{const y=e.target.closest('[data-yes]'),n=e.target.closest('[data-no]'),q=GETQ;if(y)return takeS(q,[+y.dataset.yes]);if(n)return dropS(q,[+n.dataset.no]);
  if(e.target.closest('#gYes')){const l=surahsOf(q).filter(s=>!wants(q).includes(s)),size=l.reduce((a,s)=>a+sizeS(q,s),0);(navigator.storage?.estimate?.()||Promise.resolve({})).catch(()=>({})).then(({quota,usage})=>{const room=quota?quota-usage:1/0;askBox(qName(q),room<size?t('soundFull').replace('#',big(size)).replace('#',big(room)):t('askSound').replace('#',loc(l.length)).replace('#',about(q)+big(size)),t(room<size?'ok':'cancel'),room<size?'':t('offGet'),()=>takeS(q,l))})}
  else if(e.target.closest('#gNo'))askBox(qName(q),t('askDrop'),t('cancel'),t('delete'),()=>dropS(q,[...wants(q)]))};
