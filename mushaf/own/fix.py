"""Three repairs of drawn words: a small alif lost with its madd, an alif that kept its hamza, colours where letters of two parts touch."""
import numpy as np,pickle,collections,functools
def setup(g):globals().update({k:g[k] for k in('COMP','XM','REC','WORD','PICK','xf','lab','edge','BLACK','ST_','body')})
@functools.lru_cache(None)
def home():
    o={}
    for w,v in WORD.items():
        if len(v)==1:o[w]=v[0]
    return o
# strokes in which an alif and the hamza over it are one piece, found by the width of the alif's top (ab2.py)
@functools.lru_cache(None)
def heads():
    B=pickle.load(open('ab2.pkl','rb'));H=set()
    for g,v in B.items():
        if g[1] not in('لA','كA','طA'):H|={x[1] for x in v if x[0]>5.55}
    return H
@functools.lru_cache(None)
def bare():
    return [x[1] for x in pickle.load(open('ab2.pkl','rb'))[True,'A'] if x[0]<2.6 and abs(REC[x[1][:2]]['box'][x[1][2]][3]-REC[x[1][:2]]['box'][x[1][2]][1]-19.6)<.8]
# strokes that carry the name of a letter and are a hamza or a fatha: the letter itself is one stroke with its neighbour
NAME={(325,16,6),(426,116,2)}
SWAP={(262,93,12):1,(262,93,14):2,(519,173,11):1,(519,173,12):2}
def names(k,C,log):
    for z in C:
        if isinstance(z[0],int) and tuple(z[:3]) in NAME and z[6][0]=='P':z[6]=('M',*z[6][1:]);log.append(('name',k))
        elif isinstance(z[0],int) and tuple(z[:3]) in SWAP and len(XM[k][1][0])==3:
            j=SWAP[tuple(z[:3])];p=XM[k][1][0][j];z[6]=('P',j,(p[0]+p[1])/2);z[5]=p[6][0][2];log.append(('swap',k))
    if XM[k][0]==58579:
        # the alif at the end is one stroke with its madd; it had been taken for a waw
        g=min(bare(),key=lambda a:abs(a[0]-455));x,y,_=low((455,37,13));x2,y2,_=low(g)
        C[:]=[z for z in C if z[:3]!=[455,11,7]]+[[*g,x-x2,y-y2,BLACK,('P',3,92.)]];
        for z in C:
            if z[:3]==[455,37,10]:z[3]=0.
        log.append(('alif at the end',k))
def inside(k,C,log):
    for j in {z[6][1] for z in C}:
        # two letters with one colour, one drawn inside the other: the clip goes from the middle of the coloured one outward
        cs=XM[k][1][0][j][6] if j<len(XM[k][1][0]) else []
        Z=[z for z in C if isinstance(z[0],int) and z[6][:2]==('P',j) and isinstance(z[5],list)]
        if len(Z)!=1 or len(cs)<2 or any(c[2] is None for c in Z[0][5]):continue
        if cs[0][2]==BLACK and cs[1][2]!=BLACK and cs[0][0]<=cs[1][0] and cs[0][1]>=cs[1][1]:
            z=Z[0];S=[c for c in z[5] if c[2]==cs[1][2]]
            if S:
                n=max(S,key=lambda c:c[1]);z[5]=[c for c in z[5] if c is not n]+[((n[0]+min(n[1],edge(z)[1]))/2,1e9,n[2])];log.append(('inside',k))
def hamza(k,C,log):
    """an alif that should be bare gets a bare alif; what was dropped as its hamza was another sign, and comes back"""
    import comp2 as c
    XP,M=XM[k][1];did=False
    for n_,z in enumerate(C):
        if not isinstance(z[0],int) or z[6][0]!='P' or tuple(z[:3]) not in heads():continue
        if REC[z[0],z[1]]['box'][z[2]][3]-REC[z[0],z[1]]['box'][z[2]][1]<14:continue
        j=z[6][1];p=XP[j];key=c.key(p)
        if not key.endswith('A') or any(m[0] in('HZ','WS') and p[0]-150<m[1]+m[3]/2<p[0]+250 for m in M):continue
        w=XM[k][0]
        if w not in home():continue
        H=c.src(w)
        own=[n for n,m in enumerate(H.M) if m[0]=='HZ']
        if not own or z[:2]!=[H.r['p'],H.r['i']]:continue
        if key=='A':
            g=min(bare(),key=lambda a:abs(a[0]-z[0]));x,y,_=low(tuple(z[:3]));x2,y2,_=low(g);C[n_]=[*g,z[3]+x-x2,z[4]+y-y2,*z[5:]];log.append(('bare',k,z[0]));top=REC[g[:2]]['box'][g[2]][1]+z[4]+y-y2
            for m in M:
                if m[0]=='F' and m[2]<-500 and p[0]-150<m[1]+m[3]/2<p[1]+250:
                    for f in C:
                        if isinstance(f[0],int) and f[6][0]=='M' and len(f[6])>2 and abs(f[6][2]-m[1])<1:f[4]=min(f[4],top-3.4-REC[f[0],f[1]]['box'][f[2]][3])
        else:C[:]=swap(k,C,j,log);j_=j
        did=True
        here={tuple(z[:3]) for z in C if isinstance(z[0],int)};X=[y[6][2] for y in C if y[6][0]=='M' and len(y[6])>2]
        for n in own:
            i=H.mark[n]
            if i is None or (H.r['p'],H.r['i'],i) in here:continue
            L=[m for m in M if m[0][0]!='W' and m[0]!='HZ' and not any(abs(x-m[1])<1 for x in X)]
            L=[m for m in L if m[0] in(('D1','D2','SH','F') if key=='A' else ('D1','D2'))]
            if L:m=min(L,key=lambda m:abs(m[1]-H.M[n][1]));C.append([H.r['p'],H.r['i'],i,0.,0.,m[5],('M',c.owner(XP,m),m[1])]);log.append(('back',k,m[0]))
    return C
def sig(k,j):
    import comp2 as c
    XP,M=XM[k][1];M=[m for m in M if m[0][0]!='W' or m[0]=='WS'];own=[c.owner(XP,m) for m in M]
    return c.key(XP[j]),str([e[2] for e in XP[j][6]]),tuple(sorted(m[0]+str(m[5]) for m,o in zip(M,own) if o==j))
def ext(C,j):
    e=[edge(z) for z in C if isinstance(z[0],int) and z[6][:2]==('P',j)];return (min(x[0] for x in e),max(x[1] for x in e)) if e else None
@functools.lru_cache(None)
def table():
    T=collections.defaultdict(list)
    for k,v in COMP.items():
        if v[0] and XM[k][0] in home() and not any(tuple(z[:3]) in heads() for z in v[0] if isinstance(z[0],int)):
            n=v[2] or {}
            for j in range(min(2,len(XM[k][1][0]))):
                if all(isinstance(z[0],int) or z[0] in('BD','RG') for z in v[0]):T[sig(k,j)].append((k,j))
    return T
def swap(k,C,j,log):
    L=[t for t in table().get(sig(k,j),[])];e=ext(C,j);base=home()[XM[k][0]]['base'];b_=None
    wd=(XM[k][1][0][j][1]-XM[k][1][0][j][0])*.0236*1.38
    for k2,j2 in L:
        e2=ext(COMP[k2][0],j2)
        if e2 is None or (COMP[k2][2] or {}).get('stuck') or (COMP[k2][2] or {}).get('touching'):continue
        s=abs((e2[1]-e2[0])-(e[1]-e[0]))+abs(home()[XM[k2][0]]['p']-home()[XM[k][0]]['p'])*.01
        if b_ is None or s<b_[0]:b_=(s,k2,j2,e2)
    if b_ is None:log.append(('no donor',k,sig(k,j)));return C
    _,k2,j2,e2=b_;dx=e[1]-e2[1];dy=base-home()[XM[k2][0]]['base'];O=[]
    for z in COMP[k2][0]:
        if z[6][1]==j2:
            z=list(z);z[6]=(z[6][0],j,*z[6][2:])
            if isinstance(z[0],int):ST_.move(z,dx);z[4]+=dy
            else:z[3]+=dx;z[4]+=dy
            O.append(z)
    R=[z for z in C if z[6][1]!=j];d=(e[0]-(e2[0]+dx))
    for z in R:
        if z[6][1]>j:
            if isinstance(z[0],int):ST_.move(z,-d)
            else:z[3]-=d
    log.append(('swapped',k,k2));return O+R
@functools.lru_cache(None)
def small():
    """where he wrote a small alif that stands alone"""
    import comp2 as c
    o=[]
    for w in home():
        q=c.src(w)
        if q is None:continue
        for n,m in enumerate(q.M):
            i=q.mark[n]
            if m[0]=='DA' and i is not None and q.r['s'][i]>.95:
                b=q.r['box'][i];o.append((q.r['p'],q.r['i'],i,b[3]-b[1]))
    h=np.median([x[3] for x in o]);return [x for x in o if abs(x[3]-h)<.4]
def low(t):
    """lowest point of a stroke, in print places"""
    C,fx,fy=xf(*t);a=lab.flat(C[0]);y=fy(a[:,1]);m=y>y.max()-1;return float(fx(a[:,0])[m].mean()),float(y.max()),float(y.min())
def alif(k,C,log):
    import comp2 as c
    M=XM[k][1][1];X=[z[6][2] for z in C if z[6][0]=='M' and len(z[6])>2];w=XM[k][0]
    L=[m for m in M if m[0]=='DA' and not any(abs(x-m[1])<1 for x in X) and not any(y[0]=='MD' and abs(y[1]-m[1])<300 for y in M)]
    if not L or w not in home():return
    r=home()[w];s=c.src(w);here={tuple(z[:3]) for z in C if isinstance(z[0],int)};U=[]
    for n,m in enumerate(s.M):
        if m[0]=='MD' and s.mark[n] is not None and (r['p'],r['i'],s.mark[n]) not in here:
            d=[a for a,y in enumerate(s.M) if y[0]=='DA' and s.mark[a] is None and abs(y[1]-m[1])<400]
            if d:U.append((m[1],s.mark[n],m))
    U.sort();L=sorted(L,key=lambda m:m[1])
    if len(U)!=len(L):log.append(('alif?',k,len(L),len(U)));return
    for m,(_,i,_) in zip(L,U):
        g=min(small(),key=lambda a:abs(a[0]-r['p']));x,y,_=low((r['p'],r['i'],i));x2,y2,_=low(g[:3])
        pj=min(range(len(XM[k][1][0])),key=lambda j:max(0,XM[k][1][0][j][0]-m[1],m[1]-XM[k][1][0][j][1]));S=[z for z in C if isinstance(z[0],int) and z[6][:2]==('P',pj)];sh=S[0][3] if S else 0.
        C.append([*g[:3],x-x2+sh,y-y2,m[5],('M',pj,m[1])]);log.append(('alif',k))
def ckey(p):
    import comp2 as c
    return c.key(p)
def colours(k,C,log):
    """a part without a named stroke: its stroke stands there without a name, or it is one stroke with its neighbour"""
    XP,M=XM[k][1];n=len(XP);P=[z for z in C if isinstance(z[0],int) and z[6][0]=='P'];have=[z[6][1] for z in P]
    if set(have)==set(range(n)) or len(set(have))!=len(have) or all(c[2]==BLACK for p in XP for c in p[6]) or any(isinstance(z[5],list) and any(c[2] is None for c in z[5]) for z in P):return
    B=P+[z for z in C if isinstance(z[0],int) and z[6][0]=='M' and REC[z[0],z[1]]['lab'][z[2]] is None and REC[z[0],z[1]]['box'][z[2]][3]-REC[z[0],z[1]]['box'][z[2]][1]>11]
    B.sort(key=lambda z:-edge(z)[1])
    if len(B)==n:G=[[j] for j in range(n)];kind='named'
    elif len(B)<n:
        # neighbours that together are as wide as the stroke
        best=None
        def split(i,m):
            if m==1:yield [list(range(i,n))];return
            for a in range(i+1,n-m+2):
                for r in split(a,m-1):yield [list(range(i,a))]+r
        for g in split(0,len(B)):
            s=sum(abs(np.log((edge(z)[1]-edge(z)[0])/.0325/(max(XP[t][1] for t in u)-min(XP[t][0] for t in u)))) for z,u in zip(B,g))
            if best is None or s<best[0]:best=(s,g)
        G=best[1];kind='joined'
    else:log.append(('more strokes',k));return
    for z,u in zip(B,G):
        cs=[c for t in u for c in XP[t][6]];j=u[0];z[6]=('P',j,(XP[j][0]+XP[j][1])/2)
        if all(c[2]==cs[0][2] for c in cs):z[5]=cs[0][2];continue
        e=edge(z);lo=min(XP[t][0] for t in u);hi=max(XP[t][1] for t in u);A=[(lo,e[0]),(hi,e[1])];f0=lambda x:e[0]+(x-lo)/(hi-lo)*(e[1]-e[0])
        for y in C:
            if isinstance(y[0],int) and y[6][0]=='M' and len(y[6])>2:
                m=min(M,key=lambda m:abs(m[1]-y[6][2]))
                if abs(m[1]-y[6][2])<1 and m[0] in('D1','D2') and lo+60<m[1]+m[3]/2<hi-60:
                    b=REC[y[0],y[1]]['box'][y[2]];x=(b[0]+b[2])/2+y[3]
                    if abs(x-f0(m[1]+m[3]/2))<12:A.append((m[1]+m[3]/2,x))
        # the eye of a waw that follows
        K,fx,_=xf(*z[:3]);eyes=[float(fx(lab.flat(q)[:,0]).mean())+z[3] for q in K[1:]]
        for t in u:
            if ckey(XP[t])=='و' and len(XP[t][6])==1 and XP[t][1]-XP[t][0]<400 and eyes:
                x=XP[t][1]-130;y=min(eyes,key=lambda a:abs(a-f0(x)))
                if abs(y-f0(x))<14:A.append((x,y))
        if 'A' in [ckey(XP[t]) for t in u[1:]]:
            t=[t for t in u[1:] if ckey(XP[t])=='A'][0];a=lab.flat(K[0]);i=int(np.argmin(a[:,1]));A.append(((XP[t][0]+XP[t][1])/2,float(fx(a[i,0]))+z[3]))
        A.sort();A=[a for i,a in enumerate(A) if all((a[1]-b[1])*(a[0]-b[0])>=0 for b in A)];f=lambda x:float(np.interp(x,[a[0] for a in A],[a[1] for a in A]));S=[]
        for i,c in enumerate(cs):
            if c[2]==BLACK:continue
            S.append((-1e9 if i+1==len(cs) else f((c[0]+cs[i+1][1])/2),1e9 if i==0 else f((c[1]+cs[i-1][0])/2),c[2]))
        z[5]=S
        for y in C:
            if y[0] in('BD','RG'):
                for m in M:
                    if m[0]==y[0] and abs(m[1]-y[6][2])<1 and lo<m[1]+m[3]/2<hi:y[3]=f(m[1]+m[3]/2)
    log.append((kind,k))
def two(k,C,log):
    """a part he wrote in two strokes: colours and borrowed signs go by both together"""
    XP,M=XM[k][1];H=home().get(XM[k][0])
    if H is None:return
    here=(H['p'],H['i']);n=len(XP);P=[z for z in C if isinstance(z[0],int) and z[6][0]=='P'];have={z[6][1] for z in P};miss=[j for j in range(n) if j not in have];swp=any(tuple(z[:3]) in SWAP for z in P)
    big=[z for z in C if isinstance(z[0],int) and (z[6][0]=='P' or REC[z[0],z[1]]['lab'][z[2]] is None and REC[z[0],z[1]]['box'][z[2]][3]-REC[z[0],z[1]]['box'][z[2]][1]>11)]
    if len(big)>=n:miss=[]
    for j in have:
        Z=[z for z in P if z[6][1]==j];N=[z for z in C if isinstance(z[0],int) and z[6][:2]==('M',j) and REC[z[0],z[1]]['lab'][z[2]] is None and REC[z[0],z[1]]['box'][z[2]][2]-REC[z[0],z[1]]['box'][z[2]][0]>=20 and REC[z[0],z[1]]['box'][z[2]][3]-REC[z[0],z[1]]['box'][z[2]][1]>=7]
        u=[j]
        for d in(-1,1):
            t=j+d
            while t in miss:u.append(t);t+=d
        if len(Z)!=1 or not N and len(u)==1 and not swp:continue
        B=Z+N;e=[edge(z) for z in B];a=min(x[0] for x in e);b=max(x[1] for x in e);u.sort();lo=min(XP[t][0] for t in u);hi=max(XP[t][1] for t in u);r=(b-a)/.0325/(hi-lo)
        if not .6<r<1.6:log.append(('two?',k));continue
        f=lambda x:a+(x-lo)/(hi-lo)*(b-a);cs=[c for t in u for c in XP[t][6]]
        if N and any(c[2]!=BLACK for c in cs) and not(isinstance(Z[0][5],list) and any(c[2] is None for c in Z[0][5])):
            S=[(-1e9 if i+1==len(cs) else float(f((c[0]+cs[i+1][1])/2)),1e9 if i==0 else float(f((c[1]+cs[i-1][0])/2)),c[2]) for i,c in enumerate(cs) if c[2]!=BLACK]
            for z in B:z[5]=cs[0][2] if all(c[2]==cs[0][2] for c in cs) else list(S)
            log.append(('two strokes',k))
        for z in C:
            if isinstance(z[0],int) and tuple(z[:2])!=here and z[6][0]=='M' and len(z[6])>2:
                for m in M:
                    if abs(m[1]-z[6][2])<1 and lo-150<=m[1]+m[3]/2<=hi+150:
                        G=REC[z[0],z[1]]['box'][z[2]];x=(G[0]+G[2])/2+z[3];w=f(m[1]+m[3]/2)
                        if abs(x-w)>10:z[3]+=w-x;log.append(('sign back',k,round(float(w-x))))

@functools.lru_cache(None)
def meems():
    """where he wrote the small meem: word -> stroke"""
    import pickle
    return {x[8]:x[2:5] for x in pickle.load(open('mm.pkl','rb')) if x[0]=='MM'}
def cls(k,z):
    return {m[0] for m in XM[k][1][1] if abs(m[1]-z[6][2])<1} if z[6][0]=='M' and len(z[6])>2 else set()
# lone alifs in the print that are one piece with a hamza or a fatha (h3.py); glyph 547 is an alif whose hamza is dropped
HEADED={(31,1,1),(46,76,7),(65,14,2),(79,66,1),(88,91,2),(105,41,1),(137,135,2),(146,38,1),(155,16,1),(196,132,1),(219,38,3),(242,33,1),(280,118,1),(335,76,1),(363,63,6),(507,48,2),(520,6,1),(545,112,11),(495,89,1)}
@functools.lru_cache(None)
def pairs():
    """tanwins he wrote as two lines with a name each: page, item, lower line, upper line"""
    import comp2 as c
    o=[]
    for w,r in home().items():
        ms=c.H_[w][1];N=[j for j,l in enumerate(r['lab']) if l and l[0]=='M' and l[1]<len(ms) and ms[l[1]][0]=='F' and 6<r['box'][j][2]-r['box'][j][0]<12 and 3<r['box'][j][3]-r['box'][j][1]<7.5]
        for a in N:
            for b in N:
                x,y=r['box'][a],r['box'][b]
                if a!=b and abs(x[0]-y[0])<2 and 3.5<x[1]-y[1]<5.5 and x[3]<r['base']-20:o.append((r['p'],r['i'],a,b))
    return o
def bareagain(k,Z,LOG):
    XP,M=XM[k][1]
    for z in Z:
        if not isinstance(z[0],int) or z[6][0]!='P' or tuple(z[:3]) not in HEADED:continue
        p=XP[z[6][1]]
        if len(p[4])!=1 or p[4][0][1]!=547 and tuple(z[:3])!=(495,89,1):continue
        t=tuple(z[:3]);g=min(bare(),key=lambda a:abs(a[0]-z[0]));x,y,top=low(t);x2,y2,top2=low(g)
        if t in((105,41,1),(495,89,1)):y=top+(y2-top2)            # the hamza is at its foot
        z[:5]=[*g,z[3]+x-x2,z[4]+y-y2];LOG.append(('plain alif',k))
        if t==(495,89,1):
            for d in Z:
                if d[0]=='BD':d[3]=x+z[3]-(x-x2)-0. if 0 else x2+z[3]
    # the short line of a dropped hamza with a damma starts at the alif and goes out to its right, a third of the way down
    for z in Z:
        if isinstance(z[0],int) and z[6][0]=='P' and len(XP[z[6][1]][4])==1 and XP[z[6][1]][4][0][1]==547:
            b=[v+z[3+n%2] for n,v in enumerate(REC[z[0],z[1]]['box'][z[2]])];g=XP[z[6][1]][4][0][0]
            for f in Z:
                if isinstance(f[0],int) and f[6][0]=='M' and len(f[6])>2 and 'FT' in cls(k,f) and abs(f[6][2]-g)<160:
                    a=REC[f[0],f[1]]['box'][f[2]];f[3]=(b[0]+b[2])/2-.9-a[0];f[4]=b[1]+.36*(b[3]-b[1])-(a[1]+a[3])/2
    # a tanwin of which only one line was drawn
    X=[z[6][2] for z in Z if z[6][0]=='M' and len(z[6])>2];F=[m for m in M if m[0]=='F']
    for m in F:
        if any(abs(x-m[1])<1 for x in X):continue
        n=[f for f in F if f is not m and 5<abs(f[1]-m[1])<40 and 60<abs(f[2]-m[2])<150 and f[2]<-500]
        if not n:continue
        f=n[0];L=[z for z in Z if isinstance(z[0],int) and z[6][0]=='M' and len(z[6])>2 and abs(z[6][2]-f[1])<1]
        if len(L)!=1:continue
        z=L[0];a=REC[z[0],z[1]]['box'][z[2]];x,y=(a[0]+a[2])/2+z[3],(a[1]+a[3])/2+z[4];P=min(pairs(),key=lambda q:abs(q[0]-z[0]));b,u=REC[P[0],P[1]]['box'][P[2]],REC[P[0],P[1]]['box'][P[3]]
        dx,dy=x-(b[0]+b[2])/2,y-(b[1]+b[3])/2
        if f[2]<m[2]:dy=y-(u[1]+u[3])/2
        Z=[q for q in Z if q is not z]+[[P[0],P[1],j,dx,dy,z[5],z[6]] for j in P[2:]];LOG.append(('second line',k));X.append(m[1])
    return Z
@functools.lru_cache(None)
def dashes():return pickle.load(open('dash.pkl','rb'))      # k -> colour of the small bar that stands for a dropped hamza, the part it stands before
def dash(k,Z,LOG):
    """the bar before an alif whose hamza is dropped: size, height and distance as on the app's page"""
    d=dashes().get(k)
    if not d:return
    P=[z for z in Z if isinstance(z[0],int) and z[6][0]=='P'];j=d[1]
    if j<0:                                                 # the alif is in the next word
        z=min(P,key=lambda z:edge(z)[0]);x=edge(z)[0]-14.4;y=home()[XM[k][0]]['base']
    else:
        L=[z for z in P if z[6][1]==j]
        if not L:LOG.append(('dash?',k));return
        z=L[0]
        if j:
            x=edge(z)[1];go=14.4-(min(edge(y)[0] for y in P if y[6][1]==j-1)-x)
            if go>0:
                for y in Z:
                    if (y[6][1] if len(y[6])>1 else 0)>=j:ST_.move(y,-go) if isinstance(y[0],int) else y.__setitem__(3,y[3]-go)
                LOG.append(('room for dash',k,round(float(go),1)))
        r=REC[z[0],z[1]]['box'][z[2]];x=r[2]+z[3];y=r[3]+z[4]
    Z.append(['DS',10.,3.2,float(x+2.2+5),float(y-1.6),d[0],('M',z[6][1],99999.)]);LOG.append(('dash',k))
def last(k,Z,LOG):
    w=XM[k][0]
    if w==13067:
        # two letters of his word had each other's name, so what should close up had opened
        for z in Z:
            if z[:2]==[103,144]:z[3]=0.
    if w==46290:
        # what was called a letter is the hamza, and the fatha is the one of the hamza
        Z=[z for z in Z if z[:3]!=[360,34,1]]
        for z in Z:
            if z[:3]==[360,34,0]:z[2]=3;z[3]=0.
            elif z[:2]==[360,34]:z[3]=0.
    if w==51720:
        t=next(z for z in Z if z[:3]==[402,58,2]);Z=[z for z in Z if z[:3]!=[402,58,4]]+[[402,58,4,*t[3:]]]
    dash(k,Z,LOG)
    Z=bareagain(k,Z,LOG)
    w=XM[k][0];h=home().get(w);o=[];real=lambda z:isinstance(z[0],int)
    # the small meem is his own, not an oval
    for z in Z:
        if z[0]=='MM':
            s=meems().get(w);t=None
            if s and not any(real(y) and tuple(y[:3])==tuple(s) for y in Z):
                d=next((y[3] for y in Z if real(y) and y[6][0]=='P' and tuple(y[:2])==tuple(s[:2]) and y[6][1]==z[6][1]),0.)
                b=REC[s[0],s[1]]['box'][s[2]]
                if abs((b[0]+b[2])/2+d-z[3])<14 and abs((b[1]+b[3])/2-z[4])<14:t=[*s,d,0.,z[5],*z[6:]]
            if not t:
                s=(15,20,5);b=REC[15,20]['box'][5];t=[*s,z[3]-(b[0]+b[2])/2,z[4]-(b[1]+b[3])/2,z[5],*z[6:]]
            z=t;LOG.append(('meem',k))
        o.append(z)
    Z=o
    # a word that is whole, and only his: every sign where he put it
    if h:
        H=(h['p'],h['i']);R=[z for z in Z if real(z)];M=[z for z in R if z[6][0]=='M']
        if M and all(tuple(z[:2])==H and abs(z[3])<1 for z in R) and {z[2] for z in R}>={j for j,l in enumerate(h['lab']) if l and l[0]!='W'} and all(z[4]==0 for z in R if z[6][0]=='P'):
            n=0
            for z in M:
                if 0<abs(z[4])<10:z[4]=0.;z[3]=0.;n=1
            if n:LOG.append(('as written',k))
    # words seen wrong by eye
    o=[];seen=set()
    for z in Z:
        if real(z):
            t=tuple(z[:3]);x=z[6][2] if len(z[6])>2 else 0
            if t[:2]==(64,97) and t[2] in(0,2,4):z[3]=z[4]=0.
            elif w==53775 and t==(418,19,0) and abs(z[3]-89)<4:z[3]-=9;z[4]-=3
            elif w==71301 and z[6][0]=='M':            # signs our own page has several times on one spot
                q=('h' if t[:2]==(552,143) else t,round(x));near=x<480 and t[:2]!=(552,143)
                if near or q in seen:continue
                seen.add(q)
            elif w==41718 and t[:2]==(324,66) and abs(z[3]-16.9)<.3:z[3]-=7
            elif t==(236,15,6) and z[6][0]=='M' and any(real(y) and tuple(y[:2])==(236,50) for y in Z):continue
            elif t[:2]==(316,68) and any(real(y) and tuple(y[:2])==(316,67) and y[6][1]<z[6][1] for y in Z) and z[3]>10:z[3]-=13
        elif z[0]=='BD' and any(real(y) and tuple(y[:2])==(316,68) for y in Z) and any(real(y) and tuple(y[:2])==(316,67) for y in Z):z[3]-=13
        o.append(z)
    Z=o
    if any(real(z) and tuple(z[:2])==(529,137) for z in Z) and any('DA' in cls(k,z) for z in Z):
        for z in Z:
            if real(z) and tuple(z[:2])==(529,137) and z[6][1]==0 and z[2]!=3:z[3]+=10
            elif 'DA' in cls(k,z):z[3]+=13.5
    # half of the old tanwin left beside the new vowel
    hook=lambda b:7<b[2]-b[0]<14.5 and 7.9<b[3]-b[1]<14.5
    for z in list(Z):
        if not real(z) or z[6][0]!='M' or cls(k,z):continue
        r=REC[z[0],z[1]];b=r['box'][z[2]]
        if r['lab'][z[2]] is not None or not hook(b):continue
        N=[j for j,l in enumerate(r['lab']) if l and l[0]=='M' and j!=z[2] and hook(r['box'][j]) and 3<abs(r['box'][j][0]-b[0])<10.5 and abs(r['box'][j][1]-b[1])<5]
        if not N or any(real(y) and tuple(y[:2])==tuple(z[:2]) and y[2] in N for y in Z):continue
        two=[y for y in Z if real(y) and cls(k,y)&{'DM'} and y[:2]!=z[:2]];two=[y for y in two if sum(t[:3]==y[:3] for t in two)==2]
        if len(two)==2:
            for y,j in zip(two,sorted((N[0],z[2]),key=lambda j:-r['box'][j][0])):y[:5]=[z[0],z[1],j,z[3],z[4]]
        Z=[y for y in Z if y is not z];LOG.append(('half left',k))
    if any(real(z) and tuple(z[:2])==(289,42) for z in Z) and any(real(z) and z[:2]==[291,67] for z in Z):
        for z in Z:
            if (z[6][1] if real(z) else 0)>=3:z[3]-=7
    # the two lines of a tanwin keep his distance
    G={}
    for z in Z:
        if real(z) and z[6][0]=='M' and len(z[6])>2 and 'F' in cls(k,z):G.setdefault((z[0],z[1],round(z[6][2])),[]).append(z)
    for g in G.values():
        if len(g)==2 and g[0][2]!=g[1][2] and g[0][3:5]!=g[1][3:5]:
            d=min((z[3:5] for z in g),key=lambda d:abs(d[0])+abs(d[1]))
            if abs(g[0][3]-g[1][3])<6 and abs(g[0][4]-g[1][4])<8:
                for z in g:z[3],z[4]=d
                LOG.append(('two lines',k))
    return apart(k,Z,LOG)
MOVE={'F','DM','DT','SH','SK','DA','MD','MM'}
DIR=[(0,-1),(-.7,-.7),(.7,-.7),(-1,0),(1,0),(-.7,.7),(.7,.7),(0,1)]
def apart(k,Z,LOG):
    """a sign that came to lie on another sign moves off it, by as little as is needed"""
    bx=lambda z:[v+z[3+n%2] for n,v in enumerate(REC[z[0],z[1]]['box'][z[2]])]
    def hits(M):
        o=[]
        for n in range(len(M)):
            for m in range(n):
                a,b=M[n],M[m]
                if a[0]==b[0] and a[1]==b[1] and abs(a[3]-b[3])+abs(a[4]-b[4])<1:continue
                x,y=bx(a),bx(b)
                if min(x[2],y[2])-max(x[0],y[0])<1 or min(x[3],y[3])-max(x[1],y[1])<1:continue
                if body(a).intersection(body(b)).area>.8:o.append((a,b))
        return o
    for turn in range(3):
        R=[z for z in Z if isinstance(z[0],int)];M=[z for z in R if z[6][0]=='M'];H=hits(M)
        if not H:break
        a,b=H[0];best=None
        import shapely.affinity as A
        for s in(a,b):
            if not cls(k,s)&MOVE or cls(k,s)&{'HZ','D1','D2'}:continue
            g=[z for z in M if z[:2]==s[:2] and len(z[6])>2 and abs(z[6][2]-s[6][2])<1 and abs(z[3]-s[3])+abs(z[4]-s[4])<1];ids={id(z) for z in g}
            rest=[body(z) for z in R if id(z) not in ids];B=[body(z) for z in g];on=lambda d:sum(A.translate(p,*d).intersection(q).area for p in B for q in rest)
            for r in range(2,17):
                if best and r/2>=best[0]:break
                for u in DIR:
                    d=(u[0]*r/2,u[1]*r/2)
                    if on(d)<.3:
                        best=(r/2,g,d);break
        if not best:LOG.append(('still touching',k));break
        for z in best[1]:z[3]+=best[2][0];z[4]+=best[2][1]
        LOG.append(('apart',k))
    return Z
