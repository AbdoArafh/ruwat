import pages as q,collections,pickle,fix,numpy as np
from multiprocessing import Pool
def go(ks):
    o=[]
    for k in ks:
        XP,M=q.XM[k][1];E=collections.defaultdict(list);B=fix.home().get(q.XM[k][0])
        B=B['base'] if B else None
        if B is None:o.append((k,None,0,0,0,0,0,0));continue
        for z in q.close(k):
            if isinstance(z[0],int) and z[6][0]=='P':E[z[6][1]].append(z)
        for j,p in enumerate(XP):
            Z=E.get(j)
            if not Z:o.append((k,'-'+fix.ckey(p),j,0,0,0,0,0));continue
            b=[q.REC[z[0],z[1]]['box'][z[2]] for z in Z];x0=min(v[0]+z[3] for v,z in zip(b,Z));x1=max(v[2]+z[3] for v,z in zip(b,Z));y0=min(v[1]+z[4] for v,z in zip(b,Z));y1=max(v[3]+z[4] for v,z in zip(b,Z))
            o.append((k,fix.ckey(p),j,x1-x0,y0-B,y1-B,(p[1]-p[0])*.0325,tuple(Z[0][:3])))
    return o
if __name__=='__main__':
    ks=sorted({k for v in q.PICK.values() for k in v.values() if k!=-1 and q.COMP[k][0]},key=lambda k:q.XM[k][0]);R=[]
    with Pool(4) as p:
        for a in p.imap(go,[ks[i:i+300] for i in range(0,len(ks),300)]):R+=a
    pickle.dump(R,open('j1.pkl','wb'));print(len(R),'no home',sum(r[1] is None for r in R),'part without stroke',sum(r[1] is not None and r[1][0]=='-' for r in R))
    G=collections.defaultdict(list)
    for r in R:
        if r[1] and r[1][0]!='-':G[r[1]].append(r)
    bad=[];few=0
    for g,v in G.items():
        a=np.array([x[3:6] for x in v],float);u={x[7] for x in v}
        if len(u)<5:few+=len(v);continue
        m=np.median(a,0)
        for x,f in zip(v,a):
            s=max(abs(f[1]-m[1])/6,abs(f[2]-m[2])/5,(x[6]/max(f[0],1))/2 if f[0]<m[0] else f[0]/max(x[6],1)/2)
            if s>1:bad.append((round(float(s),2),q.XM[x[0]][0],x[0],g,x[2]))
    bad.sort(reverse=True);W=collections.OrderedDict()
    for b in bad:W.setdefault((b[1],b[3]),[]).append(b)
    pickle.dump((bad,W),open('j2.pkl','wb'));print('rare keys',few,'bad',len(bad),'words',len(W));print([ (v[0][0],v[0][2],k[1],len(v)) for k,v in list(W.items())[:40]]);print('DONE')
