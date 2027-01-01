"""Puts the pages of every riwayah together: his lines, with the composed words in them and the ayah numbers of that riwayah."""
import pickle,collections,sys,json,os,zlib,struct,functools,numpy as np,cv2
from multiprocessing import Pool
import lab,put2,shapely,shapely.affinity
from shapely.geometry import Polygon,box as sbox
from shapely.ops import unary_union
_,XM,PICK,_=pickle.load(open('cm.pkl','rb'));META=pickle.load(open('meta.pkl','rb'));COMP=pickle.load(open('comp.pkl','rb'));ENDS=pickle.load(open('ayends.pkl','rb'));hP,DP=pickle.load(open('pauses.pkl','rb'));HEAD=pickle.load(open('headpos.pkl','rb'));TIT=dict(pickle.load(open('titles.pkl','rb')))
# Words that our own page breaks over two lines: the pieces were joined in the wrong order. They are the same as in another mushaf (f8.py).
for b in(7,9,11):PICK[b].pop(33534)
PICK[18][58579]=PICK[17][58579];PICK[11][1684]=PICK[9][1684];PICK[7].pop(71013);PICK[21][33738]=PICK[2][33738];PICK[21][33739]=PICK[2][33739]
for b in(1,2,15):PICK[b][71301]=PICK[6][71301]     # a kasra was lost
for b in(7,11):DP[b].pop(71013)   # the pause sign of 60:10, missing in the PDFs, approved by the owner
BOOKS=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21];S=33.2;Q=4;BLACK=(0,0,0)
SMALL=pickle.load(open('src.pkl','rb'));WORD={};MARK=collections.defaultdict(list);SIGN=collections.defaultdict(list);REC={}
for p,v in sorted(META.items()):
    last=None
    for r in v:
        r['p']=p;REC[p,r['i']]=r
        if 'lab' in r:last=r['it'][-1][1];[WORD.setdefault(t[1],[]).append(r) for t in r['it']]
        elif r['k']=='waqf' and last is not None:
            r['of']=last;h=hP[last];n={'W1':2,'W2':1,'W3':2,'W4':1,'W5':1,'W?':3}
            if len(h)==1 and n[h[0]]==len(r['box']) and r['sc']>.8:SIGN[h[0]].append(r)
        elif r['k']=='ayah' and last is not None:
            r['of']=last
            if (p,r['i'])==(552,176):r['digits']=[6,7]   # the number 14, one digit had been missed
            if last in ENDS[10] and r['box'] and r['digits']:r['num']=ENDS[10][last][1];MARK[r['num']].append(r)
size=lambda r:(max(b[2] for b in r['box'])-min(b[0] for b in r['box']),max(b[3] for b in r['box'])-min(b[1] for b in r['box']))
for k,l in SIGN.items():
    m=np.median([size(r) for r in l],0);SIGN[k]=[r for r in l if abs(size(r)[0]-m[0])<1.6 and abs(size(r)[1]-m[1])<1.6]
def reach(P,B,base):
    """how far a word goes: its letters, and a hamza or small letter that stands on the line beside them. P, B: (x0,y0,x1,y1)"""
    lo=min(b[0] for b in P);hi=max(b[2] for b in P);sd=sorted(b for b in B if b[3]-b[1]>=5.5 and b[2]-b[0]>=4 and -16<(b[1]+b[3])/2-base<9)
    for b in sd:hi=max(hi,b[2])
    return min([lo]+[b[0] for b in sd]),hi
def pparts(r):return [b for b,l in zip(r['box'],r['lab']) if l and l[0]=='P'] or r['box']
SOFF={}
for k,l in SIGN.items():SOFF[k]=np.median([(min(b[0] for b in r['box'])-min(b[0] for b in pparts(WORD[r['of']][-1])),max(b[3] for b in r['box'])-r_['base']) for r in l for r_ in [WORD[r['of']][-1]]],0)
COL={};xs=lambda p:[x for r in META[p] if 'lab' in r for b in r['box'] for x in(b[0],b[2])]
@functools.lru_cache(24)
def pl(p):return pickle.load(open(f'pl/{p}.pkl','rb'))
def xf(p,i,j):
    d=pl(p)[i];c=d['cs'][j];m=d['m'];return c['c'],lambda x:(x*m[0]*3+m[2]+c['d'][0])/3,lambda y:(y*m[1]*3+m[3]+c['d'][1])/3
STY=[];
def solid(a):
    """an outline as a shape; where it crosses itself no part of it is lost"""
    P=Polygon(a)
    if P.is_valid:return P
    o=[]
    for f in shapely.ops.polygonize(shapely.unary_union(shapely.LineString(np.r_[a,a[:1]]))):
        x,y=f.representative_point().coords[0];b=np.roll(a,-1,0);up=(a[:,1]<=y)&(b[:,1]>y);dn=(a[:,1]>y)&(b[:,1]<=y);k=(b[:,0]-a[:,0])*(y-a[:,1])-(x-a[:,0])*(b[:,1]-a[:,1])
        if (up&(k>0)).sum()-(dn&(k<0)).sum():o.append(f)
    return shapely.unary_union(o) if o else P.buffer(0)
def sty(c):
    c=tuple(c)
    if c not in STY:STY.append(c)
    return STY.index(c)
for c in [BLACK,(150,114,52),(160,205,175),(199,224,205),(255,0,255),(255,0,0),(0,0,255),(0,204,255),(255,101,0),(0,255,0),(51,204,204)]:sty(c)
class Page:
    def __init__(s,p):s.p=p;s.out=[];s.key={};s.units=[];s.ukey={}
    def add(s,key,make):
        """outline -> id, x and y of its corner in page units"""
        if key not in s.key:
            C=make();P=[q for c in C for o,a in c for q in a];x0=min(q[0] for q in P);y0=min(q[1] for q in P);b=bytearray();X=Y=0
            def num(v):
                v=v*2 if v>=0 else -v*2-1
                while v>127:b.append(v&127|128);v>>=7
                b.append(v)
            n=0;body=[]
            for c in C:
                for o,a in c:
                    a=[(round((q[0]-x0)*S/Q),-round((q[1]-y0)*S/Q)) for q in a]
                    if o!='M' and all(q==(X,Y) for q in a):continue
                    body.append(o);n+=1
                    for x,y in a:body.append((x-X,y-Y));X,Y=x,y
            num(n);num(round((max(q[0] for q in P)-x0)*S/Q))
            for t in body:
                if isinstance(t,str):b.append('MLC'.index(t))
                else:num(t[0]);num(t[1])
            s.out.append(bytes(b));s.key[key]=(len(s.out)-1,x0,y0)
        return s.key[key]
    def stroke(s,p,i,j,f=1.,cut=None):
        def make():
            C,fx,fy=xf(p,i,j)
            if cut is None:return [[(o,[(fx(a)*f,fy(b)) for a,b in q]) for o,q in c] for c in C]
            F=[lab.flat(c) for c in C];R=[solid(np.stack([fx(q[:,0]),fy(q[:,1])],1)) for q in F];G=R[0]
            for h in R[1:]:G=G.difference(h)
            a,b=cut;G=G.intersection(sbox(max(a,-1e4),-1e4,min(b,1e4),1e4));o=[]
            for g in getattr(G,'geoms',[G]):
                if g.geom_type!='Polygon' or g.area<.15:continue
                for r in [g.exterior,*g.interiors]:
                    z=list(shapely.simplify(r,.05).coords)[:-1];o.append([('M',[(z[0][0]*f,z[0][1])])]+[('L',[(x*f,y)]) for x,y in z[1:]])
            return o or [[('M',[(0,0)])]]
        return s.add((p,i,j,round(f,3),cut),make)
    def dot(s,k,w,h,f=1.):
        def make():
            c=.5523;e=lambda a,b,r=1:[('M',[(a,0)]),('C',[(a,r*c*b),(c*a,r*b),(0,r*b)]),('C',[(-c*a,r*b),(-a,r*c*b),(-a,0)]),('C',[(-a,-r*c*b),(-c*a,-r*b),(0,-r*b)]),('C',[(c*a,-r*b),(a,-r*c*b),(a,0)])]
            if k=='DI':return [[('M',[(0,-h/2)]),('L',[(w/2,0)]),('L',[(0,h/2)]),('L',[(-w/2,0)])]]
            if k=='DS':return [[('M',[(-w/2,-h/2)]),('L',[(w/2,-h/2)]),('L',[(w/2,h/2)]),('L',[(-w/2,h/2)])]]
            if k in SMALL:   # a small letter: his own letter, made small
                p,i,js=SMALL[k];B=[REC[p,i]['box'][j] for j in js];x0=min(b[0] for b in B);x1=max(b[2] for b in B);y0=min(b[1] for b in B);y1=max(b[3] for b in B);z=min(w/(x1-x0),h/(y1-y0));o=[]
                for j in js:
                    C,fx,fy=xf(p,i,j);o+=[[(a,[((fx(u)-(x0+x1)/2)*z,(fy(v)-(y0+y1)/2)*z) for u,v in q]) for a,q in c] for c in C]
                return o
            return [e(w/2,h/2)]+([e(w/2*.62,h/2*.62,-1)] if k in('RG','SN','SK2') else [])
        return s.add((k,round(w,1),round(h,1)),make)
    def unit(s,code,key,strokes,base,f=1.,LR=(0,0)):
        """strokes [page,item,stroke,dx,dy,colour,(tag),pause?] in print places -> unit number"""
        key=(key,round(f,3))
        if key not in s.ukey:
            o=[];ps=[]
            for t in strokes:
                tgt=ps if t[-1]=='W' else o
                if isinstance(t[0],str):
                    n,x,y=s.dot(t[0],t[1],t[2]);tgt+=[n,round((t[3]*f+x)*S),round((t[4]+y-base)*S),sty(t[5])];continue
                if isinstance(t[5],list):
                    b=REC[t[0],t[1]]['box'][t[2]];cuts=[];at=-1e9
                    for a,z,c in sorted(t[5],key=lambda e:tuple(e[:2])):
                        a=a-t[3] if c is None or any(e[2] is None and e[1]==a for e in t[5]) else narrow(t,a-t[3],b);z=z-t[3] if c is None or any(e[2] is None and e[0]==z for e in t[5]) else narrow(t,z-t[3],b)
                        if a>at and a>b[0]+.3:cuts.append((at,a,BLACK))
                        if z>b[0] and a<b[2]:cuts.append((a,z,c))
                        at=max(at,z)
                    if at<b[2]-.3:cuts.append((at,1e9,BLACK))
                    if len(cuts)<2:cuts=[(None,None,cuts[0][2] if cuts else BLACK)]
                    for a,z,c in cuts:
                        if c is None:continue
                        n,x,y=s.stroke(*t[:3],f,None if a is None else (round(a,2),round(z,2)))
                        if len(s.out[n])>5:tgt+=[n,round((x+t[3]*f)*S),round((y+t[4]-base)*S),sty(c)]
                else:n,x,y=s.stroke(*t[:3],f);tgt+=[n,round((x+t[3]*f)*S),round((y+t[4]-base)*S),sty(t[5])]
            s.units.append([code,len(o)//4,o+ps,round(LR[0]*f*S),round(LR[1]*f*S)]);s.ukey[key]=len(s.units)-1
        return s.ukey[key]
@functools.lru_cache(3000)
def thin(p,i,j,x):
    C,fx,fy=xf(p,i,j);F=[lab.flat(c) for c in C];s=4;best=None
    y0=min(fy(q[:,1]).min() for q in F)-1;x0=x-6;z=np.zeros((int((max(fy(q[:,1]).max() for q in F)-y0+2)*s),12*s),'u1')
    for n,q in enumerate(F):cv2.fillPoly(z,[np.round(np.stack([(fx(q[:,0])-x0)*s,(fy(q[:,1])-y0)*s],1)).astype('i4')],0 if n else 1)
    h=z.sum(0).astype(float)
    if not h.any():return x
    e=np.where(h>0,h,99)/s+np.abs(np.arange(len(h))/s-6)*.35;return x0+int(e.argmin())/s
def narrow(t,x,b):
    """a colour ends where the stroke between two letters is thinnest"""
    return x if x<b[0]+1 or x>b[2]-1 else round(thin(t[0],t[1],t[2],round(x,2)),2)
import comp2ink,stitch as ST_
def edge(z):b=REC[z[0],z[1]]['box'][z[2]];lo,hi=ST_.seen(z);return max(b[0]+z[3],lo),min(b[2]+z[3],hi)
def body(z):
    """the ink of a stroke as a polygon, where it stands"""
    C,fx,fy=xf(*z[:3]);R=[solid(np.stack([fx(q[:,0])+z[3],fy(q[:,1])+z[4]],1)) for q in map(lab.flat,C)];G=R[0]
    for h in R[1:]:G=G.difference(h)
    lo,hi=edge(z);return G.intersection(sbox(lo,-1e4,hi,1e4))
import fix;fix.setup(globals());LOG=[]
# nameless leftovers of two words whose letters were all borrowed again, so they stood twice
LEFT={(164,142,4),(164,142,5),(164,142,6),(164,142,7),(418,133,8),(418,133,10),(581,70,6),(479,138,9),(532,83,10),(120,111,8)}
# a letter drawn as a piece of its own goes along with the letters it joins
WITH={(293,19,10),(362,57,9),(402,4,3),(521,60,7),(572,148,4),(581,136,6)}
def twice(z,before):
    """our app's page draws a few signs twice on one spot; once is enough"""
    return isinstance(z[0],int) and z[6][0]=='M' and len(z[6])>2 and any(o[:3]==z[:3] and o[6][0]=='M' and len(o[6])>2 and abs(o[6][2]-z[6][2])<20 and abs(o[4]-z[4])<1.5 for o in before)
def close(k):
    """where a letter is gone, such as a hamza, what follows it moves up"""
    C=[list(z) for z in COMP[k][0]];XP=XM[k][1][0]
    C=[z for i,z in enumerate(C) if not twice(z,C[:i]) and tuple(z[:3]) not in LEFT]
    if k==4783:C=[z for z in C if z[:2]!=[360,95]]+[[366,97,8,0.,0.,0,('P',2,0)],[366,97,9,0.,0.,0,('M',2,0)]];C[-1][5]=C[-2][5]=C[0][5]
    C=[z for z in C if z[:3]!=[481,109,1]];fix.names(k,C,LOG);C=fix.hamza(k,C,LOG)
    fix.alif(k,C,LOG);fix.colours(k,C,LOG);fix.inside(k,C,LOG);fix.two(k,C,LOG)
    if k==23579:
        for z in C:
            if z[:3]==[4,72,7]:z[3]=z[4]=0.
    # dots of a letter that has not moved stay where the print has them
    still={tuple(z[:2]) for z in C if isinstance(z[0],int) and z[6][0]=='P' and z[3]==0 and z[4]==0}
    for z in C:
        if isinstance(z[0],int) and z[6][0]=='M' and tuple(z[:2]) in still and 1<abs(z[4])<10 and abs(z[3])<4 and len(z[6])>2 and XM[k][1][1]:
            if min(XM[k][1][1],key=lambda x:min(abs(x[1]-z[6][2]),abs(x[1]+x[3]/2-z[6][2])))[0] in('D1','D2','DT'):ST_.move(z,-z[3]);z[4]=0.;REP['dots']+=1
    # a tanwin drawn as two pieces of which only one has a name: the other goes along
    for z in list(C):
        if isinstance(z[0],int) and z[6][0]=='M' and len(z[6])>2 and any(m[0]=='DT' and abs(m[1]-z[6][2])<1 for m in XM[k][1][1]):
            R=REC[z[0],z[1]];a=R['box'][z[2]]
            for s,l in enumerate(R['lab']):
                b=R['box'][s]
                if (l is None and 4<b[2]-b[0]<16 or l is not None and a[2]-a[0]<13 and 6<b[2]-b[0]<13 and 6<b[3]-b[1]<13 and abs(a[1]-b[1])<3.5 and 2.5<abs(a[0]-b[0])<8) and max(a[0]-b[2],b[0]-a[2])<2 and max(a[1]-b[3],b[1]-a[3])<2 :
                    Y=[y for y in C if y[:3]==[z[0],z[1],s]]
                    if not Y:C.append([z[0],z[1],s,*z[3:]]);REP['tanwin']+=1
                    elif 4<b[2]-b[0]<13 and 6<b[3]-b[1]<13 and Y[0][3:6]!=z[3:6]:Y[0][3:6]=z[3:6];REP['tanwin colour']+=1
    for p,i,s in WITH:
        B=REC[p,i]['box'];J=[z for z in C if z[:2]==[p,i] and z[6][0]=='P' and min(B[z[2]][2],B[s][2])-max(B[z[2]][0],B[s][0])>-2 and edge(z)[0]<B[z[2]][0]+z[3]+2]
        if not J or any(z[:3]==[p,i,s] for z in C):continue
        z=J[0];c=min(z[5],key=lambda c:c[0])[2] if isinstance(z[5],list) else z[5];C.append([p,i,s,*z[3:5],c,z[6]]);REP['piece']+=1
        if s==3:
            for t in C:
                if t[:2]==[p,i]:ST_.move(t,-8)
    for j in range(1,len(XP)):
        e=lambda j:[edge(z) for z in C if isinstance(z[0],int) and z[6][:2]==('P',j)]
        a,b=e(j-1),e(j)
        if not a or not b or any(tuple(z[:3]) in fix.SWAP for z in C) and any(m[0]=='HZ' for m in XM[k][1][1]):continue
        gap=min(x[0] for x in a)-max(x[1] for x in b);m=(XP[j-1][0]-XP[j][1])*.0236;ex=gap-m
        if gap>4 and ex>3:
            # never over another stroke: a letter that stands between may carry a wrong name
            go=min(ex-1,gap-3);A=[z for z in C if isinstance(z[0],int) and z[6][1]<j];B_=[z for z in C if isinstance(z[0],int) and z[6][1]>=j]
            FA=[(edge(z),body(z)) for z in A];FB=[(edge(z),body(z)) for z in B_]
            def hit(d):
                n=0
                for ea,pa in FA:
                    for eb,pb in FB:
                        if eb[1]+d>ea[0] and eb[0]+d<ea[1]:n+=pa.intersection(shapely.affinity.translate(pb,d,0)).area
                return n
            base=hit(0)
            while go>0 and hit(go)>base+1.5:go-=1
            if go<=0:REP['not closed']+=1;continue
            REP['closed']+=1
            for z in C:
                if z[6][1]>=j:ST_.move(z,go)
    for z in C:
        z[3]=float(z[3]);z[4]=float(z[4])
        if isinstance(z[0],int) and isinstance(z[5],list):
            c=sorted((float(a),float(b),x and tuple(x)) for a,b,x in z[5]);z[5]=c if any(b-a>.3 for a,b,_ in c) else BLACK
    return fix.last(k,C,LOG)
REP=collections.Counter()
def own(r,tag=None):return [[r['p'],r['i'],j,0.,0.,BLACK] for j in r.get('part',range(len(r['box'])))]
FW=17.4
def build(p):
    pg=Page(p);R=META[p];lines=sorted({r['line'] for r in R});rep=collections.Counter();notes=[];SF=.69 if p<3 else 1.
    X=np.array(xs(p));ls=collections.defaultdict(list)
    for r in R:ls[r['line']].append(r)
    ext=[(min(b[0] for r in l for b in (r['box'] if r['k']!='ayah' else [(r['frame'][0]-FW*SF,0,r['frame'][0]+FW*SF,0)])),max(b[2] for r in l for b in (r['box'] if r['k']!='ayah' else [(r['frame'][0]-FW*SF,0,r['frame'][0]+FW*SF,0)]))) for l in ls.values()]
    full=[e for e in ext if e[1]-e[0]>470] or ext;xl=float(np.median([e[0] for e in full]));xr=float(np.median([e[1] for e in full]));mid=(xl+xr)/2
    H=[];B={};count={b:0 for b in BOOKS};wide=1.
    for l in lines:
        q=ls[l];w=[r['base'] for r in q if 'lab' in r] or [r['base'] for r in q if r['k']=='basmala'];base=float(np.median(w))
        # what stands on the line, right to left; a pause sign goes with its word
        items=[]
        for r in q:
            if 'lab' in r:L_,R_=reach(pparts(r),[r['box'][j] for j in r.get('part',range(len(r['box'])))],r['base']);items.append(dict(k='w',r=r,L=L_,R=R_,s=own(r)))
            elif r['k']=='ayah':items.append(dict(k='n',r=r,L=r['frame'][0]-FW*SF,R=r['frame'][0]+FW*SF))
            elif r['k'] in('star','basmala'):items.append(dict(k=r['k'],r=r,L=min(b[0] for b in r['box']),R=max(b[2] for b in r['box']),s=own(r)))
        items.sort(key=lambda t:-(t['L']+t['R']))
        for r in q:
            if r['k']=='waqf':
                c=(min(b[0] for b in r['box'])+max(b[2] for b in r['box']))/2;W=[t for t in items if t['k']=='w'];t=next((t for t in W if t['r']['it'][-1][1]==r.get('of')),None) or min(W,key=lambda t:abs(t['L']-c));t.setdefault('p',[]).append(r)
        def marker(n,r,cx):
            """the number: whose digits, moved to the middle of the frame"""
            cy=r['frame'][1] if r else base-6.7*SF
            if r and r.get('num')==n and r['box']:d=r
            else:
                M=[m for m in MARK[n] if m['p']>2] if p>2 else MARK[n];d=min(M,key=lambda m:abs(m['p']-p)) if M else None
            if d is None:   # a number that Hafs never reaches: the one before it with another last digit
                u=[m for q in (n//10*10+k for k in range(9,-1,-1)) for m in MARK[q] if q!=n];v=[m for q in range(n%10,287,10) for m in MARK[q] if len(m['digits'])==len(str(n))]
                u=[m for m in u if len(m['digits'])==len(str(n))]
                if not u or not v:notes.append(('nonum',n));return [],cx,cy
                right=lambda m:sorted(m['digits'],key=lambda j:m['box'][j][0]);a,b=u[0],v[-1];return [[m['p'],m['i'],j,cx-m['frame'][0],cy-m['frame'][1],BLACK] for m,J in((a,right(a)[:-1]),(b,right(b)[-1:])) for j in J],cx,cy
            return [[d['p'],d['i'],j,cx-d['frame'][0],cy-d['frame'][1],BLACK] for j in d['digits']],cx,cy
        def place(b):
            new=[];chg=False;E=ENDS[b]
            for n_,t in enumerate(items):
                u=dict(t)
                if t['k']=='w':
                    ids=[x[1] for x in t['r']['it']];w=ids[-1];pk=[PICK[b].get(x) for x in ids] if b!=10 else [None];u['code']=w;u['key']=('h',t['r']['i'],w);u['ps']=[z for r in t.get('p',[]) for z in own(r)]
                    if any(k is not None for k in pk):
                        chg=True
                        if all(k==-1 for k in pk):
                            if w<4:u['code']=-3;u['key']=('bas',w)
                            else:rep['dropped']+=1;continue
                        elif len(ids)>1 or len(WORD[w])>1 or COMP[pk[-1]][0] is None:notes.append(('uncomposed',b,w))
                        else:
                            C=close(pk[0]);u['s']=C;u['key']=('c',pk[0]);bx_=lambda z:(lambda e,b:(e[0],b[1]+z[4],e[1],b[3]+z[4]))(edge(z),REC[z[0],z[1]]['box'][z[2]]);P=[bx_(z) for z in C if isinstance(z[0],int) and z[6][0]=='P'];u['L'],u['R']=reach(P,[bx_(z) for z in C if isinstance(z[0],int)],t['r']['base'])
                    d=DP[b].get(w) if b!=10 else None
                    if d is not None:
                        d=tuple('W2' if x=='W?' and hP[w]!=('W?',) else x for x in d)
                        if d!=hP[w]:
                            have=t.get('p',[]);kind=hP[w];chg=True;u['ps']=[];u['key']=(u['key'],d);rep['signs']+=1
                            if d and d[0]!='W?':
                                g=min(SIGN[d[0]],key=lambda r:abs(r['p']-p));bx=g['box'];off=SOFF[d[0]];dx=u['L']+off[0]-min(z[0] for z in bx);dy=t['r']['base']+off[1]-max(z[3] for z in bx)
                                if have:hb=have[0]['box'];dy=max(z[3] for z in hb)-max(z[3] for z in bx)
                                u['ps']=[[g['p'],g['i'],j,dx,dy,BLACK] for j in range(len(bx))]
                                # clear of the letters
                                rest=list(u['s']);nx=items[n_+1] if n_+1<len(items) else None
                                if nx and nx['k']=='w':rest+=nx['s']
                                dy2=comp2ink.lift(rest,u['ps'],pl)
                                for z in u['ps']:z[4]-=dy2
                            elif d:u['ps']=[z for r in have for z in own(r)]
                        # signs the app has in both: his own stay
                    if u['ps'] and u['L']!=t['L'] and d is None or (u['ps'] and d is not None and d==hP[w] and u['L']!=t['L']):
                        for z in u['ps']:z[3]+=u['L']-t['L']
                    if u['ps'] and u['key'][0]=='c':
                        up=comp2ink.lift(list(u['s']),u['ps'],pl)
                        if 1<up<16:
                            rep['pauses']+=1
                            for z in u['ps']:z[4]-=up
                    new.append(u)
                    if w in E and (n_+1>=len(items) or items[n_+1]['k']!='n') and not (n_+2<len(items) and items[n_+1]['k']=='star' and items[n_+2]['k']=='n') and not nextline(b,w,l):
                        new.append(dict(k='n',num=E[w][1],r=None,code=-1,key=('n',E[w][1],None),L=0,R=2*FW*SF,ins=True));chg=True;rep['new ends']+=1
                elif t['k']=='n':
                    w=t['r'].get('of');n=E.get(w)
                    if n is None:chg=True;rep['no end']+=1;continue
                    u['num']=n[1];u['code']=-1;u['key']=('n',n[1],t['r']['i'])
                    if n[1]!=t['r'].get('num'):chg=True
                    new.append(u)
                else:u['code']=-2 if t['k']=='star' else -3;u['key']=(t['k'],t['r']['i']);new.append(u)
            return new,chg
        def nextline(b,w,l):
            return any(r['k']=='ayah' and r.get('of')==w for r in R if r['line']!=l) or any(r['k']=='ayah' and r.get('of')==w for r in META.get(p+1,[])[:3])
        def sbox(t):
            o=[]
            for z in t['s']:
                if isinstance(z[0],str):o.append(((z[3]-z[1]/2,z[4]-z[2]/2,z[3]+z[1]/2,z[4]+z[2]/2),True,z));continue
                e=edge(z);b=REC[z[0],z[1]]['box'][z[2]];bx=(e[0],b[1]+z[4],e[1],b[3]+z[4]);small=z[6][0]=='M' if len(z)>6 else False
                # only signs on or under the line: those above have their own room
                o.append((bx,small and (bx[1]+bx[3])/2>t['r']['base']-12 and tuple(z[5] if isinstance(z[5],tuple) else ())!=BLACK,z))
            return o
        def lay(new,first):
            """right to left; the ends of the line stay where they are"""
            old=items;Rt=old[0]['R'];Lt=old[-1]['L'];g0=[a['L']-b['R'] for a,b in zip(old,old[1:])];usual=float(np.median([g for g in g0 if g>0] or [5]));at={id(t['r']):i for i,t in enumerate(old) if t.get('r')}
            gaps=[]
            for a,b in zip(new,new[1:]):
                i,j=at.get(id(a.get('r')),-9),at.get(id(b.get('r')),-9)
                gaps.append(g0[i] if j==i+1 and i>=0 else (8. if 'n' in(a['k'],b['k']) else min(9,max(4,usual)))*SF)
            # a small sign that is not in Hafs, such as a small waw or a dot, keeps clear of the next word
            if not first:
                for i,(a,b) in enumerate(zip(new,new[1:])):
                    if a['k']!='w' or b['k']!='w' or not(a['key'][0]=='c' or b['key'][0]=='c'):continue
                    dx=a['L']-gaps[i]-b['R'];A=sbox(a);Q=sbox(b);need=0
                    for u,cu,_ in A:
                        for v,cv,_ in Q:
                            if not(cu or cv) or u[1]>v[3]+.5 or v[1]>u[3]+.5:continue
                            if u[0]-(v[2]+dx)<.8 and u[2]>v[0]+dx and (u[0]+u[2])/2>(v[0]+v[2])/2+dx:need=max(need,min(9,v[2]+dx-u[0]+.8))
                    if need>.5:gaps[i]+=need;rep['signs cleared']+=1
            wd=[t['R']-t['L'] for t in new];room=Rt-Lt;short=room<470 and p>2;f=1.;d=room-sum(wd)-sum(gaps);shift=0.
            if len(new)==1:shift=(d/2 if short else 0);d=0
            if d>0 and gaps:
                add=min(d,len(gaps)*(4 if short else 40));gaps=[g+add/len(gaps) for g in gaps];shift=(d-add)/2
            elif d<-.05 and gaps:
                can=[max(0,(g-2.2)*.55) for g in gaps];c=sum(can);k=min(1,-d/c) if c else 0;gaps=[g-k*x for g,x in zip(gaps,can)];d+=k*c
                if d<-.02*room: # very full: the words stand closer before they are made narrower
                    can=[max(0,(g-1.2)*.8) for g in gaps];c=sum(can);k=min(1,(-d-.02*room)/c) if c else 0;gaps=[g-k*x for g,x in zip(gaps,can)];d+=k*c
                if d<-.05:
                    grow=min(-d,max(0,(xr-xl)-room) if short else min(6,max(1.5,-d-.03*room)) if p>2 else 24);Rt+=grow/2;room+=grow;f=(room-sum(gaps))/sum(wd)
            x=Rt-shift;o=[];mn=f
            for i,t in enumerate(new):
                # everything of the unit is multiplied by f, then moved
                o+=[draw(t,f),round((x-t['R']*f)*S)];x-=wd[i]*f+(gaps[i] if i<len(gaps) else 0)
            return o,f
        def draw(t,f):
            if t['k']=='n':
                r=t['r'];s,cx,cy=marker(t['num'],r,(t['L']+t['R'])/2)
                key=(t['key'],round(f,3))
                if key not in pg.ukey:
                    u=pg.unit(-1,t['key'],s,base,f);U=pg.units[u];U[2]=[-1,round((cx*f)*S),round((cy-base)*S),SF]+U[2];U[1]+=1
                return pg.ukey[key]
            return pg.unit(t['code'],t['key'],t['s']+[[*z[:6],'W'] for z in t.get('ps',[])],base,f,(t['L'],t['R']))
        h,_=place(10);o,_=lay(h,True);H.append([round(base*S),o]);nH=sum(t['k']=='n' for t in h)
        for b in BOOKS:
            if b==10:count[b]+=nH;continue
            n,c=place(b);count[b]+=sum(t['k']=='n' for t in n)
            if c:
                o,f=lay(n,False);B.setdefault(b,{})[len(H)-1]=o;rep['lines']+=1
                if f<.995:rep['squeezed']+=1;wide=min(wide,f);rep['f<.95']+=f<.95
    heads=[]
    if p>2 and p in HEAD:
        for (y,x,s),t in zip(sorted(HEAD[p]),sorted(TIT[p],key=lambda t:t['box'][1])):
            bx=t['box'];k=2.1;C=[c for z in t['cs'] for c in z['c']];n,x0,y0=pg.add(('title',len(heads)),lambda:[[(o,[(a*k,b*k) for a,b in q]) for o,q in c] for c in C]);heads.append([round((y+36)*S),n,round((bx[2]-bx[0])*k*S),round((bx[3]-bx[1])*k*S)])
    d=dict(H=H,B=B,U=pg.units,mid=round(mid*S),w=round((xr-xl)*S),heads=heads);return p,pg.out,d,STY,count,rep,notes,wide
def job(p):
    try:return build(p)
    except Exception:
        import traceback;return p,None,traceback.format_exc()
def pack(p,out,d):
    b=b''.join([struct.pack('<I',len(out))]+out);return zlib.compress(b,9),zlib.compress(json.dumps(d,separators=(',',':'),default=float).encode(),9)
if __name__=='__main__':
    P=[int(a) for a in sys.argv[1:]] or range(1,605);os.makedirs('out',exist_ok=True);tot=[0,0];rep=collections.Counter();N=[];cnt={};W=[];sts=set()
    with Pool(4) as q:
        for r in q.imap_unordered(job,P,chunksize=2):
            if r[1] is None:print(r[0],r[2][-700:],flush=True);continue
            p,out,d,st,c,rp,nt,w=r;d['sty']=st;a,b=pack(p,out,d);tot[0]+=len(a);tot[1]+=len(b);pickle.dump((a,b),open(f'out/{p}.pkl','wb'));rep+=rp;N+=[(p,*x) for x in nt];cnt[p]=c;W.append((w,p))
    print(len(cnt),'pages',tot,rep);print(collections.Counter(n[1] for n in N),N[:30]);print(sorted(W)[:12]);pickle.dump(cnt,open('count.pkl','wb'))
    if len(cnt)==604:print({b:sum(c[b] for c in cnt.values())-len(ENDS[b]) for b in BOOKS})
