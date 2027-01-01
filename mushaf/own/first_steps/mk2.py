import json
P={}
for p in range(8,16):
    w=json.load(open(f'b{p}.json'));x=[]
    pp=json.load(open(f'pp{p}.json'));L=min(u[1]-u[4][2]/2/v['sx'] for v in pp for u in v['parts'])*4;R=max(u[1]+u[4][2]/2/v['sx'] for v in pp for u in v['parts'])*4
    fx=[v['frame'][0] for v in w if v['kind']=='N'];L=min([L]+[f-76 for f in fx]);R=max([R]+[f+76 for f in fx]);T=min(u[2]-u[4][3]/2/v['sy'] for v in pp for u in v['parts'])*4;B=max(u[2]+u[4][3]/2/v['sy'] for v in pp for u in v['parts'])*4;B=max([B]+[v['frame'][1]+100 for v in w if v['kind']=='N'])
    P[p]=dict(box=[round(L-22),round(T-20),round(R-L+44),round(B-T+40)],words=w);print(p,P[p]['box'])
d=dict(frame=json.load(open('fr.json')),pages=P)
open('site/index.html','w').write('''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Our own mushaf: first trial</title><meta name="claude:search" content="A trial of eight mushaf pages, 8 to 15, copied from the 1405 AH mushaf of Madinah, for private study. The reader turns pages and switches between Hafs and Shubah, and only the words that differ change. The letters that differ in Shubah are coloured."><style>
:root{--bg:#fffdf3;--ink:#1c1a17;--soft:#7a7265;--line:#e2dac6;--mark:#1c1a17;--diff:rgb(255 0 255);--merge:rgb(0 0 255)}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#171512;--ink:#ece6d8;--soft:#a09786;--line:#3a352c;--mark:#ece6d8;--diff:color-mix(in srgb,rgb(255 0 255) 70%,white);--merge:color-mix(in srgb,rgb(0 0 255) 70%,white)}}
:root[data-theme=dark]{--bg:#171512;--ink:#ece6d8;--soft:#a09786;--line:#3a352c;--mark:#ece6d8;--diff:color-mix(in srgb,rgb(255 0 255) 70%,white);--merge:color-mix(in srgb,rgb(0 0 255) 70%,white)}
*{box-sizing:border-box;margin:0}body{background:var(--bg);color:var(--ink);font:16px/1.4 system-ui,sans-serif;min-height:100dvh;display:flex;flex-direction:column;align-items:center;-webkit-tap-highlight-color:transparent}
h1{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
main{width:min(100%,calc((100dvh - 90px)*.61),760px);min-width:min(100%,330px);padding:12px 10px 0;flex:1;touch-action:pan-y}svg{display:block;width:100%;height:auto;fill:var(--ink)}.c1{fill:var(--diff)}.c2{fill:var(--merge)}
.gr{fill:#5aa673}.go2{fill:#9a7a40}.fk{fill:#1c1a17}:root[data-theme=dark] .fk{fill:#0c0b09}@media(prefers-color-scheme:dark){:root:not([data-theme=light]) .fk{fill:#0c0b09}}
nav{position:sticky;bottom:0;width:100%;background:var(--bg);border-top:1px solid var(--line);padding:10px 12px calc(10px + env(safe-area-inset-bottom));display:flex;flex-wrap:wrap;gap:8px;justify-content:center;align-items:center}
button{font:inherit;color:inherit;background:none;border:1px solid var(--line);border-radius:10px;min-height:44px;padding:4px 14px;cursor:pointer}button:focus-visible{outline:2px solid var(--mark);outline-offset:2px}button:disabled{opacity:.35}
.two{display:flex;border:1px solid var(--line);border-radius:10px;overflow:hidden}.two button{border:0;border-radius:0}.two [aria-pressed=true]{background:var(--ink);color:var(--bg)}
#no{min-width:3.2em;text-align:center;color:var(--soft);font-variant-numeric:tabular-nums}.go{display:flex;align-items:center;gap:4px}</style></head><body><h1>Our own mushaf: first trial</h1><main id="page" aria-label="Page of the mushaf"></main>
<nav><span class="go" dir="rtl"><button id="prev" aria-label="Previous page, الصفحة السابقة">›</button><span id="no" dir="ltr"></span><button id="next" aria-label="Next page, الصفحة التالية">‹</button></span><span class="two" dir="rtl"><button data-b="0">حفص</button><button data-b="1">شعبة</button></span></nav>
<script type="application/json" id="data">'''+json.dumps(d,separators=(',',':'))+'''</script><script>
const D=JSON.parse(document.getElementById('data').textContent),F=D.frame,K=Object.keys(D.pages),main=document.getElementById('page');let at=0,book=0;
const P=(d,c,t)=>`<path ${c?`class="${c}" `:''}transform="${t}" d="${d}"/>`,W=l=>(l||[]).map(([d,x,y,a,b,k])=>P(d,k?'c'+k:'',`translate(${x} ${y}) scale(${a} ${b})`)).join('');
const N=([x,y])=>`<g transform="translate(${x-34*4} ${y-34*4}) scale(${F.unit*4}) translate(0 ${F.size}) scale(.5 -.5)"><path class="gr" d="${F.green}"/><path class="go2" d="${F.gold}"/><path class="fk" d="${F.black}"/></g>`;
function show(){const p=D.pages[K[at]],b=p.box;main.innerHTML=`<svg viewBox="${b.join(' ')}" role="img" aria-label="Page ${K[at]}">${p.words.map(w=>w.kind==='N'?N(w.frame)+W(w.all):w.all?`<g>${W(w.all)}</g>`:`<g class="d" data-v="0">${W(w.hafs)}</g><g class="d" data-v="1">${W(w.shubah)}</g>`).join('')}</svg>`;no.textContent=K[at]+' / '+K.at(-1);prev.disabled=!at;next.disabled=at===K.length-1;pick(book)}
function pick(b){book=b;main.querySelectorAll('.d').forEach(e=>e.style.display=+e.dataset.v===b?'':'none');document.querySelectorAll('[data-b]').forEach(e=>e.setAttribute('aria-pressed',+e.dataset.b===b))}
const go=n=>{const t=Math.max(0,Math.min(K.length-1,at+n));if(t!==at){at=t;show()}};
prev.onclick=()=>go(-1);next.onclick=()=>go(1);document.querySelectorAll('[data-b]').forEach(e=>e.onclick=()=>pick(+e.dataset.b));
addEventListener('keydown',e=>{if(e.key==='ArrowLeft')go(1);if(e.key==='ArrowRight')go(-1)});let x0,y0;main.addEventListener('touchstart',e=>{x0=e.touches[0].clientX;y0=e.touches[0].clientY},{passive:true});main.addEventListener('touchend',e=>{const t=e.changedTouches[0],x=t.clientX-x0;if(Math.abs(x)>50&&Math.abs(x)>2*Math.abs(t.clientY-y0))go(x>0?1:-1)});show();
</script></body></html>''')
