// ---- words ----
// words.bin (mushaf/words.py) pairs every word of every mushaf with its word in Hafs, and says which riwayat draw it alike.
// SEL.w is the chosen word: {b,o,i} its place in the mushaf it was chosen in, {h,k} its Hafs ayah and place there, or h=-1.
// SEL.ay means the whole ayah is chosen, though a word is remembered.
let WD=null,wdWait=null;const wordsReady=()=>wdWait??=blocks('words.bin').then(async([b])=>{const d=JSON.parse(new TextDecoder().decode(await unz(b)));let n=0;d.at=d.count.map(c=>(n+=c)-c);return WD=d}).catch(e=>{wdWait=null;throw e});
setTimeout(()=>wordsReady().catch(()=>{}),2500);
const wordy=()=>!!SEL?.w&&!SEL.ay;
// The words of an ayah: not its number, nor the signs that stand between words (star of a quarter, sajdah)
const ALONE=new Set([264,87,528]),isWord=w=>!w.L.some((v,i)=>i%4===0&&isEnd(v))&&!(w.L.length===4&&ALONE.has(w.L[0])),REAL=new Map();
function realOf(b,o,print){const k=b+'.'+o+(ourHand(b)&&!print?'o':'');let p=REAL.get(k);if(!p){p=linesOf(b,o,o,print).then(l=>l.flatMap(l=>wordsOf(l).filter(isWord).map(w=>({...w,n:l.n,y:l.y})))).then(l=>l.map(w=>({...w,first:l.findIndex(x=>x.n===w.n)})));p.catch(()=>REAL.delete(k));REAL.set(k,p);if(REAL.size>240)REAL.delete(REAL.keys().next().value)}return p}
// the same words on a page as it stands on the screen: [{o,l,x0,x1,mark}]
function wordsOn(g){return g.p.wo??=ayatOn(g).list.flatMap(a=>a.parts.flatMap(([l,x1,x2])=>wordsOf({L:letters(g,l,x1,x2)}).map(w=>({o:a.o,l,x0:w.x0,x1:w.x1,mark:w.L.some((v,i)=>i%4===0&&isEnd(v)),real:isWord(w)}))))}
// the ayat around `o` that begin and end at the same places in this mushaf and in Hafs
function groupOf(b,o){const A=ayatOf(b).all,s=A[o].s;let a=o,z=o;while(a&&A[a-1].s===s&&A[a-1].v%1)a--;while(A[z].v%1&&A[z+1]?.s===s)z++;const from=A[a].n>1?A[a-1].v:0;hafsOf(b,o);return{o:Array.from({length:z-a+1},(_,i)=>a+i),h:Array.from({length:A[z].v-from},(_,i)=>HF[s]+from+i)}}
const sumOf=l=>l.reduce((n,x)=>n+x,0);
// a word of a mushaf -> its word in Hafs
async function hafsWord(b,o,i){await wordsReady();const g=groupOf(b,o);let at=i;for(const x of g.o){if(x===o)break;at+=(await realOf(b,x)).length}
  const list=WD.other[b]?.[g.h[0]];if(list)at=list.findIndex(l=>l.includes(at));else if(at>=sumOf(g.h.map(h=>WD.count[h])))at=-1;if(at<0)return{h:-1,k:0};for(const h of g.h){if(at<WD.count[h])return{h,k:at};at-=WD.count[h]}}
const surahOfHafs=h=>{let s=114;while(HF[s]>h)s--;return s};
// a word of Hafs -> its pieces in a mushaf: [{o,i,n,L,x0,x1,y}], empty when it is not there
async function wordIn(b,{h,k},print){if(h<0)return[];await wordsReady();if(!HF.length)hafsOf(b,0);const s=surahOfHafs(h),v=h-HF[s],A=ayatOf(b);let o=A.from[s];while(A.all[o].v<=v&&A.all[o+1]?.s===s)o++;const g=groupOf(b,o);let at=k;for(const x of g.h){if(x===h)break;at+=WD.count[x]}
  const all=(await Promise.all(g.o.map(async x=>(await realOf(b,x,print)).map((w,i)=>({...w,o:x,i}))))).flat(),list=WD.other[b]?.[g.h[0]];return(list?list[at]:[at]).map(i=>all[i]).filter(Boolean)}
const refOf=async(b,o,i)=>({b,o,i,...await hafsWord(b,o,i)});
// where the chosen word is in the mushaf on the screen
const hereW=async(b=book(),w=SEL.w)=>w.b===b?(await realOf(b,w.o)).map((x,i)=>({...x,o:w.o,i})).filter((x,i)=>i===w.i):wordIn(b,w);

// the word under a finger, or null on the number of an ayah
async function spotWord(x,y){const p=spotAt(x,y);if(!p)return null;const on=wordsOn(p.g).filter(w=>w.l===p.l),far=w=>p.px<w.x0?w.x0-p.px:p.px>w.x1?p.px-w.x1:0,w=on.reduce((a,b)=>!a||far(b)<far(a)?b:a,null);if(!w||w.mark||!w.real)return null;
  const b=p.g.book,j=wordsOn(p.g).filter(v=>v.o===w.o&&v.real).indexOf(w),all=await realOf(b,w.o),i=all.findIndex(v=>v.n===p.g.n)+j;return all[i]?.n===p.g.n?refOf(b,w.o,i):null}
const pickWord=w=>pick({...startOf(w.b,w.o),w});
// the word after or before, through the whole mushaf
async function nextWord({b,o,i},d){let l=await realOf(b,o);if(l[i+d])return refOf(b,o,i+d);for(o+=d;ayatOf(b).all[o];o+=d){l=await realOf(b,o);if(l.length)return refOf(b,o,d>0?0:l.length-1)}return null}

async function stepWord(d){const at=SEL,b=book(),here=(await hereW())[0];if(!here)return;const w=await nextWord({b,o:here.o,i:here.i},d);if(!w||SEL!==at)return;const n=(await realOf(b,w.o))[w.i].n;if(n<S.page||n>=S.page+step())go(n);seek=true;pickWord(w)}

// from the word to its ayah and back: by a tap on the chosen word, or by the button, whose arrows open or close
const wider=(e,word)=>{e.innerHTML=svg(word?'wide':'narrow');e.title=t(word?'toAyah':'toWord');e.setAttribute('aria-label',e.title)};
async function turnTo(ay){if(!SEL||wordy()===!ay)return;if(ay)return pick({...SEL,ay:true});const at=SEL,b=book();let w=SEL.w;if(w&&!(await hereW(b,w)).length)w=null;w??=await refOf(b,selAyah(),0);if(SEL===at&&book()===b)pick({...startOf(b,w.b===b?w.o:selAyah()),w})}

// ---- drawing a word: cut from the page, pause signs left out ----
function drawWord(c,ws,size,wide=1e9,middle){const L=[];let x=0;for(const w of ws){const d=x-w.x1;for(let i=0;i<w.L.length;i+=4)if(!PAUSE.has(w.L[i]))L.push(w.L[i],w.L[i+1]+d,w.L[i+2]-w.y,w.L[i+3]);x+=w.x0-w.x1-120}
  const e=[1e9,1e9,-1e9,-1e9];for(let i=0;i<L.length;i+=4){const h=shapes[L[i]],k=styles[L[i+3]][0]/2/h.u,b=bounds(h);e[0]=Math.min(e[0],L[i+1]+b[0]*k);e[2]=Math.max(e[2],L[i+1]+b[2]*k);e[1]=Math.min(e[1],L[i+2]-b[3]*k);e[3]=Math.max(e[3],L[i+2]-b[1]*k)}
  const box=[e[0]-40,Math.min(e[1]-40,-1150),e[2]+40,Math.max(e[3]+40,620)],s=Math.min(size/1770,wide/(box[2]-box[0])),q=Math.min(3,devicePixelRatio||1),w=(box[2]-box[0])*s,h=(box[3]-box[1])*s;c.width=Math.ceil(w*q);c.height=Math.ceil(h*q);c.style.width=w+'px';c.style.height=h+'px';paint(c.getContext('2d'),{box,L},s*q,0,0,S.theme)}

// ---- the word in the reading sheet ----
const WT=['means','irab','sarf','qiraat'];let wt='means';
const wordTabs=()=>WT.map(k=>`<button role="tab" data-wt="${k}">${t('w_'+k)}</button>`).join('')+'<i></i>';
// Riwayat named together, always in Arabic: an imam when all his narrators agree, and the known groups of imams.
// The mushafs hold two ways of Warsh, al-Azraq and al-Asbahani, named only where they part.
const IMAMS=[...new Set(RIWAYAT.map(r=>r.arFrom==='ورش'?'نافع':r.arFrom))],imamOf=i=>RIWAYAT[i].arFrom==='ورش'?'نافع':RIWAYAT[i].arFrom;
const GROUPS=[['الكوفيون',['عاصم','حمزة','الكسائي','خلف العاشر']],['المدنيان',['نافع','أبي جعفر']],['البصريان',['أبي عمرو','يعقوب']]];
const AR=i=>RIWAYAT[i].ar+(RIWAYAT[i].arFrom==='ورش'||RIWAYAT[i].ar==='خلف'||RIWAYAT.filter(r=>r.ar===RIWAYAT[i].ar).length>1?` عن ${RIWAYAT[i].arFrom}`:'');
function together(l){const has=new Set(l),of=m=>RIWAYAT.map((_,i)=>i).filter(i=>imamOf(i)===m),full=m=>of(m).every(i=>has.has(i)),out=[],done=new Set();
  for(const m of IMAMS){if(done.has(m))continue;const g=GROUPS.find(([,k])=>k.includes(m)&&k.every(full));if(g){g[1].forEach(k=>done.add(k));out.push(g[0])}else if(full(m))out.push(m.replace(/^أبي /,'أبو '));
    else{const mine=of(m).filter(i=>has.has(i)),w=RIWAYAT.findIndex(r=>r.ar==='ورش'),a=RIWAYAT.findIndex(r=>r.arFrom==='ورش');for(const i of mine)if(i===a&&has.has(w))continue;else out.push(i===w&&!has.has(a)?'الأزرق عن ورش':AR(i))}}
  return out.join('، ')}
// what the source says about the readings: lines of @readers/how, for stopping on the word and for joining it
const readHtml=(say,note)=>`<div class="tx" lang="ar" dir="rtl">`+(say?say.split('\n').flatMap(l=>l[0]==='#'?[`<h4>${escT(l.slice(1))}</h4>`]:l.split('@').filter(x=>x.trim()).map(x=>{const[who,...how]=x.split('/');return how.length?`<p><b>${escT(who.trim())}</b><br>${escT(how.join('/').trim())}</p>`:`<p>${escT(x)}</p>`})).join(''):`<p>${'لا خلاف بين القراء في هذا الموضع'}</p>`)+(note?`<h4>التوجيه</h4>${textHtml(note,{lang:'ar'})}`:'')+`<p class="by">${T.ar.from}</p></div>`;
async function wordHtml(w){const b=bookT('words');if(w.h<0)return`<p class="say">${t('w_none')}</p>`;const q=wt==='qiraat';
  if(!TX.length)await textsReady();if(!S.texts.includes('words'))return`<p class="say">${t('w_get')}</p>${rowT(bookT('words'))}`;
  const n=pieceAt(bookT('words'),w.h),c=await pieceT(bookT('words'),n),at=k=>c[k][w.h-bookT('words').pieces[n][0]][w.k];
  if(q)return readHtml(at(4),at(5));await wordsReady();const root=at(3);return(notHafs(w)?`<p class="hf">${t('w_hafs')}</p>`:'')+`<div class="tx" lang="ar" dir="rtl">${wt==='sarf'&&root?`<p class="root"><span>الجذر</span> <b>${escT(root)}</b></p>`:''}${textHtml(at(WT.indexOf(wt)),{lang:'ar'})}<p class="by">${T.ar.from}</p></div>`}
// the meaning, grammar and form are written for Hafs; true if the mushaf on the screen draws the word otherwise
const notHafs=w=>{const k=WD.kinds[WD.word[WD.at[w.h]+w.k]],c=k[WD.books.indexOf(book())];return c==='.'||c!==k[WD.books.indexOf(10)]};
// how the riwayat draw the word, one tile for each drawing; a tap opens that mushaf at this word
async function wordTiles(e,w){await wordsReady();if(w.h<0)return;const kind=WD.kinds[WD.word[WD.at[w.h]+w.k]],by=new Map(),none=[];R.forEach(([b],i)=>{const c=kind[WD.books.indexOf(b)];if(c==='.')none.push(i);else by.has(c)?by.get(c).push(i):by.set(c,[i])});
  if(by.size===1&&!none.length){e.innerHTML='<p class="say">تُرسم هكذا في جميع الروايات</p>';return}
  const mine=l=>l.some(i=>R[i][0]===w.b),sets=[...by.values()].sort((a,b)=>mine(b)-mine(a)||b.length-a.length),most=sets.reduce((a,b)=>b.length>a.length?b:a,[]);
  const tiles=await Promise.all(sets.map(async l=>{const i=l.find(i=>i===shown())??l.find(i=>R[i][0]===w.b)??l[0],x=document.createElement('button'),c=document.createElement('canvas'),p=document.createElement('span');x.className='tile'+(mine(l)?' on':'');x.dataset.r=i;p.textContent=l===most&&l.length>9?'باقي الروايات':together(l);x.append(c,p);const ws=await wordIn(R[i][0],w,true);if(ws.length)drawWord(c,ws,58,Math.min(300,view.clientWidth-64));return x}));
  e.replaceChildren(...tiles);if(none.length){const p=document.createElement('p');p.className='say';p.textContent='لا يقابلها موضع واحد في: '+together(none);e.append(p)}}
async function fillWord(p,w){const key=w?['w',w.b,w.o,w.i,wt,S.texts.includes('words'),S.ar,S.theme,shown(),view.clientWidth].join():'w-';if(p.key===key)return;const same=p.wkey&&w&&p.wkey===[w.b,w.o,w.i,S.theme].join();p.key=key;p.scrollTop=0;if(!w){p.wkey='';p.innerHTML='';return}
  if(!same){p.innerHTML='<div class="wd"><canvas></canvas></div><div class="wc"></div>';p.wkey=[w.b,w.o,w.i,S.theme].join();const l=await realOf(w.b,w.o);if(p.key!==key)return;drawWord(p.querySelector('canvas'),[l[w.i]],78,view.clientWidth-40)}
  const e=p.querySelector('.wc'),slow=setTimeout(()=>{if(p.key===key)e.innerHTML=`<p class="say in">${t('textWait')}</p>`},260);
  try{const tiles=document.createElement('div');tiles.className='tiles';tiles.dir='rtl';tiles.lang='ar';const[h]=await Promise.all([wordHtml(w).catch(()=>`<p class="say">${t('fail1')} <button data-again>${t('again')}</button></p>`),wt==='qiraat'?wordTiles(tiles,w):0]);if(p.key===key){e.innerHTML=h;if(wt==='qiraat'){e.prepend(tiles);}}}catch{if(p.key===key){e.innerHTML=`<p class="say">${t('fail1')} <button data-again>${t('again')}</button></p>`;p.key=''}}finally{clearTimeout(slow)}}
// the words on both sides, found ahead so that a swipe has something to show
async function around(w){const n=READ.near=[null,w,null];const[a,b]=await Promise.all([nextWord(w,-1),nextWord(w,1)]);if(READ.near===n){n[0]=a;n[2]=b;n.ok=true}return n}
