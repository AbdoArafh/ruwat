"""Ink that gets lost: 1 outlines that cross themselves and are cut, 2 pieces of a sign left behind."""
import pages as q,collections,pickle,numpy as np,shapely
from shapely.geometry import Polygon
import cv2,lab
P=pickle.load(open('cm.pkl','rb'))[2];use=collections.defaultdict(list)
for b in P:
    for w,k in P[b].items():
        if k is not None and k>=0:use[k].append((w,b))
bad={};seen={}
def loss(t):
    if t in seen:return seen[t]
    C,fx,fy=q.xf(*t);r=0
    F=[lab.flat(c) for c in C];A=[np.stack([fx(z[:,0]),fy(z[:,1])],1) for z in F]
    a=Polygon(A[0]);r=0
    for z in A:
        p_=Polygon(z);b=p_.buffer(0).area
        x0,y0=z.min(0);s=8;m=np.zeros((int((z[:,1].max()-y0)*s)+3,int((z[:,0].max()-x0)*s)+3),'u1');cv2.fillPoly(m,[np.round((z-[x0,y0])*s).astype('i4')],1)
        r=max(r,abs(m.sum()/s/s-b)-cv2.arcLength(z.astype('f4'),True)/s*.6)
    seen[t]=r;return r
A_=collections.defaultdict(list);N=collections.defaultdict(list)
from multiprocessing import Pool
def pre(p):
    return {t:loss(t) for t in TP[p]}
TP=collections.defaultdict(set)
for k in use:
    for z in q.COMP[k][0]:
        if isinstance(z[0],int) and isinstance(z[5],list):TP[z[0]].add(tuple(z[:3]))
if __name__=='__main__':
    with Pool(4) as po:
        for d in po.imap_unordered(pre,list(TP),8):seen.update(d)
    print('measured',len(seen),flush=True)
for k,u in (use.items() if __name__=='__main__' else ()):
    Z=[z for z in q.COMP[k][0] if isinstance(z[0],int) and tuple(z[:3]) not in q.LEFT];H={tuple(z[:3]):z for z in Z}
    for t,z in H.items():
        if isinstance(z[5],list):
            l=loss(t)
            if l>2:A_[t].append((round(l,1),k,len(u),u[0]))
    for pi in {t[:2] for t in H}:
        R=q.REC[pi]
        for s,l in enumerate(R['lab']):
            if l is None and (*pi,s) not in H and (*pi,s) not in q.WITH and (*pi,s) not in q.LEFT:
                b=R['box'][s]
                n=[(t,z) for t,z in H.items() if t[:2]==pi and z[6][0]=='M' for a in [R['box'][t[2]]] if max(a[0]-b[2],b[0]-a[2])<2 and max(a[1]-b[3],b[1]-a[3])<2]
                if n:N[(*pi,s)].append((u[0],len(u),b.round().tolist() if hasattr(b,'round') else [round(v) for v in b],[t[2] for t,_ in n]))
if __name__=='__main__':
    print('crossing',len(A_),sum(x[2] for v in A_.values() for x in v));[print(t,v[:3]) for t,v in A_.items()]
    print('left signs',len(N),sum(x[1] for v in N.values() for x in v));[print(t,v[:2]) for t,v in list(N.items())[:70]]
    pickle.dump((dict(A_),dict(N)),open('lost.pkl','wb'))
