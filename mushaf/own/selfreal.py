"""Every drawn word of every riwayah: strokes that lie on each other inside one word."""
import pickle,zlib,json,struct,sys,cv2,numpy as np,lab
from multiprocessing import Pool
def load(p):
    a,d=pickle.load(open(f'out/{p}.pkl','rb'));a=zlib.decompress(a);d=json.loads(zlib.decompress(d));n=struct.unpack('<I',a[:4])[0];q=4
    def num():
        nonlocal q
        v=s=0
        while 1:
            c=a[q];q+=1;v|=(c&127)<<s;s+=7
            if c<128:break
        return (v>>1) if not v&1 else -((v+1)>>1)
    G=[]
    for _ in range(n):
        m=num();num();X=Y=0;C=[]
        for _ in range(m):
            o='MLC'[a[q]];q+=1;z=[]
            for _ in range(3 if o=='C' else 1):X+=num();Y+=num();z.append((X*4,-Y*4))
            if o=='M':C.append([])
            C[-1].append((o,z))
        F=[lab.flat(c) for c in C if c];G.append((F,np.r_[F[0].min(0),F[0].max(0)] if F else None))
    return G,d
K=.1
def page(p):
    G,d=load(p);use={}
    for b,L in [('10',{}),*d['B'].items()]:
        for li,(y,o) in enumerate(d['H']):
            for u in (L.get(str(li)) if b!='10' and L.get(str(li)) else o if b=='10' else [])[::2]:use.setdefault(u,[]).append((int(b),li))
    R=[]
    for u,(c,m,t,l,r) in enumerate(d['U']):
        if c<0 or u not in use:continue
        t=t[:];S=[t[i:i+4] for i in range(0,len(t),4)];H=0;W=[]
        for i,s in enumerate(S):
            for j in range(i):
                z=S[j];a,b=G[s[0]][1],G[z[0]][1]
                if a is None or b is None:continue
                a=a+[s[1],s[2]]*2;b=b+[z[1],z[2]]*2;x0,y0=np.maximum(a[:2],b[:2]);x1,y1=np.minimum(a[2:],b[2:])
                if x1-x0<25 or y1-y0<25:continue
                M=[]
                for q in(s,z):
                    k=np.zeros((int((y1-y0)*K)+2,int((x1-x0)*K)+2),'u1')
                    for n,f in enumerate(G[q[0]][0]):cv2.fillPoly(k,[np.round((f+[q[1]-x0,q[2]-y0])*K).astype('i4')],0 if n else 1)
                    M.append(k)
                e=M[0]&M[1];n=int(e.sum())
                if n>25:
                    ys,xs=np.where(e);B=slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1)
                    if (M[0][B]^M[1][B]).sum()<.35*n:continue
                if n>25:H+=n;W.append((n,i,j))
        if H:R.append((H,p,c,u,use[u],W))
    return R
if __name__=='__main__':
    with Pool(4) as P:R=sorted((x for r in P.imap_unordered(page,range(1,605),4) for x in r),key=lambda x:-x[0])
    pickle.dump(R,open('selfreal.pkl','wb'));v=np.array([r[0] for r in R]);print(len(R),[(t,int((v>t).sum())) for t in(50,100,150,200,300,500,800)])
    for r in R[::max(1,len(R)//25)]:print(r[0],r[1],r[2],r[4][:4],r[5][:3])
