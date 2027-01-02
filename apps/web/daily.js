// ---- khatmah: one for each riwayah, kept in S.khatm by its place in the list ----
// days and end: the plan. read: the last page read, in order. goal: where today's part ends, set once a day.
// Days are counted from 1970 in local time, so a new part begins at midnight.
const DAYS=[7,10,15,30,60,90],PG=604,today=()=>{const d=new Date;return Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())/864e5};
const khatm=(i=S.riw)=>S.khatm[i]?.days?S.khatm[i]:null,lastSeen=()=>S.page+(spread&&S.page<PG?1:0);
// A missed day spreads the rest over the days left. After the last day the usual part goes on, and the end moves.
function part(k){const d=today();if(k.day!==d){k.day=d;if(k.end<d)k.end=d+Math.ceil((PG-k.read)/k.per)-1;k.from=k.read+1;k.goal=Math.min(PG,k.read+Math.ceil((PG-k.read)/(k.end-d+1)));save()}return k}
function plan(days,read,times=0){const d=today();S.khatm[S.riw]={days,read,times,end:d+days-1,per:Math.ceil((PG-read)/days),day:0};part(khatm());save()}
// "3 pages": Arabic has its own word for two, and for three to ten
const COUNT={page:['صفحة واحدة','صفحتان','صفحات','صفحة','صفحة'],day:['يوم واحد','يومان','أيام','يومًا','يوم']};
const count=(n,k)=>{if(!S.ar)return`${n} ${k}${n===1?'':'s'}`;const c=COUNT[k],m=n%100;return n===1?c[0]:n===2?c[1]:`${loc(n)} ${m>2&&m<11?c[2]:m>10?c[3]:c[4]}`};
const onDay=d=>new Intl.DateTimeFormat(S.ar?'ar-EG-u-nu-arab':'en',{weekday:'long',day:'numeric',month:'long',timeZone:'UTC'}).format(d*864e5);
// Turning forward from a page that stayed open counts it as read, if it is the next one. Up to two short pages may be passed quickly.
let sat=0,since=0;
function seen(){if(S.page!==sat){sat=S.page;since=Date.now()}past();partShow()}
function readOn(){const k=khatm();if(k&&!SEL?.play&&Date.now()-since>8000&&lastSeen()>k.read&&S.page<=part(k).read+3)readTo(lastSeen())}
function readTo(p){const k=part(khatm()),was=k.read>=k.goal;k.read=p;if(p<k.from-1){k.day=0;part(k)}save();partShow();
  if(p>=PG){const{days,times}=k;S.khatm[S.riw]={times:times+1};save();partShow();askBox(t('k_done'),t('k_doneS'),t('close'),t('k_again'),()=>{plan(days,0,times+1);go(1)})}
  else if(!was&&k.read>=k.goal)toast(t('k_today'))}
// on the last page of today's part
function partShow(){const k=mode?null:khatm(),on=k&&part(k).read<k.goal&&S.page<=k.goal&&lastSeen()>=k.goal;app.classList.toggle('parting',!!on);if(on)$('part').innerHTML=svg('check')+`<span>${t(k.goal===PG?'k_endAll':'k_end')}</span>`}
$('part').onclick=()=>readTo(khatm().goal);
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible'&&INDEX.length)partShow()});

// ---- its tab in the index ----
let form=null;
function khatmHtml(){const k=khatm(),[a,b]=who(S.riw),pages=(x,y)=>x===y?`${t('page')} ${loc(x)}`:`${t('k_pages')} ${loc(x)} ${S.ar?'إلى':'to'} ${loc(y)}`;let h=`<h3 class="kh">${a} ${b}</h3>`;
  if(form||!k){const f=form??={days:k?.days||30,from:0},read=k?k.read:f.from?S.page-1:0,n=Math.ceil((PG-read)/f.days);
    h+=`${k?'':`<p class="say">${t('k_what')}</p>`}<h4 class="kl">${t(k?'k_left':'k_in')}</h4><div class="pills" role="radiogroup" aria-label="${t('k_in')}">${DAYS.map(d=>`<button role="radio" data-kd="${d}" aria-checked="${f.days===d}">${count(d,'day')}</button>`).join('')}</div>`;
    if(!k&&S.page>1)h+=`<h4 class="kl">${t('k_from')}</h4><div class="pills" role="radiogroup" aria-label="${t('k_from')}">${[[0,surah(1)[S.ar?0:1]],[1,`${t('page')} ${loc(S.page)}`]].map(([v,n])=>`<button role="radio" data-kf="${v}" aria-checked="${f.from===v}">${n}</button>`).join('')}</div>`;
    h+=`<p class="kn">${t('k_daily')} <b>${count(n,'page')}</b></p><div class="kb"><button class="act go" data-kgo>${t(k?'k_save':'k_start')}</button>${k?`<button class="act" data-kback>${t('k_back')}</button>`:''}</div>${k?`<button class="act no_" data-kstop>${t('k_stop')}</button>`:''}`}
  else{part(k);const done=k.read>=k.goal,here=lastSeen(),x=surah(Math.min(PG,k.from)),y=surah(k.goal),nm=s=>`<span class="${S.ar?'ar':''}">${s[S.ar?0:1]}</span>`;
    h+=`<div class="kp" role="progressbar" aria-valuemin="0" aria-valuemax="${PG}" aria-valuenow="${k.read}"><i style="width:${k.read/PG*100}%"></i></div><p class="ks"><span>${t('k_read')} ${loc(k.read)} ${S.ar?'من':'of'} ${loc(PG)}</span><span>${loc(Math.floor(k.read/PG*100))}%</span></p>
    <section class="kd${done?' ok':''}"><h4>${t('k_part')}</h4><p><b>${pages(k.from,k.goal)}</b></p><p>${x===y?nm(x):`${nm(x)} ${S.ar?'إلى':'to'} ${nm(y)}`}</p><small>${done?svg('check')+t('k_today'):`${t('k_rest')} ${count(k.goal-k.read,'page')}`}</small></section>
    <div class="kb"><button class="act go" data-p="${k.read+1}">${t(k.read?'k_go':'k_begin')}</button>${here!==k.read&&(k.read||here>2)?`<button class="act" data-kto="${here}">${t('k_to')} ${loc(here)}</button>`:''}</div>
    <button class="set go" data-kform><p>${t('k_ends')} ${onDay(k.end)}<small>${t('k_change')}</small></p>${svg('down')}</button>`}
  if(S.khatm[S.riw]?.times)h+=`<p class="say">${t('k_times')} ${loc(S.khatm[S.riw].times)}</p>`;
  const others=R.map((_,i)=>i).filter(i=>i!==S.riw&&khatm(i));if(others.length)h+=`<h4 class="kl">${t('k_others')}</h4>`+others.map(i=>{const[p,q]=who(i);return`<button class="set go" data-kr="${i}"><p>${p} ${q}<small>${t('k_read')} ${loc(khatm(i).read)} ${S.ar?'من':'of'} ${loc(PG)}</small></p>${svg('down')}</button>`}).join('');
  return h}
// true if the tap was for the khatmah
function khatmTap(e){const b=e.target.closest('button');if(!b)return false;const d=b.dataset;
  if(d.kd)form.days=+d.kd;else if(d.kf)form.from=+d.kf;else if('kform' in d)form={days:khatm().days,from:0};else if('kback' in d)form=null;
  else if('kgo' in d){const k=khatm();plan(form.days,k?k.read:form.from?S.page-1:0,S.khatm[S.riw]?.times);form=null;partShow()}
  else if(d.kto){readTo(+d.kto);if(ask.open)return sheet(''),true}
  else if('kstop' in d){askBox(t('k_stopQ'),t('k_stopS'),t('k_back'),t('k_stop'),()=>{S.khatm[S.riw]={times:khatm().times};form=null;save();partShow();rowsOf()});return true}
  else if(d.kr){S.riw=sel=+d.kr;form=null;sheet('');app.classList.remove('ctl');go(Math.min(PG,khatm().read+1));return true}
  else return false;rowsOf();return true}

// ---- places read lately: S.past, newest first ----
// A page open for eight seconds is remembered. Reading on moves the same entry along, so it is one place, not many.
let pastT=0;
function past(){clearTimeout(pastT);const p=S.page,i=S.riw;pastT=setTimeout(()=>{if(document.hidden||S.page!==p||S.riw!==i||mode)return;const a=S.past[0],on=a&&a.riw===i&&Math.abs(a.p-p)<=3;
  S.past=[{p,riw:i,day:today()},...S.past.filter((x,j)=>!(j===0&&on)&&!(x.riw===i&&Math.abs(x.p-p)<=1))].slice(0,30);save()},8000)}

// ---- notes on ayat: S.notes, by the place of the ayah in the Hafs count, so a note is there in every riwayah ----
const ayahOf=(b,a)=>{const A=ayatOf(b);let o=A.from[a.s];while(A.all[o].v<=a.v&&A.all[o+1]?.s===a.s)o++;return o};
const noteAt=()=>{const b=book(),o=selAyah();return S.notes.find(n=>n.s===SEL.s&&ayahOf(b,n)===o)};
let NOTE=null,noteT=0;
function noteSheet(){const b=book(),o=selAyah(),n=noteAt();NOTE=n||{s:SEL.s,v:SEL.v,text:'',at:0};
  $('sNote').innerHTML=head('noteA').replace(t('noteA'),`${t('noteA')} <small>${span(b,o,o)}</small>`)+`<div class="body"><canvas class="na" aria-hidden="true"></canvas><textarea id="noteT" dir="auto" maxlength="20000" aria-label="${t('noteA')}" placeholder="${t('noteHint')}"></textarea><p class="say">${t('noteS')}</p><button class="act no_" id="noteX"${n?'':' hidden'}>${t('noteDel')}</button></div>`;
  const e=$('noteT');e.value=NOTE.text;e.oninput=()=>{$('noteX').hidden=!e.value.trim();clearTimeout(noteT);noteT=setTimeout(noteKeep,400)};
  $('noteX').onclick=()=>askBox(t('noteDelQ'),t('noteDelS'),t('k_back'),t('noteDel'),()=>{e.value='';noteKeep();sheet(from)});
  rowsFrom(b,o,o).then(all=>{const c=document.querySelector('#sNote .na');if(!c||!c.clientWidth)return;const cut=all.rows.length>3,l=cut?{...all,rows:all.rows.slice(0,3)}:all,q=Math.min(3,devicePixelRatio||1),w=Math.round(c.clientWidth*q),h=Math.round(drawRows(null,l,w,0));c.width=w;c.height=h;c.style.height=h/q+'px';drawRows(c.getContext('2d'),l,w,0,S.theme);c.classList.toggle('cut',cut)}).catch(()=>{});
  if(!n)setTimeout(()=>$('sNote').classList.contains('on')&&e.focus({preventScroll:true}),350)}
// written while typing; an empty note is removed
function noteKeep(){clearTimeout(noteT);const e=$('noteT');if(!NOTE||!e)return;const x=e.value.trim(),i=S.notes.findIndex(n=>n.s===NOTE.s&&n.v===NOTE.v);if(x===(S.notes[i]?.text||''))return;
  if(x){NOTE.text=x;NOTE.at=Date.now();if(i<0)S.notes.push(NOTE);else S.notes[i]=NOTE;S.notes.sort((a,b)=>a.s-b.s||a.v-b.v)}else{S.notes.splice(i,1);NOTE={...NOTE,text:''}}save();slots.forEach(keptOn);glow()}
addEventListener('pagehide',noteKeep);document.addEventListener('visibilitychange',()=>{if(document.hidden)noteKeep()});

// On the page a saved ayah is highlighted, and one with a note has a wavy line under it. Both lie behind the letters, so they can never cover one.
const wave=(l,r,y)=>{const n=Math.max(2,Math.round((r-l)/3.5)),w=(r-l)/n;return`M${l} ${y.toFixed(1)}q${(w/2).toFixed(2)} -2.6 ${w.toFixed(2)} 0`+`t${w.toFixed(2)} 0`.repeat(n-1)};
function keptOn(c){let sv='',nt='';if(AYAT&&c.geo&&S.ayat.length+S.notes.length)for(const g of c.geo){const has=l=>new Set(l.map(a=>ayahOf(g.book,a))),a=has(S.ayat),n=has(S.notes);
  for(const{o,parts}of ayatOn(g).list)for(const q of parts){const[l,r,t,b]=a.has(o)||n.has(o)?boxOf(g,q):[];if(a.has(o))sv+=`M${l} ${t}H${r}V${b}H${l}Z`;if(n.has(o))nt+=wave(+l,+r,b-2.5)}}
  c.k.innerHTML=(sv&&`<path class="sv" d="${sv}"/>`)+(nt&&`<path class="nt" d="${nt}"/>`)}

// ---- the tab of what the reader kept: places read lately, notes, ayat, pages ----
function keptHtml(row){const b=book(),side=S.ar?0:1,when=d=>{const n=today()-d;return n<1?t('p_today'):n<2?t('p_yest'):onDay(d)},h=[];
  const old=S.past.map((x,i)=>[x,i]).filter(([x])=>!(x.riw===S.riw&&x.p===S.page)).slice(0,5);
  const put=(k,l)=>{if(l.length)h.push(`<h3 class="kl">${t(k)}</h3>${l.join('')}`)};
  put('past',old.map(([x,i])=>row(x.p,0,`${t('page')} ${loc(x.p)}`,`${who(x.riw)[0]}${S.ar?'،':','} ${when(x.day)}`,surah(x.p)[side],false).replace('data-p','data-old="'+i+'" data-p')));
  put('notes',S.notes.map((n,i)=>{const o=ayahOf(b,n);return`<button class="row nt" data-n="${i}" data-p="${pageOf(b,o)}"><span>${span(b,o,o)}<small dir="auto">${escT(n.text)}</small></span></button>`}));
  put('keptAyat',S.ayat.map((a,i)=>{const o=ayahOf(b,a),p=pageOf(b,o);return row(p,0,`${t('ayah')} ${loc(ayatOf(b).all[o].n)}`,`${t('page')} ${loc(p)}`,INDEX[a.s-1][side],false).replace('data-p','data-a="'+i+'" data-p')}));
  put('keptPages',S.marks.map(p=>row(p,0,`${t('page')} ${loc(p)}`,S.ar?'الجزء '+ORD[juz(p)-1]:'Juz '+juz(p),surah(p)[side],p===S.page)));
  return h.join('')||`<p class="say">${t('none')}</p>`}
function keptOpen(d){if(d.old){const x=S.past[d.old];S.riw=sel=x.riw}go(+d.p);const a=d.a?S.ayat[d.a]:d.n?S.notes[d.n]:null;if(a)pick(startOf(book(),ayahOf(book(),a)))}

// ---- a copy in a file: what the reader made, and the looks. Not what was downloaded. ----
const LOOKS=['theme','deco','ownDeco','colour','keep','pick','left','ar','alike'],MADE=['marks','ayat','notes','khatm','past'];
const copyRow=()=>`<div class="set cp"><p>${t('copy')}<small>${t('copyS')}</small></p><button class="act" id="cpOut">${t('copyOut')}</button><button class="act" id="cpIn">${t('copyIn')}</button><input type="file" id="cpFile" accept=".json,application/json" hidden></div>`;
function copyOut(){const d=new Date,p=n=>String(n).padStart(2,'0'),o={app:'ruwat',version:1,made:d.toISOString()};for(const k of['riw','page',...LOOKS,...MADE])o[k]=S[k];
  const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(o,null,1)],{type:'application/json'}));a.download=`ruwat-${d.getFullYear()}-${p(d.getMonth()+1)}-${p(d.getDate())}.json`;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),6e4);toast(t('copyDone'))}
// A file can come from anywhere, so only what has the right form is taken from it.
function copyRead(x){const d=JSON.parse(x);if(d?.app!=='ruwat'||d.version!==1)throw 0;const int=(n,a,b)=>Number.isInteger(n)&&n>=a&&n<=b,list=(l,f)=>Array.isArray(l)?l.filter(e=>{try{return f(e)}catch{return false}}):[],num_=n=>Number.isFinite(n)&&n>=0;
  const place=a=>int(a.s,1,114)&&num_(a.v)&&a.v<=INDEX[a.s-1][2],o={marks:list(d.marks,p=>int(p,1,PG)),ayat:list(d.ayat,place).map(({s,v})=>({s,v})),notes:list(d.notes,n=>place(n)&&typeof n.text==='string'&&n.text.trim()&&num_(n.at)).map(({s,v,text,at})=>({s,v,text:text.slice(0,20000),at})),past:list(d.past,x=>int(x.p,1,PG)&&int(x.riw,0,R.length-1)&&int(x.day,0,1e5)).map(({p,riw,day})=>({p,riw,day})),khatm:{}};
  for(const[i,k]of Object.entries(d.khatm||{})){if(!int(+i,0,R.length-1)||!k)continue;const times=int(k.times,0,1e4)?k.times:0;if(int(k.days,1,1e4)&&int(k.read,0,PG-1)&&['day','end'].every(q=>int(k[q],0,1e5))&&int(k.per,1,PG)&&int(k.from,1,PG)&&int(k.goal,1,PG))o.khatm[i]={days:k.days,read:k.read,times,end:k.end,per:k.per,day:k.day,from:k.from,goal:k.goal};else if(times)o.khatm[i]={times}}
  o.looks={};if(PAPER[d.theme])o.looks.theme=d.theme;for(const k of['deco','ownDeco'])if(d[k]==='none'||Object.hasOwn(DECO,d[k]))o.looks[k]=d[k];for(const k of LOOKS.slice(3))if(typeof d[k]==='boolean')o.looks[k]=d[k];if(int(d.page,1,PG)&&int(d.riw,0,R.length-1))o.at=[d.page,d.riw];return o}
// Added to what is here, never in place of it. Of two notes on one ayah the newer stays, and of two khatmahs the one read later.
function copyMix(o){const same=(a,b)=>a.s===b.s&&a.v===b.v,by=(a,b)=>a.s-b.s||a.v-b.v;S.marks=[...new Set([...S.marks,...o.marks])].sort((a,b)=>a-b);for(const a of o.ayat)if(!S.ayat.some(b=>same(a,b)))S.ayat.push(a);S.ayat.sort(by);
  for(const n of o.notes){const i=S.notes.findIndex(m=>same(n,m));if(i<0)S.notes.push(n);else if(n.at>S.notes[i].at)S.notes[i]=n}S.notes.sort(by);
  for(const i in o.khatm){const a=S.khatm[i],b=o.khatm[i],times=Math.max(a?.times||0,b.times),k=!a?.days||b.days&&(b.day>a.day||b.day===a.day&&b.read>a.read)?b.days?b:a||b:a;S.khatm[i]={...k,times}}
  for(const x of o.past)if(!S.past.some(y=>y.p===x.p&&y.riw===x.riw))S.past.push(x);S.past=S.past.sort((a,b)=>b.day-a.day).slice(0,30);
  Object.assign(S,o.looks);if('ar' in o.looks)S.picked=true;save();apply();slots.forEach(keptOn);if(o.at){S.riw=sel=o.at[1];go(o.at[0])}setSheet();toast(t('copyBack'))}
async function copyIn(f){let o;try{if(f.size>2e7)throw 0;o=copyRead(await f.text())}catch{return toast(t('copyBad'))}
  const n=[[o.notes.length,'notes'],[o.ayat.length,'keptAyat'],[o.marks.length,'keptPages'],[Object.values(o.khatm).filter(k=>k.days).length,'khatms']].map(([n,k])=>`${t(k)}: ${loc(n)}`).join('<br>');askBox(t('copyQ'),`${n}<br><br>${t('copyQS')}`,t('k_back'),t('copyIn'),()=>copyMix(o))}
