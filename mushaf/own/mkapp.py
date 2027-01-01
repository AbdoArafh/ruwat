"""The private app: the public app's own build, with these pages in place of its pages."""
import json,pickle,re,shutil,subprocess,pathlib,struct,hashlib,bisect,sys,zlib
import numpy as np
D=pathlib.Path('..');K=D/'kq';O=K/'own';R=pathlib.Path('repo')
shutil.rmtree(O,ignore_errors=True);subprocess.run(['python3',R/'apps/web/build.py',O],check=True)
shutil.rmtree(O/'mushaf');shutil.rmtree(O/'texts');shutil.rmtree(O/'recitations');[ (O/f).unlink() for f in('sw.js','_headers','manifest.webmanifest','icon-512.png','icon-full-512.png')]
BOOKS=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21]
cnt=pickle.load(open(K/'count.pkl','rb'));TEST='test' in sys.argv;cnt={**{p:cnt[3] for p in range(1,605)},**cnt} if TEST else cnt;assert len(cnt)==604
(O/'mushaf/p').mkdir(parents=True);names=[]
for c in range(0,604,4):
    B=[]
    for p in range(c+1,min(605,c+5)):B+=pickle.load(open(K/(f'out/{p}.pkl' if not TEST or (K/f'out/{p}.pkl').exists() else 'out/3.pkl'),'rb'))
    body=struct.pack(f'<{len(B)+1}I',len(B),*map(len,B))+b''.join(B);n=f'mushaf/p/{c//4}-{hashlib.sha256(body).hexdigest()[:8]}.bin';names.append(n);(O/n).write_bytes(body)
# where the ayat are
A=json.loads((R/'shared/ayat.json').read_text());old={b:A['books'][str(b)]['pages'][:] for b in BOOKS}
for b in BOOKS:
    n=[int(cnt[p][b]) for p in range(1,605)];print(b,sum(n)-sum(old[b]),sum(x!=y for x,y in zip(n,old[b])),end=' | ');A['books'][str(b)]['pages']=n
(O/'ayat.json').write_text(json.dumps(A,separators=(',',':')))
W=json.loads((R/'shared/words.json').read_text());META=pickle.load(open(K/'meta.pkl','rb'));first={}
for p in sorted(META):
    for r in META[p]:
        for t in r.get('it') or []:
            if t[0]=='W':first.setdefault(t[1],p)
S=json.loads((R/'shared/surahs.json').read_text());a=w=0;start=[]
for s in range(114):
    q=first.get(w) or first[w+1];print('' if q==S[s][3] else f'{s+1}:{S[s][3]}->{q}',end=' ');S[s][3]=q
    for _ in range(S[s][2]):start.append(w);w+=W['count'][a];a+=1
ends=np.cumsum([0]+old[10]);S[114]=[1]+[first[start[int(ends[p-1])]] for p in S[114][1:]];print(S[114])
(O/'index.json').write_text(json.dumps(S,ensure_ascii=False,separators=(',',':')))
s=(O/'app.js').read_text()
def r(a,b,n=1):
    global s;assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r(json.dumps(json.loads(re.search(r'const MUSHAF=(\[.*?\]);',s)[1]),separators=(',',':')),json.dumps(names,separators=(',',':')))
def fn(start,new):
    """swaps one whole line of the app"""
    global s;L=s.split('\n');i=[k for k,l in enumerate(L) if l.startswith(start)];assert len(i)==1,(start,len(i));L[i[0]]=new;s='\n'.join(L)
F=json.loads((D/'kf2/fr.json').read_text());hd=json.loads((K/'head.json').read_text())
sh=lambda d:re.sub(r'M(\d+) (\d+)',lambda m:f"M{int(m[1])-548} {int(m[2])-340}",d)
org='M'+' M'.join(' L'.join(f'{x} {-y}' for x,y in c)+'Z' for _,C in hd for c in C)
orn=[[n,''.join('M'+'L'.join(f'{round(x*31.1)} {-round((y-36)*31.1)} ' for x,y in c)+'Z' for c in C)] for n,C in hd]
fn('async function boot(',"async function boot(){const [ix,ay]=await Promise.all([json('index.json'),json('ayat.json'),restore()]);AYAT=ay;JUZ=ix.pop();INDEX=ix;ownBoot()}")
i=s.index("  for(let n=r.int();n--;){const u=r.int(),adv=r.sig()");j=s.index("const BOOKS=[",i);s=s[:i]+s[j:]
own=r'''
// ---- the pages copied from the 1405 AH mushaf, for a private trial ----
const FRAME=__F__,ORN=__O__;
const STAMP=new Set(),TITLE=new Set(),styleOf={};
const styleId=(size,c,fixed)=>styleOf[[size,c,fixed]]??=styles.push([size,0,...c,fixed])-1;
function ownBoot(){while(shapes.length<30)shapes.push({u:50,adv:0,d:'',m:0});
  // the frame of an ayah number: its box is 34.6 wide and 34.2 high from the middle in print dots of .0625 -> units
  shapes[21]={u:48.193,adv:20*1120*1.0375,d:'',b:[0,0,1120,1],m:11.62,mark:1,frame:1}}
function load(n){return pages[n]??=(async()=>{const c=(n-1)>>2,k=((n-1)&3)*2;chunks[c]??=blocks(MUSHAF[c]);const f=await chunks[c],a=await unz(f[k]),d=JSON.parse(new TextDecoder().decode(await unz(f[k+1]))),r=reader(a,4),N=new DataView(a.buffer,a.byteOffset).getUint32(0,true),at=[];
  for(let i=0;i<N;i++){at.push(r.at);for(let m=r.sig(),_=r.sig();m--;)for(let q=a[r.at++]===2?6:2;q--;)r.sig()}
  const out=(i,ox,oy,b)=>{const r=reader(a,at[i]);let m=r.sig(),X=0,Y=0,s='';r.sig();while(m--){const o=a[r.at++];s+='MLC'[o];for(let q=o===2?3:1;q--;){X+=r.sig();Y+=r.sig();const x=X*4+ox,y=Y*4-oy;s+=x+' '+y+' ';if(x<b[0])b[0]=x;if(x>b[2])b[2]=x;if(y<b[1])b[1]=y;if(y>b[3])b[3]=y}}return s};
  const made={},done={},black=styleId(100,[0,0,0]);
  // a word is one shape for each colour in it; a pause sign is one more
  const unit=j=>made[j]??=(()=>{const[code,main,t,l,R]=d.U[j],L=[],mark=code===-1,o=mark?4:0,mid=mark?t[1]:(l+R)/2,sets=new Map();
    if(mark){const z=t[3],k=100*z;const x=t[1]-Math.round(560*1.0375*z),y=Math.round(800-t[2]/1.0375/z);L.push([21,x,0,styleId(k,[199,224,205],1)]);
      for(const[q,c]of[['green',[199,224,205]],['gold',[150,114,52]],['black',[30,30,30]]]){shapes.push({u:48.193,adv:0,d:FRAME[q].replace(/M(-?\d+) (-?\d+)/g,(_,a,b)=>`M${a} ${b-1600+y}`),b:[0,y-1600,1120,y],m:11.62,mark:1});L.push([shapes.length-1,x,0,styleId(k,c,1)])}}
    for(let i=o;i<t.length;i+=4){const p=(i-o)/4>=main-(mark?1:0),k=(p?'p':'')+(code===-3?i:'')+'.'+t[i+3];(sets.get(k)||sets.set(k,[]).get(k)).push(i)}
    for(const[k,I]of sets){const b=[1e9,1e9,-1e9,-1e9];let q='';for(const i of I)q+=out(t[i],t[i+1],t[i+2],b);const x=k[0]==='p'?b[0]:l,id=shapes.length;
      shapes.push({u:50,adv:20*(R-l),d:q,b,m:mid/50,w:code,l,r:R,mark:mark?1:0});if(k[0]==='p')PAUSE.add(id);if(code===-3)TITLE.add(id);L.push([id,0,0,styleId(100,d.sty[t[I[0]+3]],0)])}
    return L})();
  const heads=d.heads.map(([y,g,w,h])=>{const b=[1e9,1e9,-1e9,-1e9];return{y,d:out(g,0,0,b),w,h}});
  return book=>done[book]??=(()=>{const L=[],B=d.B[book]||{};d.H.forEach(([y,o],i)=>{o=B[i]||o;for(let k=0;k<o.length;k+=2)for(const[id,x,dy,st]of unit(o[k]))L.push(id,x+o[k+1],y+dy,st)});
    const T=Int32Array.from(L),ys=d.H.map(h=>h[0]),t=Math.min(ys[0]-1500,...heads.map(h=>h.y-1250)),e=Math.max(ys.at(-1)+900,...heads.map(h=>h.y+1250));
    const hw=Math.max(8550,d.w/2+330);return{box:[d.mid-hw,t,d.mid+hw,e],L:T,hdk:heads.length?heads.map(h=>({...h,mid:d.mid})):null}})()})().catch(e=>{delete pages[n];delete chunks[(n-1)>>2];throw e})}
function ink(s,th=S.theme){const [,,r,g,b,fixed]=s,dark=th==='dark'||th==='black';if(fixed)return dark?r>190?'rgb(52 74 58)':r<40?INK[th]:'rgb(196 164 106)':`rgb(${r} ${g} ${b})`;if(r+g+b<90||!S.colour)return INK[th];return dark?`color-mix(in srgb,rgb(${r} ${g} ${b}) 70%,white)`:`rgb(${r} ${g} ${b})`}
function drawHdk(g,p,s,ox,oy,th,tall){for(const h of p.hdk||[]){g.setTransform(s,0,0,-s,ox+(h.mid-p.box[0])*s,oy+(h.y-p.box[1])*s);g.save();g.translate(-8553,0);for(const[n,d]of ORN){ORN[n]??=new Path2D(d);g.fillStyle=ink([100,0,...{green:[199,224,205],gold:[150,114,52],dark:[30,30,30]}[n],1],th);g.fill(ORN[n],'evenodd')}g.restore();
  h.t??=TPATH[h.d]??=new Path2D(h.d);g.scale(.93,.93);g.translate(-h.w/2,h.h/2);g.fillStyle=INK[th];g.fill(h.t)}}
const TPATH={};
'''.replace('__F__',json.dumps({k:sh(F[k]) for k in('green','gold','black')})).replace('__O__',json.dumps(orn))
i=s.index('function load(n){return pages[n]');j=s.index("const INK={white",i);s=s[:i]+own.strip()+'\n'+s[j:]
i=s.index("function ink(s,th=S.theme){const [,,r,g,b]=s;");j=s.index('\n',i);s=s[:i]+s[j+1:]
r("g.stroke(h.p)}}}g.restore()}","g.stroke(h.p)}}}drawHdk(g,p,s,ox,oy,th,tall);g.restore()}")
r("p.heads?.forEach(d=>at.push(d.y-d.d));at.sort","p.hdk?.forEach(d=>{at.push(d.y);rows.push(d.y)});p.heads?.forEach(d=>at.push(d.y-d.d));at.sort")
r("L:M,tall,heads:","L:M,tall,hdk:p.hdk?.map(d=>({...d,y:to(d.y)})),heads:")
r("if(!heads.length)return p;const L=Int32Array","if(!heads.length)return p.hdk?{...p,hdk:null}:p;const L=Int32Array")
r("const own=sets.filter(l=>l.n>2),title=own.map(l=>l.n<6)","const bas=new Set();for(let i=0;i<L.length;i+=4)if(TITLE.has(L[i]))bas.add(L[i+2]);const own=sets,title=own.map(l=>bas.has(l.y))")
# words
i=s.index('function wordsOf({L}){');j=s.index("// The words of some ayat, set one after another",i)
s=s[:i]+r'''function wordsOf({L}){const words=[];let last=null;
  for(let i=0;i<L.length;i+=4){const id=L[i],h=shapes[id],x=L[i+1],y=L[i+2],new_=h.mark?h.frame&&id===21:!last||last.key!==h.w+'.'+h.l+'.'+h.r+'.'+x;
    if(new_)words.push(last=h.mark?{x0:x,x1:x+h.adv*styles[L[i+3]][0]/2000,L:[],mark:true,key:'n',code:-1}:{x0:x+h.l,x1:x+h.r,L:[],mark:false,key:h.w+'.'+h.l+'.'+h.r+'.'+x,code:h.w});last.L.push(id,x,y,L[i+3])}
  words.sort((a,b)=>b.x1-a.x1);words.forEach((w,i)=>{w.end=w.x0;w.gap=i?Math.max(60,words[i-1].x0-w.x1):0;w.tight=i>0&&w.mark});return words}
'''+s[j:]
i=s.index("isWord=w=>!w.L.some(");j=s.index(",REAL=new Map()",i);s=s[:i]+"isWord=w=>w.code>=0"+s[j:]
fn("  const list=WD.other[b]?.[g.h[0]];if(list)at=list.findIndex","  const code=(await realOf(b,o))[i]?.code;if(!(code>=0))return{h:-1,k:0};for(const h of g.h)if(code>=WD.at[h]&&code<WD.at[h]+WD.count[h])return{h,k:code-WD.at[h]};return{h:-1,k:0}}")
r("list=WD.other[b]?.[g.h[0]];return(list?list[at]:[at]).map(i=>all[i]).filter(Boolean)}","code=WD.at[h]+k;return all.filter(w=>w.code===code)}")
r("x=q.L[i+1],a=shapes[q.L[i]].adv*styles[q.L[i+3]][0]/2000","h=shapes[q.L[i]],x=q.L[i+1]+(h.l===undefined?0:h.b[0]),a=h.l===undefined?h.adv*styles[q.L[i+3]][0]/2000:h.b[2]-h.b[0]")
(O/'app.js').write_text(s)
h=(O/'index.html').read_text();h=h.replace('<link rel="manifest" href="manifest.webmanifest">','').replace('<title>رواة Ruwat</title>','<title>Ruwat: the 1405 mushaf trial</title><meta name="claude:search" content="Private trial of the Ruwat mushaf app with all 604 pages copied from the 1405 AH mushaf of Madinah, in all 20 riwayat.">',1);(O/'index.html').write_text(h)
f=[p for p in O.rglob('*') if p.is_file()];print(len(f),'files',sum(p.stat().st_size for p in f)/1e6,'MB')
