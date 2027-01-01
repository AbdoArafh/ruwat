import pages as q,collections,pickle,fix,numpy as np
from multiprocessing import Pool
def go(ks):
    o=[];LA=collections.defaultdict(list);q.LOG.clear()
    for k in ks:
        XP,M=q.XM[k][1];E=collections.defaultdict(list);Z=q.close(k)
        for z in Z:
            if isinstance(z[0],int) and z[6][0]=='P':
                e=q.edge(z);E[z[6][1]].append(e)
                key=fix.ckey(XP[z[6][1]])
                if key[-2:] in('لA','كA','طA'):
                    p=XP[z[6][1]];s=tuple(sorted({m[0] for m in M if p[0]-170<m[1]+m[3]/2<p[0]+400}));LA[tuple(z[:3])].append((k,key,s))
        J=sorted(E);c={j:(min(e[0] for e in E[j]),max(e[1] for e in E[j])) for j in J}
        for a,b in zip(J,J[1:]):
            if b==a+1 and (c[b][1]>c[a][1]+1 or c[b][0]>c[a][0]+1) :
                # our app's page: does the same overlap exist there
                ma=(XP[a][1]-XP[b][1])*.0236*1.38;mb=(XP[a][0]-XP[b][0])*.0236*1.38
                o.append((k,a,b,round(c[a][1]-c[b][1],1),round(ma,1),round(c[a][0]-c[b][0],1),round(mb,1)))
    return o,dict(LA),len(q.LOG)
if __name__=='__main__':
    ks=sorted({k for v in q.PICK.values() for k in v.values() if k!=-1 and q.COMP[k][0]},key=lambda k:q.XM[k][0]);R=[];LA=collections.defaultdict(list)
    with Pool(4) as p:
        for a,b,_ in p.imap(go,[ks[i:i+300] for i in range(0,len(ks),300)]):
            R+=a
            for s,v in b.items():LA[s]+=v
    pickle.dump((R,dict(LA)),open('i1.pkl','wb'));print(len(ks),'order',len(R));B=[r for r in R if r[3]<r[4]-6 or r[5]<r[6]-6];print('against the app',len(B));
    for r in B[:40]:print(r)
    ab=pickle.load(open('ab2.pkl','rb'))
    for g,v in ab.items():
        if g[1] in('لA','كA','طA'):x=[a[0] for a in v];print(g,len(v),np.percentile(x,[1,10,50,90,99]).round(1))
    print('DONE')
