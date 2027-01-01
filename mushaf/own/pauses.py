import pickle,collections
use,M=pickle.load(open('models.pkl','rb'));P=lambda i:() if i<0 else tuple(sorted(m[0] for m in M[i][1] if m[0] in('W1','W2','W3','W4','W5','W?')))
h=[P(i) for i in use[10]];D={}
for b in use:
    D[b]={w:P(x) for w,x in enumerate(use[b]) if P(x)!=h[w]}
    print(b,len(D[b]),collections.Counter((h[w],q) for w,q in D[b].items()).most_common(6))
pickle.dump((h,D),open('pauses.pkl','wb'));print(collections.Counter(h))
# sizes of his own signs
META=pickle.load(open('meta.pkl','rb'));c=collections.Counter();last=None;pair=collections.Counter()
import numpy as np;T=collections.defaultdict(list)
for p,v in META.items():
    for r in v:
        if 'lab' in r:last=r
        elif r['k']=='waqf':
            b=r['box'];w=max(x[2] for x in b)-min(x[0] for x in b);hh=max(x[3] for x in b)-min(x[1] for x in b);L=[x for x,l in zip(last['box'],last['lab']) if l and l[0]=='P'];kd=(len(b),round(w/4),round(hh/4));pair[kd,h[last['it'][-1][1]]]+=1;T[h[last['it'][-1][1]]].append((min(b_[0] for b_ in b)-min(x[0] for x in L),max(b_[3] for b_ in b)-last['base']))
print(pair.most_common(40));print({k:np.percentile(np.array(v),[10,50,90],0).round(1).tolist() for k,v in T.items() if len(v)>20})
