"""Samples: the app's drawing, his Hafs word, and the composed word."""
import pickle,sys,random,numpy as np,cv2,functools,json
import lab
H_,X_,PICK,_=pickle.load(open('cm.pkl','rb'));META=pickle.load(open('meta.pkl','rb'))
@functools.lru_cache(60)
def pl(p):return pickle.load(open(f'pl/{p}.pkl','rb'))
U=3
def pts(p,i,j):
    d=pl(p)[i];c=d['cs'][j];m=d['m'];o=[]
    for q in c['c']:
        f=lab.flat(q);o.append(np.stack([(f[:,0]*m[0]*U+m[2]+c['d'][0])/U,(f[:,1]*m[1]*U+m[3]+c['d'][1])/U],1))
    return o
def shape_(k,w,h,x,y):
    a=np.linspace(0,2*np.pi,40);e=lambda s:np.stack([x+w/2*s*np.cos(a),y+h/2*s*np.sin(a)],1)
    if k=='DS':return [np.array([[x-w/2,y-h/2],[x+w/2,y-h/2],[x+w/2,y+h/2],[x-w/2,y+h/2]])]
    if k=='DI':return [np.array([[x,y-h/2],[x+w/2,y],[x,y+h/2],[x-w/2,y]])]
    return [e(1),e(.62)[::-1]] if k in('RG','SN','SK2') else [e(1)]
def fillp(im,polys,col,x0,y0,s):
    m=np.zeros(im.shape[:2],'u1')
    for n,q in enumerate(polys):cv2.fillPoly(m,[np.round((q-[x0,y0])*s*16).astype('i4')],0 if n else 255,cv2.LINE_AA,4)
    a=m[...,None]/255.;im[:]=im*(1-a)+np.array(col[::-1])*a
WORD={}
for p,v in META.items():
    for r in v:
        r['p']=p
        if 'lab' in r:
            for t in r['it']:WORD[t[1]]=r
from shp import *
import shp,collections
def model(q):
    """boxes of parts and marks are not enough: the app's own word, from its strokes"""
    return None
def pic(strokes,box,s=5,h=300,w=420):
    im=np.full((h,w,3),255.);x0=(box[0]+box[2])/2-w/s/2;y0=box[4]-h/s*.62
    for t in strokes:
        P=pts(*t[:3]) if isinstance(t[0],int) else shape_(*t[:5])
        if isinstance(t[0],int):P=[q+[t[3],t[4]] for q in P]
        if isinstance(t[5],list):
            import stitch;lo,hi=stitch.seen(t);P=[np.stack([np.clip(q[:,0],lo,hi),q[:,1]],1) for q in P];fillp(im,P,(0,0,0),x0,y0,s)
            for a,b,c in t[5]:
                if c is None:continue
                u=im.copy();fillp(u,P,c,x0,y0,s);i,j=max(0,min(w,int((a-x0)*s))) if a>-1e8 else 0,max(0,min(w,int((b-x0)*s))) if b<1e8 else w;im[:,i:j]=u[:,i:j]
        else:fillp(im,P,t[5],x0,y0,s)
    return im.astype('u1')
def cell(k,C):
    w,q=X_[k];r=WORD[w];b=[min(b[0] for b in r['box']),0,max(b[2] for b in r['box']),0,r['base']];haf=[[r['p'],r['i'],i,0,0,(0,0,0)] for i in range(len(r['box']))]
    A=pic(haf,b);B=pic(C[k][0] or [],b);return A,B
DR=None
def appcell(b,w,s=.118*5/5,h=300,wd=420):
    global DR
    DR=DR or pickle.load(open('drawn.pkl','rb'))
    im=np.full((h,wd,3),255.);P=[x for q in DR[b][w] for x in (q if isinstance(q[0],list) else [q])]
    xs=[p[1] for p in P];x0=min(xs);y0=collections.Counter(p[2] for p in P).most_common(1)[0][0];k=5*ZX_;tot=max(xs)-x0+500
    for g,x,y,st in P:
        S_=ST[st];m,ox,oy=draw_(g,S_[0]*k/2);X,Y=int((x-x0)*k+20+ox),int((y-y0)*k+h*.62+oy);H2,W2=m.shape
        for (yy,xx) in [(slice(max(0,Y),min(h,Y+H2)),slice(max(0,X),min(wd,X+W2)))]:
            if yy.stop<=yy.start or xx.stop<=xx.start:continue
            q=m[yy.start-Y:yy.stop-Y,xx.start-X:xx.stop-X][...,None]
            if q.size:im[yy,xx]=im[yy,xx]*(1-q)+np.array([S_[4],S_[3],S_[2]])*q
    return im.astype('u1')
ZX_=.0236*1.4
draw_=shp.draw
def sheet(ks,C,name='t.png',cols=2):
    where={}
    for b,v in PICK.items():
        for w,k in v.items():where.setdefault(k,(b,w))
    R=[]
    for k in ks:
        A,B=cell(k,C);b,w=where[k];Z=appcell(b,w);cv2.putText(Z,f'{k} b{b} p{WORD[w]["p"]}',(5,16),0,.5,(120,120,120),1);r=np.hstack([Z,A,B]);r[:,-2:]=0;r[-2:]=160;R.append(r)
    while len(R)%cols:R.append(np.full_like(R[0],255))
    im=np.vstack([np.hstack(R[i:i+cols]) for i in range(0,len(R),cols)]);cv2.imwrite(name,cv2.resize(im,None,fx=.72,fy=.72,interpolation=cv2.INTER_AREA))
if __name__=='__main__':
    C=pickle.load(open('comp.pkl','rb'));random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1);kind=sys.argv[1]
    ks=[k for k,v in C.items() if kind=='any' or kind in v[2]];sheet(random.sample(ks,min(16,len(ks))),C)
