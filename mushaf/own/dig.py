# every ayah number: as many digits as it should have, and each digit looks like its kind
import pages as q,numpy as np,cv2,collections
T=collections.defaultdict(list);bad=[]
def ras(p,i,j):
    C,fx,fy=q.xf(p,i,j);F=[q.lab.flat(c) for c in C];P=np.concatenate([np.stack([fx(f[:,0]),fy(f[:,1])],1) for f in F]);o=P.min(0);s=28/max(np.ptp(P[:,1]),np.ptp(P[:,0]),1);im=np.zeros((32,32),'u1')
    c=(P.max(0)+o)/2
    for n,f in enumerate(F):cv2.fillPoly(im,[np.round((np.stack([fx(f[:,0]),fy(f[:,1])],1)-c)*s+16).astype('i4')],0 if n else 1)
    return im
n0=0
for n,m in sorted(((n,m) for n,L in q.MARK.items() for m in L),key=lambda t:t[1]['p']):
    if 1:
        n0+=1;D=sorted(m['digits'],key=lambda j:m['box'][j][0])
        if len(D)!=len(str(n)):bad.append((n,m['p'],m['i'],len(D),len(m['box']),[[round(float(v),1) for v in np.array(b)-np.array(m['box'][0])[[0,1,0,1]]] for b in m['box']]));continue
        for d,j in zip(str(n),D):T[d].append((ras(m['p'],m['i'],j),n,m['p'],m['i'],j))
print(n0,'marks',len(bad),'wrong count');[print(b) for b in bad[:40]]
o=[]
for d,L in T.items():
    A=np.array([x[0] for x in L],float);t=A.mean(0);t/=np.linalg.norm(t)
    s=(A*t).sum((1,2))/np.sqrt((A**2).sum((1,2)).clip(1));
    # against the other digits too
    o+=[(float(v),d,*x[1:]) for v,x in zip(s,L)]
M={d:(lambda t:t/np.linalg.norm(t))(np.mean([x[0] for x in L],0)) for d,L in T.items()}
w=[]
for d,L in T.items():
    for x in L:
        a=x[0]/max(np.linalg.norm(x[0]),1);c={e:float((a*t).sum()) for e,t in M.items()};b=max(c,key=c.get)
        if b!=d:w.append((d,b,round(c[d],2),round(c[b],2),*x[1:]))
print('look like another digit',len(w));[print(x) for x in w[:40]];print(sorted(o)[:25])
