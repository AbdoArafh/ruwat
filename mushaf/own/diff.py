import json,collections,sys,pickle
W=json.load(open('repo/shared/words.json'));SL={int(k):v for k,v in json.load(open('repo/mushaf/shape_letters.json')).items()}
AL=json.load(open('repo/mushaf/alike.json'))
par={}
def find(a):
    while par.get(a,a)!=a:a=par[a]
    return a
for a,b in AL:
    if len(a)==len(b)==1:par[find(max(a[0],b[0]))]=find(min(a[0],b[0]))
start=[0]
for n in W['count']:start.append(start[-1]+n)
def words(b):
    """per Hafs word: list of drawn pieces of this mushaf [[c,x,y,style]..]; same as page_letters.Pages.drawn"""
    return DR[b]
def load(b):return json.load(open(f'w/{b}.json'))
H=load(10);ay={(s,int(v)):i for i,(s,v,_,_) in enumerate(H)}
def drawn(b):
    out=[[] for _ in range(start[-1])];pl=W['other'].get(str(b),{});ours=collections.defaultdict(set);th=collections.defaultdict(list);loose=0
    for s,v,_,_ in H:ours[s].add(v)
    for s,v,_,w in load(b):th[s].append((v,w))
    for s in range(1,115):
        before=0
        for end in sorted(ours[s]&{v for v,_ in th[s]}):
            ws=[w for v,x in th[s] if before<v<=end for w in x];f=start[ay[s,int(before)+1]];before=end
            rows=[list(j) for j in pl.get(str(start.index(f))) or [[i] for i in range(len(ws))]];used={j for r in rows for j in r}
            for j in range(len(ws)):
                if j not in used:loose+=1;k=next((i for i,r in enumerate(rows) if j-1 in r or j+1 in r),0);rows[k]=sorted(rows[k]+[j]);used.add(j)
            for i,r in enumerate(rows):out[f+i]=[ws[j] for j in r]
    return out,loose
if __name__=='__main__':
    D={}
    for b in W['books']:
        D[b],l=drawn(b);print(b,'loose',l,'empty',sum(not x for x in D[b]),'multi',sum(len(x)>1 for x in D[b]))
    pickle.dump(D,open('drawn.pkl','wb'))
    cnt=collections.Counter();ex={};per=collections.Counter();uniq=set()
    n=lambda ps:tuple(sorted((find(q[0]) for p in ps for q in p)))
    for b in D:
        if b==10:continue
        for i,(x,h) in enumerate(zip(D[b],D[10])):
            a,c=collections.Counter(n(h)),collections.Counter(n(x))
            if a==c:continue
            k=(tuple(sorted((a-c).elements())),tuple(sorted((c-a).elements())));cnt[k]+=1;per[b]+=1;ex.setdefault(k,(b,i));uniq.add((i,n(x)))
    print(per);print('kinds',len(cnt),'uses',sum(cnt.values()),'distinct word drawings',len(uniq))
    c=0
    for k,v in cnt.most_common(45):
        c+=v;print(v,[(q,SL[q]) for q in k[0]],'->',[(q,SL[q]) for q in k[1]],ex[k])
    ma=[k for k in cnt if not any(SL[q] for q in k[0]+k[1])];print('marks only: kinds',len(ma),'uses',sum(cnt[k] for k in ma))
