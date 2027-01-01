import sys,view,cv2,numpy as np
from multiprocessing import Pool
def f(a):im=view.page(*a,k=.036);h=900;im=im[60:60+h] if im.shape[0]>h+60 else im;im=cv2.copyMakeBorder(im,0,max(0,h-im.shape[0]),0,0,cv2.BORDER_CONSTANT,value=(255,255,255))[:h,:690];im=cv2.copyMakeBorder(im,0,0,0,max(0,690-im.shape[1])+6,cv2.BORDER_CONSTANT,value=(200,200,200));cv2.putText(im,f'{a[0]} b{a[1]}',(4,14),0,.5,(0,0,200),1);return im
if __name__=='__main__':
    B=[1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,21,10];s=int(sys.argv[1]);J=[(p,B[(i+s)%20]) for i,p in enumerate(range(3+s*7,604,75))][:8]
    with Pool(4) as P:o=P.map(f,J)
    while len(o)<8:o.append(o[0]*0+255)
    cv2.imwrite(f'm{s}.png',np.vstack([np.hstack(o[:4]),np.hstack(o[4:])])[:,:,::-1])
