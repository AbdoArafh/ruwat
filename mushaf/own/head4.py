import cv2,numpy as np,json
a=cv2.imread('headavg.png').astype('f4');H,W=a.shape[:2]
# level it, then average with its mirror picture
g=cv2.cvtColor(a.astype('u1'),6);best=None
c=np.float32([[20,8],[1630,14],[1628,204],[20,193]])  # corners of the outer line
from scipy.optimize import minimize
dst=np.float32([[20,10],[1630,10],[1630,199],[20,199]]);M=cv2.getPerspectiveTransform(c,dst);b=cv2.warpPerspective(a,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
b=b[:,:W//2].copy();b=(b+cv2.warpAffine(b[::-1].copy(),np.float32([[1,0,0],[0,1,209-(H-1)]]),(W//2,H),borderMode=cv2.BORDER_REPLICATE)*0)
b[34:176,545:]=(203,232,244);b[:4]=b[206:]=(203,232,244);b[:,:14]=(203,232,244);b=np.concatenate([b,b[:,::-1]],1);cv2.imwrite('headsym.png',b)
k=3;b=cv2.resize(b,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)
C=dict(dark=(30,30,32),gold=(50,112,145),green=(190,220,200),cream=(203,232,244));N=list(C)
lab=cv2.cvtColor((b/255).clip(0,1).astype('f4'),cv2.COLOR_BGR2LAB);cc=[cv2.cvtColor(np.float32([[np.array(v)/255]]),cv2.COLOR_BGR2LAB)[0,0] for v in C.values()]
D=np.stack([((lab-v)*np.array([1,1.6,1.6])).__pow__(2).sum(2) for v in cc],2);D=np.stack([cv2.GaussianBlur(D[...,i],(0,0),2) for i in range(4)],2)
L=D.argmin(2);dark=(lab[...,0]<38).astype('u1');out=[]
def trace(m,eps,mn):
    m=cv2.GaussianBlur(m.astype('f4'),(0,0),2.2);m=(m>.5).astype('u1');cs,h=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);r=[]
    for q in cs:
        if cv2.contourArea(q)<mn:continue
        r.append((cv2.approxPolyDP(q,eps,True)[:,0]/k/3).round(3).tolist())
    return r
K=cv2.getStructuringElement(2,(9,9))
free=((dark==0)&(L!=N.index('gold'))).astype('u1');nn,cl,st,_=cv2.connectedComponentsWithStats(free,connectivity=4);isg=(L==N.index('green'));gm=np.zeros_like(free)
for i in range(1,nn):
    q=cl==i
    if st[i,4]>200 and isg[q].mean()>.4 and st[i,2]<W*k*.2:gm[q]=1
near=cv2.dilate(dark,cv2.getStructuringElement(2,(15,15)))
for n,col in(('green',(199,224,205)),('gold',(150,114,52)),('dark',None)):
    m=dark if n=='dark' else gm if n=='green' else (L==N.index(n)).astype('u1')
    if n!='dark':
        m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_OPEN,K),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(13,13)));m=cv2.dilate(m,K)&(m|dark)
    out.append([n,trace(m,.9,260 if n!='dark' else 60)])
json.dump(out,open('head.json','w'));print([(n,len(r),sum(map(len,r))) for n,r in out],W/3,H/3)
z=np.full((int(H/3*7),int(W/3*7),3),255,'u1')
for (n,r),col in zip(out,((205,224,199),(52,114,150),(30,30,30))):cv2.fillPoly(z,[np.round(np.array(q)*7*16).astype('i4') for q in r],col,cv2.LINE_AA,4)
cv2.imwrite('t.png',np.vstack([cv2.resize(z,(1900,int(1900*z.shape[0]/z.shape[1])),interpolation=cv2.INTER_AREA),z[:,:1900],cv2.resize(cv2.imread('headsym.png'),None,fx=7/3,fy=7/3)[:,:1900]]))
