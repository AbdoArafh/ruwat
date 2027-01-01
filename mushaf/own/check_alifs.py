import pages as q,collections,pickle,fix,comp2 as c,numpy as np
from multiprocessing import Pool
def go(ks):
    o=collections.defaultdict(list)
    for k in ks:
        XP,M=q.XM[k][1]
        for z in q.close(k):
            if not isinstance(z[0],int) or z[6][0]!='P' or not fix.ckey(XP[z[6][1]]).endswith('A'):continue
            p=XP[z[6][1]]
            # signs that the app has by the alif (left end of the part)
            s=tuple(sorted({m[0] for m in M if p[0]-170<m[1]+m[3]/2<p[0]+270 and m[0][0]!='W' or m[0]=='WS' and p[0]-170<m[1]+m[3]/2<p[0]+270}))
            o[tuple(z[:3])].append((k,fix.ckey(p),s,p[4][0][1],round(float(z[3]),1)))
    return dict(o)
if __name__=='__main__':
    ks=sorted({k for v in q.PICK.values() for k in v.values() if k!=-1 and q.COMP[k][0]},key=lambda k:q.XM[k][0]);R=collections.defaultdict(list)
    with Pool(4) as p:
        for r in p.imap(go,[ks[i:i+300] for i in range(0,len(ks),300)]):
            for a,b in r.items():R[a]+=b
    pickle.dump(dict(R),open('h2.pkl','wb'));print(len(R));hd=fix.heads()
    B=[(s,x) for s,v in R.items() if s in hd for x in v if 'HZ' not in x[2] and 'WS' not in x[2]]
    print('hamza on a bare alif',len({x[0] for _,x in B}),collections.Counter((x[1],x[2],x[3]) for _,x in B).most_common(30));print('DONE')
