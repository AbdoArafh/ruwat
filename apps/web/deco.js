// Decoration around the page: a band above with surah and juz, a band below with riwayah and page, and a heading
// before every surah, where the printed pages leave a place for it. All of it is drawn here from simple shapes.
// It never touches the text: headings only push lines apart.
const TAU=Math.PI*2,BAND=31;
let C;// the colours of the current theme
const tones=th=>{const n=th==='dark'||th==='black';return{paper:PAPER[th],ink:INK[th],tint:n?'#1b2636':'#e9eef6',pale:n?'#2c261d':'#f3e7c6',blue:'#1d4f91',deep:'#143a6d',line:n?'#8db4ec':'#1d4f91',gold:n?'#b08a3a':'#c49a3c',leaf:n?'#b5964d':'#e2bf6a',dark:n?'#15110a':'#141414',brown:'#6b5526',red:n?'#c0564c':'#a8372f',copper:n?'#8a5c3d':'#cf9566',edge:n?'#0d0a08':'#3a2d26',cream:n?'#c9bcae':'#fdfaf5',plate:n?'#241f1b':'#ebe4df',taupe:n?'#8f8078':'#8d7f78'}};
const shape=(g,f,c,lw,s)=>{g.beginPath();f();if(c){g.fillStyle=c;g.fill()}if(lw){g.lineWidth=lw;g.strokeStyle=s;g.stroke()}};
const star=(g,x,y,r,n,k,c,lw,s)=>shape(g,()=>{for(let i=0;i<n*2;i++){const a=i*Math.PI/n,R=i%2?r*k:r;g.lineTo(x+R*Math.cos(a),y+R*Math.sin(a))}g.closePath()},c,lw,s);
const dot=(g,x,y,r,c,lw,s)=>shape(g,()=>g.arc(x,y,r,0,TAU),c,lw,s);
const rect=(g,x,y,w,h,c,lw,s)=>shape(g,()=>g.rect(x,y,w,h),c,lw,s);
const gem=(g,x,y,a,b,c)=>shape(g,()=>{g.moveTo(x-a,y);g.lineTo(x,y-b);g.lineTo(x+a,y);g.lineTo(x,y+b);g.closePath()},c);
const leaf=(g,x,y,a,l,c,w=.34,t=.35)=>{g.save();g.translate(x,y);g.rotate(a);shape(g,()=>{g.moveTo(0,0);g.bezierCurveTo(l*.25,-l*w,l*.75,-l*w*1.05,l,-l*t*.5);g.bezierCurveTo(l*.7,-l*w*.15,l*.45,l*w*.75,0,0)},c);g.restore()};
const flower=(g,x,y,r,c,mid)=>{for(let i=0;i<5;i++){const q=.3+i*TAU/5;shape(g,()=>g.ellipse(x+Math.cos(q)*r*.58,y+Math.sin(q)*r*.58,r*.46,r*.34,q,0,TAU),c)}dot(g,x,y,r*.27,mid)};
// a plate with pointed, lobed ends
const plate=(g,x,y,w,h,c,lw,s)=>shape(g,()=>{const r=h/2;for(const m of[1,-1]){const X=v=>x+w/2+m*(w/2-v*r),Y=v=>y+r-m*r+m*v*r;m>0?g.moveTo(x+r*1.5,y):0;g.lineTo(X(1.5),Y(0));g.bezierCurveTo(X(1.1),Y(.05),X(1.05),Y(.5),X(.62),Y(.55));g.bezierCurveTo(X(.3),Y(.6),X(.25),Y(.92),X(0),Y(1));g.bezierCurveTo(X(.25),Y(1.08),X(.3),Y(1.4),X(.62),Y(1.45));g.bezierCurveTo(X(1.05),Y(1.5),X(1.1),Y(1.95),X(1.5),Y(2))}g.closePath()},c,lw,s);
// text that shrinks to fit
const label=(g,text,x,y,size,max,c,font)=>{g.font=`${size}px ${font}`;const w=g.measureText(text).width;if(w>max)g.font=`${size*max/w}px ${font}`;g.fillStyle=c;g.textAlign='center';g.direction=S.ar||font==='Marker'?'rtl':'ltr';g.textBaseline='alphabetic';g.fillText(text,x,y+Math.min(1,max/w)*size*.3)};
const words=()=>S.ar?'Mushaf':'Ui';
// a motif repeated a whole number of times down both sides
const sides=(g,x,y,w,h,b,size,put)=>{const n=Math.round(h/size),s=h/n;for(let i=0;i<n;i++)for(const[X,a]of[[x+b/2,-1],[x+w-b/2,1]]){g.save();g.translate(X,y+(i+.5)*s);g.rotate(a*Math.PI/2);put(s,b);g.restore()}};
const along=(w,size,put)=>{const n=Math.round(w/size/2)*2+1,s=w/n;for(let i=0;i<n;i++)put((i+.5)*s,i-(n-1)/2)};
// copper lace: scallops outside, a straight edge inside. Drawn for an outer edge at the top
function lace(g,x,y,w,h){const n=Math.max(1,Math.round(w/h/1.9)),a=w/n/2;g.save();g.translate(x,y+h);g.scale(1,-1);
  const Y=v=>v*h,edge=()=>{g.moveTo(0,0);g.lineTo(0,Y(.62));for(let i=0;i<n;i++){const X=v=>(i*2+1+v)*a;g.bezierCurveTo(X(-.98),Y(.9),X(-.5),Y(.98),X(-.4),Y(.72));g.bezierCurveTo(X(-.27),Y(.72),X(-.1),Y(.84),X(0),Y(1));g.bezierCurveTo(X(.1),Y(.84),X(.27),Y(.72),X(.4),Y(.72));g.bezierCurveTo(X(.5),Y(.98),X(.98),Y(.9),X(1),Y(.62))}g.lineTo(w,0);g.closePath()};
  shape(g,edge,C.copper);g.save();g.beginPath();edge();g.clip();
  const vine=(f,lw)=>{shape(g,f,null,lw+1.5,C.edge);shape(g,f,null,lw,C.cream)};
  for(let i=0;i<n;i++){const X=v=>(i*2+1+v)*a,k=h*.058;for(const m of[1,-1]){const Z=v=>X(m*v);
      vine(()=>{g.moveTo(Z(1),Y(0));g.bezierCurveTo(Z(.72),Y(.22),Z(.78),Y(.42),Z(.52),Y(.44));g.bezierCurveTo(Z(.3),Y(.46),Z(.3),Y(.74),Z(0),Y(.9))},k);
      vine(()=>{g.moveTo(Z(0),Y(.3));g.bezierCurveTo(Z(.22),Y(.02),Z(.6),Y(-.02),Z(.86),Y(.32))},k);
      vine(()=>{g.moveTo(Z(1),Y(.55));g.bezierCurveTo(Z(.95),Y(.82),Z(.6),Y(.86),Z(.62),Y(.66));g.bezierCurveTo(Z(.64),Y(.56),Z(.76),Y(.6),Z(.72),Y(.67))},k*.85);
      // half palmettes
      const pal=f=>shape(g,f,C.cream,.8,C.edge);
      pal(()=>{g.moveTo(Z(.12),Y(.2));g.bezierCurveTo(Z(.3),Y(.26),Z(.24),Y(.44),Z(.24),Y(.6));g.bezierCurveTo(Z(.36),Y(.42),Z(.34),Y(.3),Z(.62),Y(.24));g.bezierCurveTo(Z(.42),Y(.16),Z(.26),Y(.1),Z(.12),Y(.2))});
      pal(()=>{g.moveTo(Z(1),Y(.4));g.bezierCurveTo(Z(.88),Y(.42),Z(.84),Y(.54),Z(.74),Y(.5));g.bezierCurveTo(Z(.8),Y(.38),Z(.88),Y(.32),Z(1),Y(.32))})}
    // a flower in the middle, then a bud between scallops
    for(let j=0;j<5;j++)leaf(g,X(0),Y(.52),Math.PI/2+j*TAU/5,h*.17,j?C.taupe:C.cream,.3,0);dot(g,X(0),Y(.52),h*.045,C.edge)}
  for(let i=0;i<=n;i++){const X=i*2*a;shape(g,()=>{g.moveTo(X-h*.1,Y(.56));g.quadraticCurveTo(X-h*.07,Y(.72),X,Y(.8));g.quadraticCurveTo(X+h*.07,Y(.72),X+h*.1,Y(.56));g.quadraticCurveTo(X,Y(.5),X-h*.1,Y(.56))},C.taupe,.8,C.edge);for(const m of[1,-1])dot(g,X+m*h*.055,Y(.36),h*.045,C.cream,.7,C.edge)}
  g.restore();shape(g,edge,null,1.3,C.edge);g.restore()}
// the plates of the copper bands: wide at the straight edge, drawn in at the scallops
const bracket=(g,x,y,w,h)=>{const f=()=>{for(const m of[-1,1]){const X=v=>x+w/2+m*(w/2-v*h),q=m<0?[[0,1],[.12,.86,.1,.62,.34,.56],[.5,.5,.42,.16,.72,0]]:[[.72,0],[.42,.16,.5,.5,.34,.56],[.1,.62,.12,.86,0,1]];g[m<0?'moveTo':'lineTo'](X(q[0][0]),y+q[0][1]*h);for(const c of q.slice(1))g.bezierCurveTo(X(c[0]),y+c[1]*h,X(c[2]),y+c[3]*h,X(c[4]),y+c[5]*h)}g.closePath()};shape(g,f,C.plate,3.4,C.edge);shape(g,f,C.plate,1.6,C.cream)};

const DECO={
  copper:{side:0,mark:()=>C.taupe,pick:()=>[C.plate,C.ink,C.copper],
    band(g,x,y,w,h,up){g.save();if(!up){g.translate(0,y*2+h);g.scale(1,-1)}lace(g,x,y,w,h-4);rect(g,x-2,y+h-4,w+4,3.4,C.plate,1,C.edge);g.restore()},
    slot(g,x,y,w,h,up){g.save();if(!up){g.translate(0,y*2+h);g.scale(1,-1)}bracket(g,x,y,w,h-4.5);g.restore()},text:()=>C.ink,
    page(g,x,y,r){shape(g,()=>{const a=r*1.45,b=r*.86;g.moveTo(x-a,y);g.quadraticCurveTo(x-a*.9,y-b*.4,x-a*.62,y-b);g.lineTo(x+a*.62,y-b);g.quadraticCurveTo(x+a*.9,y-b*.4,x+a,y);g.quadraticCurveTo(x+a*.9,y+b*.4,x+a*.62,y+b);g.lineTo(x-a*.62,y+b);g.quadraticCurveTo(x-a*.9,y+b*.4,x-a,y)},C.plate,1.5,C.edge)},
    head(g,x,y,w,h){lace(g,x,y,w,h/2);g.save();g.translate(0,y*2+h);g.scale(1,-1);lace(g,x,y,w,h/2);g.restore();plate(g,x+w*.2,y+h*.06,w*.6,h*.88,C.cream,3,C.edge);plate(g,x+w*.2,y+h*.06,w*.6,h*.88,C.plate,1.4,C.cream)}},
  geometric:{side:12,mark:()=>C.line,pick:()=>[C.paper,C.ink,C.line],
    side_(g,x,y,w,h,b){rect(g,x,y,b,h,C.tint,1,C.line);rect(g,x+w-b,y,b,h,C.tint,1,C.line);sides(g,x,y,w,h,b,17,(s,b)=>{star(g,0,0,b*.36,8,.72,C.line);dot(g,0,0,b*.12,C.paper);star(g,s/2,0,b*.2,4,.5,C.gold)})},
    band(g,x,y,w,h){rect(g,x,y,w,h,C.tint);along(w,17,X=>{star(g,x+X,y+h/2,5,8,.72,C.line);dot(g,x+X,y+h/2,1.7,C.paper)});rect(g,x,y,w,h,null,2,C.line)},
    slot(g,x,y,w,h){plate(g,x,y+2.5,w,h-5,C.paper,1.2,C.gold)},text:()=>C.ink,page(g,x,y,r){star(g,x,y,r*1.16,16,.88,C.line);dot(g,x,y,r*.92,C.paper,1,C.gold)},
    head(g,x,y,w,h){rect(g,x,y,w,h,C.tint);g.save();g.beginPath();g.rect(x,y,w,h);g.clip();const u=h/2;for(let j=0;j<3;j++)along(w,u,X=>{const a=x+X+(j%2?u/2:0),b=y+j*u;star(g,a,b,u*.34,8,.72,C.line);dot(g,a,b,u*.1,C.paper);star(g,a+u/2,b,u*.17,4,.5,C.gold)});g.restore();plate(g,x+w*.19,y+2.5,w*.62,h-5,C.paper,2.2,C.gold);rect(g,x,y,w,h,null,1.4,C.line)}},
  ottoman:{side:6,mark:()=>C.gold,pick:()=>[C.leaf,C.dark,C.gold],
    side_(g,x,y,w,h,b){for(const X of[x+b/2,x+w-b/2]){rect(g,X-1.7,y,3.4,h,C.gold);for(const d of[-3,3])rect(g,X+d-.3,y,.6,h,C.brown)}},
    band(g,x,y,w,h){rect(g,x,y,w,h,C.blue);along(w,17,X=>{for(const m of[0,Math.PI])leaf(g,x+X,y+h/2,m+.5,8,C.leaf);flower(g,x+X,y+h/2,3.8,'#fff',C.red)});rect(g,x,y,w,h,null,2.4,C.gold);rect(g,x+2.5,y+2.5,w-5,h-5,null,.6,C.brown)},
    slot(g,x,y,w,h){plate(g,x,y+2.5,w,h-5,C.leaf,1,C.brown)},text:()=>C.dark,page(g,x,y,r){star(g,x,y,r*1.16,16,.88,C.gold);dot(g,x,y,r*.92,C.leaf,1,C.brown)},
    head(g,x,y,w,h){rect(g,x,y,w,h,C.blue);const cw=w*.5,sw=(w-cw)/2+14,at=t=>[5+t*sw,Math.sin(t*TAU*1.25)*h*.25];for(const m of[1,-1]){g.save();g.translate(m>0?x:x+w,y+h/2);g.scale(m,1);shape(g,()=>{for(let i=0;i<=40;i++)g.lineTo(...at(i/40))},null,1,C.gold);for(let i=0;i<9;i++){g.save();g.translate(...at((i+.4)/9));g.scale(1,i%2?1:-1);leaf(g,0,0,.75,h*.27,C.leaf);g.restore()}flower(g,...at(.6),h*.17,'#fff',C.red);g.restore()}
      plate(g,x+(w-cw)/2,y+3,cw,h-6,C.leaf,1,C.brown);rect(g,x,y,w,h,null,2.6,C.gold);rect(g,x+2.2,y+2.2,w-4.4,h-4.4,null,.6,C.brown)}},
  mamluk:{side:11,mark:()=>C.gold,pick:()=>[C.deep,'#f4dda0',C.gold],
    side_(g,x,y,w,h,b){for(const X of[x,x+w-b])rect(g,X,y,b,h,C.blue,1.2,C.gold);sides(g,x,y,w,h,b,18,(s,b)=>{const a=b*.27,st=(p,f,t)=>{for(const[lw,c]of[[b*.17+1.1,C.deep],[b*.17,C.leaf]])shape(g,()=>{for(let i=0;i<=10;i++){const q=f+(t-f)*i/10;g.lineTo(-s/2+s*q,p*a*Math.sin(TAU*q))}},null,lw,c)};st(1,0,.5);st(-1,0,.5);st(-1,.5,1);st(1,.5,1);st(1,.36,.64)})},
    band(g,x,y,w,h){rect(g,x,y,w,h,C.blue);along(w,17,X=>{for(const q of[0,Math.PI/4]){g.save();g.translate(x+X,y+h/2);g.rotate(q);rect(g,-5,-5,10,10,null,.8,C.leaf);g.restore()}star(g,x+X,y+h/2,3,8,.6,C.red)});rect(g,x,y,w,h,null,2,C.gold)},
    slot(g,x,y,w,h){plate(g,x,y+2.5,w,h-5,C.deep,1.1,C.leaf)},text:()=>'#f4dda0',page(g,x,y,r){star(g,x,y,r*1.16,16,.88,C.gold);dot(g,x,y,r*.92,C.deep,1,C.leaf)},
    head(g,x,y,w,h){rect(g,x,y,w,h,C.blue);for(const X of[x+h*.62,x+w-h*.62])rect(g,X-h*.55,y+3,h*1.1,h-6,null,.8,C.leaf);plate(g,x+h*1.3,y+3.5,w-h*2.6,h-7,C.deep,1.3,C.leaf);rect(g,x,y,w,h,null,2,C.gold)}},
  maghribi:{side:4,mark:()=>C.gold,pick:()=>[C.paper,C.line,C.red],
    side_(g,x,y,w,h){for(const[d,c]of[[0,C.red],[3,C.line]])for(const X of[x+d,x+w-d])rect(g,X-.55,y,1.1,h,c)},
    band(g,x,y,w,h){rect(g,x,y,w,h,C.pale);const c=[C.red,C.line,C.gold];along(w,17,(X,i)=>{gem(g,x+X,y+h/2,7,7,c[(i%3+3)%3]);gem(g,x+X,y+h/2,3,3,C.paper)});rect(g,x,y,w,h,null,2,C.red);rect(g,x+2.5,y+2.5,w-5,h-5,null,.6,C.line)},
    slot(g,x,y,w,h){plate(g,x,y+2.5,w,h-5,C.paper,1.1,C.line)},text:()=>C.line,page(g,x,y,r){star(g,x,y,r*1.16,16,.88,C.red);dot(g,x,y,r*.92,C.paper,1,C.line)},
    head(g,x,y,w,h){const b=h*.18,c=[C.red,C.line,C.gold];rect(g,x,y,w,h,C.pale);for(const Y of[y+b/2,y+h-b/2])along(w,12,(X,i)=>{gem(g,x+X,Y,6,b/2,c[(i%3+3)%3]);gem(g,x+X,Y,2.4,b*.2,C.paper)});for(const Y of[y+b,y+h-b])rect(g,x,Y-.5,w,1,C.ink);rect(g,x,y,w,h,null,1.4,C.ink)}}};
// each hand keeps its own choice: the printed pages start plain, ours starts in turquoise
const styled=()=>S.hand==='ours'?'ownDeco':'deco',deco=()=>DECO[S[styled()]],framed=n=>!!deco()&&!(deco().bare&&n>2);// bare: only the first two pages, the headings and the ayah numbers are decorated
let titles;const decoFonts=()=>titles??=Promise.all([document.fonts.load('30px Title','\ue001'),document.fonts.load('20px Mushaf','سورة'),document.fonts.load('20px Marker','١'),document.fonts.load('20px Ui','Juz')]).catch(()=>{});

// a page with room for a heading before each surah that starts on it
function withHeads(p,n,book){return n<3?p:p.hd??=(()=>{const{ys,pitch,list,title}=ayatOn({n,book,p}),A=ayatOf(book),seen={},heads=[];
  for(const a of list){const s=A.all[a.o].s;if(seen[s])continue;seen[s]=1;if(INDEX[s-1][3]!==n)continue;let l=s===1?0:a.parts[0][0];if(l&&title[l-1])l--;heads.push({s,l})}
  if(!heads.length)return p;const L=Int32Array.from(p.L),box=[...p.box],add=ys.map(()=>0);
  for(const h of heads)add[h.l]=h.l?Math.max(0,pitch*2-(ys[h.l]-ys[h.l-1])):0;
  const near=y=>ys.reduce((b,v,i)=>Math.abs(v-y)<Math.abs(ys[b]-y)?i:b,0),sum=add.map((_,i)=>add.slice(0,i+1).reduce((a,b)=>a+b,0));
  for(let i=2;i<L.length;i+=4)L[i]+=sum[near(L[i])];if(!heads[0].l)box[1]=Math.min(box[1],ys[0]-pitch*1.72);box[3]+=sum.at(-1);
  return{...p.own&&{own:true,frames:[],lines:p.lines.map((l,i)=>({...l,y:l.y+sum[i]}))},box,L,heads:heads.map(h=>({s:h.s,y:ys[h.l]+sum[h.l],d:pitch*1.13,h:pitch*.86}))}})()}

// The first two pages are built like the opening of a printed mushaf: a pointed crest with fine rays, a strap border,
// scrolls around a scalloped window, the name of the surah in a cartouche joined to it, and a second cartouche below.
// In print the lower one holds an ornament; here it says the riwayah and the page, so these pages need no other bars.
// The lines are shaped to the window and its letters are as large as it allows. A short screen scrolls
function opening(p,n,book,w,H){const k=clamp(w/412,.76,1.7),wide=w>520,ray=13*k,crest=(wide?36:40)*k,strap=13*k,card=66*k,eye=26*k,side=(wide?ray*.6+crest:3*k)+strap+4*k,ends=ray+crest+strap+(deco().bare?24:7)*k;
  const rx=w/2-side-11*k,h=Math.max(H,(rx+ends+card+eye)*2+12*k),ry=Math.min(rx*1.22,h/2-ends-card-eye);let best;
  for(let open=1.1;open<1.8;open+=.05){const q=layOut(n,book,p,1,1,open),{ys}=q.ay,mid=(q.box[0]+q.box[2])/2,e=ys.map(()=>[1e9,-1e9]),near=y=>ys.reduce((b,v,i)=>Math.abs(v-y)<Math.abs(ys[b]-y)?i:b,0);
    for(let i=0;i<q.L.length;i+=4){const r=e[near(q.L[i+2])],x=q.L[i+1],a=shapes[q.L[i]].adv*styles[q.L[i+3]][0]/2000;r[0]=Math.min(r[0],x);r[1]=Math.max(r[1],x+a)}
    const cy=(ys[0]+ys.at(-1))/2-300,s=Math.min(760/17100*1.3,...ys.map((y,i)=>1/Math.hypot((Math.max(mid-e[i][0],e[i][1]-mid)+350)/rx,(Math.abs(y-cy-300)+700)/ry)));if(!best||s>best.s*1.004)best={p:q,s,cy,e}}
  const{p:q,s,cy,e}=best;q.ay.list=q.ay.list.map(a=>({...a,parts:a.parts.map(([l,x1,x2])=>[l,Math.max(x1,e[l][0]-250),Math.min(x2,e[l][1]+250)])}));
  return{p:q,s,w,h,rx,ry,k,ray,crest,strap,card,eye,side,ends,wide,y:h/2-(cy-q.box[1])*s}}
// a lotus seen from the side, pointing up
const petal=(g,l,w,c,e,lw)=>shape(g,()=>{g.moveTo(0,0);g.bezierCurveTo(-w,-l*.25,-w*.9,-l*.62,0,-l);g.bezierCurveTo(w*.9,-l*.62,w,-l*.25,0,0)},c,lw,e);
function lotus(g,x,y,r,a,P){g.save();g.translate(x,y);g.rotate(a);const lw=Math.max(.5,r*.055);for(const[q,l,c]of[[-1.75,.62,P.v],[1.75,.62,P.v],[-1.12,.86,P.f],[1.12,.86,P.f],[-.56,.98,P.f2],[.56,.98,P.f2],[0,1.12,P.f]]){g.save();g.rotate(q);petal(g,r*l,r*.27,c,P.e,lw);g.restore()}petal(g,r*.6,r*.13,P.m);shape(g,()=>g.ellipse(0,r*.06,r*.3,r*.17,0,0,TAU),P.v,lw,P.e);g.restore()}
const vine=(g,P,lw,f)=>{g.lineCap='round';shape(g,f,null,lw*2.1,P.e);shape(g,f,null,lw,P.v)};
const sprig=(g,x,y,a,l,P,flip)=>{g.save();g.translate(x,y);g.rotate(a);g.scale(1,flip);shape(g,()=>{g.moveTo(0,0);g.bezierCurveTo(l*.2,-l*.42,l*.7,-l*.5,l,-l*.12);g.bezierCurveTo(l*.72,-l*.22,l*.62,l*.02,l*.42,l*.04);g.bezierCurveTo(l*.3,l*.2,l*.12,l*.12,0,0)},P.v,Math.max(.5,l*.05),P.e);g.restore()};
// scrolls: one stem runs over a roll and under the next, and each roll closes around a flower. The right half mirrors the left
function scrolls(g,x,y,w,h,P,size){const nx=Math.max(2,Math.round(w/size/2)),cx=w/nx/2,ny=Math.max(2,Math.round(h/cx/2)*2),cy=h/ny,R=cx/2;
  for(const m of[1,-1]){g.save();g.translate(x+w/2,y);g.scale(m,1);for(let pass=0;pass<2;pass++)for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const J=j<ny/2?j:ny-1-j,d=((i+J)%2?1:-1)*(j<ny/2?1:-1);g.save();g.translate((i+.5)*cx,(j+.5)*cy);g.scale(1,cy/cx*d);
      const at=a=>{const r=a<0?.93:.93-.5*(a/7);return[R*((a<0?1:r)*Math.cos(a)+(a<0?0:.07*Math.max(0,1-a))),R*r*Math.sin(a)]};
      if(!pass){vine(g,P,R*.075,()=>{for(let a=-Math.PI;a<=6.6;a+=.12)g.lineTo(...at(a))})}
      else{for(const[a,l,f]of[[-2.75,.5,1],[-2.1,.42,-1],[-1.35,.5,1],[-.6,.44,-1],[.35,.44,1],[1.15,.4,-1],[1.9,.42,1],[2.8,.34,-1],[3.6,.36,1],[4.5,.28,-1]]){const[X,Y]=at(a);sprig(g,X,Y,a+Math.PI/2+f*.5,l*R,P,-f)}
        if((i+J)%2){for(let b=0;b<8;b++){g.save();g.rotate(b*TAU/8);petal(g,R*.42,R*.13,b%2?P.f2:P.f,P.e,R*.03);g.restore()}dot(g,0,0,R*.11,P.m,R*.03,P.e)}else lotus(g,0,R*.14*d,R*.42,d<0?Math.PI:0,P)}g.restore()}
    // buds where four rolls meet
    for(let i=0;i<=nx;i++)for(let j=0;j<=ny;j++){g.save();g.translate(i*cx,j*cy);for(let b=0;b<4;b++){g.save();g.rotate(b*Math.PI/2);petal(g,cx*.17,cx*.055,b%2?P.f:P.f2,P.e,cx*.015);g.restore()}dot(g,0,0,cx*.035,P.v);g.restore()}g.restore()}}
// one unit of the crest, its base on the line y = 0 and its point up
function merlon(g,s,h,P,ray){const f=()=>{g.moveTo(-s/2,1);g.lineTo(-s/2,-h*.5);g.bezierCurveTo(-s*.42,-h*.74,-s*.3,-h*.6,-s*.25,-h*.76);g.bezierCurveTo(-s*.16,-h*.74,-s*.06,-h*.86,0,-h);g.bezierCurveTo(s*.06,-h*.86,s*.16,-h*.74,s*.25,-h*.76);g.bezierCurveTo(s*.3,-h*.6,s*.42,-h*.74,s/2,-h*.5);g.lineTo(s/2,1)};
  for(const[X,Y,l]of[[0,-h,ray],[-s/2,-h*.56,ray+h*.36]]){rect(g,X-.4,Y-l,.8,l,P.r);gem(g,X,Y-l*.62,1.7,2.9,P.r);if(!X)dot(g,X,Y-1,2,P.f2,.6,P.e)}
  shape(g,f,P.a,1.1,P.e);g.save();g.beginPath();f();g.clip();
  for(const m of[1,-1]){g.save();g.scale(m,1);vine(g,P,h*.045,()=>{g.moveTo(0,-h*.02);g.bezierCurveTo(s*.42,-h*.02,s*.46,-h*.42,s*.27,-h*.55);g.bezierCurveTo(s*.16,-h*.62,s*.1,-h*.7,0,-h*.9)});vine(g,P,h*.035,()=>{g.moveTo(s*.5,-h*.4);g.bezierCurveTo(s*.4,-h*.4,s*.36,-h*.2,s*.5,-h*.12)});sprig(g,s*.36,-h*.3,-2.3,h*.24,P,1);sprig(g,s*.3,-h*.08,-.5,h*.24,P,-1);g.restore()}
  lotus(g,0,-h*.24,h*.4,0,P);for(const X of[-s/2,s/2]){g.save();g.translate(X,-h*.02);petal(g,h*.42,h*.1,P.d,P.e,.7);petal(g,h*.24,h*.05,P.f2);g.restore()}g.restore()}
function strapBand(g,x,y,w,b,P,unit){rect(g,x,y,w,b,P.s);const n=Math.max(2,Math.round(w/unit)),s=w/n,a=b*.2;for(const p of[1,-1])for(let i=0;i<n;i++){const X=x+i*s,over=()=>{g.moveTo(X,y+b/2-p*a*(i%2?-1:1));g.bezierCurveTo(X+s*.36,y+b/2-p*a*(i%2?-1:1),X+s*.64,y+b/2+p*a*(i%2?-1:1),X+s,y+b/2+p*a*(i%2?-1:1))};shape(g,over,null,b*.17,P.e);shape(g,over,null,b*.1,P.v)}for(let i=0;i<=n;i++)if(i<n||1)gem(g,x+i*s,y+b/2,b*.13,b*.17,i%2?P.f:P.f2);for(const Y of[y,y+b])rect(g,x,Y-.5,w,1,P.e);for(const Y of[y+b*.14,y+b*.86])rect(g,x,Y-.35,w,.7,P.v)}
// the cartouche: a domed top, points at the sides, drawn in below
const card=(g,W,h,d=0)=>{g.beginPath();for(const m of[1,-1]){const X=v=>m*(v*W+(v>.5?d:v*d)),Y=v=>v*h+(v<0?-d:d*.6),q=[[0,-.74],[.05,-.58,.17,-.6,.27,-.52],[.36,-.5,.4,-.38,.47,-.34],[.6,-.34,.7,-.08,1,.04],[.86,.12,.84,.36,.6,.44],[.42,.3,.2,.28,0,.44]];if(m>0){g.moveTo(X(0),Y(-.74));for(const c of q.slice(1))g.bezierCurveTo(X(c[0]),Y(c[1]),X(c[2]),Y(c[3]),X(c[4]),Y(c[5]))}else for(let i=5;i>0;i--){const c=q[i],p=q[i-1].slice(-2);g.bezierCurveTo(X(c[2]),Y(c[3]),X(c[0]),Y(c[1]),X(p[0]),Y(p[1]))}}g.closePath()};
// the scenery is the same for both pages and all riwayat, so it is drawn once and kept
let scene={};
function drawOpening(g,s,x,o,riw,q){const P=deco().colours(),{w,h,ry,k,eye}=o,ch=o.card,key=[w,h,q,S[styled()],S.theme].join();if(scene.key!==key){const c=document.createElement('canvas');c.width=Math.round(w*q);c.height=Math.round(h*q);const d=c.getContext('2d');d.scale(q,q);const cw=deco().scene?.(d,0,o)??scenery(d,0,o,P);scene={key,c,cw}}
  const{c,cw}=scene,cx=x+w/2,at=m=>h/2+m*(ry+5*k+eye+ch*.44);g.drawImage(c,x,0,c.width/q,c.height/q);title(g,s,cx,at(-1)-ch*.05,ch*.54,cw*1.2,P.t);label(g,who(riw).join(' '),cx,at(1)-ch*.12,18*k,cw*1.32,P.t,words());label(g,loc(s)+'',cx,at(1)+ch*.24,16*k,cw,P.t,S.ar?'Marker':words())}
function scenery(g,x,o,P){const D=deco(),{w,h,rx,ry,k,ray,crest,strap,eye,side,wide}=o,cx=x+w/2,cy=h/2,ch=o.card,x0=x+side-strap-4*k,w0=w-(side-strap-4*k)*2,y0=ray+crest,h0=h-y0*2;
  const row=(X,Y,a,len)=>{const n=Math.max(1,Math.round(len/(crest*1.06))),u=len/n;g.save();g.translate(X,Y);g.rotate(a);for(let i=0;i<n;i++){g.save();g.translate((i+.5)*u,0);merlon(g,u,crest,P,ray*.9);g.restore()}g.restore()};
  g.save();g.beginPath();g.rect(x,0,w,h);g.clip();
  if(wide){for(const[X,Y,a]of[[x0,y0,-Math.PI/4],[x0+w0,y0,Math.PI/4],[x0+w0,y0+h0,Math.PI*.75],[x0,y0+h0,-Math.PI*.75]]){g.save();g.translate(X,Y);g.rotate(a);const l=crest*1.32,f=()=>{g.moveTo(-crest*.8,crest*.1);g.bezierCurveTo(-crest*.9,-crest*.5,-crest*.3,-crest*.6,-crest*.28,-crest*.86);g.bezierCurveTo(-crest*.1,-crest*.9,-crest*.05,-l*.9,0,-l);g.bezierCurveTo(crest*.05,-l*.9,crest*.1,-crest*.9,crest*.28,-crest*.86);g.bezierCurveTo(crest*.3,-crest*.6,crest*.9,-crest*.5,crest*.8,crest*.1)};rect(g,-.4,-l-ray*.6,.8,ray*.7,P.r);shape(g,f,P.a,1.1,P.e);for(const m of[1,-1])sprig(g,0,-crest*.2,m>0?-.7:-2.44,crest*.55,P,m);lotus(g,0,-crest*.28,crest*.56,0,P);g.restore()}
    row(x0,y0+h0,-Math.PI/2,h0);row(x0+w0,y0,Math.PI/2,h0)}
  const xa=wide?x0:x,wa=wide?w0:w;row(xa,y0,0,wa);row(xa+wa,y0+h0,Math.PI,wa);
  // the panel, its strap border, and the scrolls
  rect(g,x0,y0,w0,h0,P.b,1.2,P.e);const ix=x0+strap,iy=y0+strap,iw=w0-strap*2,ih=h0-strap*2;g.save();g.beginPath();g.rect(ix,iy,iw,ih);g.clip();D.ground(g,ix,iy,iw,ih,P,k);g.restore();
  strapBand(g,x0,y0,w0,strap,P,strap*1.5);strapBand(g,x0,y0+h0-strap,w0,strap,P,strap*1.5);for(const[X,a]of[[x0+strap,Math.PI/2],[x0+w0,Math.PI/2]]){g.save();g.translate(X,y0);g.rotate(a);strapBand(g,0,0,h0,strap,P,strap*1.5);g.restore()}
  for(const X of[x0,x0+w0-strap])for(const Y of[y0,y0+h0-strap]){rect(g,X,Y,strap,strap,P.s,1,P.e);star(g,X+strap/2,Y+strap/2,strap*.38,8,.6,P.f,.6,P.e)}
  rect(g,ix,iy,iw,ih,null,3.4*k,P.e);rect(g,ix,iy,iw,ih,null,1.8*k,P.v);
  // the scalloped window
  const m=Math.max(6,Math.round((rx+ry)*Math.PI/(34*k)/4))*4,at=(i,d)=>{const a=(i+.5)*TAU/m-Math.PI/2;return[cx+(rx+d)*Math.cos(a),cy+(ry+d)*Math.sin(a)]},mid=(i,d)=>{const a=(i+1)*TAU/m-Math.PI/2;return[cx+(rx+d)*Math.cos(a),cy+(ry+d)*Math.sin(a)]},lobes=d=>()=>{g.moveTo(...at(0,d));for(let i=0;i<m;i++)g.quadraticCurveTo(...mid(i,d+12*k),...at(i+1,d));g.closePath()};
  const line=(f,b=1)=>{shape(g,f,null,8.4*k*b,P.e);shape(g,f,null,6.8*k*b,P.v);shape(g,f,null,3*k*b,P.w2);shape(g,f,null,.7*k*b,P.e)};
  shape(g,lobes(0),C.paper);line(lobes(0));
  // the two cartouches
  const cw=Math.min(iw*.34,122*k);for(const q of[-1,1]){g.save();g.translate(cx,cy+q*(ry+5*k+eye+ch*.42));g.scale(1,-q);const f=d=>()=>card(g,cw,ch,d);for(const[lw,c]of[[8.4,P.e],[6.8,P.v],[3,P.w2],[.7,P.e]]){card(g,cw,ch);g.lineWidth=lw*k;g.strokeStyle=c;g.lineJoin='round';g.stroke();if(lw===8.4){g.fillStyle=P.w;g.fill()}}card(g,cw,ch);g.fillStyle=P.w;g.fill();g.restore()}
  // a pointed loop ties each cartouche to the window
  for(const q of[-1,1]){g.save();g.translate(cx,cy);g.scale(1,-q);const a=-ry+3*k,b=-ry-eye-14*k,f=()=>{g.moveTo(0,a);g.bezierCurveTo(-7*k,a-9*k,-14*k,a-10*k,-14*k,(a+b)/2);g.bezierCurveTo(-14*k,b+10*k,-7*k,b+9*k,0,b);g.bezierCurveTo(7*k,b+9*k,14*k,b+10*k,14*k,(a+b)/2);g.bezierCurveTo(14*k,a-10*k,7*k,a-9*k,0,a);g.closePath()};shape(g,f,P.b);line(f,.72);g.save();g.translate(0,(a+b)/2+7*k);petal(g,14*k,4*k,P.f2,P.e,.6);g.restore();g.restore()}
  g.restore();return cw}
// a field of motifs, each second row shifted by half a step
const tile=(g,x,y,w,h,s,put)=>{const n=Math.ceil(w/s/2)+1,m=Math.ceil(h/s)+1;for(let j=-m;j<=m;j++)for(let i=-n;i<=n;i++){g.save();g.translate(x+w/2+(i+(j&1)/2)*s,y+h/2+j*s*.5);put(i,j);g.restore()}};
// a crest, b panel, s strap, v vines, e outlines, f and f2 petals, m heart, d buds, w cartouche, w2 its line, t text, r rays
const vines=(g,x,y,w,h,P,k)=>{rect(g,x,y,w,h,P.b);scrolls(g,x,y,w,h,P,Math.min(70*k,w/4))};
Object.assign(DECO.copper,{colours:()=>({a:C.copper,b:C.copper,s:C.taupe,v:C.cream,e:C.edge,f:C.cream,f2:C.taupe,m:C.edge,d:C.edge,w:C.plate,w2:C.copper,t:C.ink,r:C.taupe}),ground:vines});
Object.assign(DECO.ottoman,{colours:()=>({a:C.blue,b:C.blue,s:C.deep,v:C.leaf,e:'#10294c',f:'#f0b9ad',f2:C.red,m:'#fff',d:C.deep,w:C.leaf,w2:C.red,t:C.dark,r:C.gold}),ground:vines});
Object.assign(DECO.geometric,{colours:()=>({a:C.line,b:C.tint,s:C.tint,v:C.paper,e:C.blue,f:C.tint,f2:C.gold,m:C.blue,d:C.gold,w:C.paper,w2:C.gold,t:C.ink,r:C.line}),ground(g,x,y,w,h,P,k){rect(g,x,y,w,h,C.tint);tile(g,x,y,w,h,34*k,()=>{g.scale(k,k);star(g,0,0,11,8,.72,C.line);star(g,0,0,6.2,8,.7,C.paper);dot(g,0,0,2,C.gold);star(g,17,0,5.4,4,.45,C.gold);for(const q of[0,1,2,3]){g.save();g.rotate(q*Math.PI/2+Math.PI/4);rect(g,10.5,-.5,3.6,1,C.line);g.restore()}})}});
Object.assign(DECO.mamluk,{colours:()=>({a:C.deep,b:C.blue,s:C.deep,v:C.leaf,e:'#0c2342',f:C.leaf,f2:C.red,m:C.deep,d:C.red,w:C.deep,w2:C.red,t:'#f4dda0',r:C.gold}),ground(g,x,y,w,h,P,k){rect(g,x,y,w,h,C.blue);tile(g,x,y,w,h,44*k,()=>{g.scale(k,k);for(const q of[0,Math.PI/8])shape(g,()=>{for(let i=0;i<8;i++){const a=q+i*3*TAU/8;g.lineTo(22*Math.cos(a),22*Math.sin(a))}g.closePath()},null,.9,C.leaf);star(g,0,0,7,8,.62,C.red,.8,C.leaf);dot(g,0,0,1.8,C.leaf)})}});
Object.assign(DECO.maghribi,{colours:()=>({a:C.red,b:C.pale,s:C.line,v:C.pale,e:C.ink===INK.white?'#3b1512':'#120c08',f:C.pale,f2:C.gold,m:C.line,d:C.line,w:C.paper,w2:C.gold,t:C.line,r:C.red}),ground(g,x,y,w,h,P,k){rect(g,x,y,w,h,C.pale);const c=[C.red,C.line,C.gold];tile(g,x,y,w,h,24*k,(i,j)=>{g.scale(k,k);const q=c[((i-(j>>1)+j*2)%3+3)%3];gem(g,0,0,11.2,11.2,q);gem(g,0,0,7,7,C.pale);gem(g,0,0,3.6,3.6,q)})}});

function drawHead(g,s,x,y,w,h,book){const D=deco();D.head(g,x,y,w,h);const all=ayatOf(book).all,n=all.reduce((m,a)=>a.s===s?Math.max(m,a.v):m,0);
  for(const[X,a,b]of S.ar?[[x+w-h*.62,'ترتيبها',loc(s)],[x+h*.62,'آياتها',loc(n)]]:[[x+w-h*.62,'Surah',s],[x+h*.62,'Ayat',n]]){D.page(g,X,y+h/2,h*.43);label(g,a,X,y+h*.33,h*.25,h*.72,D.text(),words());label(g,String(b),X,y+h*.63,h*.36,h*.7,D.text(),S.ar?'Marker':words())}
  title(g,s,x+w/2,y+h/2,h*.62,w*.4,D.text())}
// 'surah' and its name, each one drawing in the font
function title(g,s,x,y,h,max,c){const one=n=>String.fromCodePoint(parseInt('E'+String(n).padStart(3,'0'),16)),a=[one(s),one(0)];g.font='100px Title';g.textAlign='left';g.direction='ltr';g.textBaseline='alphabetic';g.fillStyle=c;const m=a.map(q=>g.measureText(q)),W=q=>q.actualBoundingBoxLeft+q.actualBoundingBoxRight,H=q=>q.actualBoundingBoxAscent+q.actualBoundingBoxDescent,w=W(m[0])+W(m[1])+22,k=Math.min(h/Math.max(...m.map(H)),max/w);g.save();g.translate(x-w*k/2,y);g.scale(k,k);let X=0;a.forEach((q,i)=>{g.fillText(q,X+m[i].actualBoundingBoxLeft,(m[i].actualBoundingBoxAscent-m[i].actualBoundingBoxDescent)/2);X+=W(m[i])+22});g.restore()}
// bands and sides, on paper from x, 0 to x + w, h
function frame(g,x,w,h,u,n,riw,first){const D=deco(),m=D.side?5:0,b=BAND*u,X=x+m,W2=w-m*2,top=5,low=h-5-b,s=INDEX[first-1];if(D.side_)D.side_(g,X,top+b,W2,low-top-b,D.side*u);
  const slot=Math.min(122*u,W2*.31),put=(right,y,up,text)=>{const a=right?X+W2-slot-7*u:X+7*u;D.slot(g,a,y,slot,b,up);label(g,text,a+slot/2,y+b*(up&&!D.side?.5:.48),17*u,slot-b*1.1,D.text(),words())};
  D.band(g,X,top,W2,b,true);put(S.ar,top,true,S.ar?'سورة '+s[0]:s[1]);put(!S.ar,top,true,S.ar?'الجزء '+ORD[juz(n)-1]:'Juz '+juz(n));
  D.band(g,X,low,W2,b,false);put(S.left||!S.pick&&!S.ar,low,false,who(riw).join(' '));D.page(g,x+w/2,low+b/2,b*.6);label(g,S.ar?loc(n):String(n),x+w/2,low+b/2,b*.62,b*1.1,D.text(),S.ar?'Marker':words())}
// a small sample for the settings: a band, a heading and the space for text
function looks(g,D){C=tones(S.theme);g.fillStyle=C.paper;g.fillRect(0,0,330,190);if(D){D.side_?.(g,8,40,314,150,D.side*1.2);D.band?.(g,D.side?8:0,6,D.side?314:330,40,true);D.head(g,24,66,282,54)}title(g,1,165,93,D?31:44,D?116:200,D?D.text():C.ink);g.strokeStyle=C.ink;g.globalAlpha=.28;g.lineWidth=5;g.beginPath();for(const y of D?[143,166]:[20,43,143,166]){g.moveTo(34,y);g.lineTo(296,y)}g.stroke();g.globalAlpha=1}

// Firuzi: lapis and turquoise under fine scrolls of small white flowers, gold outlines, pointed arches with medallions.
// Inspired by the illumination of the first Madinah mushaf; every shape here is our own and drawn by this code.
const FZ=()=>{const n=S.theme==='dark'||S.theme==='black';return{lapis:n?'#122a63':'#17388a',teal:n?'#1d6474':'#2b8ea6',pale:n?'#1a3a42':'#d3ebea',mist:n?'#5fa9b4':'#9fd3d6',gold:n?'#a98238':'#c2943f',bright:n?'#c9a45a':'#e0b964',milk:n?'#e2dccd':'#fffaf0',e:n?'#090d18':'#141b38',paper:C.paper,ink:C.ink}};
// a curve through points with a lobe between each two; `b` is how far a lobe swells
const lobed=(g,p,b)=>{g.moveTo(...p[0]);for(let i=1;i<p.length;i++){const[x,y]=p[i-1],[X,Y]=p[i];g.quadraticCurveTo((x+X)/2+(Y-y)*b,(y+Y)/2-(X-x)*b,X,Y)}};
const rope=(g,f,k,F,hue=F.gold)=>{g.lineJoin='round';for(const[w,c]of[[4.6,F.e],[3.3,hue],[1,F.bright]])shape(g,f,null,w*k,c)};
function blossom(g,x,y,r,F,c=F.milk,q=0){for(const[d,f]of[[.13*r,F.e],[0,c]])for(let i=0;i<5;i++){const a=q+i*TAU/5;dot(g,x+Math.cos(a)*r*.56,y+Math.sin(a)*r*.56,r*.4+d,f)}dot(g,x,y,r*.24,F.gold)}
const leaflet=(g,x,y,a,l,c,e)=>{g.save();g.translate(x,y);g.rotate(a);shape(g,()=>{g.moveTo(0,0);g.quadraticCurveTo(l*.45,-l*.5,l,0);g.quadraticCurveTo(l*.45,l*.28,0,0)},c,l*.07,e);g.restore()};
// a field of small scrolls: each turns against its neighbour, and the right half mirrors the left
// a picture of a piece that comes back many times: drawn once at the size of the screen, then only placed
const STAMP=new Map();function stamp(g,name,x,y,w,h,draw){const m=g.getTransform(),q=Math.hypot(m.a,m.b),key=[name,w,h,q,S.theme].join();let c=STAMP.get(key);if(!c){if(STAMP.size>24)STAMP.clear();c=document.createElement('canvas');c.width=Math.ceil(w*q);c.height=Math.ceil(h*q);const d=c.getContext('2d');d.scale(q,q);draw(d);STAMP.set(key,c)}g.drawImage(c,x,y,c.width/q,c.height/q)}
function garden(g,x,y,w,h,s,F,stem,leafs){const o=1;for(const m of[1,-1])for(const v of[1,-1]){g.save();g.translate(x+w/2,y+h/2);g.scale(m,v);stamp(g,['garden',s,stem,leafs].join(),-o,-o,w/2+o*2,h/2+o*2,d=>{d.translate(o,o);quarter(d,w,h,s,F,stem,leafs)});g.restore()}}
function quarter(g,w,h,s,F,stem,leafs){const nx=Math.max(1,Math.round(w/2/s)),c=w/2/nx,ny=Math.max(1,Math.round(h/2/c)),d=h/2/ny,R=c*.49,at=a=>{const r=R*(1-a/12.5);return[r*Math.cos(a),r*Math.sin(a)*d/c]};
    // one stem runs from scroll to scroll, over one and under the next
    for(let j=0;j<ny;j++)shape(g,()=>{g.moveTo(0,(j+.5)*d);for(let i=0;i<nx;i++){const X=i*c,u=(i+j)%2?1:-1;g.bezierCurveTo(X+c*.05,(j+.5+u*.62)*d,X+c*.95,(j+.5+u*.62)*d,X+c,(j+.5)*d)}},null,c*.045,stem);
    for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const o=(i+j)%2?1:-1;g.save();g.translate((i+.5)*c,(j+.5)*d);g.scale(1,o);
      shape(g,()=>{for(let a=0;a<8.1;a+=.15)g.lineTo(...at(a))},null,c*.045,stem);
      for(let n=0;n<13;n++){const a=.2+n*.58,[X,Y]=at(a),l=c*(.2-n*.007);leaflet(g,X,Y,a+Math.PI/2+(n%2?.8:-.8),l,leafs[n%leafs.length],F.e)}
      for(const[a,r,q]of[[.9,.06,1],[2.3,.085,0],[3.9,.06,1],[5.3,.085,0]])blossom(g,...at(a),c*r,F,q?F.bright:F.milk,a);
      if((i+j)%2)for(const[l,q]of[[.25,F.e],[.225,F.milk]])for(let b=0;b<6;b++){const a=b*TAU/6;dot(g,Math.cos(a)*c*l*.58,Math.sin(a)*c*l*.58,c*l*.42,q)}else for(const[l,q]of[[.27,F.bright],[.17,F.milk]])for(let b=0;b<8;b++)leaflet(g,0,0,b*TAU/8+(l<.2?.39:0),c*l,q,F.e);
      dot(g,0,0,c*.07,F.gold,c*.015,F.e);g.restore()}
    for(let i=0;i<=nx;i++)for(let j=0;j<=ny;j++)blossom(g,i*c,j*d,c*.1,F,(i+j)%2?F.mist:F.milk,.3)}
// a lobed medallion, pointed above and below
const medal=(g,x,y,a,b)=>()=>{const q=[];for(let i=0;i<=8;i++){const t=i*TAU/8-Math.PI/2,r=i%4===0?1:i%2?.72:.86;q.push([x+a*r*Math.cos(t),y+b*(i%4===0?1:r)*Math.sin(t)])}lobed(g,q,.26);g.closePath()};
// one arch of the crest; its base lies on y = 0
function arch(g,u,h,tip,F,k){const side=m=>[[-.5,-.34],[-.4,-.52],[-.24,-.68],[-.1,-.82],[0,-1]].map(([a,b])=>[a*u*m,b*h]),L=side(1),f=()=>{lobed(g,L,.24);const R=side(-1).reverse();for(let i=1;i<R.length;i++){const[x,y]=R[i-1],[X,Y]=R[i];g.quadraticCurveTo((x+X)/2+(Y-y)*.24,(y+Y)/2-(X-x)*.24,X,Y)}},all=()=>{f();g.lineTo(u/2,1);g.lineTo(-u/2,1);g.closePath()};
  for(const[X,Y]of[[0,-h]]){rect(g,X-.6*k,Y-tip*.5,1.2*k,tip*.5,F.gold);for(const m of[1,-1])leaflet(g,X,Y-tip*.2,-Math.PI/2+m*.8,tip*.42,F.gold,F.e);gem(g,X,Y-tip*.62,2.3*k,tip*.34,F.gold)}
  shape(g,all,F.lapis);g.save();g.beginPath();all();g.clip();garden(g,-u/2,-h,u,h,u*.25,F,F.gold,[F.teal,F.mist]);
  // turquoise between two arches, and a medallion in the middle of each
  for(const m of[1,-1]){const q=()=>{g.save();g.translate(m*u/2,0);g.scale(-m,1);lobed(g,[[u*.3,2],[u*.2,-h*.16],[u*.1,-h*.3],[0,-h*.5]],.25);g.restore()};shape(g,()=>{q();g.lineTo(m*u/2,2);g.closePath()},F.teal);rope(g,q,.5*k,F);blossom(g,m*u*.43,-h*.13,u*.07,F)}
  const M=medal(g,0,-h*.44,u*.25,h*.27);shape(g,M,F.teal);rope(g,M,.55*k,F);const I=medal(g,0,-h*.44,u*.13,h*.14);shape(g,I,F.lapis);shape(g,I,null,.8*k,F.bright);blossom(g,0,-h*.44,u*.068,F);for(const v of[1,-1])leaflet(g,0,-h*.44+v*h*.15,v*Math.PI/2,h*.09,F.milk,F.e);
  g.restore();rope(g,f,.72*k,F)}
// the plaque with the name: a lobed dome over a waved foot
const dome=(g,W,h,d=0)=>()=>{const p=[[-1,.34],[-.9,.06],[-.66,-.2],[-.36,-.42],[-.13,-.6],[0,-.84]].map(([a,b])=>[a*(W+d),b*h-(b<0?d:0)]),q=p.map(([a,b])=>[-a,b]).reverse();lobed(g,[...p,...q.slice(1)],.2);g.quadraticCurveTo((W+d)*.86,h*.5+d,(W+d)*.5,h*.42+d);g.quadraticCurveTo((W+d)*.2,h*.36+d,0,h*.48+d);g.quadraticCurveTo(-(W+d)*.2,h*.36+d,-(W+d)*.5,h*.42+d);g.quadraticCurveTo(-(W+d)*.86,h*.5+d,-(W+d),h*.34);g.closePath()};
function firuziOpening(g,x,o){const F=FZ(),{w,h,rx,ry,k,ray,crest,strap,eye,side,wide}=o,cx=x+w/2,cy=h/2,ch=o.card,x0=x+side-strap-4*k,w0=w-(side-strap-4*k)*2,y0=ray+crest,h0=h-y0*2,tip=ray*.95;
  g.save();g.beginPath();g.rect(x,0,w,h);g.clip();
  const row=(X,Y,a,l,tip)=>{const n=Math.max(1,Math.round(l/(crest*1.5))),u=l/n;g.save();g.translate(X,Y);g.rotate(a);for(let i=0;i<n;i++){g.save();g.translate((i+.5)*u,0);stamp(g,['arch',tip,k].join(),-u*.6,-crest-tip,u*1.2,crest+tip+2,d=>{d.translate(u*.6,crest+tip);arch(d,u,crest,tip,F,k)});g.restore()}g.restore()};
  if(wide){for(const[X,Y,a]of[[x0,y0,-1],[x0+w0,y0,1],[x0+w0,y0+h0,3],[x0,y0+h0,-3]]){g.save();g.translate(X,Y);g.rotate(a*Math.PI/4);g.translate(0,crest*.34);arch(g,crest*1.5,crest*1.42,tip*.5,F,k);g.restore()}row(x0,y0+h0,-Math.PI/2,h0,tip*.5);row(x0+w0,y0,Math.PI/2,h0,tip*.5)}
  const xa=wide?x0:x,wa=wide?w0:w;row(xa,y0,0,wa,tip);row(xa+wa,y0+h0,Math.PI,wa,tip);
  // the border: a dark strip with a gold chain
  rect(g,x0,y0,w0,h0,F.e);const b=strap*.72;for(const[X,Y,W,a]of[[x0,y0,w0,0],[x0,y0+h0-b,w0,0],[x0+b,y0,h0,1],[x0+w0,y0,h0,1]]){g.save();g.translate(X,Y);g.rotate(a*Math.PI/2);const n=Math.round(W/(b*1.25)),u=W/n;for(let i=0;i<n;i++)i%2?blossom(g,(i+.5)*u,b/2,b*.24,F):shape(g,()=>g.ellipse((i+.5)*u,b/2,u*.52,b*.2,0,0,TAU),F.teal,.9*k,F.gold);g.restore()}
  rect(g,x0,y0,w0,h0,null,1.6*k,F.gold);const ix=x0+b,iy=y0+b,iw=w0-b*2,ih=h0-b*2;rect(g,ix,iy,iw,ih,F.lapis);
  g.save();g.beginPath();g.rect(ix,iy,iw,ih);g.clip();garden(g,ix,iy,iw,ih,34*k,F,F.gold,[F.teal,F.mist]);
  // a turquoise field that rises to a point above and below; the lapis stays in the corners
  const apex=ih/2-5*k,low=Math.min(ry*.5,apex*.45),half=[];for(let i=0;i<=8;i++){const t=i/8;half.push([-(iw/2)*(1-t),-(low+(apex-low)*(.88*Math.sin(t*Math.PI/2)**.5+.12*t**7))])}
  const edge=(v)=>()=>{g.save();g.translate(cx,cy);g.scale(1,v);lobed(g,[...half,...half.slice(0,-1).reverse().map(([a,c])=>[-a,c])],.2);g.restore()};
  const field=()=>{g.save();g.translate(cx,cy);lobed(g,[...half,...half.slice(0,-1).reverse().map(([a,c])=>[-a,c])],.2);const q=half.map(([a,c])=>[-a,-c]);g.lineTo(...q[0]);const r=[...q,...half.slice(0,-1).reverse().map(([a,c])=>[a,-c])];for(let i=1;i<r.length;i++){const[X,Y]=r[i-1],[U,V]=r[i];g.quadraticCurveTo((X+U)/2+(V-Y)*.2,(Y+V)/2-(U-X)*.2,U,V)}g.closePath();g.restore()};
  shape(g,field,F.teal);g.save();g.beginPath();field();g.clip();garden(g,ix,iy,iw,ih,29*k,F,F.lapis,[F.lapis,F.mist,F.gold]);
  g.restore();for(const v of[1,-1])rope(g,edge(v),.95*k,F);
  // a medallion in each corner of the lapis
  if(apex-low>70*k)for(const m of[1,-1])for(const v of[1,-1]){const X=cx+m*(iw/2-27*k),Y=cy+v*(ih/2-31*k),M=medal(g,X,Y,17*k,22*k);shape(g,M,F.teal);rope(g,M,.6*k,F);blossom(g,X,Y,7*k,F)}
  g.restore();rect(g,ix,iy,iw,ih,null,1.5*k,F.gold);
  // the window, in a wreath of gold leaves
  const n=Math.max(7,Math.round((rx+ry)*Math.PI/(30*k)/4))*4,pt=(i,d)=>{const a=i*TAU/n-Math.PI/2;return[cx+(rx+d)*Math.cos(a),cy+(ry+d)*Math.sin(a),a]},ring=d=>()=>{const q=[];for(let i=0;i<=n;i++)q.push(pt(i,d).slice(0,2));lobed(g,q,.24);g.closePath()};
  shape(g,ring(2.5*k),F.gold,9*k,F.e);shape(g,ring(2.5*k),null,7.4*k,F.gold);for(let i=0;i<n;i++){const[X,Y,a]=pt(i,3*k);for(const m of[1,-1]){leaflet(g,X,Y,a+m*.95,11*k,F.gold,F.e);leaflet(g,X,Y,a+m*.3,8*k,F.bright,F.e)}dot(g,X,Y,1.7*k,F.milk,.6*k,F.e)}
  shape(g,ring(0),C.paper,1.5*k,F.e);shape(g,ring(1.6*k),null,1*k,F.bright);
  // the two plaques
  const cw=Math.min(iw*.37,128*k);for(const q of[-1,1]){g.save();g.translate(cx,cy+q*(ry+5*k+eye+ch*.42));g.scale(1,-q);shape(g,dome(g,cw,ch,3*k),F.gold,2*k,F.e);shape(g,dome(g,cw,ch),C.paper,1.1*k,F.e);
    for(const m of[1,-1]){blossom(g,m*(cw+9*k),ch*.3,5*k,F);leaflet(g,0,-ch*.84-3*k,-Math.PI/2+m*.75,11*k,F.gold,F.e)}gem(g,0,-ch*.84-9*k,3*k,8*k,F.bright);blossom(g,0,ch*.48+eye*.42,5.4*k,F);for(const m of[1,-1])leaflet(g,m*6*k,ch*.48+eye*.42,m>0?0:Math.PI,11*k,F.gold,F.e);g.restore()}
  g.restore();return cw}
const nameplate=(g,x,y,w,h)=>()=>{const r=h*.3;g.moveTo(x+r*1.5,y);g.lineTo(x+w-r*1.5,y);g.quadraticCurveTo(x+w-r*1.4,y+r*.9,x+w-r*.5,y+r*.9);g.quadraticCurveTo(x+w-r*.45,y+h*.42,x+w,y+h/2);g.quadraticCurveTo(x+w-r*.45,y+h*.58,x+w-r*.5,y+h-r*.9);g.quadraticCurveTo(x+w-r*1.4,y+h-r*.9,x+w-r*1.5,y+h);g.lineTo(x+r*1.5,y+h);g.quadraticCurveTo(x+r*1.4,y+h-r*.9,x+r*.5,y+h-r*.9);g.quadraticCurveTo(x+r*.45,y+h*.58,x,y+h/2);g.quadraticCurveTo(x+r*.45,y+h*.42,x+r*.5,y+r*.9);g.quadraticCurveTo(x+r*1.4,y+r*.9,x+r*1.5,y);g.closePath()};
DECO.firuzi={bare:true,mark:()=>FZ().gold,pick:()=>{const F=FZ();return[F.teal,F.milk,F.gold]},colours:()=>({t:C.ink}),scene:firuziOpening,text:()=>C.ink,
  page(g,x,y,r){const F=FZ();r*=.94;shape(g,medal(g,x,y,r*1.5,r*1.06),F.teal);dot(g,x,y,r,C.paper,2.2,F.e);dot(g,x,y,r,null,1.3,F.gold)},
  head(g,x,y,w,h){stamp(g,'head',x-3,y-3,w+6,h+6,d=>{d.translate(3-x,3-y);DECO.firuzi.heading(d,x,y,w,h)})},
  heading(g,x,y,w,h){const F=FZ(),p=w*.5,f=nameplate(g,x+(w-p)/2,y+4.5,p,h-9);rect(g,x,y,w,h,F.lapis);g.save();g.beginPath();g.rect(x,y,w,h);g.clip();garden(g,x,y,w,h,h*.5,F,F.gold,[F.teal,F.mist]);g.restore();
    rect(g,x+1.5,y+1.5,w-3,h-3,null,5,F.e);rect(g,x+1.5,y+1.5,w-3,h-3,null,3.4,F.gold);rect(g,x+1.5,y+1.5,w-3,h-3,null,.7,F.bright);shape(g,f,F.teal,7,F.e);shape(g,f,null,5.4,F.gold);shape(g,f,C.paper,1.2,F.e)},
  // the end of an ayah: a turquoise ring between gold lines, with a bud above and below
  ayah(g,x,y,r){const F=FZ();for(const v of[1,-1]){g.save();g.translate(x,y+v*r*.95);g.scale(1,v);for(const m of[1,-1])shape(g,()=>{g.moveTo(0,r*.04);g.bezierCurveTo(m*r*.1,r*.2,m*r*.4,r*.16,m*r*.52,-r*.14);g.bezierCurveTo(m*r*.34,0,m*r*.14,-r*.04,0,r*.04)},F.gold);shape(g,()=>{g.moveTo(-r*.15,r*.02);g.quadraticCurveTo(-r*.16,r*.22,0,r*.5);g.quadraticCurveTo(r*.16,r*.22,r*.15,r*.02);g.closePath()},F.gold);g.restore()}
    dot(g,x,y,r,C.paper);dot(g,x,y,r*.94,null,r*.13,F.teal);dot(g,x,y,r*1.015,null,r*.05,F.gold)}};
