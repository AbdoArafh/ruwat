"""Basmalas: the sharp ones have other proportions, so width and height are fitted apart."""
import pickle,cv2,numpy as np,put2,sys
from multiprocessing import Pool
U=3
def f(p):
    ds=pickle.load(open(f'pl/{p}.pkl','rb'));L={}
    for d in ds:
        if d['kind']=='basmala':L.setdefault(d['line'],[]).append(d)
    if not L or p==1:return p,[]
    I=put2.dark(p);res=[]
    for l,D in L.items():
        cs=[c for d in D for c in d['cs']];b0=[min(c['b'][0] for c in cs),min(c['b'][1] for c in cs),max(c['b'][2] for c in cs),max(c['b'][3] for c in cs)]
        for c in cs:c['F']=[put2.lab.flat(q) for q in c['c']]
        # between the ink of the lines around it: rough place from the line below
        nx=[d for d in ds if d['line']==l+1 and 'm' in d and d['kind'] in('one','two')];base=np.median([(d['y']*d['m'][1]*U+d['m'][3])/U for d in nx]);bx=[(c['b'][k]*d['m'][0]*U+d['m'][2])/U for d in nx for c in d['cs'] for k in(0,2)];mid=405 if p%2==0 else 347
        if p==2:mid=479
        best=None;s=.5;J=cv2.resize(I,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);dy=62 if p>2 else 42
        # the printed one has a longer stroke in the first word
        W=max(D,key=lambda d:max(c['b'][2] for c in d['cs'])) if p>2 else None
        if W:
            w0=min(c['b'][0] for c in W['cs']);w1=max(c['b'][2] for c in W['cs']);za,zb=w0+.56*(w1-w0),w0+.87*(w1-w0);dl=.0
            for c in W['cs']:c['c0']=c['c']
            W['z']=(za,zb)
        def warp(dl):
            za,zb=W['z'];fx=lambda x:x+dl*min(1,max(0,(x-za)/(zb-za)))
            for c in W['cs']:
                c['c']=[[(o,[(fx(a),y) for a,y in q]) for o,q in k] for k in c['c0']];c['F']=[put2.lab.flat(q) for q in c['c']];a=np.concatenate(c['F']);c['b']=(a[:,0].min(),a[:,1].min(),a[:,0].max(),a[:,1].max())
            W['warp']=dl
        if W:warp(36.)
        def go(KX,KY,fine):
            nonlocal best
            for kx in KX:
                for ky in KY:
                    t,x0,y0,m=put2.tmpl(cs,kx,ky);h,w=t.shape;ex,ey=(mid*U-w/2,(base-dy)*U-h*.62) if not fine else fine
                    if not fine:
                        t2=cv2.resize(t,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);r=put2.find(J,t2,ex*s,ey*s,45*U*s,16*U*s);r=(r[0],r[1]/s,r[2]/s)
                    else:r=put2.find(I,t,best[3]+best[5]/2-w/2,best[4]+best[6]/2-h/2,10,10)
                    if best is None or r[0]>best[0]:best=(r[0],kx,ky,r[1],r[2],w,h,m-x0*kx*U,m-y0*ky*U)
        S=1. if p>2 else .72
        go(np.arange(1.14,1.23,.02) if p>2 else np.arange(.84,1.5,.04)*S,np.arange(1.1,1.2,.03) if p>2 else np.arange(1.,1.6,.06)*S,None);b=best;go(b[1]+np.arange(-.03,.031,.01),b[2]+np.arange(-.04,.041,.02),(1,1))
        if W:
            z=None
            for dl in np.arange(32,41,2.):
                warp(dl);t,x0,y0,m=put2.tmpl(cs,best[1],best[2]);r=put2.find(I,t,x0*best[1]*U+best[3]+best[7]-m,y0*best[2]*U+best[4]+best[8]-m,24,6)
                if z is None or r[0]>z[0]:z=(r[0],dl,r[1],r[2])
            warp(z[1]);b=None
            for kx in best[1]+np.arange(-.02,.021,.01):
                for ky in best[2]+np.arange(-.04,.041,.02):
                    t,x0,y0,m=put2.tmpl(cs,kx,ky);r=put2.find(I,t,z[2],z[3],14,8)
                    if b is None or r[0]>b[0]:b=(r[0],kx,ky,r[1],r[2],0,0,m-x0*kx*U,m-y0*ky*U)
            best=b
        for d in D:
            x0,y0=min(c['b'][0] for c in d['cs']),min(c['b'][1] for c in d['cs']);d['m']=[best[1],best[2],best[3]+best[7],best[4]+best[8]];d['score']=best[0];d['redo']=1
            t,x0,y0,m=put2.tmpl(d['cs'],best[1],best[2]);r=put2.find(I,t,x0*best[1]*U+d['m'][2]-m,y0*best[2]*U+d['m'][3]-m,14,8)
            if r[0]>.6:d['m'][2]=r[1]+m-x0*best[1]*U;d['m'][3]=r[2]+m-y0*best[2]*U;d['score']=r[0]
            for c in d['cs']:c['d']=[0.,0.];c['s']=d['score']
            big=[]
            for c in d['cs']:
                t,x0,y0,m=put2.tmpl([c],best[1],best[2]);ex=x0*best[1]*U+d['m'][2]-m;ey=y0*best[2]*U+d['m'][3]-m
                if c['a']>9:
                    r=put2.find(I,t,ex,ey,16,8)
                    if r[0]>.8:c['d']=[r[1]-ex,r[2]-ey];c['s']=r[0];big.append(((c['b'][0]+c['b'][2])/2,c))
            for c in d['cs']:
                if c['a']<=9 and big:
                    n=min(big,key=lambda b:abs(b[0]-(c['b'][0]+c['b'][2])/2))[1]['d'];t,x0,y0,m=put2.tmpl([c],best[1],best[2]);ex=x0*best[1]*U+d['m'][2]-m+n[0];ey=y0*best[2]*U+d['m'][3]-m+n[1];r=put2.find(I,t,ex,ey,9,8);c['d']=[r[1]-ex+n[0],r[2]-ey+n[1]] if r[0]>.72 else list(n);c['s']=r[0]
        res.append((l,round(best[0],2),round(best[1],2),round(best[2],2),W and W['warp'],[round(d['score'],2) for d in D]))
    for d in ds:
        for c in d['cs']:c.pop('F',None);c.pop('c0',None)
    pickle.dump(ds,open(f'pl/{p}.pkl','wb'),4);return p,res
if __name__=='__main__':
    cv2.setNumThreads(1);P=[int(x) for x in sys.argv[1:]] or range(2,605)
    with Pool(3) as q:
        for r in q.imap_unordered(f,P):
            if r[1]:print(r,flush=True)
