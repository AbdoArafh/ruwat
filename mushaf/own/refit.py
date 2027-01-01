"""Words that landed in the wrong place: each word against the print with every other word's ink taken away."""
import pickle,sys,os,numpy as np,cv2,collections
from multiprocessing import Pool
import put2,lab
U=3
def at(d,cs=None):
    cs=cs or d['cs'];q=[]
    for c in cs:
        x0=min(f[:,0].min() for f in c['F'])*d['m'][0]*U+d['m'][2]+c['d'][0];q.append(c)
    return q
def draw(shape,d,cs=None):
    """ink of a word in page pixels, as a crop"""
    m=d['m'];P=[[np.stack([f[:,0]*m[0]*U+m[2]+c['d'][0],f[:,1]*m[1]*U+m[3]+c['d'][1]],1) for f in c['F']] for c in cs or d['cs']]
    a=np.concatenate([q for c in P for q in c]);x0,y0=np.floor(a.min(0)).astype(int)-5;x1,y1=np.ceil(a.max(0)).astype(int)+6;z=np.zeros((y1-y0,x1-x0),'u1')
    for c in P:
        for i,q in enumerate(c):cv2.fillPoly(z,[np.round((q-[x0,y0])*16).astype('i4')],0 if i else 255,cv2.LINE_AA,4)
    z=cv2.GaussianBlur(z,(0,0),1.15).astype('f4')/255;X0,Y0=max(x0,0),max(y0,0);X1,Y1=min(x1,shape[1]),min(y1,shape[0]);return z[Y0-y0:Y1-y0,X0-x0:X1-x0],X0,Y0
def put(T,g,k):
    z,x,y=g;T[y:y+z.shape[0],x:x+z.shape[1]]+=k*z
def own(I,T,g):
    z,x,y=g;h,w=z.shape
    if not h or not w:return 0.
    r=np.clip(I[y:y+h,x:x+w]-(T[y:y+h,x:x+w]-z),0,1);return float((r*z).sum()/max(1e-6,(z*z).sum()))
def load(p):
    ds=pickle.load(open(f'pl/{p}.pkl','rb'));I=put2.dark(p);W=[]
    for d in ds:
        if 'm' not in d or not d['cs']:continue
        for c in d['cs']:c['F']=[lab.flat(q) for q in c['c']]
        d['G']=draw(I.shape,d,[c for i,c in enumerate(d['cs']) if d['kind']!='ayah' or i in d['digits']] if d['kind']!='ayah' or d['digits'] else None);W.append(d)
    T=np.zeros(I.shape,'f4')
    for d in W:put(T,d['G'],1)
    return ds,I,T,W
def work(p):
    cv2.setNumThreads(1);ds,I,T,W=load(p);return [(own(I,T,d['G']),p,d['line'],d['kind'],d['items'],round(d.get('score',1),2)) for d in W]
if __name__=='__main__':
    with Pool(4) as P:R=[x for r in P.imap_unordered(work,range(1,605),chunksize=4) for x in r]
    pickle.dump(R,open('own.pkl','wb'));R.sort(key=lambda r:r[0]);s=np.array([r[0] for r in R]);print(len(s),np.percentile(s,[.05,.1,.2,.5,1,5,50]));print([int((s<t).sum()) for t in (.3,.4,.5,.6,.65,.7,.75,.8)])
    for r in R[:110]:print(round(r[0],2),*r[1:])
