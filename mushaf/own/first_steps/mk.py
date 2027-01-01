import json
d={str(p):json.load(open(f'v{p}.json')) for p in range(8,16)}
open('site/index.html','w').write('''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Our own mushaf: first trial</title><meta name="claude:search" content="A trial of eight mushaf pages, 8 to 15, copied from the 1405 AH mushaf of Madinah, for private study. The reader turns pages and switches between Hafs and Shubah, and only the words that differ change. The letters that differ in Shubah are coloured."><style>
:root{--bg:#fffdf3;--ink:#1c1a17;--soft:#7a7265;--line:#e2dac6;--mark:#1c1a17;--diff:rgb(255 0 255);--merge:rgb(0 0 255)}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#171512;--ink:#ece6d8;--soft:#a09786;--line:#3a352c;--mark:#ece6d8;--diff:color-mix(in srgb,rgb(255 0 255) 70%,white);--merge:color-mix(in srgb,rgb(0 0 255) 70%,white)}}
:root[data-theme=dark]{--bg:#171512;--ink:#ece6d8;--soft:#a09786;--line:#3a352c;--mark:#ece6d8;--diff:color-mix(in srgb,rgb(255 0 255) 70%,white);--merge:color-mix(in srgb,rgb(0 0 255) 70%,white)}
*{box-sizing:border-box;margin:0}body{background:var(--bg);color:var(--ink);font:16px/1.4 system-ui,sans-serif;min-height:100dvh;display:flex;flex-direction:column;align-items:center;-webkit-tap-highlight-color:transparent}
h1{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
main{width:min(100%,calc((100dvh - 90px)*.61),760px);min-width:min(100%,330px);padding:12px 10px 0;flex:1;touch-action:pan-y}svg{display:block;width:100%;height:auto;fill:var(--ink)}.c1{fill:var(--diff)}.c2{fill:var(--merge)}
nav{position:sticky;bottom:0;width:100%;background:var(--bg);border-top:1px solid var(--line);padding:10px 12px calc(10px + env(safe-area-inset-bottom));display:flex;flex-wrap:wrap;gap:8px;justify-content:center;align-items:center}
button{font:inherit;color:inherit;background:none;border:1px solid var(--line);border-radius:10px;min-height:44px;padding:4px 14px;cursor:pointer}button:focus-visible{outline:2px solid var(--mark);outline-offset:2px}button:disabled{opacity:.35}
.two{display:flex;border:1px solid var(--line);border-radius:10px;overflow:hidden}.two button{border:0;border-radius:0}.two [aria-pressed=true]{background:var(--ink);color:var(--bg)}
#no{min-width:3.2em;text-align:center;color:var(--soft);font-variant-numeric:tabular-nums}.go{display:flex;align-items:center;gap:4px}</style></head><body><h1>Our own mushaf: first trial</h1><main id="page" aria-label="Page of the mushaf"></main>
<nav><span class="go" dir="rtl"><button id="prev" aria-label="Previous page, الصفحة السابقة">›</button><span id="no" dir="ltr"></span><button id="next" aria-label="Next page, الصفحة التالية">‹</button></span><span class="two" dir="rtl"><button data-b="0">حفص</button><button data-b="1">شعبة</button></span></nav>
<script type="application/json" id="data">'''+json.dumps(d,separators=(',',':'))+'''</script><script>
const D=JSON.parse(document.getElementById('data').textContent),K=Object.keys(D),main=document.getElementById('page');let at=0,book=0;
const P=(d,c)=>d?`<path ${c?`class="${c}" `:''}d="${d}"/>`:'';
function show(){const p=D[K[at]];main.innerHTML=`<svg viewBox="70 0 ${p.w-140} ${p.h-90}" role="img" aria-label="Page ${K[at]}"><g transform="translate(0 ${p.h}) scale(.5 -.5)">${P(p.base)}<g class="d" data-v="0">${P(p.hafs)}</g><g class="d" data-v="1">${P(p.shubah[0])}${P(p.shubah[1],'c1')}${P(p.shubah[2],'c2')}</g></g></svg>`;no.textContent=K[at]+' / '+K.at(-1);prev.disabled=!at;next.disabled=at===K.length-1;pick(book)}
function pick(b){book=b;main.querySelectorAll('.d').forEach(e=>e.style.display=+e.dataset.v===b?'':'none');document.querySelectorAll('[data-b]').forEach(e=>e.setAttribute('aria-pressed',+e.dataset.b===b))}
const go=n=>{const t=Math.max(0,Math.min(K.length-1,at+n));if(t!==at){at=t;show()}};
prev.onclick=()=>go(-1);next.onclick=()=>go(1);document.querySelectorAll('[data-b]').forEach(e=>e.onclick=()=>pick(+e.dataset.b));
addEventListener('keydown',e=>{if(e.key==='ArrowLeft')go(1);if(e.key==='ArrowRight')go(-1)});let x0,y0;main.addEventListener('touchstart',e=>{x0=e.touches[0].clientX;y0=e.touches[0].clientY},{passive:true});main.addEventListener('touchend',e=>{const t=e.changedTouches[0],x=t.clientX-x0;if(Math.abs(x)>50&&Math.abs(x)>2*Math.abs(t.clientY-y0))go(x>0?1:-1)});show();
</script></body></html>''')
