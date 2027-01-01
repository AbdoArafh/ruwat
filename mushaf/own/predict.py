"""Can the editor's moves be predicted? Each word's place in the print, guessed from the sharp scan in three ways, against its measured place."""
import pickle,numpy as np,lab
from multiprocessing import Pool
S=33.2/50*0+1
def f(p):
    a=pickle.load(open(f'pl/{p}.pkl','rb'));L=a if isinstance(a,list) else a[0];W=[]
    for r in L:
        if r['kind']!='one' or not r.get('cs') or r.get('line') is None:continue
        P=[np.concatenate([lab.flat(c) for c in s['c']]) for s in r['cs']];i=int(np.argmax([np.ptp(q[:,0])+np.ptp(q[:,1]) for q in P]));q=P[i];c=(q.min(0)+q.max(0))/2;m=r['m'];d=r['cs'][i]['d']
        W.append((r['line'],c[0],c[1],c[0]*m[0]*3+m[2]+d[0],c[1]*m[1]*3+m[3]+d[1]))
    if len(W)<40:return None
    W=np.array(W,float);o=[]
    for ax in(0,1):
        s,t=W[:,1+ax],W[:,3+ax];A=np.c_[s,np.ones(len(s))]
        k=np.ones(len(s),bool)
        for _ in range(4):
            c=np.linalg.lstsq(A[k],t[k],rcond=None)[0];e=t-A@c;k=abs(e-np.median(e))<4*np.median(abs(e))+.5
        g=e/3;ln=np.full(len(g),np.nan);nb=ln.copy()
        for l in set(W[:,0]):
            J=np.where(W[:,0]==l)[0]
            if len(J)<5:continue
            J=J[np.argsort(W[J,1])]
            for n,j in enumerate(J):
                O=J[J!=j];x=W[O,1];y=g[O];cc=np.polyfit(x,y,1);ln[j]=g[j]-np.polyval(cc,W[j,1])
                if 0<n<len(J)-1:a_,b_=J[n-1],J[n+1];w=(W[j,1]-W[a_,1])/(W[b_,1]-W[a_,1]+1e-9);nb[j]=g[j]-(g[a_]*(1-w)+g[b_]*w)
        o.append((g,ln,nb))
    return o
if __name__=='__main__':
    with Pool(2) as P:R=[r for r in P.map(f,range(3,605)) if r]
    print(len(R),'pages')
    for ax,n in((0,'across'),(1,'up/down')):
        for i,w in enumerate(('one rule for the page','rule from the rest of its line','from its two neighbours')):
            e=np.concatenate([r[ax][i] for r in R]);e=abs(e[~np.isnan(e)]);print(n,'|',w,'| n',len(e),'median %.2f 90%% %.2f 99%% %.2f  within1 %.0f%%'%(np.median(e),*np.percentile(e,(90,99)),100*(e<1).mean()))
