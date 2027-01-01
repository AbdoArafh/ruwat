import view,cv2,numpy as np
from multiprocessing import Pool
B=[1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,21,10];W,H=428,640
def f(p):
    b=B[(p*7+p//20)%20];im=view.page(p,b,k=.036);im=np.asarray(im)[:,:,:3];g=np.where(im.min(2)<200);im=im[max(0,g[0].min()-6):g[0].max()+6,max(0,g[1].min()-6):g[1].max()+6]
    z=min((W-8)/im.shape[1],(H-20)/im.shape[0]);im=cv2.resize(im,None,fx=z,fy=z,interpolation=cv2.INTER_AREA);o=np.full((H,W,3),255,np.uint8);o[18:18+im.shape[0],4:4+im.shape[1]]=im;o[:,-1]=150;o[-1]=150
    cv2.putText(o,f'{p} b{b}',(4,13),0,.45,(200,0,0),1);return o
if __name__=='__main__':
    with Pool(4) as P:
        for s in range(34):
            L=[p for p in range(1+s*18,19+s*18) if p<605]
            if not L:break
            o=P.map(f,L)
            while len(o)<18:o.append(o[0]*0+255)
            cv2.imwrite(f'a{s:02d}.png',np.vstack([np.hstack(o[i:i+6]) for i in(0,6,12)])[:,:,::-1])
