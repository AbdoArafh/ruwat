import pickle,cv2,numpy as np,sys
from multiprocessing import Pool
import lab,put2
U=3
def f(p):
    v=pickle.load(open(f'../kf2/v/{p}.pkl','rb'));o=[]
    def bx(g):
        m=g['m'];X=[m[0]*q[i]+m[4] for c in g['C'] for k,q in c for i in range(0,len(q),2)];Y=[m[3]*q[i+1]+m[5] for c in g['C'] for k,q in c for i in range(0,len(q),2)];return min(X),min(Y),max(X),max(Y)
    F=[bx(g) for g in v if abs(g['rgb'][0]-.867)<.004 and abs(g['m'][0]-1)<.01];F.sort(key=lambda b:-b[1])
    for b in F:
        G=[]
        for g in v:
            if max(g['rgb'])>.05 or not g['C']:continue
            a=bx(g)
            if a[0]>b[0]-2 and a[2]<b[2]+2 and a[1]>b[1]-3 and a[3]<b[3]+3:G.append(g)
        o.append([[(k,[(m[0]*q[i]+m[4],-(m[3]*q[i+1]+m[5])) for i in range(0,len(q),2)]) for k,q in c] for g in G for m in [g['m']] for c in g['C']])
    o=[x for x in o if x]
    if not o:return p,[]
    I=put2.dark(p);res=[]
    for T in o:
        CS=lab.comps(T);best=None
        for c in CS:c['F']=[lab.flat(q) for q in c['c']]
        BB=(min(c['b'][0] for c in CS),min(c['b'][1] for c in CS),max(c['b'][2] for c in CS),max(c['b'][3] for c in CS))
        for k in (np.arange(1.7,2.5,.06) if p>2 else np.arange(.9,2.5,.06)):
            t,x0,y0,m=put2.tmpl(CS,k,k);t2=cv2.resize(t,None,fx=.34,fy=.34,interpolation=cv2.INTER_AREA);J=cv2.resize(I,None,fx=.34,fy=.34,interpolation=cv2.INTER_AREA);r=cv2.matchTemplate(J,t2,cv2.TM_CCORR_NORMED)
            for q in res:   # one place each
                yy=int((q['y'])*U*.34);r[max(0,yy-45):yy+45]=0
            j,i=np.unravel_index(r.argmax(),r.shape)
            if best is None or r[j,i]>best[0]:best=(r[j,i],k,i/.34,j/.34)
        b=None
        for k in np.arange(best[1]-.04,best[1]+.041,.01):
            t,x0,y0,m=put2.tmpl(CS,k,k);q=put2.find(I,t,best[2],best[3],10,10)
            if b is None or q[0]>b[0]:b=(q[0],k,(q[1]+m)/U-x0*k,(q[2]+m)/U-y0*k,(q[1]+m)/U,(q[2]+m)/U)
        res.append(dict(s=float(b[0]),k=b[1],ox=b[2],oy=b[3],x=b[4],y=b[5],cs=CS,box=BB))
    return p,res
if __name__=='__main__':
    cv2.setNumThreads(1)
    with Pool(2) as q:R=[r for r in q.imap(f,range(1,605),chunksize=8) if r[1]]
    n=sum(len(r[1]) for r in R);print(len(R),n);pickle.dump(R,open('titles.pkl','wb'));s=0
    for p,l in R:
        for r in l:
            if r['s']<.8 or len(l)>2:print(p,[(round(r['s'],2),round(r['k'],2),round(r['x']),round(r['y'])) for r in l]);break
