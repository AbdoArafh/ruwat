import pickle,sys,numpy as np,cv2,collections
from multiprocessing import Pool
import put2,lab
from refit import *
def cx(d):return (min(c['b'][0] for c in d['cs'])+max(c['b'][2] for c in d['cs']))/2
def page(a):
    p,bad=a;cv2.setNumThreads(1);ds,I,T,W=load(p);key=lambda d:(d['line'],d['kind'],tuple(d['items']))
    for d in W:d['own']=own(I,T,d['G'])
    B=[d for d in W if d['own']<.66 and d['kind'] in('one','two','split') or d['own']<.5 and d['kind'] in('ayah','waqf')];log=[]
    if p==31:B=[d for d in B if d['own']<.3]
    for d in B:put(T,d['G'],-1)
    for d in sorted(B,key=lambda d:-len(d['cs'])):
        put2.U=3;L=[e for e in W if e['line']==d['line'] and e['kind']in('one','two','split') and e not in B];res=np.clip(I-T,0,1);old=(d['m'][:],[c['d'][:] for c in d['cs']],d['own'],d['G'])
        L.sort(key=lambda e:abs(cx(e)-cx(d)));best=None
        if d['kind']=='ayah':
            g=[d['cs'][i] for i in d['digits']];
            if not g:continue
            sx,sy=put2.np.median([e['m'][0] for e in L]),np.median([e['m'][1] for e in L]);C=[]
            for k in(1,.95,.9,1.05,.85,.8):
                t,x0,y0,m=put2.tmpl(g,sx*k,sy*k);r=put2.find(res,t,d['frame'][0]*3+1.5-t.shape[1]/2,d['frame'][1]*3+5-t.shape[0]/2,14,14);C.append((r[0]-.1*abs(k-1),sx*k,sy*k,r[1]+m-x0*sx*k*3,r[2]+m-y0*sy*k*3))
            cs=g
        elif d['kind']=='waqf':
            e=next((e for e in W if e['items'] and e['kind']=='one' and ('W',d.get('of')) in e['items']),L[0]);C=[];cs=d['cs']
            for k in(1,.95,.9,.85,1.05):
                sx,sy=e['m'][0]*k,e['m'][1]*k;t,x0,y0,m=put2.tmpl(cs,sx,sy);X=cx(d)*e['m'][0]*3+e['m'][2];Y=(y0+max(c['b'][3] for c in cs))/2*e['m'][1]*3+e['m'][3];r=put2.find(res,t,X-t.shape[1]/2,Y-t.shape[0]/2,70,40);C.append((r[0]-.1*abs(k-1),sx,sy,r[1]+m-x0*sx*3,r[2]+m-y0*sy*3))
        else:
            C=[];cs=d['cs'];xs=sorted(L,key=cx);l=[e for e in xs if cx(e)<cx(d)][-1:];r_=[e for e in xs if cx(e)>cx(d)][:1]
            n=l+r_;base=np.median([e['y']*e['m'][1]*3+e['m'][3] for e in n]);lo=min([cx(d)*e['m'][0]*3+e['m'][2] for e in n])-60;hi=max([cx(d)*e['m'][0]*3+e['m'][2] for e in n])+60;sx0=np.median([e['m'][0]*e['s'] for e in L])/d['s'];sy0=np.median([e['m'][1]*e['s'] for e in L])/d['s']
            for k in np.arange(.66,1.16,.03):
              for f in(.94,1,1.06):
                sx,sy=sx0*k*f,sy0*k;t,x0,y0,m=put2.tmpl(cs,sx,sy);X=(lo+hi)/2;r=put2.find(res,t,X-t.shape[1]/2,base-(d['y']-y0)*sy*3-m,(hi-lo)/2,13);C.append((r[0]-.12*abs(k-1)-.1*abs(f-1),sx,sy,r[1]+m-x0*sx*3,r[2]+m-y0*sy*3))
        b=max(C,key=lambda c:c[0])
        d['m']=list(b[1:]);
        for c in d['cs']:c['d']=[0.,0.]
        # strokes inside
        for c in cs:
            t,x0,y0,m=put2.tmpl([c],d['m'][0],d['m'][1]);X=x0*d['m'][0]*3+d['m'][2]-m;Y=y0*d['m'][1]*3+d['m'][3]-m;r2=res-0
            o=np.zeros(I.shape,'f4')
            for e in cs:
                if e is not c:put(o,draw(I.shape,d,[e]),1)
            r=put2.find(np.clip(res-o*1.1,0,1),t,X,Y,*((9,4) if c['a']>22 else (15,9)));c['s']=r[3]
            if r[0]>.72 and r[0]>r[3]+.04:c['d']=[r[1]-X,r[2]-Y];c['s']=r[0]
        d['G']=draw(I.shape,d,cs);z=T.copy();put(z,d['G'],1);new=own(I,z,d['G'])
        if new<old[2]+.03:
            d['m'],q,_,d['G']=old
            for c,s in zip(d['cs'],q):c['d']=s
            new=old[2]
        else:d['score']=max(b[0],new);d['redo']=b[2]/max(1e-6,sy0) if d['kind']=='one' else 1
        put(T,d['G'],1);log.append((p,d['line'],d['kind'],d['items'][0][1] if d['items'] else d.get('of'),round(old[2],2),round(new,2)))
    for d in ds:
        for k in('G','own'):d.pop(k,None)
        for c in d['cs']:c.pop('F',None)
    if B:pickle.dump(ds,open(f'pl/{p}.pkl','wb'),4)
    return log
if __name__=='__main__':
    R=pickle.load(open('own.pkl','rb'));P=sorted({r[1] for r in R if r[0]<.66 and r[3]!='basmala'})
    with Pool(4) as q:L=[x for l in q.imap_unordered(page,[(p,0) for p in P]) for x in l]
    print(len(P),len(L));L.sort(key=lambda l:l[5]);print(*L,sep='\n')
