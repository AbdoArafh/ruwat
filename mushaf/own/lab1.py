import lab,pickle,sys,collections,numpy as np
from multiprocessing import Pool
def stats(res):
    X=collections.defaultdict(list)
    for r in res:
        for d in r:
            if 'lab' not in d:continue
            for c,l in zip(d['cs'],d['lab']):
                if l and l[0]=='M':b=c['b'];s=d['s'];X[l[2]].append((np.log((b[2]-b[0])/s+.3),np.log((b[3]-b[1])/s+.3),np.log(c['a']/s/s+.3)))
    out={}
    for k,v in X.items():
        v=np.array(v)
        if len(v)<8:continue
        m=np.median(v,0);out[k]=(m,np.maximum(1.4826*np.median(abs(v-m),0),.1))
    return out
def report(res):
    un=collections.Counter();mi=collections.Counter();n=0;t=0;ex=[];kd=collections.Counter()
    for r in res:
        for d in r:
            if 'lab' not in d:continue
            t+=1;a=[(round(c['b'][2]-c['b'][0],1),round(c['b'][3]-c['b'][1],1),round(c['a'],1)) for c,l in zip(d['cs'],d['lab']) if l is None]
            for q in d['miss']:mi[q[2] or 'part']+=1
            if a or d['miss']:n+=1;kd[(tuple(sorted('big%d'%(q[2]>14) for q in a)),tuple(sorted(str(q[2]) for q in d['miss'])))]+=1;ex.append((d['page'],d['items'][0][1],a,d['miss']))
            for q in a:un['big' if q[2]>14 else 'small']+=1
    print('words',t,'not all named',n,'unnamed strokes',dict(un),'missing',dict(mi));print(kd.most_common(40));return ex
def work(a):
    res=lab.one(a);out=[]
    P=collections.defaultdict(list)
    for d in res:
        if d['kind']=='miss':continue
        if d['kind']=='one' and d['items'][0][0]=='N':d['kind']='ayah'
        for c in d['cs']:c['b']=tuple(map(float,c['b']));c['a']=float(c['a']);c['c']=[[(o,[(round(float(x),3),round(float(y),3)) for x,y in v]) for o,v in q] for q in c['c']]
        P[d['page']].append(d)
    for p,d in P.items():pickle.dump(d,open(f'pg/{p}.pkl','wb'),4)
    return [(len(P),sum(len(x) for x in P.values()),[(d['items']) for d in res if d['kind']=='miss'])]
if __name__=='__main__':
    if sys.argv[1]=='all':
        R=pickle.load(open('valign.pkl','rb'));st=pickle.load(open('lab_t.pkl','rb'))[1];R.sort(key=lambda r:-len(r[2]));n=0
        pickle.dump(st,open('stat.pkl','wb'))
        with Pool(4) as P:
            for o in P.imap_unordered(work,[(r,st) for r in R],chunksize=1):n+=o[0][0];o[0][2] and print(o[0][2])
        print('pages',n);sys.exit()
    R=pickle.load(open('valign.pkl','rb'));k=int(sys.argv[1]);R=[r for r in R if r[0]%k==0 and (k==1 or r[0]<563)]
    R.sort(key=lambda r:-len(r[2]));st=pickle.load(open('lab_t.pkl','rb'))[1] if k==1 else {}
    with Pool(4) as P:
        for rnd in range(int(sys.argv[2])):
            res=P.map(lab.one,[(r,st) for r in R],chunksize=1);
            st=st if k==1 else stats(res);ex=report(res)
    for k_,v in sorted(st.items()):print(k_,np.exp(v[0]).round(1),v[1].round(2))
    for e in ex[:40]:print(e)
    pickle.dump((res,st),open('lab.pkl' if k==1 else 'lab_t.pkl','wb'))
