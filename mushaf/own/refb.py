import put2
from refit import *
def w(p):
    cv2.setNumThreads(1);ds,I,T,W=load(p);log=[];ch=False
    for d in W:
        if d['kind']!='basmala' or p<3:continue
        o=own(I,T,d['G']);put(T,d['G'],-1);res=np.clip(I-T,0,1);sx,sy=d['m'][:2];cs=d['cs'];s0=(d['m'][:],[c['d'][:] for c in cs]);b=None
        ax=(min(c['b'][0] for c in cs)+max(c['b'][2] for c in cs))/2;ay=(min(c['b'][1] for c in cs)+max(c['b'][3] for c in cs))/2
        def go(ks,fs,cx,cy,rx,ry):
            B=None
            for k in ks:
                for f in fs:
                    t,x0,y0,m=put2.tmpl(cs,f,k);r=put2.find(res,t,cx-t.shape[1]/2,cy-t.shape[0]/2,rx,ry)
                    if B is None or r[0]>B[0]:B=(r[0],f,k,r[1]+m-x0*f*3,r[2]+m-y0*k*3)
            return B
        b=go(sy*np.arange(.84,1.17,.04),sx*np.arange(.84,1.17,.04),ax*sx*3+d['m'][2],ay*sy*3+d['m'][3],60,24)
        b=go(b[2]*np.arange(.98,1.021,.01),b[1]*np.arange(.98,1.021,.01),ax*b[1]*3+b[3],ay*b[2]*3+b[4],8,8)
        d['m']=list(b[1:])
        for c in cs:c['d']=[0.,0.]
        for _ in range(2):
            G=[draw(I.shape,d,[c]) for c in cs];A=np.zeros(I.shape,'f4')
            for g in G:put(A,g,1)
            for c,g in zip(cs,G):
                put(A,g,-1);t,x0,y0,m=put2.tmpl([c],*d['m'][:2]);X=x0*d['m'][0]*3+d['m'][2]+c['d'][0]-m;Y=y0*d['m'][1]*3+d['m'][3]+c['d'][1]-m;r=put2.find(np.clip(res-A*1.1,0,1),t,X,Y,12,9)
                if r[0]>.7 and r[0]>r[3]+.02:c['d']=[c['d'][0]+r[1]-X,c['d'][1]+r[2]-Y]
                c['s']=max(r[0],r[3]);put(A,draw(I.shape,d,[c]),1)
        g=draw(I.shape,d);put(T,g,1);n=own(I,T,g)
        if n>o+.01:ch=True;d['score']=b[0];log.append((p,round(o,2),round(n,2),round(b[1]/sx,2),round(b[2]/sy,2)));d['G']=g
        else:put(T,g,-1);d['m'],q=s0;[c.__setitem__('d',v) for c,v in zip(cs,q)];put(T,d['G'],1);log.append((p,round(o,2),'kept',round(n,2)))
    for d in ds:
        d.pop('G',None)
        for c in d['cs']:c.pop('F',None)
    if ch:pickle.dump(ds,open(f'pl/{p}.pkl','wb'),4)
    return log
if __name__=='__main__':
    P=sorted({r[1] for r in pickle.load(open('own.pkl','rb')) if r[3]=='basmala'})
    with Pool(4) as q:L=[x for l in q.imap_unordered(w,P) for x in l]
    print(len(L),sum(l[2]=='kept' for l in L));print(sorted(L,key=lambda l:l[2] if l[2]!='kept' else l[1])[:60])
