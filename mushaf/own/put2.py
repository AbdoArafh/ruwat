"""Printed places: each stroke of the sharp outlines is moved to where it stands on the scan of the print."""
import pickle,sys,numpy as np,cv2,collections,json
from multiprocessing import Pool
import lab
U=3
def poly(c,pts=None):return lab.flat(c)
def render(shape,cs,f):
    """cs strokes, f(x,y arrays)->print px; adds ink to a U-times picture"""
    z=np.zeros(shape,'u1')
    for c in cs:
        for i,q in enumerate(c['F']):
            p=np.stack(f(q[:,0],q[:,1]),1)*U;cv2.fillPoly(z,[np.round(p*16).astype('i4')],0 if i else 255,cv2.LINE_AA,4)
    return z
def tmpl(cs,sx,sy):
    x0=min(c['b'][0] for c in cs);y0=min(c['b'][1] for c in cs);x1=max(c['b'][2] for c in cs);y1=max(c['b'][3] for c in cs);m=4
    w,h=int((x1-x0)*sx*U)+2*m+2,int((y1-y0)*sy*U)+2*m+2
    z=render((h,w),cs,lambda X,Y:((X-x0)*sx+m/U,(Y-y0)*sy+m/U));return cv2.GaussianBlur(z,(0,0),1.15).astype('f4')/255,x0,y0,m
def find(I,t,x,y,rx,ry):
    """best place of template with its corner expected at (x,y) in U pixels"""
    h,w=t.shape;X,Y=int(round(x-rx)),int(round(y-ry));X2,Y2=int(round(x+rx))+w,int(round(y+ry))+h
    if X<0 or Y<0 or X2>I.shape[1] or Y2>I.shape[0]:return -1,x,y,-1
    r=cv2.matchTemplate(I[Y:Y2,X:X2],t,cv2.TM_CCORR_NORMED);j,i=np.unravel_index(r.argmax(),r.shape);s=float(r[j,i])
    def sub(a,b,c):
        d=a-2*b+c;return 0 if d>=0 else .5*(a-c)/d
    dx=sub(r[j,i-1],r[j,i],r[j,i+1]) if 0<i<r.shape[1]-1 else 0;dy=sub(r[j-1,i],r[j,i],r[j+1,i]) if 0<j<r.shape[0]-1 else 0
    yy,xx=min(max(int(round(y))-Y,0),r.shape[0]-1),min(max(int(round(x))-X,0),r.shape[1]-1)
    return s,X+i+dx,Y+j+dy,float(r[yy,xx])
def dark(p):
    a=cv2.imread(f'pr/{p}.png');g=a.astype('f4').min(2) if False else cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype('f4');d=np.clip((190-g)/150,0,1)
    b=a[...,0].astype('f4');rgb=a.astype('f4');sat=rgb.max(2)-rgb.min(2);d[sat>70]*=.3
    return np.clip(cv2.resize(d,None,fx=U,fy=U,interpolation=cv2.INTER_CUBIC),0,1)
f_=cv2.imread('../kf2/frame.png').astype('f4')[...,0];f_=cv2.resize(np.clip((235-f_)/150,0,1),(68*U,68*U),interpolation=cv2.INTER_AREA)
q_=np.argwhere(f_>.35);FR=f_[16*U:52*U+3,15*U:53*U]
def BL(p):
    global _b
    if _b[0]!=p:a=cv2.imread(f'pr/{p}.png').astype('f4')[...,0];_b=(p,cv2.resize(np.clip((235-a)/150,0,1),None,fx=U,fy=U,interpolation=cv2.INTER_CUBIC))
    return _b[1]
_b=(0,None)
def page(a):
    p,ds=a;I=dark(p);S=I.shape
    if p<3:
        yy,xx=np.mgrid[:S[0],:S[1]];cx,cy=((280,537) if p==1 else (479,537));I=I*((yy/U-cy)**2+(xx/U-cx)**2<172**2)
    for d in ds:
        for c in d['cs']:c['F']=[lab.flat(q) for q in c['c']]
    # 1. the whole page: offset of the average scale
    s_=float(np.median([d['s'] for d in ds]));sx0,sy0=1.398/s_,1.392/s_;allc=[c for d in ds if d['kind']!='ayah' for c in d['cs']];best=None;q=.25
    small=cv2.resize(I,None,fx=q,fy=q,interpolation=cv2.INTER_AREA)
    for sx in(np.array([.97,.985,1,1.015,1.03]) if p>2 else np.array([1.02,1.04,1.06]))*sx0:
        t,x0,y0,m=tmpl(allc,sx,sy0 if p>2 else sx*sy0/sx0);t=cv2.resize(t,None,fx=q,fy=q,interpolation=cv2.INTER_AREA);pad=cv2.copyMakeBorder(small,60,60,60,60,cv2.BORDER_CONSTANT,value=0)
        if pad.shape[0]<t.shape[0] or pad.shape[1]<t.shape[1]:continue
        r=cv2.matchTemplate(pad,t,cv2.TM_CCORR_NORMED);j,i=np.unravel_index(r.argmax(),r.shape)
        if best is None or r[j,i]>best[0]:best=(float(r[j,i]),sx,(i-60)/q+m-x0*sx*U,(j-60)/q+m-y0*(sy0 if p>2 else sx*sy0/sx0)*U)
    if best is None:return p,None,None
    sc,sx,ox,oy=best;sy0=sy0 if p>2 else sx*sy0/sx0;log=dict(page=round(sc,3),scale=round(sx/sx0,3))
    # 2. each line: own stretch and place
    L=collections.defaultdict(list)
    for d in ds:L[d['line']].append(d)
    def fit(D,dx,dy,rx,ry,ks):
        cs=[c for d in D if d['kind'] in('one','two','split','basmala') for c in d['cs']] or [c for d in D for c in d['cs']];b=None
        for k in ks:
            t,x0,y0,m=tmpl(cs,sx*k,sy0);cx=(min(c['b'][0] for c in cs)+max(c['b'][2] for c in cs))/2
            ex=cx*sx*U+ox-(cx-x0)*sx*k*U-m+dx;ey=y0*sy0*U+oy-m+dy;r=find(I,t,ex,ey,rx,ry)
            if b is None or r[0]>b[0]:b=(r[0],sx*k,r[1]+m-x0*sx*k*U,r[2]+m-y0*sy0*U,r[1]-ex+dx,r[2]-ey+dy)
        return b
    # the surest line first; from there outwards, each line says where the next one is
    KS=np.arange(.94,1.061,.01);G={l:fit(D,0,0,30,14 if p>2 else 46,(.97,1.,1.03)) for l,D in L.items()};B={};o=sorted(L);c=max(o,key=lambda l:G[l][0]*(1 if len(L[l])>3 else .7));B[c]=fit(L[c],0,0,30,14 if p>2 else 46,KS)
    for way in(1,-1):
        seq=[l for l in (o if way>0 else o[::-1]) if (l-c)*way>0]
        for l in seq:
            pr=[x for x in o if x in B and (l-x)*way>0 and B[x][0]>.42];pr=sorted(pr,key=lambda x:abs(x-l))[:3] or [c];n1=pr[0];dy=B[n1][5];dx=B[n1][4]
            sl=[(B[a][5]-B[b_][5])/(a-b_) for a in pr for b_ in pr if a>b_];dy2=dy+(float(np.median(sl))*(l-n1) if sl else 0)
            B[l]=max((fit(L[l],dx,y,34,15,KS) for y in {round(dy,1),round(dy2,1)}),key=lambda b:b[0])
            if B[l][0]<.45:
                z=fit(L[l],dx,dy2,60,48,KS);B[l]=z if z[0]>B[l][0]+.12 else B[l]
    for l,D in L.items():
        b=B[l]
        # 3. each word
        for d in D:
            if not d['cs']:continue
            t,x0,y0,m=tmpl(d['cs'],b[1],sy0);ex=x0*b[1]*U+b[2]-m;ey=y0*sy0*U+b[3]-m
            r=find(I,t,ex,ey,24,6);r2=find(I,t,ex,ey,54,6) if r[0]<.9 else r;r=r2 if r2[0]>r[0]+.08 else r
            if r[0]<.6:r=(r[0],ex,ey,r[0])
            d['m']=[b[1],sy0,r[1]+m-x0*b[1]*U,r[2]+m-y0*sy0*U];d['score']=r[0]
            for c in d['cs']:c['d']=[0.,0.]
        # words that did not fit: from the nearest one that did, further away and in other sizes
        ok=[d for d in D if d.get('score',0)>=.72 and d['kind']!='ayah'];X=lambda d:(min(c['b'][0] for c in d['cs'])+max(c['b'][2] for c in d['cs']))/2
        for d in sorted([d for d in D if d['cs'] and d['score']<.72 and d['kind']!='ayah'],key=lambda d:min([abs(X(d)-X(e)) for e in ok] or [0])):
            n_=min(ok,key=lambda e:abs(X(d)-X(e))) if ok else None;px,py=(n_['m'][2],n_['m'][3]+(n_['m'][1]-sy0)*0) if n_ else (b[2],b[3]);big=None
            for k in ((1.,) if d['kind']=='waqf' else (1.,.95,1.05,.9,.85,.8,.75,.7)):
                t,x0,y0,m=tmpl(d['cs'],b[1]*k,sy0*k);h,w=t.shape;cx=X(d)*b[1]*U+px;yb=d['y']*sy0*U+py;ex=cx-w/2;ey=yb-(d['y']-y0)*sy0*k*U-m
                q_=find(I,t,ex,ey,70 if d['kind']!='waqf' else 30,16)
                if big is None or q_[0]>big[0]+(.05 if k in(.95,1.05,.9) else .1 if k!=1 else 0):big=(q_[0],k,q_[1]+m-x0*b[1]*k*U,q_[2]+m-y0*sy0*k*U)
            if big[0]>d['score']+.04:
                d['m']=[b[1]*big[1],sy0*big[1],big[2],big[3]];d['score']=big[0];d['redo']=big[1]
                if big[0]>.8 and big[1]==1:ok.append(d)
        log.setdefault('lines',[]).append((l,round(b[0],3),round(b[1]/sx,3)))
        # neighbours should agree: a word far from both neighbours goes back between them
        W=[d for d in D if 'm' in d and d['kind']!='ayah'];off=np.array([d['m'][2]-b[2] for d in W]);med=np.array([np.median(np.delete(off[max(0,i-2):i+3],min(i,2))) if len(off)>1 else 0 for i in range(len(off))])
        for d,o,mm in zip(W,off,med):
            if abs(o-mm)>13:
                t,x0,y0,m=tmpl(d['cs'],b[1],sy0);r=find(I,t,x0*b[1]*U+b[2]+mm-m,y0*sy0*U+b[3]-m,9,6);
                if r[0]>d['score']-.06:d['m'][2]=r[1]+m-x0*b[1]*U;d['m'][3]=r[2]+m-y0*sy0*U;d['score']=r[0]
        # his frame round the ayah number, then the digits inside it
        for d in D:
            if d['kind']!='ayah':continue
            nb=[w for w in W];cx=(min(c['b'][0] for c in d['cs'])+max(c['b'][2] for c in d['cs']))/2;cy=(min(c['b'][1] for c in d['cs'])+max(c['b'][3] for c in d['cs']))/2;d['mid']=[cx,cy]
            near=min(W,key=lambda w:abs((w['cs'][0]['b'][0]+w['cs'][0]['b'][2])/2-cx))['m'][2] if W else b[2]
            ex,ey=cx*b[1]*U+near,cy*sy0*U+b[3];FR_=FR if p>2 else cv2.resize(FR,None,fx=.69,fy=.69,interpolation=cv2.INTER_AREA);h,w=FR_.shape;r=find(BL(p),FR_,ex-w/2,ey-h/2,45,14);d['frame']=[(r[1]+w/2)/U,(r[2]+h/2)/U];d['fs']=r[0]
            g=[c for c in d['cs'] if c['b'][0]>cx-10*s_ and c['b'][2]<cx+10*s_ and c['b'][1]>cy-9*s_ and c['b'][3]<cy+9*s_ and c['a']>1.5];d['digits']=[i for i,c in enumerate(d['cs']) if any(c is e for e in g)]
            if g:
                t,x0,y0,m=tmpl(g,sx0,sy0);gx=(min(c['b'][0] for c in g)+max(c['b'][2] for c in g))/2;gy=(min(c['b'][1] for c in g)+max(c['b'][3] for c in g))/2
                r=find(I,t,(d['frame'][0]+(.5 if p>2 else .3))*U-t.shape[1]/2,(d['frame'][1]+(1.7 if p>2 else 1.1))*U-t.shape[0]/2,9,9);d['m']=[sx0,sy0,r[1]+m-x0*sx0*U,r[2]+m-y0*sy0*U];d['score']=r[0]
    # 4. strokes that moved inside their word
    f=lambda d,c:(lambda X,Y:((X*d['m'][0]*U+d['m'][2]+c['d'][0])/U,(Y*d['m'][1]*U+d['m'][3]+c['d'][1])/U))
    allc=[(d,c) for d in ds if 'm' in d for i,c in enumerate(d['cs']) if d['kind']!='ayah' or i in d['digits']]
    moved=0
    for sweep in range(2):
        T=np.zeros(S,'f4');one=[]
        for d,c in allc:
            t,x0,y0,m=tmpl([c],d['m'][0],d['m'][1]);X=x0*d['m'][0]*U+d['m'][2]+c['d'][0]-m;Y=y0*d['m'][1]*U+d['m'][3]+c['d'][1]-m;one.append((t,X,Y))
            i,j=int(round(X)),int(round(Y))
            if i>=0 and j>=0 and j+t.shape[0]<=S[0] and i+t.shape[1]<=S[1]:T[j:j+t.shape[0],i:i+t.shape[1]]+=t
        for (d,c),(t,X,Y) in zip(allc,one):
            i,j=int(round(X)),int(round(Y));h,w=t.shape;R=18
            if d['kind']=='ayah' or i<R or j<R or j+h+R>S[0] or i+w+R>S[1]:continue
            ex=T[j-R:j+h+R,i-R:i+w+R].copy();ex[R:R+h,R:R+w]-=t;res=np.clip(I[j-R:j+h+R,i-R:i+w+R]-ex*1.1,0,1)
            big=c['a']>22;rx,ry=(9,4) if big else (15,9);r=find(res,t,R+X-i,R+Y-j,rx,ry);c['s']=r[3]
            if r[0]>.72 and r[0]>r[3]+(.02 if big else .05):
                nx,ny=r[1]-(R+X-i),r[2]-(R+Y-j)
                if abs(c['d'][0]+nx)<20 and abs(c['d'][1]+ny)<14:
                    c['d'][0]+=nx;c['d'][1]+=ny;c['s']=r[0];moved+=1;T[j:j+h,i:i+w]-=t;a,b_=int(round(X+nx)),int(round(Y+ny));T[b_:b_+h,a:a+w]+=t
    log['moved']=moved;s=[c.get('s',1) for d,c in allc if d['kind']!='ayah'];log['fs']=round(min([d['fs'] for d in ds if 'fs' in d] or [1]),2);log['far']=[(d['line'],d['items'][0] if d['items'] else d['kind'],round(d['score'],2)) for d in ds if d.get('score',1)<.8 and d['kind']!='ayah'];log['median']=round(float(np.median(s)),3);log['low']=sum(x<.75 for x in s);log['n']=len(s)
    # what is printed and not covered
    T=np.zeros(S,'f4')
    for d,c in allc:
        t,x0,y0,m=tmpl([c],d['m'][0],d['m'][1]);i,j=int(round(x0*d['m'][0]*U+d['m'][2]+c['d'][0]-m)),int(round(y0*d['m'][1]*U+d['m'][3]+c['d'][1]-m))
        if i>=0 and j>=0 and j+t.shape[0]<=S[0] and i+t.shape[1]<=S[1]:T[j:j+t.shape[0],i:i+t.shape[1]]+=t
    for d in ds:
        for c in d['cs']:c.pop('F',None)
    return p,ds,(log,T)
def load(pages):return {p:pickle.load(open(f'pg/{p}.pkl','rb')) for p in pages}
def run(p):
    try:
        _,ds,lt=page((p,load([p])[p]))
        if ds is None:return p,'none'
        pickle.dump(ds,open(f'pl/{p}.pkl','wb'),4);return p,lt[0]
    except Exception as e:
        import traceback;return p,traceback.format_exc()[-300:]
if __name__=='__main__':
    
    if sys.argv[1]=='all':
        import os;cv2.setNumThreads(1);os.makedirs('pl',exist_ok=True);todo=[p for p in range(1,605) if not os.path.exists(f'pl/{p}.pkl')]
        with Pool(4) as P:
            for r in P.imap_unordered(run,todo):print(r,flush=True)
        sys.exit()
    pages=[int(x) for x in sys.argv[1:]];P=load(set(pages))
    for p in pages:
        _,ds,lt=page((p,P[p]))
        if ds is None:print(p,'none');continue
        log,T=lt;I=dark(p);print(p,log);o=np.stack([1-np.clip(T,0,1),1-I,1-I],2);o[...,0]=np.minimum(o[...,0],1);cv2.imwrite(f'put{p}.png',(np.stack([1-I*.9,1-I*.9-.0,1-np.clip(T,0,1)*.9],2)*255).astype('u1'))
