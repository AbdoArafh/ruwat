"""Averages the printed heading and traces it in three flat colours."""
import pickle,cv2,numpy as np
R=pickle.load(open('titles.pkl','rb'));T=cv2.imread('pr/50.png')[133:205,128:678];tm=T.copy();H,W=T.shape[:2];mask=np.ones((H,W),'u1');mask[9:63,142:412]=0
out={};acc=[]
for p,l in R:
    if p<3:continue
    a=cv2.imread(f'pr/{p}.png');best=[]
    b=cv2.copyMakeBorder(a,20,20,20,20,cv2.BORDER_REPLICATE);A_=cv2.GaussianBlur(b,(0,0),1.2);r=np.maximum(cv2.matchTemplate(A_,cv2.GaussianBlur(T,(0,0),1.2)[:,:142],cv2.TM_CCOEFF_NORMED),0);r2=np.maximum(cv2.matchTemplate(A_,cv2.GaussianBlur(T,(0,0),1.2)[:,412:],cv2.TM_CCOEFF_NORMED),0);r2=cv2.dilate(r2,np.ones((7,13)));w_=r2.shape[1]-412;r=r[:,:w_]*.5+.5*r2[:,412:412+w_]
    for _ in l:
        j,i=np.unravel_index(r.argmax(),r.shape);best.append((int(j)-20,int(i)-20,float(r[j,i])));r[max(0,j-60):j+60]=0
    best.sort();out[p]=best
    for y,x,s in best:
        if s>.6:acc.append((s,p,y,x))
print(len(out),sum(map(len,out.values())),sorted((round(q[2],2),p) for p,l in out.items() for q in l)[:12])
acc.sort(reverse=True)
U=3;ref=cv2.resize(T,None,fx=U,fy=U,interpolation=cv2.INTER_CUBIC).astype('f4')
for rnd in range(2):
    S=np.zeros_like(ref);n=0
    for s,p,y,x in acc[:48]:
        c=cv2.copyMakeBorder(cv2.imread(f'pr/{p}.png'),20,20,20,20,cv2.BORDER_REPLICATE)[y+16:y+24+H,x+16:x+24+W]
        # registration in left and right halves is not needed: one affine by ECC on the grey picture
        c=cv2.resize(c,None,fx=U,fy=U,interpolation=cv2.INTER_CUBIC);M=np.array([[1,0,4*U],[0,1,4*U]],'f4')
        try:_,M=cv2.findTransformECC(cv2.GaussianBlur(cv2.cvtColor(ref.clip(0,255).astype('u1'),6),(0,0),2),cv2.GaussianBlur(cv2.cvtColor(c,6),(0,0),2),M,cv2.MOTION_AFFINE,(3,40,1e-4),None,5)
        except cv2.error:continue
        w=cv2.warpAffine(c,M,(W*U,H*U),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE).astype('f4');w=w*(np.array([210,240,250.])/np.percentile(w.reshape(-1,3),92,0)).astype('f4');S+=w;n+=1
    S=S/n;ref=S;print('round',rnd,n)
cv2.imwrite('headavg.png',ref.clip(0,255));pickle.dump(out,open('headpos.pkl','wb'))
