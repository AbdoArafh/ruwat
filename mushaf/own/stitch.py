"""Joins pieces of his own joined letters where he never wrote the whole. Each piece comes from a place where
it stands between the same letters, and is cut where the stroke between two letters is thinnest."""
import numpy as np,cv2,functools
BLACK=(0,0,0)
CL={'ب':'ٮ','ن':'ٮ','ى':'ٮ','ف':'ڡ','ق':'ڡ'}
def move(t,d):
    t[3]+=d
    if isinstance(t[5],list):t[5]=[((a if abs(a)>1e8 else a+d),(b if abs(b)>1e8 else b+d),*c) for a,b,*c in t[5]]
def seen(t):
    """the part of a stroke that is drawn, left to right"""
    lo,hi=-1e9,1e9
    if isinstance(t[5],list):
        for a,b,c in t[5]:
            if c is None:
                if a<-1e8:lo=max(lo,b)
                else:hi=min(hi,a)
    return lo,hi
def setup(g):globals().update({k:v for k,v in g.items() if k not in('build','stitch','col','find','letters','atcut','seen','move','setup')})
@functools.lru_cache(None)
def letters(k_,w,j):
    q=src(w);o=[]
    for n,(_,g) in enumerate(q.P[j][4]):
        for c in SL.get(g,'').replace('a',''):o.append(n)
    return o
def atcut(s,j,n):
    """page x, middle and thickness of his stroke between glyphs n-1 and n of a part"""
    P=s.P[j];b=bb(s.r,s.part[j]);e=P[6];m=(e[n-1][0]+e[n][1])/2;x=b[0]+(m-P[0])/max(P[1]-P[0],1)*(b[2]-b[0]);best=None
    for dx in np.arange(-5,5.1,.5):
        h=col(s.r['p'],s.r['i'],tuple(s.part[j]),round(x+dx,2))
        if h and (best is None or h[2]+abs(dx)*.3<best[0]):best=(h[2]+abs(dx)*.3,x+dx,h[1],h[2],h[0])
    return best and best[1:]
@functools.lru_cache(20000)
def col(p,i,js,x):
    """(runs, middle, thickness) of the ink in one column"""
    y=[]
    for j in js:
        for q in ink([p,i,j,0.,0.]):
            a=q;b=np.roll(q,-1,0);k=(a[:,0]<=x)!=(b[:,0]<=x);a,b=a[k],b[k];y+=list(a[:,1]+(x-a[:,0])/(b[:,0]-a[:,0])*(b[:,1]-a[:,1]))
    y.sort()
    if len(y)<2:return None
    return len(y)//2,(y[-1]+y[-2])/2,(y[-1]-y[-2])+(3 if len(y)>2 else 0)
def find(K,a,b,p,strict=True,top=14):
    """his parts that hold letters a..b of K with their neighbours"""
    soft=b<len(K);v=(lambda k:k[:-1]+CL.get(k[-1:],k[-1:])) if soft else (lambda k:k);l=v(K)[max(a-1,0) if strict else a:min(b+1,len(K))];o=[]
    for k,c in PARTS.items():
        k=v(k)
        at=k.find(l)
        while at>=0:
            if (at>=(0 if strict else 1) if a else not at) and (b<len(K) or at+len(l)==len(k)):
                A=at+(a>0 and strict);B=A+b-a
                for w,j in sorted(c,key=lambda t:abs(WORD[t[0]]['p']-p))[:top]:
                    s=src(w);L=letters(k,w,j)
                    if len(L)!=len(k) or len(s.part[j])!=1 or min(s.r['s'][i] for i in s.part[j])<.75 or a and L[A]==L[A-1] or b<len(K) and L[B]==L[B-1]:continue
                    o.append((s,j,L,A,B))
            at=k.find(l,at+1)
    o.sort(key=lambda t:abs(t[0].r['p']-p));return o[:30]
DONE={}
def build(K,p,xp):
    if K not in DONE:DONE[K]=min([z for z in(build_(K,p,True,xp),build_(K,p,False,xp)) if z],key=lambda z:z[0],default=None)
    return DONE[K]
def build_(K,p,strict,xp):
    n=len(K);best=None;L=[i for i,(_,g) in enumerate(xp[4]) for _ in SL.get(g,'').replace('a','')]
    for cuts in [(c,) for c in range(n-1,0,-1)]+[(c,d) for c in range(1,n-1) for d in range(c+1,n)]:
        if best and best[0]<2.5 and len(cuts)==2:break
        e=(0,*cuts,n);F=[find(K,x,y,p,strict) for x,y in zip(e,e[1:])]
        if not all(F):continue
        # left edge of a piece meets the right edge of the next
        S=[[(f,atcut(f[0],f[1],f[2][f[3]]) if x else None,atcut(f[0],f[1],f[2][f[4]]) if y<n else None) for f in G] for G,x,y in zip(F,e,e[1:])]
        def wide(g,x,y):
            s,j=g[0][0],g[0][1];b=bb(s.r,s.part[j]);w=(g[1][0] if g[1] else b[2])-(g[2][0] if g[2] else b[0]);m=((xp[6][L[x]][1] if x else xp[1])-(xp[6][L[y-1]][0] if y<n else xp[0]))*ZX
            return 9 if w<1 else 2.5*max(0,abs(np.log(w/max(m,2)))-.3)
        S=[[(*g,wide(g,x,y)) for g in G] for G,x,y in zip(S,e,e[1:])]
        for f in S[0]:
            ch=[f];c=f[3]
            for G in S[1:]:
                u=ch[-1][2]
                if u is None:break
                z=[(abs(u[1]-ch[-1][0][0].r['base']-g[1][1]+g[0][0].r['base'])*1.+abs(u[2]-g[1][2])*1.5+abs(g[0][0].r['p']-p)*.001+g[3],i) for i,g in enumerate(G) if g[1]]
                if not z:break
                q=min(z);c+=q[0];ch.append(G[q[1]])
            else:
                c+=len(cuts)*.5
                if best is None or c<best[0]:best=(c,ch,cuts)
        if best and best[0]<1.2 and len(cuts)==1:break
    return best
def stitch(K,xp,xm,p,right,base,j_,off_y=0):
    """-> strokes with the part's right edge at `right`, and its left edge"""
    z=build(K,p,xp)
    if not z:return None
    c,ch,_=z;out=[];R=right;dy=0.;segs=[];L=[i for i,(_,g) in enumerate(xp[4]) for _ in SL.get(g,'').replace('a','')];at=0
    for f,lo,hi,_ in ch:
        # lo is the cut at the piece's right, hi the one at its left
        s,j=f[0],f[1];b=bb(s.r,s.part[j]);x1=lo[0] if lo else b[2];x0=hi[0] if hi else b[0];d=R-x1;y=base-s.r['base']
        if lo:y+=(prev-(lo[1]+y))*.9
        m0=xp[6][L[at]][1] if at else xp[1];at+=f[4]-f[3];m1=xp[6][L[at-1]][0] if at<len(K) else xp[0];sp=[]
        if lo:sp.append((x1+d+.15,1e9,None))
        if hi:sp.append((-1e9,x0+d-.15,None))
        fm=lambda x,m0=m0,m1=m1,A=x1+d,B=x0+d:B+(x-m1)/(m0-m1)*(A-B);segs.append((m0,m1,fm))
        for n,e in enumerate(xp[6]):
            if e[2]!=BLACK and e[1]>m1 and e[0]<m0:sp.append((fm(max(e[0],m1)),fm(min(e[1],m0)),e[2]))
        for i in s.part[j]:out.append([s.r['p'],s.r['i'],i,d,y,sp or BLACK,('P',j_,(xp[0]+xp[1])/2)])
        if hi:prev=hi[1]+y
        R=x0+d
    def px(x):
        for m0,m1,fm in segs:
            if x>=m1:return fm(x)
        return fm(x)
    return out,R,px,c
