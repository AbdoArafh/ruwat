import view,cv2,numpy as np,sys
# page,book,y0,y1 as fractions of the ink
o=[]
for a in sys.argv[2:]:
    p,b,y0,y1,x0,x1=[float(v) for v in a.split(',')];im=np.asarray(view.page(int(p),int(b),k=.07))[:,:,:3];g=np.where(im.min(2)<200);im=im[g[0].min():g[0].max(),g[1].min():g[1].max()];h,w=im.shape[:2]
    c=im[max(0,int(y0*h)):int(y1*h),int(x0*w):int(x1*w)].copy();c=cv2.resize(c,(760,int(c.shape[0]*760/c.shape[1])),interpolation=cv2.INTER_AREA)[:150];c=cv2.copyMakeBorder(c,18,150-c.shape[0]+4,0,8,cv2.BORDER_CONSTANT,value=(255,255,255));cv2.putText(c,f'{int(p)} b{int(b)}',(4,14),0,.5,(200,0,0),1);o.append(c)
while len(o)%2:o.append(o[0]*0+255)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o),2)])[:,:,::-1])
