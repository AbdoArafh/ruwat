from vec import *
import json,sys,pickle
from multiprocessing import Pool
def f(p):
    g=page(p);pickle.dump(g,open(f'v/{p}.pkl','wb'));return p,[(round(x['m'][0],8),round(x['m'][4],2),round(x['m'][5],2),len(x['C']),x['op'],tuple(round(v,2) for v in x['rgb'])) for x in g]
if __name__=='__main__':
    import os;os.makedirs('v',exist_ok=True)
    with Pool(4) as P:R=dict(P.imap_unordered(f,range(1,605),chunksize=8))
    pickle.dump(R,open('vc.pkl','wb'));K=json.load(open('../qtext/data/mushaf/hafs.json'));ps=K['page_starts']+[77432]
    bad=[];sc=collections.Counter()
    for p in range(1,605):
        a=sum(ps[p-1]<=x-1<ps[p] for x in K['ayah_starts'][1:]+[77432]);n=[x for x in R[p] if abs(x[0]-(.00063197))<3e-6 or p<3 and x[0]<.0008];st=sum(ps[p-1]<=m[0]<ps[p] and K['mark_types'][m[1]]['sign']=='۞' for m in K['marks'])
        for x in R[p]:sc[x[0]]+=1
        lines=len({x[2] for x in n});want=ps[p]-ps[p-1]+a
        if len(n)!=want+st and len(n)!=want:bad.append((p,len(n)-want,st,lines))
    print(len(bad),bad[:60]);print(sc.most_common(12))
