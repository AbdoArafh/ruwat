"""Strokes of one word that lie on each other, on every page."""
import pickle,sys,cv2,numpy as np,lab
from multiprocessing import Pool
U=3
def polys(d,c,off=None):
    m=d['m'];o=c['d'] if off is None else off
    return [np.stack([f[:,0]*m[0]*U+m[2]+o[0],f[:,1]*m[1]*U+m[3]+o[1]],1) for f in map(lab.flat,c['c'])]
def mask(P,x0,y0,w,h):
    z=np.zeros((h,w),'u1')
    for k,p in enumerate(P):cv2.fillPoly(z,[np.round(p-[x0,y0]).astype('i4')],0 if k else 1)
    return z
def hits(d):
    S=[polys(d,c) for c in d['cs']];B=[np.r_[s[0].min(0),s[0].max(0)] for s in S];o=[]
    for i in range(len(S)):
        for j in range(i):
            a,b=B[i],B[j];x0,y0=np.floor(np.maximum(a[:2],b[:2]));x1,y1=np.ceil(np.minimum(a[2:],b[2:]))
            if x1-x0<2 or y1-y0<2:continue
            w,h=int(x1-x0+1),int(y1-y0+1);n=int((mask(S[i],x0,y0,w,h)&mask(S[j],x0,y0,w,h)).sum())
            if n>25:o.append((n,i,j))
    return o
def page(p):
    r=[]
    for k,d in enumerate(pickle.load(open(f'pl/{p}.pkl','rb'))):
        if 'm' not in d or d['kind']=='ayah':continue
        h=hits(d)
        if h:r.append((sum(x[0] for x in h),p,k,d['kind'],d.get('line'),d.get('items'),h))
    return r
if __name__=='__main__':
    with Pool(4) as P:R=sorted((x for r in P.imap_unordered(page,range(1,605),4) for x in r),key=lambda x:-x[0])
    pickle.dump(R,open('selfhit.pkl','wb'));v=np.array([r[0] for r in R]);print(len(R),[(t,int((v>t).sum())) for t in(50,100,200,300,500,1000)]);print(*R[:5],sep='\n')
