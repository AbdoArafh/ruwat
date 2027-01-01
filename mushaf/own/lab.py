"""Every word of the 1405 mushaf: its strokes named by the parts and marks of the same word in the app's Hafs pages."""
import pickle,sys,collections,numpy as np,math
from multiprocessing import Pool
from scipy.optimize import linear_sum_assignment as lsa
import valign as V
H=V.H
def flat(c):
    o=[];a=None
    for op,v in c:
        if op=='C':
            for t in(.25,.5,.75,1):o.append(tuple((1-t)**3*a[k]+3*t*(1-t)**2*v[0][k]+3*t*t*(1-t)*v[1][k]+t**3*v[2][k] for k in(0,1)))
            a=v[2]
        else:o.append(v[0]);a=v[0]
    return np.array(o)
def inside(p,q):
    x,y=p;X,Y=q[:,0],q[:,1];X2,Y2=np.roll(X,1),np.roll(Y,1);c=(Y>y)!=(Y2>y)
    with np.errstate(all='ignore'):return bool((c&(x<(X2-X)*(y-Y)/(Y2-Y)+X)).sum()%2)
def comps(C):
    F=[flat(c) for c in C];A=[abs(np.dot(f[:,0],np.roll(f[:,1],1))-np.dot(f[:,1],np.roll(f[:,0],1)))/2 for f in F];B=[(*f.min(0),*f.max(0)) for f in F]
    dep=[[j for j in range(len(C)) if j!=i and A[j]>A[i] and B[j][0]<=B[i][0] and B[j][2]>=B[i][2] and B[j][1]<=B[i][1] and B[j][3]>=B[i][3] and inside(F[i][0],F[j])] for i in range(len(C))]
    out=[]
    for i in range(len(C)):
        if len(dep[i])%2==0:
            h=[j for j in range(len(C)) if len(dep[j])==len(dep[i])+1 and i in dep[j]]
            out.append(dict(c=[C[i]]+[C[j] for j in h],b=B[i],a=A[i]-sum(A[j] for j in h)))
    return out
Zx=.0236;Zy=.0236
STAT={}   # class -> mean and spread of log width, height, area; filled by the second round
def label(ws,cs,base,s=1.):
    """cs: strokes; -> for each stroke (kind, n): ('P',part) ('M',mark) or None; and the marks and parts nobody has"""
    P,M=H[ws[0]] if len(ws)==1 else ([],[])
    if len(ws)>1:
        off=0
        for w in ws[::-1]:
            p,m=H[w];w_=max([q[1] for q in p]);P=[[q[0]+off,q[1]+off,*q[2:]] for q in p]+P;M=[[q[0],q[1]+off,*q[2:]] for q in m]+M;off+=w_+60
    W_=[i for i,q in enumerate(M) if q[0][0]=='W' and q[0]!='WS' and q[0]!='WW']
    T=[('P',i,(q[0]+q[1])/2,(q[2]+q[3])/2,q[1]-q[0],q[3]-q[2]) for i,q in enumerate(P)]+[('M',i,q[1],q[2],q[3],q[4]) for i,q in enumerate(M) if i not in W_]
    B=np.array([c['b'] for c in cs]);cx,cy=(B[:,0]+B[:,2])/2,(B[:,1]+B[:,3])/2-base;w,h=B[:,2]-B[:,0],B[:,3]-B[:,1];area=np.array([c['a'] for c in cs])
    t=np.array([q[2:] for q in T]);np_=len(P);lo,hi=min(q[0] for q in P),max(q[1] for q in P)
    big=[i for i in range(len(cs)) if area[i]>14*s*s and cy[i]>-24] or list(range(len(cs)))
    X0,X1=min(B[i,0] for i in big),max(B[i,2] for i in big);kx=(X1-X0)/max(hi-lo,1);tx=(t[:,0]-lo)*kx+X0;ty=t[:,1]*Zy*s;tw=t[:,2].copy()
    tw=np.where(np.arange(len(T))<np_,tw*kx,tw*Zx*s);th=t[:,3]*Zy*s;res=None
    for rnd in range(3):
        D=np.hypot((cx[:,None]-tx)/(4.5*s),(cy[:,None]-ty)/(4*s));S=np.abs(np.log((w[:,None]+1)/(tw+1)))+np.abs(np.log((h[:,None]+1)/(th+1)))
        C=D+1.6*S
        if STAT:
            f=np.stack([np.log(w/s+.3),np.log(h/s+.3),np.log(area/s/s+.3)],1)
            for j,q in enumerate(T):
                if q[0]=='M' and M[q[1]][0] in STAT:
                    m,sd=STAT[M[q[1]][0]];C[:,j]=D[:,j]+.5*np.minimum(np.abs((f-m)/sd).sum(1),14)
        n,m=C.shape;G=np.full((n+m,n+m),0.);G[:n,:m]=C;G[:n,m:]=6.;G[n:,:m]=5.;r,c=lsa(G);res=[None]*n
        for i,j in zip(r,c):
            if i<n and j<m:res[i]=j
        pr=sorted((t[j,0],cx[i]) for i,j in enumerate(res) if j is not None and j<np_)
        if pr:   # letters found: marks move with them
            a,b=[q[0] for q in pr],[q[1] for q in pr];xs=t[:,0];i_=np.array([min(range(len(a)),key=lambda k:abs(a[k]-x)) for x in xs]);tx=np.interp(xs,a,b)+np.where((xs<a[0])|(xs>a[-1]),(xs-np.clip(xs,a[0],a[-1]))*kx,0)
            # inside one long part, follow its own width
            for j in range(np_,len(T)):
                for i,q in enumerate(res):
                    if q is not None and q<np_ and P[q][0]<=xs[j]<=P[q][1]:tx[j]=B[i,0]+(xs[j]-P[q][0])/(P[q][1]-P[q][0])*w[i];break
    miss=[T[j][:2] for j in range(len(T)) if j not in res]
    return [T[j][:2] if j is not None else None for j in res],miss,(P,M)
def one(a):
    r,stat=a;STAT.clear();STAT.update(stat);pq,_,out,_,line,pg=r;G=[]
    for p in range(min(pg),max(pg)+1):G+=V.groups(p)
    res=[];ys={p:sorted({round(g['y'],1) for g,q in zip(G,pg) if q==p}) for p in set(pg)}
    # baseline of a line under its origin: the flat bottom of most letters
    for k,it,js,c in out:
        g=[G[j] for j in js];p=pg[js[0]] if js else None
        if not js:res.append(dict(kind='miss',items=it));continue
        s=g[0]['s']/.00063197;base=g[0]['y']+OFF*s;d=dict(kind=k,items=it,page=p,line=ys[p].index(min(ys[p],key=lambda y:abs(y-g[0]['y']))),y=base,s=s)
        if k in('one','two','split') and it[0][0]=='W':
            cs=[c for q in g for c in comps(q['C'])];l,m,pm=label([t[1] for t in it],cs,base,s);d.update(cs=cs,lab=[(q[0],q[1],pm[1][q[1]][0] if q[0]=='M' else None) if q else None for q in l],miss=[(q[0],q[1],pm[1][q[1]][0] if q[0]=='M' else None) for q in m])
        else:d.update(cs=[c for q in g for c in comps(q['C'])])
        res.append(d)
    return res
OFF=-.45
if __name__=='__main__':
    R=pickle.load(open('valign.pkl','rb'))
    # where the baseline is: bottom of plain alefs
    if len(sys.argv)>1:R=[r for r in R if r[0]%int(sys.argv[1])==0 and r[0]<563]
    E=[]
    for r in R[:10]:
        G=V.groups(r[0])
        for k,it,js,c in r[2]:
            if k=='one' and it[0][0]=='W':E.append((max(q['b'][3]-G[js[0]]['y'] for q in comps(G[js[0]]['C']) if q['a']>12 and q['b'][3]-q['b'][1]>8 and q['b'][2]-q['b'][0]<7) if any(q['a']>12 and q['b'][3]-q['b'][1]>8 and q['b'][2]-q['b'][0]<7 for q in comps(G[js[0]]['C'])) else None))
    E=[e for e in E if e];print('alef feet',np.percentile(E,[10,30,50,70,90]))
