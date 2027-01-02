// Reads the pages of our own mushaf, and mushaf/pen_pack.js writes them with the same code. In the app it runs beside
// the page, in a worker, so that turning pages never waits for it.
// Nothing is rounded or left out: every number of every outline comes back as it was.
//
// An outline is a chain of curves, and most of each curve follows from what came before: it leaves in the direction the
// last one arrived, its two handles lie along its chord, and the other edge of the stroke is near. So each number is told
// as its distance from a guess, and a decision tree, grown from our own pages, picks the chances for it. Likely numbers
// then take a fraction of a bit (range coding, in the form known as rANS).
// Dots, vowels and other small marks often come back exactly the same. Those are kept once, in a list, and a page only
// says which one stands where.
// Only + - * / and square roots are used, so that every device works out the same guesses.
const PEN=(()=>{const NF=32;
const A=(x,y)=>x||y?Math.round(atan(y,x)):0;
// angle in 1/128 of a half turn, from + - * / only, so that every browser finds the same whole number
function atan(y,x){const ax=Math.abs(x),ay=Math.abs(y),m=Math.max(ax,ay),z=Math.min(ax,ay)/m,s=z*z;let r=((-.0464964749*s+.15931422)*s-.327622764)*s*z+z;r*=40.74366543;if(ay>ax)r=64-r;if(x<0)r=128-r;return y<0?-r:r}
const TY={119:0,98:1,112:2,115:3,106:4,110:5,108:6};const TC=[119,98,112,115,106,110,108];
const isq=v=>Math.floor(Math.sqrt(v)*2);
function page(D,io){const w=!!D,d=D||{lines:[],frames:[],box:[],items:[]},f=io.f,V=(k,v,...c)=>{f.fill(0);c.forEach((x,i)=>f[i]=x);return io.val(k,v)};
 const nL=V(0,d.lines.length);let py=0;for(let i=0;i<nL;i++){const L=w?d.lines[i]:[0,0],y=py+V(0,L[0]-py,1,i),t=V(0,L[1],2,i);py=y;if(!w)d.lines.push([y,t])}
 const nF=V(0,d.frames.length,3);const four=(q,k)=>{for(let j=0;j<4;j++)q[j]=V(0,w?q[j]:0,k+j);return q};for(let i=0;i<nF;i++){const q=four(w?d.frames[i]:[],8);if(!w)d.frames.push(q)}d.box=four(w?d.box:[],4);
 const nI=V(0,d.items.length,12);let t1=7,l=0,x=0;const info=[];
 for(let j=0;j<nI;j++){const it=w?d.items[j]:{t:0,l:0,x:0,w:0,c:0,ops:[],p:[]};if(!w)d.items.push(it);const t=V(1,w?TY[it.t]:0,0,t1);it.t=TC[t];const dl=V(1,it.l-l,1,t,t1);it.l=l+dl;if(dl)x=0;l=it.l;it.w=V(2,it.w>>2,0,t)*4;const X=V(2,(it.x+it.w-x)>>2,1,t,t1,dl?1:0,it.w>>2)*4;it.x=X+x-it.w;x=it.x;t1=t;outline(it,t,w,io)}
 for(const it of d.items)it.c=it.ops.length;return d}
// the last segments of the contour: where each begins, its chord
const SX=new Int32Array(4096),SY=new Int32Array(4096),EX=new Int32Array(4096),EY=new Int32Array(4096);
// a number from 0 up as the kind of number that is told best, and back
const up=v=>v&1?-(v+1)/2:v/2,low=v=>v<0?-2*v-1:2*v;
function outline(it,t,w,io){const O=it.ops,Q=it.p,f=io.f,W4=it.w>>2;let o=0,q=0,X=0,Y=0,hx=0,hy=0,nc=0,bw=0,p1=-2,p2=-2,p3=-2;
 for(;;nc++){
  f.fill(0);f[0]=t;f[1]=nc;f[2]=hx;f[3]=hy;f[4]=Y;f[5]=W4;f[6]=X;f[7]=bw;f[9]=p1;f[10]=p2;const id=w&&it.use?it.use[o]??-1:-1,g=io.val(3,w?(o<O.length?id<0?1:-1:0):0);if(!g)break;
  // one of the list: its number in three steps, then its place
  if(g<0){f[14]=p3;const a=low(io.val(15,up(id>>8)));f[11]=a;const b=low(io.val(16,up(id>>4&15)));f[11]=a*16+b;const s=(a*16+b)*16+low(io.val(17,up(id&15))),m=io.list[s];f[8]=0;f[11]=m.w;f[12]=m.h;f[13]=s;
   const dx=io.val(4,w?Q[q]:0);f[8]=dx;const dy=io.val(5,w?Q[q+1]:0);X+=dx;Y+=dy;hx=dx;hy=dy;p3=p2;p2=p1;p1=s;if(w){o+=m.ops.length;q+=m.p.length}else{O.push(...m.ops);Q.push(dx,dy);for(let i=2;i<m.p.length;i++)Q.push(m.p[i])}X+=m.x;Y+=m.y;if(!nc)bw=W4;continue}
  p3=p2;p2=p1;p1=-1;if(w)o++;else O.push(77);let dx=w?Q[q]:0,dy=w?Q[q+1]:0;dx=io.val(4,dx);f[8]=dx;dy=io.val(5,dy);if(!w)Q.push(dx,dy);q+=2;X+=dx;Y+=dy;hx=dx;hy=dy;
  let px=0,py=0,Tx=0,Ty=0,lc=0,lc2=0,lc3=0,lt=0,lt2=0,lo=0,ns=0,n=0,mnx=0,mxx=0;const X0=X,Y0=Y;
  for(;;ns++){
   const sw=Math.abs(Ty)>Math.abs(Tx),sx=Tx<0?-1:1,sy=Ty<0?-1:1,oct=(sw?4:0)+(sx<0?2:0)+(sy<0?1:0),fx=(x,y)=>sw?y*sy:x*sx,fy=(x,y)=>sw?x*sx:y*sy,ta=fx(Tx,Ty),tb=fy(Tx,Ty),sl=ta?tb/ta:0,hX=fx(-px,-py),hY=fy(-px,-py);
   // the edge across: the nearest earlier segment that runs the other way
   let best=1e9,od=0,oa=0,ot=0,ol=0,tl=Math.sqrt(Tx*Tx+Ty*Ty);if(tl)for(let i=0;i<n-1;i++){const vx=EX[i]-SX[i],vy=EY[i]-SY[i];if(vx*Tx+vy*Ty>=0)continue;const ax=EX[i]-px,ay=EY[i]-py,bx=SX[i]-px,by=SY[i]-py,a0=(ax*Tx+ay*Ty)/tl,a1=(bx*Tx+by*Ty)/tl;if(a1<-2||a0>2&&a0>a1)continue;const c=(Tx*by-Ty*bx)/tl,g=Math.abs(c)+(a0>0?a0:0);if(g<best){best=g;od=Math.round(c);oa=Math.round(a1);ol=Math.round(Math.sqrt(vx*vx+vy*vy));ot=A(-(vx*Tx+vy*Ty),-(Tx*vy-Ty*vx))}}
   f[0]=t;f[1]=lo&7;f[2]=lo>>3;f[3]=ns;f[4]=nc;f[5]=lc;f[6]=lc2;f[7]=lc3;f[8]=lt;f[9]=lt2;f[10]=Math.round(sl*64);f[11]=oct;f[12]=ta;f[13]=hX;f[14]=hY;f[15]=od;f[16]=oa;f[17]=ol;f[18]=ot;f[19]=Y;f[20]=W4-X;f[21]=A(Tx,Ty);for(let i=22;i<32;i++)f[i]=0;
   let k=0;if(w){const c=O[o],e=c===67?6:2;if(c===90)k=4;else{let a=px,b=py;for(let i=0;i<e;i+=2){a+=Q[q+i];b+=Q[q+i+1]}k=(c===67?0:1)+(O[o+1]===90&&!a&&!b?2:0)}}
   k=io.val(6,k);lo=(lo*8+k+1)&511;if(k===4){if(w)o++;else O.push(90);break}
   const last=k>1,curve=!(k&1);if(w)o+=last?2:1;let ex=0,ey=0;
   if(last){ex=hX;ey=hY}else{const a=w?curve?Q[q]+Q[q+2]+Q[q+4]:Q[q]:0,b=w?curve?Q[q+1]+Q[q+3]+Q[q+5]:Q[q+1]:0;f[22]=curve?1:0;
    ex=io.val(curve?7:12,fx(a,b));const g=ex*sl,p=Math.round(g);f[23]=ex;f[24]=Math.round((g-p)*16);f[25]=oa-ex;f[26]=p;ey=io.val(curve?8:13,fy(a,b)-p)+p}
   const bx0=sw?ey*sx:ex*sx,by0=sw?ex*sy:ey*sy;let turn=0;
   if(!curve){if(w)q+=2;else Q.push(bx0,by0);turn=ta||tb?A(ex*ta+ey*tb,ey*ta-ex*tb):0;if(ex||ey){Tx=bx0;Ty=by0}}
   else{const C=Math.sqrt(ex*ex+ey*ey);turn=ta||tb?A(ex*ta+ey*tb,ey*ta-ex*tb):0;const big=Math.abs(ey)>Math.abs(ex),L=big?ey:ex,M=big?ex:ey,sg=L<0?-1:1,aL=sg*L;
    f[22]=last?1:0;f[23]=ex;f[24]=ey;f[25]=turn;f[26]=Math.round(C);const g=Math.round(ex*.38);
    const ax=io.val(9,(w?fx(Q[q],Q[q+1]):0)-g)+g,g1=ax*sl,p1=Math.round(g1);f[27]=ax;f[28]=Math.round((g1-p1)*16);const ay=io.val(10,(w?fy(Q[q],Q[q+1]):0)-p1)+p1;
    const u=sg*(big?ay:ax),g2=aL-2*u;f[29]=g2;f[28]=Math.round(aL?u/aL*128:0);f[30]=aL;const m=sg*(io.val(11,(w?sg*(big?fy(Q[q+2],Q[q+3]):fx(Q[q+2],Q[q+3])):0)-g2)+g2);
    const g3=L?m*M/L:0,p3=Math.round(g3);f.fill(0);f[0]=Math.round((g3-p3)*32);f[1]=aL;f[2]=m;f[3]=M;f[4]=u;f[5]=oct+(big?8:0);f[6]=turn;f[7]=aL?Math.round(M*sg/aL*32):0;f[8]=t;const r=io.val(14,(w?big?fx(Q[q+2],Q[q+3]):fy(Q[q+2],Q[q+3]):0)-p3)+p3;
    const bx=big?r:m,by=big?m:r,cx=ex-ax-bx,cy=ey-ay-by;if(w)q+=6;else{const P=(x,y)=>sw?Q.push(y*sx,x*sy):Q.push(x*sx,y*sy);P(ax,ay);P(bx,by);P(cx,cy)}
    const vx=cx||cy?cx:bx,vy=cx||cy?cy:by;if(vx||vy){Tx=sw?vy*sx:vx*sx;Ty=sw?vx*sy:vy*sy}}
   if(n<4096){SX[n]=px;SY[n]=py;px+=bx0;py+=by0;EX[n]=px;EY[n++]=py}else{px+=bx0;py+=by0}X+=bx0;Y+=by0;
   lc3=lc2;lc2=lc;lc=Math.round(Math.sqrt(ex*ex+ey*ey));lt2=lt;lt=turn;if(last){if(!w)O.push(curve?67:76,90);break}if(!w)O.push(curve?67:76)}
  if(!nc)bw=W4}
}
// a number as a class and the low bits that the class leaves open
const split=v=>{const u=v>=0?2*v:-2*v-1;if(u<16)return[u,0,0];const k=31-Math.clz32(u),e=k-2;return[16+(k-4)*4+(u>>e&3),e,u&(1<<e)-1]};
// the trees: for each kind of number the questions, and at their ends the chances out of 4096.
// N holds two numbers for each place: the limit, then the question plus where a greater number goes on (x 64).
// At an end the question is 0 and the first number leads to the chances: C has class, chance and sum together
function model(b){let at=0;const int=()=>{let n=0,m=1,c;do{c=b[at++];n+=(c&127)*m;m*=128}while(c>127);return n},N=[],C=[],roots=[];
 const grow=()=>{const i=N.length,q=int();N.push(0,q);if(q){const t=int();N[i]=t&1?-(t+1)/2:t/2;grow();N[i+1]=q+N.length*64;grow()}else{N[i]=C.length;const l=[];let s=-1,n=int();while(n--){s+=1+int();l.push([s,int()])}l.sort((a,b)=>b[1]-a[1]||a[0]-b[0]);let c=0;for(const[s,f]of l){C.push(s|f<<6|c<<18);c+=f+1}if(c!==4096)throw Error('pen')}};
 while(at<b.length){roots.push(N.length);grow()}return{N:Int32Array.from(N),C:Int32Array.from(C),roots:Int32Array.from(roots)}}
function leafOf(N,i,f){let q;while(q=N[i+1])i=f[(q&63)-1]<=N[i]?i+2:q>>6;return N[i]}
// the list of repeated shapes: kept like the words of one page, each with its size and where it ends
const list=d=>d.items.map(({ops,p})=>{let x=0,y=0,q=0,x0=0,x1=0,y0=0,y1=0;for(const o of ops){for(let k=o===67?3:o===90?0:1;k--;){x+=p[q++];y+=p[q++];x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}}return{ops,p,w:x1-x0,h:y1-y0,x,y}});
function read(m,b,l=[]){let at=4,x=b[0]|b[1]<<8|b[2]<<16|b[3]<<24;const f=new Int32Array(NF),{N,C,roots}=m;
 return page(null,{f,list:l,val(k){let j=leafOf(N,roots[k],f),c=C[j];const s=x&4095;let d=s-(c>>18),r=c>>6&4095;while(d>r){c=C[++j];d=s-(c>>18);r=c>>6&4095}
  x=(r+1)*(x>>12)+d;if(x<32768){x=x<<16|b[at]|b[at+1]<<8;at+=2}
  let u=c&63;if(u>15){let e=(u>>2)-2;u=4+(u&3);while(e>0){const n=e>8?8:e;u=u<<n|x&(1<<n)-1;x>>=n;if(x<32768){x=x<<16|b[at]|b[at+1]<<8;at+=2}e-=n}}return u>>1^-(u&1)}})}
return{page,model,list,read,leafOf,split,NF,FIELDS:18}})();
if(typeof importScripts==='function'){let trees,marks;const unz=async b=>new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer());
  // first the trees, then one page at a time; the outlines go back as the text that the browser draws from
  onmessage=async({data:{id,model,shapes,page}})=>{if(model){trees=unz(model).then(PEN.model);marks=trees.then(m=>PEN.list(PEN.read(m,shapes)));return}try{const p=PEN.read(await trees,page,await marks);for(const i of p.items){let x=0,y=0,q=0,d='';for(const o of i.ops){d+=String.fromCharCode(o);for(let k=o===67?3:o===90?0:1;k--;){x+=i.p[q++];y+=i.p[q++];d+=x+' '+y+' '}}i.d=d;i.t=String.fromCharCode(i.t);delete i.ops;delete i.p}postMessage({id,p})}catch(e){postMessage({id,e:String(e)})}}}
