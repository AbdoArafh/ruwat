# signs lying on signs in a drawn word, where the print has them apart
import pages as q,fix,pickle
from shapely.geometry import Polygon
import numpy as np
def run(ks):
    o=[]
    for k in ks:
        try:Z=[z for z in q.close(k) if isinstance(z[0],int) and z[6][0]=='M']
        except KeyError:continue
        B=[]
        for z in Z:b=q.REC[z[0],z[1]]['box'][z[2]];B.append([b[0]+z[3],b[1]+z[4],b[2]+z[3],b[3]+z[4]])
        for i in range(len(Z)):
            for j in range(i):
                a,b=B[i],B[j];w=min(a[2],b[2])-max(a[0],b[0]);h=min(a[3],b[3])-max(a[1],b[1])
                if w<1 or h<1:continue
                x,y=Z[i],Z[j]
                if x[:2]==y[:2] and abs(x[3]-y[3])+abs(x[4]-y[4])<1:continue
                s=q.body(x).intersection(q.body(y)).area
                if s==-1 or s>.8:o.append((s,k,q.XM[k][0],x[:3],y[:3]))
    return o
if __name__=='__main__':
    from multiprocessing import Pool
    
    ks=sorted({k for v in q.PICK.values() for k in v.values() if k!=-1},key=lambda k:q.XM[k][0]);R=[]
    with Pool(4) as p:
        for r in p.imap(run,[ks[i:i+300] for i in range(0,len(ks),300)]):R+=r
    g={}
    for r in sorted(R,reverse=True):g.setdefault((tuple(r[3]),tuple(r[4])),r)
    print(len(R),len(g),sum(r[0]==-1 for r in R));g=list(g.values());pickle.dump(g,open('touch.pkl','wb'))
    for r in g[:30]:print(round(r[0],1),r[1:])
