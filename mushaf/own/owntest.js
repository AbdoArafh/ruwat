// every page of every riwayah as the app reads it
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const srv=http.createServer((q,r)=>{const n=path.join('own',q.url==='/'?'index.html':decodeURI(q.url.split('?')[0]));if(!fs.existsSync(n))return r.writeHead(404).end();let b=fs.readFileSync(n);if(n.endsWith('app.js'))b=String(b).trimEnd().slice(0,-1)+'\nwindow.D={S,load,ayatOn,ayatOf,wordsOn,realOf,hafsWord,wordIn,wordsReady,WD:()=>WD,shapes,pages,INDEX:()=>INDEX,BOOKS,linesOf}}';r.writeHead(200,{'content-type':n.endsWith('html')?'text/html':n.endsWith('js')?'text/javascript':'application/octet-stream'}).end(b)}).listen(0,async()=>{
const br=await chromium.launch(),p=await br.newPage();p.on('pageerror',e=>console.log('PAGE',e.message));p.on('console',m=>console.log(m.text()));await p.addInitScript(()=>localStorage.tqm2??=JSON.stringify({ar:true,picked:true}));await p.goto(`http://localhost:${srv.address().port}`);await p.waitForFunction(()=>{try{return D.ayatOf(10).all.length}catch{return 0}});
const books=(process.argv[2]||'10,1,2,21,3,8,15,17').split(',').map(Number);
for(const b of books){const p=await br.newPage();await p.addInitScript(()=>localStorage.tqm2??=JSON.stringify({ar:true,picked:true}));await p.goto(`http://localhost:${srv.address().port}`);await p.waitForFunction(()=>{try{return D.ayatOf(10).all.length}catch{return 0}});console.log(b,await p.evaluate(async b=>{await D.wordsReady();const A=D.ayatOf(b),seen=new Map(),bad=[];let words=0,marks=0,ay=new Set();
 for(let n=1;n<=604;n++){const g={n,book:b,p:(await D.load(n))(b)},on=D.ayatOn(g),w=D.wordsOn(g);marks+=w.filter(x=>x.mark).length;if(w.filter(x=>x.mark).length!==A.pages[n-1])bad.push('marks '+n);
  for(const a of on.list){ay.add(a.o);if(!A.all[a.o])bad.push('no ayah '+n)}
  const L=g.p.L,ids=new Set();let c=0;for(let i=0;i<L.length;i+=4){const h=D.shapes[L[i]];if(h.w>=0)ids.add(h.w)}c=ids.size;const r=w.filter(x=>x.real).length;if(r!==c)bad.push(`words ${n}: ${r} of ${c}`);words+=r;for(const i of ids)seen.set(i,n);
  // the words of an ayah follow the words of Hafs
  delete D.pages[n];for(let i=30;i<D.shapes.length;i++)D.shapes[i].d=''}
 const total=D.WD().count.reduce((a,b)=>a+b);return JSON.stringify({ayat:A.all.length,listed:ay.size,marks,words,total,missing:[...Array(total).keys()].filter(i=>!seen.has(i)).slice(0,12),bad:bad.slice(0,12),nbad:bad.length})},b));await p.close()}
// there and back: a word of one mushaf -> Hafs -> the same word
console.log(await p.evaluate(async()=>{let bad=[],n=0;for(const b of [1,2,7,15,21])for(const o of [0,3,6,7,100,290,1500,3000,5000,6100]){const l=await D.realOf(b,o);for(let i=0;i<l.length;i+=3){const h=await D.hafsWord(b,o,i),r=await D.wordIn(b,h);n++;if(r.length!==1||r[0].o!==o||r[0].i!==i)bad.push([b,o,i,h,r.length])}}return JSON.stringify([n,bad.slice(0,6),bad.length])}));
await br.close();srv.close()});
