"""Placed pages -> light records: every word with its strokes (where, what), without the outlines."""
import pickle,collections,sys,os,numpy as np
from multiprocessing import Pool
import lab
U=3;ST=pickle.load(open('stat.pkl','rb'))
ST['DA']=(ST['DA'][0],np.maximum(ST['DA'][1],.12))
def box(d,c):
    m=d['m'];X=lambda x:(x*m[0]*U+m[2]+c['d'][0])/U;Y=lambda y:(y*m[1]*U+m[3]+c['d'][1])/U;b=c['b'];return (X(b[0]),Y(b[1]),X(b[2]),Y(b[3]))
def work(p):
    lab.STAT.clear();lab.STAT.update(ST);ds=pickle.load(open(f'pl/{p}.pkl','rb'));out=[]
    for i,d in enumerate(ds):
        if 'm' not in d and d['kind']!='ayah':continue
        r=dict(k=d['kind'],line=d['line'],it=d['items'],i=i)
        if d['kind']=='ayah':r.update(frame=d['frame'],fs=d['fs'],digits=d.get('digits',[]),box=[box(d,c) for c in d['cs']] if 'm' in d else None);out.append(r);continue
        r['box']=[box(d,c) for c in d['cs']];r['a']=[c['a'] for c in d['cs']];r['sc']=round(float(d['score']),3);r['s']=[round(float(c.get('s',1)),2) for c in d['cs']]
        r['base']=(d['y']*d['m'][1]*U+d['m'][3])/U;r['kx']=d['m'][0]*d['s'];r['ky']=d['m'][1]*d['s']
        if d['items'] and d['items'][0][0]=='W':
            l,m,_=lab.label([t[1] for t in d['items']],d['cs'],d['y'],d['s']);r['lab']=l;r['miss']=m
        out.append(r)
    return p,out
if __name__=='__main__':
    P=[int(f[:-4]) for f in os.listdir('pl')]
    with Pool(4) as q:R=dict(q.imap_unordered(work,P,chunksize=4))
    pickle.dump(R,open('meta.pkl','wb'),4);n=sum('lab' in r for v in R.values() for r in v);un=collections.Counter();mi=collections.Counter()
    for v in R.values():
        for r in v:
            if 'lab' in r:
                for a,l in zip(r['a'],r['lab']):
                    if l is None:un['big' if a>14 else 'small' if a>1.5 else 'speck']+=1
                H=lab.H[r['it'][0][1]]
                for q in r['miss']:mi[H[1][q[1]][0] if q[0]=='M' and len(r['it'])==1 else 'part']+=1
    print(len(R),'pages',n,'words, unnamed',dict(un),'missing',dict(mi))
