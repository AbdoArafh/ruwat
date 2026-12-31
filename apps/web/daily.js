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
function seen(){if(S.page!==sat){sat=S.page;since=Date.now()}partShow()}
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
