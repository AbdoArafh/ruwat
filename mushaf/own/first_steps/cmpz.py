import sys,json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
L=[tuple(map(float,a.split(':'))) for a in sys.argv[1:]]
o=Image.new('RGB',(1500,len(L)*300),'white')
for k,(p,q,f) in enumerate(L):
    p=int(p);q=int(q)-1;pp=json.load(open(f'pp{p}.json'));a=np.asarray(Image.open(f'p{p}.jpg').convert('L'))[150:]<128;l,_=nd.label(a,np.ones((3,3)));ob=nd.find_objects(l)
    X=[u[1] for x in pp if x['q']==q for u in x['parts']];y=np.median([u[2] for x in pp if x['q']==q for u in x['parts']]);x0=min(X)+f*(max(X)-min(X))-95;U=7.8
    im=np.asarray(Image.open(f'../s8/n{p}.png').convert('L').crop((int(x0),int(y-28),int(x0)+192,int(y+10))).resize((1500,297),Image.BICUBIC)).astype(int);c=np.stack([im]*3,-1)
    for x in pp:
        for u in x['parts']:
            if abs(u[2]-y)>45:continue
            for i in u[0]:
                s=ob[i];z=np.kron((l[s]==i+1).astype(np.uint8),np.ones((3,3),np.uint8));g=np.argwhere(z)/3;b=u[4]
                XX=(((g[:,1]+s[1].start-b[0]-b[2]/2)/x['sx']+u[1]-int(x0))*U).astype(int);YY=(((g[:,0]+s[0].start-b[1]-b[3]/2)/x['sy']+u[2]-int(y-28))*U).astype(int);m=(XX>=0)&(XX<1500)&(YY>=0)&(YY<297);c[YY[m],XX[m]]=c[YY[m],XX[m]]*[0.3,.5,.5]+[178,0,0]
    o.paste(Image.fromarray(c.clip(0,255).astype('uint8')),(0,k*300))
o.save('cz.png')
