// ---- search ----
// build.py puts this file inside app.js. The index holds bare letters (see mushaf/search_index.py);
// every result is drawn from the mushaf pages.
const FIND={q:'',place:'',scope:'',differs:'',withW:'',without:'',tab:0,hits:[],at:-1,shown:0};
let IX=null;
const LET='ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىي';
function indexed(){return IX??=(async()=>{
  const d=JSON.parse(new TextDecoder().decode(await unz((await blocks('search.bin'))[0]))),every=[],mushaf=[],ayah=[],surahAt=[];
  for(const s of d.ayat){surahAt.push(every.length);for(const a of s){ayah.push(every.length);for(const w of a.split(' ')){const[e,m]=w.split('/');every.push(e);mushaf.push(m||e)}}}
  surahAt.push(every.length);const own={};for(const k in d.others)own[k]=new Map(d.others[k].map(([at,n,w])=>[at,[n,w]]));
  return{every,mushaf,ayah,surahAt,own,texts:{},ends:{},inner:d.inner}})()}

// How closely letters must agree. 0: as typed. 1: hamza does not matter. 2: the last try, only when nothing else is found.
const LEVEL=[w=>w,w=>w.replace(/[أإآ]/g,'ا').replace(/ؤ/g,'و').replace(/ئ/g,'ي').replace(/ء/g,''),
  w=>w.replace(/[اأإآءؤئ]/g,'').replace(/ى/g,'ي').replace(/ة/g,'ه').replace(/([وي])\1+/g,'$1')];
const alike=w=>S.alike?w.replace(/ى/g,'ي').replace(/ة/g,'ه'):w;
// the whole text of a riwayah as one string, surahs apart, and where each word begins in it; `h` is the matching word in Hafs
// With `near`, only the surroundings of words that differ from that riwayah, which is all that matters there and much faster.
function text(name,level,form,near){const k=[name,level,form,!!S.alike,near].join();return IX2.texts[k]??=(()=>{const src=form?IX2.mushaf:IX2.every,own=IX2.own[name],f=w=>alike(LEVEL[level](w)),parts=[],at=[],h=[];let n=0;const put=(w,i)=>{at.push(n);h.push(i);w=f(w)+' ';parts.push(w);n+=w.length};
  const runs=[];if(near){let last=null;for(const w of differing(near,name)){const s=wordAt(IX2.surahAt,w),a=Math.max(IX2.surahAt[s],w-20),b=Math.min(IX2.surahAt[s+1],w+21);if(last&&a<=last[1]&&IX2.surahAt[s]<last[1])last[1]=Math.max(last[1],b);else runs.push(last=[a,b])}}else for(let s=0;s<114;s++)runs.push([IX2.surahAt[s],IX2.surahAt[s+1]]);
  for(const[from,to]of runs){parts.push('\n ');n+=2;for(let i=from;i<to;i++){const o=own?.get(i);if(o){for(const w of o[1].split(' '))if(w){const[e,m]=w.split('/');put(form&&m||e,i)}if(o[0])i+=o[0]-1;else put(src[i],i)}else put(src[i],i)}}
  return{t:parts.join(''),at,h}})()}
let IX2=null;
const wordAt=(at,x)=>{let a=0,b=at.length-1;while(a<b){const m=a+b+1>>1;at[m]<=x?a=m:b=m-1}return a};
// what was typed, ready to compare: only letters, single spaces, and ؟ for any one letter
function typed(q){q=q.replace(/[\u064b-\u065f\u0670\u0640\u06d6-\u06ed]/g,'').replace(/ٱ/g,'ا').replace(/\?/g,'؟').replace(new RegExp(`[^${LET}؟ ]+`,'g'),' ').replace(/ +/g,' ');const start=q[0]===' ',end=q.length>1&&q.at(-1)===' ';return{core:q.trim().replace(/(^| )(يا|ها) (?=\S)/g,'$1$2'),start,end}}
// all places of the typed words in one riwayah, as [first word, last word] counted in Hafs words
function places(name,q,level,near){const p=alike(LEVEL[level](q.core)).replace(/ +/g,' ');if(!p.trim())return[];const s=(q.start?' ':'')+p+(q.end?' ':''),wild=(q.joined||s.includes('؟'))&&new RegExp((q.joined?' [وف]?[بلك]?ل{0,2}':'')+s.replace(/؟/g,'[^ \\n]'),'g'),seen=new Set(),out=[];
  for(const form of [0,1]){const{t,at,h}=text(name,level,form,near),add=(x,len)=>{let a=x,b=x+len-1;while(t[a]===' ')a++;while(t[b]===' ')b--;const i=wordAt(at,a),j=wordAt(at,b),k=i+','+j;if(!seen.has(k)){seen.add(k);out.push([h[i],h[j]])}};
    if(wild)for(let m;m=wild.exec(t);){add(m.index,m[0].length);wild.lastIndex=m.index+1}else for(let x=t.indexOf(s);x>=0;x=t.indexOf(s,x+1))add(x,s.length)}
  return out.sort((a,b)=>a[0]-b[0]||a[1]-b[1])}
// the last word of every ayah of a mushaf, counted in Hafs words
function endsOf(b){return IX2.ends[b]??=(()=>{const{ayah,mushaf,inner}=IX2,first=[];let n=0;for(const x of INDEX){first.push(n);n+=x[2]}return ayatOf(b).all.map(({s,v})=>{const n=Math.ceil(v),a=first[s-1]+n-1;return n===v?(ayah[a+1]??mushaf.length)-1:ayah[a]+inner[s+':'+n][+(v-n+1).toFixed(3)]})})()}
const ayahOfWord=(b,w)=>{const e=endsOf(b);let x=0,y=e.length-1;while(x<y){const m=x+y>>1;e[m]>=w?y=m:x=m+1}return x};
const textName=i=>RIWAYAT[i].text;
const unlike=(a,b,w)=>{const x=IX2.own[a]?.get(w),y=IX2.own[b]?.get(w);return(x&&x[0]+x[1])!==(y&&y[0]+y[1])};
const differing=(a,b)=>[...new Set([...(IX2.own[a]?.keys()||[]),...(IX2.own[b]?.keys()||[])])].filter(w=>unlike(a,b,w)).sort((x,y)=>x-y);

// Answers for the current filters: ayat of the reader's riwayah, nearest spelling first, then what only other riwayat have
function answer(){const F=FIND,b=book(),mine=textName(S.riw),q=typed(F.q),A=ayatOf(b),ends=endsOf(b),from=A.all[0].v>1?IX2.ayah[1]:0,res={mine:[],more:0,others:[],all:0,loose:false,per:{}};
  if(F.place==='start'||F.place==='both')q.start=true;if(F.place==='end'||F.place==='both')q.end=true;
  const enough=q.core.replace(/[ ؟]/g,'').length>1||q.core&&(F.place||q.start||q.end);if(!enough&&!F.differs)return null;
  const ay=w=>ayahOfWord(b,w),inside=(w)=>{const p=typed(w);if(!p.core)return null;return new Set(places(mine,p,1).map(([x])=>ay(x)))},yes=inside(F.withW),no=inside(F.without),dif=F.differs&&new Set(differing(mine,F.differs).map(ay));
  const fits=([x,y])=>{if(x<from)return false;const o=ay(x),e=ay(y);if((F.place==='start'||F.place==='both')&&x!==(o?ends[o-1]+1:from))return false;if((F.place==='end'||F.place==='both')&&y!==ends[e])return false;for(let i=o;i<=e;i++)if(no?.has(i))return false;const any=set=>{for(let i=o;i<=e;i++)if(set.has(i))return true};return(!yes||any(yes))&&(!dif||any(dif))};
  const scoped=o=>{if(!F.scope)return true;const n=+F.scope.slice(1);return F.scope[0]==='s'?A.all[o].s===n:juz(pageOf(b,o))===n};
  const unique=(l,seen=new Set())=>{const out=[];for(const[x,y]of l){const o=ay(x),e=ay(y),k=o+','+e;if(seen.has(k))continue;seen.add(k);res.per[A.all[o].s]=(res.per[A.all[o].s]||0)+1;if(scoped(o))out.push({o,e,x,y})}return out};
  if(!enough){res.mine=unique(differing(mine,F.differs).map(w=>[w,w]).filter(fits));return res}
  let level=1,main=places(mine,q,1),exact=/[أإآؤئء]/.test(q.core)?places(mine,q,0):null;
  // where other riwayat have it and the letters there are not those of this riwayah
  const found=new Map();for(const r of TEXTS)if(r.text!==mine)for(const[x,y]of places(r.text,q,exact?.length?0:1,mine)){let d=false;for(let i=x;i<=y&&!d;i++)d=unlike(mine,r.text,i);if(d&&fits([x,y])){const k=ay(x)+','+ay(y);found.has(k)?found.get(k).r.add(r):found.set(k,{o:ay(x),e:ay(y),x,y,r:new Set([r])})}}
  const have=new Set((exact?.length?exact:main).map(([x,y])=>ay(x)+','+ay(y)));res.others=[...found].filter(([k,f])=>!have.has(k)&&scoped(f.o)).map(([,f])=>({...f,r:[...f.r]})).sort((a,b)=>a.o-b.o);
  if(!main.length&&!res.others.length){level=2;main=places(mine,{...q,joined:!q.start},2);if(!main.length)main=places(mine,q,2);res.loose=main.length>0}
  main=main.filter(fits);if(exact?.length){const seen=new Set();res.mine=unique(exact.filter(fits),seen);const rest=unique(main,seen);if(!res.mine.length||F.wide)res.mine.push(...rest);else res.more=rest.length}else res.mine=unique(main);
  // a space that hides results, often added by the keyboard, is always pointed out
  if(!F.place&&(q.start||q.end)&&level===1){const wide=new Set(places(mine,{...q,start:false,end:false},1).filter(fits).map(([x,y])=>ay(x)+','+ay(y)));if(wide.size>res.mine.length&&!F.scope)res.all=wide.size}
  return res}
// one for each text: Ishaq and Idris have the same mushaf
const TEXTS=R.map((_,i)=>({...RIWAYAT[i],i})).filter((r,i,l)=>l.findIndex(x=>x.text===r.text)===i),withText=x=>R.map((_,i)=>i).filter(i=>textName(i)===x);
const textWho=r=>withText(r.text).map(i=>S.ar?AR(i):RIWAYAT[i].en+(RIWAYAT.filter(x=>x.en===RIWAYAT[i].en).length>1?` (${RIWAYAT[i].enFrom})`:'')).join(S.ar?' و':' & ');

// surahs, ayat and pages that the typed text names
const article=/^(al|ar|as|at|an|ad|az|ash|adh|ath|aal)[- ](?=.)/;
const latin=s=>plain(s.toLowerCase().replace(/[‘’'ʿʾ]/g,'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').trim().replace(article,'')).replace(/ /g,'').replace(/ee/g,'i').replace(/ou|oo/g,'u').replace(/q/g,'k').replace(/(.)\1+/g,'$1').replace(/ah$/,'a');
const arab=s=>plain(LEVEL[1](s.replace(/^سوره? |^سورة /,''))).replace(/ى/g,'ي').replace(/ /g,'').replace(/^ال(?=..)/,'');
function named(q){q=q.trim().replace(/[٠-٩]/g,d=>'٠١٢٣٤٥٦٧٨٩'.indexOf(d));if(!q)return[];const out=[],A=ayatOf(book()),count=s=>(A.from[s+1]??A.all.length)-A.from[s],put=(s,a)=>{if(s>0&&s<115)a?a<=count(s)&&out.push({s,a}):out.push({s})};let m;
  if(m=q.match(/^(\d{1,3})\s*[:،,.\/ -]\s*(\d{1,3})$/))put(+m[1],+m[2]);
  else if(/^\d{1,3}$/.test(q)){if(+q&&+q<605)out.push({p:+q});put(+q)}
  else{const n=q.match(/^(.*?[^\d\s:،,-])[\s:،,-]*(\d{1,3})?$/);if(!n)return out;const ar=/[\u0600-\u06ff]/.test(n[1]),f=ar?arab:latin,k=f(n[1]),names=INDEX.map((x,i)=>[f(x[ar?0:1]),i+1]);if(k.length<(ar?2:3)&&!names.some(x=>x[0]===k))return out;
    let l=names.filter(x=>x[0]===k);if(!l.length||!n[2])l=[...l,...names.filter(x=>x[0]!==k&&x[0].startsWith(k)),...names.filter(x=>x[0]!==k&&!x[0].startsWith(k)&&k.length>2&&x[0].includes(k))];
    if(!l.length&&!ar){const bones=s=>s.replace(/[aeiouh]/g,''),b=bones(k);if(b.length>1)l=names.filter(x=>bones(x[0])===b)}
    for(const[,s]of l.slice(0,n[2]?2:4))put(s,+n[2]||0)}
  return out}

const field=()=>$('q');
function findSheet(){const e=$('sFind');if(!e.firstChild){const F=FIND,opt=(v,l)=>`<option value="${v}">${l}</option>`;
  e.innerHTML=`<header><button class="ic" data-x aria-label="${t('close')}">${svg(S.ar?'right':'arrowL')}</button><div class="fld">${svg('find')}<input id="q" type="text" inputmode="search" enterkeyhint="search" autocomplete="off" autocorrect="off" spellcheck="false" placeholder="${t('findIn')}" aria-label="${t('findIn')}"><button class="ic" id="qX" aria-label="${t('clear')}" hidden>${svg('x')}</button></div></header>
  <div class="chips"><label class="chip"><select id="fPlace" aria-label="${t('place')}">${opt('',t('anywhere'))+opt('start',t('atStart'))+opt('end',t('atEnd'))+opt('both',t('whole'))}</select>${svg('down')}</label><label class="chip"><select id="fScope" aria-label="${t('scope')}"></select>${svg('down')}</label><label class="chip"><select id="fDiffers" aria-label="${t('differs')}"></select>${svg('down')}</label><label class="chip"><input id="fWith" placeholder="${t('withW')}" aria-label="${t('withW')}" autocomplete="off" size="9"></label><label class="chip"><input id="fWithout" placeholder="${t('without')}" aria-label="${t('without')}" autocomplete="off" size="9"></label></div><div class="body" id="found"></div>`;
  field().value=F.q;for(const[i,k]of[['fPlace','place'],['fScope','scope'],['fDiffers','differs'],['fWith','withW'],['fWithout','without']]){const x=$(i);x.oninput=()=>{F[k]=x.value;later_()}}
  field().oninput=()=>{F.q=field().value;later_()};$('qX').onclick=()=>{field().value=F.q='';field().focus();run()};
  field().onkeydown=ev=>{if(ev.key==='Enter'){ev.preventDefault();const f=$('found').querySelector('[data-n],[data-i]');f?.click()}else if(ev.key==='ArrowDown'){ev.preventDefault();$('found').querySelector('button')?.focus()}};
  $('found').onscroll=more;$('found').onclick=chosen;$('found').onkeydown=ev=>{const d={ArrowDown:1,ArrowUp:-1}[ev.key];if(!d)return;ev.preventDefault();const l=[...$('found').querySelectorAll('button')],i=l.indexOf(document.activeElement)+d;i<0?field().focus():l[i]?.focus()}}
  // the same search again keeps its place in the list
  const same=[F_(),IX2].join();if(IX2&&FIND.last===same)return;
  IX2?run():(run(),indexed().then(x=>{IX2=x;run()}).catch(()=>{IX=null;$('found').innerHTML=`<p class="say">${t('fail')}</p>`}));if(!FIND.q)setTimeout(()=>field().focus({preventScroll:true}),60)}
let findT=0;const later_=()=>{FIND.tab=0;FIND.wide=false;clearTimeout(findT);findT=setTimeout(run,90)};
const esc=s=>s.replace(/[&<>"]/g,c=>'&#'+c.charCodeAt()+';'),said=(k,...v)=>t(k).replace(/#/g,()=>v.shift());
const ayatN=n=>S.ar?n===1?'آية واحدة':n===2?'آيتان':`${num(n)} ${n%100>2&&n%100<11?'آيات':'آية'}`:`${n} ${n===1?'ayah':'ayat'}`;
const span=(b,o,e)=>{const x=ayatOf(b).all,a=x[o],n=INDEX[a.s-1];return`${n[S.ar?0:1]} ${loc(a.n)}${e>o?'–'+loc(x[e].n):''}`};
let RES=null,drawer=null;const F_=()=>[S.riw,S.theme,S.colour,S.alike,S.ar,FIND.q,FIND.tab].join();
function run(){const F=FIND,box=$('found');if(!box)return;$('qX').hidden=!F.q;for(const i of['fPlace','fScope','fDiffers','fWith','fWithout'])$(i).parentNode.classList.toggle('on',!!$(i).value);drawer?.disconnect();F.shown=0;F.hits=[];const names=named(F.q);let h='';
  RES=IX2&&answer();scopes();
  const row=(x,i)=>x.p?`<button class="row" data-n="${i}"><b class="no"></b><span>${t('page')} ${loc(x.p)}</span><i></i></button>`:`<button class="row" data-n="${i}"><b class="no" style="font-weight:400">${S.ar?'\u06dd'+num(x.s):x.s}</b><span>${S.ar?`<i class="ar">${INDEX[x.s-1][0]}</i>`:INDEX[x.s-1][1]}</span><i class="ref">${x.a?`${t('ayah')} ${loc(x.a)}`:`${t('page')} ${loc(INDEX[x.s-1][3])}`}</i></button>`;
  F.names=names;h+=names.map(row).join('');
  if(RES){const a=RES.mine.length,o=RES.others.length;F.tab=F.pickT??(o&&!a?1:o?F.tab:0);
    h+=o?`<div class="two" role="tablist"><button role="tab" data-t="0" aria-selected="${!F.tab}">${who(S.riw)[0]}<small>${loc(a)}</small></button><button role="tab" data-t="1" aria-selected="${!!F.tab}">${t('others')}<small>${loc(o)}</small></button></div>`:a?`<p class="say">${ayatN(a)}${RES.loose?` ${t('loose')}`:''}</p>`:F.q.trim()||F.differs?names.length&&!a?'':`<p class="say">${t('nothing')}</p>`:'';
    if(RES.all&&!F.tab)h+=`<p class="say hint">${said('edges',loc(a),loc(RES.all))} <button data-all>${t('showAll')}</button></p>`;
    if(RES.more&&!F.tab)h+=`<p class="say hint">${t('similar')}: ${loc(RES.more)} <button data-wide>${t('showAll')}</button></p>`;
    F.hits=F.tab?RES.others:RES.mine}
  else if(!F.q&&S.recent?.length)h+=`<p class="say">${t('recent')} <button data-forget>${t('forget')}</button></p>`+S.recent.map((q,i)=>`<button class="rec" data-r="${i}">${svg('clock')}<span>${esc(q)}</span></button>`).join('');
  else if(!F.q)h+=`<div class="help">${t('help').split('|').map(x=>{const[a,b]=x.split('=');return`<p><b>${a}</b>${b}</p>`}).join('')}</div>`;
  else if(!IX2)h+='';else if(!names.length)h+=`<p class="say">${t('short')}</p>`;
  F.last=IX2&&[F_(),IX2].join();box.innerHTML=h+'<div id="hits"></div>';box.scrollTop=0;
  drawer=new IntersectionObserver(l=>l.forEach(x=>{const c=x.target;c.near=x.isIntersecting;if(c.near)drawRow(c);else if(c.dataset.ok){c.width=0;c.dataset.ok=''}}),{root:box,rootMargin:'600px'});more()}
function scopes(){const F=FIND,opt=(v,l)=>`<option value="${v}" ${v===F.scope?'selected':''}>${l}</option>`,per=RES?.per||{},some=RES&&F.q.trim();$('fScope').innerHTML=opt('',t('allMushaf'))+`<optgroup label="${t('surahs')}">${INDEX.map((x,i)=>!some||per[i+1]||F.scope==='s'+(i+1)?opt('s'+(i+1),(S.ar?plainName(x[0]):x[1])+(some&&per[i+1]?` (${loc(per[i+1])})`:'')):'').join('')}</optgroup><optgroup label="${t('juz')}">${JUZ.map((_,i)=>opt('j'+(i+1),S.ar?'الجزء '+ORD[i]:'Juz '+(i+1))).join('')}</optgroup>`;
  const mine=textName(S.riw);if(F.differs===mine)F.differs='';$('fDiffers').innerHTML=`<option value="">${t('differs')}</option>`+TEXTS.filter(r=>r.text!==mine).map(r=>`<option value="${r.text}" ${F.differs===r.text?'selected':''}>${said('differsFrom',textWho(r).replace(/^أبو /,'أبي '))}</option>`).join('');$('fDiffers').parentNode.classList.toggle('on',!!F.differs)}
const plainName=s=>s.replace(/[\u064b-\u0652]/g,'');
function more(){const box=$('found'),F=FIND,hits=$('hits');if(!hits||F.shown>=F.hits.length||hits.getBoundingClientRect().bottom>box.getBoundingClientRect().bottom+900)return;const to=Math.min(F.hits.length,F.shown+15);let h='';
  for(let i=F.shown;i<to;i++){const x=F.hits[i];
    if(F.tab){const r=x.r[0],b=r.book,o=ayahOfWord(b,x.x),e=ayahOfWord(b,x.y);h+=`<div class="res"><button data-i="${i}" data-riw="${r.i}"><span class="h">${head_(b,o,e)}<small lang="ar" dir="rtl">${together(x.r.flatMap(r=>withText(r.text)))}</small></span><canvas data-d="${b},${o},${e}"></canvas></button><button data-i="${i}"><span class="h">${head_(book(),x.o,x.e)}<small>${said('yours',who(S.riw)[0])}</small></span><canvas data-d="${book()},${x.o},${x.e}"></canvas></button></div>`}
    else h+=`<div class="res"><button data-i="${i}"><span class="h">${head_(book(),x.o,x.e)}</span><canvas data-d="${book()},${x.o},${x.e}"></canvas></button></div>`}
  const from=hits.childElementCount;hits.insertAdjacentHTML('beforeend',h);F.shown=to;[...hits.children].slice(from).forEach(e=>e.querySelectorAll('canvas').forEach(c=>drawer.observe(c)));more()}
const head_=(b,o,e)=>`<b class="${S.ar?'ar':''}">${span(b,o,e)}</b>`;
async function drawRow(c){if(c.width&&c.dataset.ok==='1')return;const[b,o,e]=c.dataset.d.split(',').map(Number),w=c.parentNode.clientWidth;if(!w)return;const all=await rowsFrom(b,o,e);if(!c.isConnected||!c.near)return;const cut=all.rows.length>7,l=cut?{...all,rows:all.rows.slice(0,7)}:all,q=Math.min(3,devicePixelRatio||1),W2=Math.round(w*q),h=drawRows(null,l,W2,0);c.width=W2;c.height=Math.round(h);c.style.height=h/q+'px';drawRows(c.getContext('2d'),l,W2,0,S.theme);c.classList.toggle('cut',cut);c.dataset.ok=1}
function remember(q){if(!q.trim())return;q=q.trim();if(!q)return;S.recent=[q,...(S.recent||[]).filter(x=>x!==q)].slice(0,8);save()}
function chosen(ev){const x=ev.target.closest('button');if(!x)return;const d=x.dataset,F=FIND;if(d.t!==undefined){F.pickT=+d.t;run();delete F.pickT;return}
  if(d.all!==undefined){F.q=field().value=F.q.trim();return run()}if(d.wide!==undefined){F.wide=true;return run()}if(d.forget!==undefined){S.recent=[];save();return run()}
  if(d.r!==undefined){F.q=field().value=S.recent[d.r];return run()}
  if(d.n!==undefined){remember(F.q);const n=F.names[d.n];sheet('');app.classList.remove('ctl');if(n.p)return go(n.p);if(!n.a)return go(INDEX[n.s-1][3]);const b=book(),o=ayatOf(b).from[n.s]+n.a-1;return showAyat(b,o,o)}
  if(d.i!==undefined){remember(F.q);if(d.riw!==undefined&&+d.riw!==S.riw){S.riw=sel=+d.riw;save()}sheet('');app.classList.remove('ctl');step_(+d.i)}}
function showAyat(b,o,e){go(pageOf(b,o));seek=true;const s=startOf(b,o);if(e>o)s.e=ayatOf(b).all[e].v;pick(s)}
// next and previous result, without going back to the list
function step_(i){const F=FIND;if(!F.hits.length)return;F.at=(i+F.hits.length)%F.hits.length;const x=F.hits[F.at],b=book();
  showAyat(b,ayahOfWord(b,x.x),ayahOfWord(b,x.y));F.on=true;stepper()}
function stepper(){const F=FIND,on=!!(F.on&&SEL);app.classList.toggle('stepping',on);if(!on){F.on=false;return}$('stN').textContent=`${loc(F.at+1)} ${t('of')} ${loc(F.hits.length)}`}
