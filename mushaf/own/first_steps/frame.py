import json,glob,numpy as np
from PIL import Image
from scipy import ndimage as nd
U=8;C=[];Q=[]
al=json.load(open('../s8/al.json'))
for p in range(8,16):
    im=Image.open(f'../s8/n{p}.png').convert('RGB');hw=Image.open(glob.glob(f'../s8/hh{p}-*.png')[0]).width;R=hw/759;hh=round(1100*R);l=.165 if p%2==0 else .10;hx,hy=int(hw*(l+.012)),int(hh*.118)
    for q,r in enumerate(al[str(p)][2]):
        for x in r:
            if x[0]=='N':
                cx,cy=(hx+(x[2]+x[3])/2)/R,(hy+al[str(p)][1][q]-22)/R
                a=np.asarray(im.crop((int(cx)-34,int(cy)-34,int(cx)+34,int(cy)+34)).resize((68*U,68*U),Image.BICUBIC)).astype('f4');C.append(a);Q.append((p,q,x[2],int(cx),int(cy)))
C=np.array(C);dark=lambda a:np.clip(230-a[...,2],0,200)  # gold and green are dark in blue
ref=dark(C[0]);sh=[(0,0)]*len(C)
import numpy.fft as F
for it in range(4):
    acc=[]
    f=F.rfft2(ref-ref.mean())
    for i,a in enumerate(C):
        c=F.irfft2(f*np.conj(F.rfft2(dark(a)-dark(a).mean())),ref.shape);lim=12*U;c[lim:-lim]=-1e9;c[:,lim:-lim]=-1e9
        j,k=np.unravel_index(c.argmax(),c.shape);j-=(j>ref.shape[0]//2)*ref.shape[0];k-=(k>ref.shape[1]//2)*ref.shape[1];sh[i]=(j,k);acc.append(nd.shift(a,(j,k,0),order=0,mode='nearest'))
    med=np.median(np.array(acc),0);ref=dark(med)
Image.fromarray(np.clip(np.mean(np.sort(np.array(acc),0)[len(C)//4:-len(C)//4],0),0,255).astype('uint8')).save('frame.png')
json.dump([(p,q,x,cx-sh[i][1]/U,cy-sh[i][0]/U) for i,(p,q,x,cx,cy) in enumerate(Q)],open('frames.json','w'),default=float);print(len(C),'frames',[tuple(map(int,s)) for s in sh][:12])
