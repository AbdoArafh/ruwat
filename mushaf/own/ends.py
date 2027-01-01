"""After which Hafs word every ayah of every mushaf ends, and its number."""
import diff,json,collections,pickle
from diff import W,H,start,ay,load
out={}
for b in W['books']:
    pl=W['other'].get(str(b),{});ours=collections.defaultdict(set);th=collections.defaultdict(list);e={}
    for s,v,_,_ in H:ours[s].add(v)
    for s,v,n,w in load(b):th[s].append((v,n,w))
    for s in range(1,115):
        before=0
        for end in sorted(ours[s]&{v for v,_,_ in th[s]}):
            g=[(v,n,w) for v,n,w in th[s] if before<v<=end];ws=[x for q in g for x in q[2]];f=start[ay[s,int(before)+1]];last=start[ay[s,int(end)]+1]-1;before=end
            rows=[list(j) for j in pl.get(str(start.index(f))) or [[i] for i in range(len(ws))]];at={j:i for i,r in enumerate(rows) for j in r};j=0
            for k,(v,n,w) in enumerate(g):
                j+=len(w);q=j-1
                while q>=0 and q not in at:q-=1
                e[last if k==len(g)-1 else f+at.get(q,0)]=(s,n)
    out[b]=e;print(b,len(e),sum(len(load(b)) for _ in [0]),len(set(e)-set(out.get(10,e))) if 10 in out else '')
pickle.dump(out,open('ayends.pkl','wb'));h=out[10]
for b in out:print(b,'ends Hafs lacks',len(set(out[b])-set(h)),'Hafs ends it lacks',len(set(h)-set(out[b])),max(n for s,n in out[b].values()))
