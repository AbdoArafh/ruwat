// Packs our own mushaf: node mushaf/pen_pack.js PLAIN.bin shared/ours.bin
// Opens it again:       node mushaf/pen_pack.js --open shared/ours.bin PLAIN.bin
// PLAIN.bin has the pages as plain numbers ("TQM2"). Both files are described in FORMAT.md. Needs gcc, about 2 GB of
// free disk in the temporary folder and two minutes. At the end every page is read back and compared byte for byte.
const fs=require('fs'),os=require('os'),path=require('path'),zlib=require('zlib'),{fork,execFileSync,spawn}=require('child_process');
const PEN=new Function(fs.readFileSync(path.join(__dirname,'../apps/web/pen.js'),'utf8')+';return PEN')(),K=PEN.FIELDS,NT=64;
const reader=(b,at=0)=>{const r={at,int(){let n=0,m=1,c;do{c=b[r.at++];n+=(c&127)*m;m*=128}while(c>127);return n},sig(){const n=r.int();return n%2?-(n+1)/2:n/2}};return r};
const plain=f=>{const b=fs.readFileSync(f),n=b.readUInt16LE(4),off=i=>b.readUInt32LE(6+n+4*i);if(b.toString('latin1',0,4)!=='TQM2')throw Error('not a plain file');return{b,n,ends:b.subarray(6,6+n),page:p=>zlib.inflateSync(b.subarray(off(p),off(p+1)))}};
function parse(b){const r=reader(b),four=()=>[r.sig(),r.sig(),r.sig(),r.sig()],lines=Array.from({length:r.int()},()=>[r.sig(),r.int()]),frames=Array.from({length:r.int()},four),box=four(),items=Array.from({length:r.int()},()=>({t:b[r.at++],l:r.int(),x:r.sig(),w:r.int(),c:r.int()})),split=r.int();let o=r.at;const X=reader(b,items.reduce((a,i)=>a+i.c,o)),Y=reader(b,X.at+split);
  for(const i of items){i.ops=[];i.p=[];for(const e=o+i.c;o<e;o++){i.ops.push(b[o]);for(let k={77:1,76:1,67:3,90:0}[b[o]];k--;)i.p.push(X.sig(),Y.sig())}}return{lines,frames,box,items}}
// the plain bytes of a page again, for the comparison
function unparse(d){const B=[],X=[],Y=[],O=[],num=(n,to=B)=>{while(n>127){to.push(n%128|128);n=Math.floor(n/128)}to.push(n)},sig=(n,to)=>num(n>=0?2*n:-2*n-1,to);
  num(d.lines.length);for(const[y,t]of d.lines){sig(y);num(t)}num(d.frames.length);for(const f of d.frames)f.forEach(v=>sig(v));d.box.forEach(v=>sig(v));num(d.items.length);
  for(const i of d.items){B.push(i.t);num(i.l);sig(i.x);num(i.w);num(i.c);O.push(...i.ops);i.p.forEach((v,j)=>sig(v,j%2?Y:X))}num(X.length);return Buffer.concat([B,O,X,Y].map(a=>Buffer.from(a)))}

// the shapes of a piece: an outline with the holes that follow it, as [first operation, operations, numbers after the place]
function shapesOf(it){const C=[];let q=0,o=0;for(const e of it.ops){if(e===77)C.push({o,q,a:0});const c=C.at(-1);o++;q+=e===67?6:e===90?0:2;c.e=o;c.z=q}
  for(const c of C){let x=0,y=0;for(let i=c.q+2;i<c.z;i+=2){const X=x+it.p[i],Y=y+it.p[i+1];c.a+=x*Y-y*X;x=X;y=Y}}
  const out=[],s=Math.sign(C[0]?.a);for(let i=0;i<C.length;){let j=i+1;while(j<C.length&&Math.sign(C[j].a)!==s)j++;const ops=it.ops.slice(C[i].o,C[j-1].e),p=it.p.slice(C[i].q+2,C[j-1].z);out.push([C[i].o,ops,p,ops.join()+':'+p.join()]);i=j}return out}
// the shapes worth keeping once, like ones side by side
function repeated(P){const D=new Map();for(let p=0;p<P.n;p++)for(const it of parse(P.page(p)).items)for(const[,ops,q,key]of shapesOf(it)){const e=D.get(key);e?e.n++:D.set(key,{n:1,ops,p:[0,0,...q]})}
  const L=[...D.values()].filter(e=>(e.n-1)*e.p.length*2.8>e.n*11+30);for(const e of L)Object.assign(e,PEN.list({items:[e]})[0]);L.sort((a,b)=>a.ops.length-b.ops.length||(a.w>>3)-(b.w>>3)||(a.h>>3)-(b.h>>3)||b.n-a.n);
  return{lines:[],frames:[],box:[0,0,0,0],items:L.map(e=>({t:119,l:0,x:0,w:0,c:e.ops.length,ops:e.ops,p:e.p}))}}
const marks=dir=>{const d=JSON.parse(fs.readFileSync(path.join(dir,'marks'))),at=new Map(d.items.map((e,i)=>[e.ops.join()+':'+e.p.slice(2).join(),i]));return{d,list:PEN.list(d),plan(q){for(const it of q.items){it.use={};for(const[o,,,key]of shapesOf(it)){const i=at.get(key);if(i!==undefined)it.use[o]=i}}return q}}};

const jobs={
  // rows for the trees: a number and the 32 things known before it
  rows({file,dir,from,step,id}){const P=plain(file),K0=marks(dir),f=new Int32Array(32),B=Array.from({length:K},()=>({n:0,b:new Int16Array(1<<20)}));
    const io={f,list:K0.list,val(k,v){const q=B[k];if((q.n+1)*33>q.b.length){const c=new Int16Array(q.b.length*2);c.set(q.b);q.b=c}let o=q.n++*33;q.b[o++]=v;for(const x of f)q.b[o++]=x>32000?32000:x<-32000?-32000:x;return v}};
    for(let p=from;p<P.n;p+=step)PEN.page(K0.plan(parse(P.page(p))),io);if(!id)PEN.page(K0.d,io);B.forEach((q,k)=>fs.writeFileSync(path.join(dir,`r${id}_${k}`),new Uint8Array(q.b.buffer,0,q.n*66)))},
  // how often each class of number comes at the end of each branch
  count({file,dir,from,step,id}){const P=plain(file),K0=marks(dir),m=bare(dir),f=new Int32Array(32),H=new Int32Array(m.leaves*NT);const io={f,list:K0.list,val(k,v){H[PEN.leafOf(m.N,m.roots[k],f)*NT+PEN.split(v)[0]]++;return v}};
    for(let p=from;p<P.n;p+=step)PEN.page(K0.plan(parse(P.page(p))),io);if(!id)PEN.page(K0.d,io);fs.writeFileSync(path.join(dir,'h'+id),new Uint8Array(H.buffer))},
  write({file,dir,from,step,id}){const P=plain(file),K0=marks(dir),m=PEN.model(zlib.inflateSync(fs.readFileSync(path.join(dir,'model')))),f=new Int32Array(32);
    const todo=[];for(let p=from;p<P.n;p+=step)todo.push(p);if(!id)todo.push(-1);for(const p of todo){const S=[],d=p<0?K0.d:parse(P.page(p)),raw=p<0?unparse(d):P.page(p);PEN.page(p<0?d:K0.plan(d),{f,list:K0.list,val(k,v){let j=PEN.leafOf(m.N,m.roots[k],f);const[s,e,low]=PEN.split(v);while((m.C[j]&63)!==s)j++;S.push(m.C[j]>>18,(m.C[j]>>6&4095)+1);for(let n=e;n>0;){const c=n>8?8:n;n-=c;S.push(Math.floor(low/2**n)%2**c*2**(12-c),-c)}return v}});
      let x=32768;const out=[];for(let i=S.length-2;i>=0;i-=2){let c=S[i],r=S[i+1];
        if(r<0){r=-r;if(x>=2**(31-r)){out.push(x%65536);x=Math.floor(x/65536)}x=x*2**r+c/2**(12-r);continue}
        if(x>=r*524288){out.push(x%65536);x=Math.floor(x/65536)}x=Math.floor(x/r)*4096+x%r+c}
      const b=Buffer.alloc(4+out.length*2);b.writeUInt32LE(x);out.reverse().forEach((v,i)=>b.writeUInt16LE(v,4+i*2));
      if(!unparse(PEN.read(m,b,K0.list)).equals(raw))throw Error(`page ${p+1} does not come back`);fs.writeFileSync(path.join(dir,'p'+p),b)}}};
// the trees without chances, leaves numbered in the order of the file
function bare(dir){const F=[],T=[],R=[],roots=[];let leaves=0;for(let k=0;k<K;k++){const b=fs.readFileSync(path.join(dir,'t'+k)),t=new Int32Array(b.buffer,b.byteOffset,b.length/4);roots.push(F.length);(function go(i){const at=F.length,[f,v,l,r]=t.subarray(i*4,i*4+4);F.push(f);T.push(f<0?leaves++:v);R.push(0);if(f>=0){go(l);R[at]=F.length;go(r)}})(0)}const N=new Int32Array(F.length*2);F.forEach((q,i)=>{N[i*2]=T[i];N[i*2+1]=q<0?0:q+1+R[i]*128});return{F,T,N,roots:roots.map(r=>r*2),leaves}}
// whole chances that add up to 4096, at least 1 for whatever comes
function shares(h){const n=h.reduce((a,b)=>a+b,0);if(!n)return[[0,4096]];const l=[];h.forEach((c,s)=>c&&l.push([s,Math.max(1,Math.round(c*4096/n)),c]));let d=4096-l.reduce((a,x)=>a+x[1],0);while(d){const s=Math.sign(d);let b=null,g=-1/0;for(const x of l){if(x[1]+s<1)continue;const v=x[2]*Math.log((x[1]+s)/x[1]);if(v>g){g=v;b=x}}b[1]+=s;d-=s}return l}

// back to plain numbers
function open(file,to){const b=fs.readFileSync(file),n=b.readUInt16LE(4),off=i=>b.readUInt32LE(6+n+4*i);if(b.toString('latin1',0,4)!=='TQM3')throw Error('not a packed file');const m=PEN.model(zlib.inflateSync(b.subarray(off(0),off(1)))),l=PEN.list(PEN.read(m,b.subarray(off(1),off(2)))),pages=Array.from({length:n},(_,p)=>zlib.deflateSync(unparse(PEN.read(m,b.subarray(off(p+2),off(p+3)),l)),{level:9})),head=Buffer.alloc(6+n+4*(n+1));
  head.write('TQM2');b.copy(head,4,4,6+n);let at=head.length;pages.forEach((q,i)=>{head.writeUInt32LE(at,6+n+4*i);at+=q.length});head.writeUInt32LE(at,6+n+4*n);fs.writeFileSync(to,Buffer.concat([head,...pages]))}

if(process.argv[2]==='--open')open(process.argv[3],process.argv[4]);
else if(process.send)process.once('message',([job,a])=>{jobs[job](a);process.exit()});
else(async()=>{const[file,to]=process.argv.slice(2),N=4,dir=fs.mkdtempSync(path.join(os.tmpdir(),'pen-')),P=plain(file);
  const all=(job,of,extra={})=>Promise.all(Array.from({length:N},(_,i)=>new Promise((ok,no)=>{const c=fork(__filename);c.on('exit',e=>e?no(Error(job)):ok());c.send([job,{file,dir,id:i,...of(i),...extra}])}))),say=s=>console.log(((Date.now()-t0)/1e3).toFixed(0)+' s',s),t0=Date.now();
  try{execFileSync('gcc',['-O3','-march=native','-o',path.join(dir,'tree'),path.join(__dirname,'pen_tree.c'),'-lm']);
    const R=repeated(P);fs.writeFileSync(path.join(dir,'marks'),JSON.stringify(R));say(`${R.items.length} repeated shapes`);await all('rows',i=>({from:1+i*4,step:16}));say('a quarter of the pages laid out');const todo=Array.from({length:K},(_,k)=>k);
    await Promise.all(Array.from({length:N},async()=>{while(todo.length){const k=todo.pop(),w=fs.openSync(path.join(dir,'a'+k),'w');for(let i=0;i<N;i++){const r=path.join(dir,`r${i}_${k}`);fs.writeSync(w,fs.readFileSync(r));fs.rmSync(r)}fs.closeSync(w);await new Promise((ok,no)=>spawn(path.join(dir,'tree'),[path.join(dir,'a'+k),path.join(dir,'t'+k),'110']).on('exit',e=>e?no(Error('tree '+k)):ok()))}}));say('trees grown');
    await all('count',i=>({from:i,step:N}));const m=bare(dir),H=new Int32Array(m.leaves*NT);for(let i=0;i<N;i++){const b=fs.readFileSync(path.join(dir,'h'+i));new Int32Array(b.buffer,b.byteOffset,b.length/4).forEach((v,j)=>H[j]+=v)}
    const B=[],num=n=>{while(n>127){B.push(n%128|128);n=Math.floor(n/128)}B.push(n)};m.F.forEach((f,i)=>{num(f+1);if(f>=0)return num(m.T[i]>=0?2*m.T[i]:-2*m.T[i]-1);const l=shares([...H.subarray(m.T[i]*NT,m.T[i]*NT+NT)]);num(l.length);let s=-1;for(const[v,c]of l){num(v-s-1);num(c-1);s=v}});
    const mod=zlib.deflateSync(Buffer.from(B),{level:9});fs.writeFileSync(path.join(dir,'model'),mod);say(`${m.leaves} branches, ${mod.length} bytes`);
    await all('write',i=>({from:i,step:N}));const pages=Array.from({length:P.n},(_,p)=>fs.readFileSync(path.join(dir,'p'+p))),parts=[mod,fs.readFileSync(path.join(dir,'p-1')),...pages],head=Buffer.alloc(6+P.n+4*(parts.length+1));head.write('TQM3');head.writeUInt16LE(P.n,4);P.ends.copy(head,6);let at=head.length;parts.forEach((b,i)=>{head.writeUInt32LE(at,6+P.n+4*i);at+=b.length});head.writeUInt32LE(at,6+P.n+4*parts.length);
    fs.writeFileSync(to,Buffer.concat([head,...parts]));say(`${P.n} pages, each read back the same; list ${parts[1].length}; ${P.b.length} -> ${at} bytes`)}finally{fs.rmSync(dir,{recursive:true})}})();
