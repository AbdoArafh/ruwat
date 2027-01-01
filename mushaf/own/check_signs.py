import pages as q,collections,pickle,fix,comp2 as c
from multiprocessing import Pool
H=fix.home();AT={(r['p'],r['i']):w for w,r in H.items()}
import functools
@functools.lru_cache(3000)
def src(w):return c.src(w)
def go(ks):
    o=[]
    for k in ks:
        Z=q.close(k);XP,M=q.XM[k][1];X=[z[6][2] for z in Z if z[6][0]=='M' and len(z[6])>2];un=[]
        for m in M:
            if m[0][0]=='W' and m[0]!='WS':continue
            if not any(abs(x-m[1])<1 for x in X):un.append((c.owner(XP,m),m[0],round(m[1]),round(m[2])))
        fu=[]
        for z in Z:
            if not isinstance(z[0],int) or z[6][0]!='P':continue
            w=AT.get((z[0],z[1]));s=src(w) if w is not None else None
            if s is None:fu.append((z[6][1],'?',0,z[0],z[1],z[2],0,0));continue
            n=next((n for n,I in enumerate(s.part) if z[2] in I),None)
            mine=[l for l in s.r['lab'] if l and l[0]=='M']
            for a,m in enumerate(s.M):
                if s.mark[a] is None and m[0][0]!='W' and (s.own[a]==n):fu.append((z[6][1],m[0],round(m[1]-(s.P[n][0] if n is not None else 0)),z[0],z[1],z[2],abs(z[3])>1,round(m[2])))
        A=collections.Counter((j,t) for j,t,*_ in un);B=collections.Counter((j,t) for j,t,*_ in fu if t!='?')
        ex=B-A;lo=A-B
        if ex or lo:o.append((k,dict(ex),dict(lo),un,fu))
    return o
if __name__=='__main__':
    ks=sorted({k for v in q.PICK.values() for k in v.values() if k!=-1 and q.COMP[k][0]},key=lambda k:q.XM[k][0]);R=[]
    with Pool(4) as p:
        for r in p.imap(go,[ks[i:i+300] for i in range(0,len(ks),300)]):R+=r
    pickle.dump(R,open('h1.pkl','wb'));print(len(ks),len(R))
    print(collections.Counter(t for r in R for (j,t),n in r[1].items()));print(collections.Counter(t for r in R for (j,t),n in r[2].items()));print('DONE')
