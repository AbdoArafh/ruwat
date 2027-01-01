"""Words the source holds twice (once filled, once as an outline): one of each stroke, filled."""
import pickle,lab,numpy as np
def ar(q):f=lab.flat(q);x,y=f[:,0],f[:,1];return abs(np.dot(x,np.roll(y,-1))-np.dot(y,np.roll(x,-1)))/2
for p in range(1,605):
    ds=pickle.load(open(f'pl/{p}.pkl','rb'));hit=[]
    for d in ds:
        ch=0
        for c in d['cs']:
            if len(c['c'])<2:continue
            A=[ar(q) for q in c['c']];o=max(A);bad=[i for i,a in enumerate(A) if a<o and a>.72*o and i>0]
            if bad:c['c']=[q for i,q in enumerate(c['c']) if i not in bad];c['a']=o-sum(a for i,a in enumerate(A) if i not in bad and a<o);ch+=1
        K={};keep=[]
        for i,c in enumerate(d['cs']):
            k=tuple(round(float(v),1) for v in c['b']);j=next((j for j in keep if all(abs(a-b)<.3 for a,b in zip(d['cs'][j]['b'],c['b']))),None)
            if j is None:keep.append(i)
            else:
                ch+=1
                if d['cs'][j]['a']<c['a']:keep[keep.index(j)]=i
        if ch:
            if 'digits' in d:d['digits']=[keep.index(i) for i in d['digits'] if i in keep]
            hit.append((d['items'],d['kind'],len(d['cs']),len(keep),ch));d['cs']=[d['cs'][i] for i in keep]
    if hit:print(p,hit);pickle.dump(ds,open(f'pl/{p}.pkl','wb'),4)
