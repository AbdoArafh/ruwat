const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const srv=http.createServer((q,r)=>{const n=path.join('own',q.url==='/'?'index.html':decodeURI(q.url.split('?')[0]));if(!fs.existsSync(n))return r.writeHead(404).end();let b=fs.readFileSync(n);if(n.endsWith('app.js'))b=String(b).trimEnd().slice(0,-1)+'\nwindow.D={S,cur,ayatOf,wordsOn,ayatOn,go,SEL:()=>SEL,shown,sheet,R}}';r.writeHead(200,{'content-type':n.endsWith('html')?'text/html':n.endsWith('js')?'text/javascript':'application/octet-stream'}).end(b)}).listen(0,async()=>{
const br=await chromium.launch(),c=await br.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true}),p=await c.newPage();p.on('pageerror',e=>console.log('PAGE',e.message));p.on('response',r=>r.status()>399&&console.log(r.status(),r.url().split('/').slice(3).join('/')));await p.addInitScript(()=>localStorage.tqm2??=JSON.stringify({ar:true,picked:true,page:50,riw:1,tip:false}));await p.goto(`http://localhost:${srv.address().port}`);await p.waitForTimeout(3500);
const spot=(i)=>p.evaluate(i=>{const g=D.cur().geo[0],w=D.wordsOn(g).filter(w=>w.real)[i],y=D.ayatOn(g).ys[w.l];return[g.x+((w.x0+w.x1)/2-g.p.box[0])*g.s,g.y+(y-300-g.p.box[1])*g.s]},i);
const s=async n=>p.screenshot({path:`tap_${n}.png`});
let q=await spot(20);await p.mouse.move(...q);await p.mouse.down();await p.waitForTimeout(800);await p.mouse.up();await p.waitForTimeout(1500);console.log('hold',await p.evaluate(()=>JSON.stringify(D.SEL())));await s('word');
q=await spot(45);await p.mouse.click(...q);await p.waitForTimeout(1500);console.log('tap other',await p.evaluate(()=>JSON.stringify(D.SEL())));await s('ayah');
await p.keyboard.press('Escape');await p.waitForTimeout(600);
await p.evaluate(()=>D.sheet('sFind'));await p.waitForTimeout(900);await p.fill('#q','يخادعون');await p.waitForTimeout(1800);await s('find');
await br.close();srv.close()});
