"""Words of one line that lie over each other, or leave a hole, in any riwayah; beside what Hafs has."""
import sys,pickle,zlib,json,struct,numpy as np,cv2,lab
from multiprocessing import Pool
K=.045
def read(p):
    a,d=pickle.load(open(f'out/{p}.pkl','rb'));a=zlib.decompress(a);d=json.loads(zlib.decompress(d));n=struct.unpack('<I',a[:4])[0];q=4;G=[]
    def num():
        nonlocal q
        v=s=0
        while 1:
            c=a[q];q+=1;v|=(c&127)<<s;s+=7
            if c<128:break
        return (v>>1) if not v&1 else -((v+1)>>1)
    for _ in range(n):
        m=num();num();X=Y=0;C=[]
        for _ in range(m):
            o='MLC'[a[q]];q+=1;z=[]
            for _ in range(3 if o=='C' else 1):X+=num();Y+=num();z.append((X*4,-Y*4))
            if o=='M':C.append([])
            C[-1].append((o,z))
        G.append([lab.flat(c) for c in C if c])
    return d,G
def work(p):
    cv2.setNumThreads(1);d,G=read(p);out=[];M={}
    def mask(u):
        if u in M:return M[u]
        c,m,t=d['U'][u][:3];t=list(t);P=[]
        if c==-1:_,cx,cy,sf=t[:4];t=t[4:]
        for i in range(0,len(t),4):P.append([(f+[t[i+1],t[i+2]])*K for f in G[t[i]] if len(f)])
        A=[f for g in P for f in g]
        if c==-1:w=900*sf*K*.62;A.append(np.array([[cx*K-w,cy*K-w],[cx*K+w,cy*K+w]]))
        if not A:M[u]=None;return None
        z=np.concatenate(A);x0,y0=np.floor(z.min(0)).astype(int)-1;x1,y1=np.ceil(z.max(0)).astype(int)+2;im=np.zeros((y1-y0,x1-x0),'u1')
        for g in P:
            b=np.zeros_like(im);cv2.fillPoly(b,[np.round(f-[x0,y0]).astype('i4') for f in g],1);im|=b
        if c==-1:cv2.ellipse(im,(int(cx*K-x0),int(cy*K-y0)),(int(w),int(w*1.1)),0,0,360,1,-1)
        M[u]=(im,x0,y0);return M[u]
    def line(o):
        B=[(u,x,mask(u)) for u,x in zip(o[::2],o[1::2])];B=[(u,x*K,m) for u,x,m in B if m];big=0;hole=0;w=[]
        for (u,x,m),(v,y,n) in zip(B,B[1:]):
            ax,ay=int(round(x))+m[1],m[2];bx,by=int(round(y))+n[1],n[2];l=max(ax,bx);r=min(ax+m[0].shape[1],bx+n[0].shape[1]);t=max(ay,by);b=min(ay+m[0].shape[0],by+n[0].shape[0]);ov=0
            if r>l and b>t:ov=int((m[0][t-ay:b-ay,l-ax:r-ax]&n[0][t-by:b-by,l-bx:r-bx]).sum())
            g=ax-(bx+n[0].shape[1]);w.append((ov,g,d['U'][u][0],d['U'][v][0]))
        return w
    hs={}
    for li,(base,o) in enumerate(d['H']):
        hw=line(o);hs[li]=(max([a[0] for a in hw] or [0]),max([a[1] for a in hw] or [0]))
        if hs[li][0]>25:out.append((hs[li][0],'H',p,10,li,max(hw)[2:]))
        seen=set()
        for b in d['B']:
            q=d['B'][b].get(str(li))
            if not q or str(q) in seen:continue
            seen.add(str(q));w=line(q)
            if not w:continue
            m=max(w);h=max(w,key=lambda a:a[1])
            if m[0]>max(25,hs[li][0]+12):out.append((m[0],'over',p,int(b),li,m[2:]))
            if h[1]>max(38,hs[li][1]+18):out.append((h[1],'hole',p,int(b),li,h[2:]))
    return out
if __name__=='__main__':
    with Pool(4) as P:R=sorted((x for r in P.imap_unordered(work,range(1,605),chunksize=4) for x in r),reverse=True)
    pickle.dump(R,open('clash.pkl','wb'));import collections
    print(collections.Counter(r[1] for r in R));[print(k,[r for r in R if r[1]==k][:25]) for k in('H','over','hole')]
