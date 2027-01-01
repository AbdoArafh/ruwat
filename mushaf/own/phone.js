// the trial on a pretended Android phone: touch, its screen size, its sharpness
const {chromium,devices}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');const R='upload/';
const srv=http.createServer((q,r)=>{const n=path.join(R,q.url==='/'?'index.html':decodeURI(q.url.split('?')[0]));if(!fs.existsSync(n)){console.log('404',q.url);return r.writeHead(404).end()}const e=n.split('.').pop();r.writeHead(200,{'content-type':{html:'text/html',js:'text/javascript',json:'application/json'}[e]||'application/octet-stream'}).end(fs.readFileSync(n))}).listen(0,async()=>{
const br=await chromium.launch(),U=`http://localhost:${srv.address().port}`;let err=0;
const mk=async(d,n,i)=>{const c=await br.newContext({...devices[d],locale:'ar-EG',serviceWorkers:'block'}),p=await c.newPage();p.on('pageerror',e=>{err++;console.log('PAGE',e.message)});p.on('console',m=>{if(m.type()==='error'){err++;console.log('ERR',m.text().slice(0,200))}});await p.addInitScript(([n,i])=>{localStorage.tqm2??=JSON.stringify({ar:true,picked:true,riw:i,page:n})},[n,i]);const t=Date.now();await p.goto(U);await p.waitForTimeout(3000);return [c,p]};
const st=p=>p.evaluate(()=>{const s=JSON.parse(localStorage.tqm2);return [s.page,s.riw]});
// index in the list: 0 Qalun 1 Warsh 2 Asbahani 3 Bazzi … 
for(const [d,n,i,f] of [['Pixel 5',1,10,'a'],['Pixel 5',2,1,'b'],['Pixel 5',416,1,'c'],['Pixel 5',418,0,'d'],['Pixel 5',552,2,'e'],['Galaxy S9+',264,2,'f'],['Pixel 5 landscape',262,7,'g'],['Galaxy Tab S4',360,1,'h']]){const [c,p]=await mk(d,n,i);console.log(d,n,i,await st(p));await p.screenshot({path:`ph_${f}.png`});await c.close()}
// swipe with a finger, then hold the mushaf button and slide
const [c,p]=await mk('Pixel 5',264,1),s=await c.newCDPSession(p),T=(type,x,y)=>s.send('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x,y}]}),{width:W,height:H}=p.viewportSize();
const swipe=async(a,b)=>{await T('touchStart',a,H/2);for(let i=1;i<=8;i++){await T('touchMove',a+(b-a)*i/8,H/2);await p.waitForTimeout(16)}await T('touchEnd');await p.waitForTimeout(900)};
for(let i=0;i<5;i++)await swipe(W*.2,W*.85);console.log('five swipes right',await st(p));for(let i=0;i<2;i++)await swipe(W*.85,W*.2);console.log('two swipes left',await st(p));
const b=await p.locator('#pick').boundingBox(),x=b.x+b.width/2,y=b.y+b.height/2;await T('touchStart',x,y);await p.waitForTimeout(500);for(let i=1;i<=12;i++){await T('touchMove',x,y-i*12);await p.waitForTimeout(25)}await p.screenshot({path:'ph_i.png'});await T('touchEnd');await p.waitForTimeout(900);console.log('hold and slide',await st(p));await p.screenshot({path:'ph_j.png'});
// a long press on a word
await T('touchStart',W*.5,H*.4);await p.waitForTimeout(700);await T('touchEnd');await p.waitForTimeout(900);await p.screenshot({path:'ph_k.png'});
// every riwayah in turn on one page, timed
let worst=0;for(let i=0;i<20;i++){const t=await p.evaluate(async()=>{const k=document.getElementById('pick');k.focus();const t=performance.now();k.dispatchEvent(new KeyboardEvent('keydown',{key:'ArrowDown',bubbles:true}));await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return performance.now()-t});worst=Math.max(worst,t);await p.waitForTimeout(150)}console.log('switch, slowest ms',Math.round(worst),await st(p));
console.log('errors',err);await br.close();process.exit()})
