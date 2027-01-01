# where each word of the sharp scan stands on the printed page
import sys
P=int(sys.argv[1]);sys.argv=[sys.argv[0]]
from seg import *
from scipy.signal import fftconvolve
al=json.load(open('../s8/al.json'))
a,pk,lab,ob,area,owner,res,num=segment(P,102)
old=255-np.asarray(Image.open(f'../s8/n{P}.png').convert('L')).astype('f4');old=np.clip(old-60,0,150)/150
hh=Image.open([f for f in glob.glob(f'../s8/hh{P}-*.png')][0]);R=hh.width/759   # hh pixels per print pixel
l=.165 if P%2==0 else .10;hx,hy=int(hh.width*(l+.012)),int(hh.height*.118)
def bodybox(q,w):
    g=[i for i,v in owner.items() if v==(q,w)]
    return g
def mask(g):
    y0=min(ob[i][0].start for i in g);y1=max(ob[i][0].stop for i in g);x0=min(ob[i][1].start for i in g);x1=max(ob[i][1].stop for i in g)
    m=np.zeros((y1-y0,x1-x0),'f4')
    for i in g:
        s=ob[i];m[s[0].start-y0:s[0].stop-y0,s[1].start-x0:s[1].stop-x0]+=lab[s]==i+1
    return m,x0,y0
def match(m,cx,cy,sx,sy,rx,ry,U=2):
    """best place (in print pixels) of a mask drawn at 1/sx,1/sy near its expected middle; score is the correlation"""
    im=Image.fromarray(nd.gaussian_filter(m,(sy*.38,sx*.38)))
    w,h=max(3,round(m.shape[1]/sx*U)),max(3,round(m.shape[0]/sy*U));t=np.asarray(im.resize((w,h),Image.BOX));t=np.pad(t,4)
    X0,X1,Y0,Y1=int(cx-w/2/U-rx-3),int(cx+w/2/U+rx+3),int(cy-h/2/U-ry-3),int(cy+h/2/U+ry+3)
    X0,Y0=max(0,X0),max(0,Y0);z=old[Y0:Y1,X0:X1];z=np.asarray(Image.fromarray(z).resize((z.shape[1]*U,z.shape[0]*U),Image.BICUBIC))
    if z.shape[0]<t.shape[0] or z.shape[1]<t.shape[1]:return -1,cx,cy
    c=fftconvolve(z,t[::-1,::-1],'valid');n=np.sqrt(np.maximum(fftconvolve(z*z,np.ones_like(t),'valid'),1e-3)*(t*t).sum());c=c/n
    j,i=np.unravel_index(c.argmax(),c.shape);return float(c.max()),X0+(i+t.shape[1]/2)/U,Y0+(j+t.shape[0]/2)/U
words=[]
for q,(its,idx,bad) in enumerate(res):
    for w,(k,t) in enumerate(its):
        g=[i for i,v in owner.items() if v==(q,w)]
        A=al[str(P)][2][q][w]
        if g:words.append((q,w,k,t,g,A[2],A[3]))
def expect(q,k,r,lf):return (hx+(r+lf)/2)/R,(hy+al[str(P)][1][q]-22)/R
if __name__=='__main__':
    if len(sys.argv)<1:pass
    test=[x for x in words if x[2]=='W' and x[5] is not None and x[5]-x[6]>190][:14];best=None
    import os
    if os.environ.get('SCALE'):
        for sx in np.arange(2.7,3.35,.05):
            s=[match(mask(x[4])[0],*expect(x[0],x[2],x[5],x[6]),sx,sx,14,12)[0] for x in test];print(P,round(sx,2),round(float(np.mean(s)),3))
        sys.exit()
    S=max(np.arange(2.80,2.94,.02),key=lambda s:np.mean([match(mask(x[4])[0],*expect(x[0],x[2],x[5],x[6]),s,s,10,8)[0] for x in test[:8]]))
    out=[]
    for q,w,k,t,g,r,lf in words:
        m,x0,y0=mask(g);h,W=m.shape
        if k=='N' or r is None:
            out.append(dict(q=q,w=w,k=k,t=t,word=res[q][1][w],g=g,score=None,x=expect(q,k,r,lf)[0] if r else None,y=None,box=[x0,y0,W,h]));continue
        cx=expect(q,k,r,lf)[0];cy=(hy+al[str(P)][1][q])/R+(y0+h/2-pk[q])/S
        c=match(m,cx,cy,S,S,9,4);c=match(m,c[1],c[2],S,S,1.5,1.5,6)
        if c[0]<.9:
            c2=match(m,cx,cy,S,S,34,5)
            if c2[0]>c[0]+.02:c=match(m,c2[1],c2[2],S,S,1.5,1.5,6)
        out.append(dict(q=q,w=w,k=k,t=t,word=res[q][1][w],g=g,score=round(c[0],3),x=c[1],y=c[2],box=[x0,y0,W,h],dx=round(c[1]-cx,1),dy=round(c[2]-cy,1)))
    json.dump(dict(S=float(S),words=out),open(f'pl{P}.json','w'),ensure_ascii=False,default=int)
    sc=[x['score'] for x in out if x['score']]
    print(P,'median',np.median(sc),'under .9',[(x['q']+1,x['t'],x['score'],float(x['dx']),float(x['dy'])) for x in out if x['score'] and x['score']<.9])
