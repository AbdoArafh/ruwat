"""tops of alifs that are too wide: a hamza is part of the same stroke"""
import pages as q,pickle,collections,numpy as np,comp2 as c,cv2,lab
from multiprocessing import Pool
P=pickle.load(open('cm.pkl','rb'))[2];U=collections.defaultdict(list)
for b in P:
    for w,k in P[b].items():
        if k is not None and k>=0:U[k].append((w,b))
def top(t):
    """widths of the ink at the top of the left end of a stroke, 1..8 dots below its top"""
    C,fx,fy=q.xf(*t);F=[np.stack([fx(a[:,0]),fy(a[:,1])],1) for a in map(lab.flat,C)];s=6;a=np.concatenate(F);x0=a[:,0].min();y0=a[:,1].min();z=np.zeros((int((a[:,1].max()-y0)*s)+3,int((a[:,0].max()-x0)*s)+3),'u1')
    for n,f in enumerate(F):cv2.fillPoly(z,[np.round((f-[x0,y0])*s).astype('i4')],0 if n else 1)
    z=z[:,:int(11*s)];ys=np.nonzero(z.any(1))[0];y=ys[0];return t,round(float(max(z[int(y+d*s)].sum() for d in np.arange(1,8,.5) if y+d*s<len(z))/s),1)
S=collections.defaultdict(list)
for k in U:
    C=q.COMP[k][0]
    if not C:continue
    XP,M=q.XM[k][1]
    for j,p in enumerate(XP):
        K=c.key(p)
        if not K.endswith('A'):continue
        if any(m[0]=='HZ' and p[0]-150<m[1]+m[3]/2<p[0]+250 for m in M):continue
        for z in C:
            if isinstance(z[0],int) and z[6][:2]==('P',j) and not(isinstance(z[5],list) and any(x[2] is None for x in z[5])):S[tuple(z[:3]),K=='A',K[-2:]].append(k)
if __name__=='__main__':
    L=sorted(S);by=collections.defaultdict(list)
    with Pool(2) as po:T=dict(po.imap_unordered(top,sorted({x[0] for x in L}),200))
    for x in L:by[x[1],x[2]].append((T[x[0]],x[0],S[x][0],len(S[x])))
    for g,v in sorted(by.items()):
        a=np.array([x[0] for x in v]);print(g,len(v),np.percentile(a,[5,50,90,95,98,99]).round(1))
    pickle.dump(dict(by),open('ab2.pkl','wb'))
