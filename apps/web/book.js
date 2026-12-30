// ---- a book on the qiraat, read live ----
// The qiraat section of Al-Mawsuah al-Quraniyyah, one printed page or a few at a time, from the official Quranpedia API,
// which is free for apps. Nothing of its text is in this repository or kept by the app. shared/qiraat_book.json holds
// numbers only: which printed page has which ayah. This part is also run by mushaf/qiraat_book.js, which makes that file.
const BONE=s=>s.replace(/[^\u0621-\u063a\u0641-\u064a]|[اأإآءئؤىيو]/g,'').replace(/ة/g,'ه');
// a page may end inside a sentence
const joinP=l=>l.reduce((s,p)=>s+(s?/[.:]\s*$/.test(s)?'\n':' ':'')+p.trim(),'');
const partOf=(text,s)=>{const at=[...text.matchAll(/- *(\d+) *- *(?:سورة|فاتحة)(?=\s)/g)],i=at.findIndex(m=>+m[1]===s);const next=at.find((m,j)=>i>=0?j>i:+m[1]===s+1);return text.slice(i<0?0:at[i].index,next?.index)};
// The headings of ayat in the text of a surah: a number, then words of the ayah. The words decide, because some
// numbers are misprinted. `ayat` are the bare letters of the surah in Hafs, and `last` is where the text begins.
function headsOf(text,ayat,last=1){const b=ayat.map(BONE),out=[];
  for(const m of text.matchAll(/(?<!\d)(\d{1,3}(?:\s*[،,]\s*\d{1,3})*)\s*- *(\([^)]{3,}|[^\n:]{8,})/g)){const open=m[2][0]==='(',v=(m[2].slice(0,40).match(/[\u064b-\u0652]/g)||[]).length;if(!open&&v<6)continue;
    const n=m[1].match(/\d+/g).map(Number),q=BONE(m[2].replace(/^\(\s*(\.\.\.)?/,'')),has=(i,k)=>i>=1&&i<=b.length&&q.length>=3&&b[i-1].includes(q.slice(0,k));
    let f=n[0]>=last&&has(n[0],6)?n[0]:0;
    if(!f)for(const k of[60,40,28,16,10]){if(q.length<k&&k>16)continue;const c=b.map((_,i)=>i+1).filter(i=>i>=last-3&&has(i,k));if(q.length>=5&&c.length===1||q.length>=8&&c.length&&k===10){f=c.includes(n[0])?n[0]:c[0];break}}
    if(!f&&n[0]>=last&&n[0]<=Math.min(b.length,last+25)&&(open||v>8))f=n[0];
    if(!f)continue;const l=n.length>1&&f===n[0]&&n.at(-1)>f&&n.at(-1)<=b.length?n.at(-1):f;out.push({at:m.index,f,l,n:n[0]});last=Math.max(last,f)}
  return out}
// what the text says on one ayah; the pages may begin in another ayah, so nearby beginnings are tried
function onAyah(text,s,ayat,a){const x=partOf(text,s);for(const last of[a-3,1,a]){const h=headsOf(x,ayat,Math.max(1,last)),l=h.flatMap((m,i)=>m.f<=a&&a<=m.l?[x.slice(m.at,h[i+1]?.at).replace(/^[\d\s،,]+- */,'').trim()]:[]);if(l.length)return l}return[]}
// ---- end of the shared part ----
// It opens in place under the notes on the word, only after a tap. It then stays open until closed or the app is left.
const BK={on:false,index:null,got:new Map()};
const bookIndex=()=>BK.index??=json('qiraat_book.json').catch(e=>{BK.index=null;throw e});
function bookPages(book,v,p,n){const k=[v,p,n].join();let job=BK.got.get(k);if(!job){const c=new AbortController(),t=setTimeout(()=>c.abort(),20000);
    job=fetch(`https://api.quranpedia.net/v2/books/${book}/passages?volume=${v}&from_page=${p}&per_page=${n}`,{signal:c.signal,referrerPolicy:'no-referrer'}).then(async r=>{if(!r.ok)throw Error(r.status);const l=(await r.json()).data;if(l.length!==n||l[0].page!==p)throw Error('other pages');return l.map(x=>x.text)}).finally(()=>clearTimeout(t));
    job.catch(()=>BK.got.delete(k));BK.got.set(k,job);if(BK.got.size>60)BK.got.delete(BK.got.keys().next().value)}return job}
async function bookSays(h){const s=surahOfHafs(h),a=h-HF[s]+1,[x,ix]=await Promise.all([bookIndex(),indexed()]),rows=x.surahs[s-1].filter(r=>r[0]<=a&&a<=r[1]);if(!rows.length)return null;
  const from=h=>ix.every.slice(ix.ayah[h],ix.ayah[h+1]??ix.every.length).join(' '),ayat=Array.from({length:HF[s+1]??ix.ayah.length},(_,i)=>i).slice(HF[s]).map(from),say=[];
  for(const[,,v,...runs]of rows){const l=[];for(let i=0;i<runs.length;i+=2)l.push(...await bookPages(x.book,v,runs[i],runs[i+1]));for(const t of onAyah(joinP(l),s,ayat,a))if(!say.includes(t))say.push(t)}
  if(!say.length)throw Error('not there');return{say,v:rows[0][2],p:rows[0][3],url:`https://quranpedia.net/book/${x.book}/${rows[0][2]}/${rows[0][3]}`}}
// The book quotes the whole ayah before the first word. The ayah is already on the page, so it is left out here.
const justWord=(l,i,all)=>{if(i)return[l];const m=l.match(/^(?:\([^)]*\)|.*[\u064b-\u0652]\S*)\s+([^\u064b-\u0652]+:)\s*$/);if(m)return[m[1]];return/^\([^)]*\)\s*$|[\u064b-\u0652]\S*\s*$/.test(l)&&/:\s*$/.test(all[1]||'')?[]:[l]};
const bookHtml=({say,v,p,url})=>say.map(t=>t.replace(/ +(?=\d{1,2}- *\D)/g,'\n').split('\n').filter(l=>l.trim()).flatMap(justWord).map(l=>{l=escT(l.trim()).replace(/\d+/g,n=>num(n));if(/^و?قر[ئى][^ ]{0,3}:$/.test(l))return`<p class="rq">${l}</p>`;return/:$/.test(l)?`<h4>${l.slice(0,-1)}</h4>`:`<p>${l}</p>`}).join('')).join('')+`<p class="by">الموسوعة القرآنية، إبراهيم الأبياري، ج ${num(v)}، ص ${num(p)}<br><a href="${url}" target="_blank" rel="noopener">quranpedia.net</a></p>`;
const bookRow=h=>`<div class="bk" data-h="${h}" lang="ar" dir="rtl"><button class="out" aria-expanded="${BK.on}"><span>القراءات في الموسوعة القرآنية للأبياري<small>تُقرأ من موقع quranpedia.net، وتحتاج إلى إنترنت</small></span>${svg('down')}</button><div class="tx"></div></div>`;
async function fillBook(e){const x=e.lastChild,h=+e.dataset.h;e.firstChild.setAttribute('aria-expanded',BK.on);if(!BK.on){x.innerHTML='';e.was='';return}if(e.was)return;e.was=1;const slow=setTimeout(()=>{if(e.was===1)x.innerHTML=`<p class="say in">${T.ar.bookWait}</p>`},260);
  try{const d=await bookSays(h);if(BK.on)x.innerHTML=d?bookHtml(d):`<p class="say">${T.ar.bookNone}</p>`}catch{if(BK.on)x.innerHTML=`<p class="say">${T.ar.fail1} <button data-bk>${T.ar.again}</button></p>`;e.was=0}finally{clearTimeout(slow);if(e.was)e.was=2}}
const fillBooks=()=>rd.querySelectorAll('.bk').forEach(fillBook);
app.addEventListener('click',e=>{const b=e.target.closest('.bk button');if(!b)return;if(!('bk'in b.dataset))BK.on=!BK.on;fillBooks()});
