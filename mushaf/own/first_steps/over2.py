import json,sys,glob
import numpy as np
from PIL import Image
o=[]
for p,q in [(15,9),(15,10),(14,1),(13,4),(9,15),(9,14),(8,10),(10,13)]:
    d=json.load(open(f'pp{p}.json'));im=Image.open(f'../s8/n{p}.png').convert('L');a=np.asarray(Image.open(f'p{p}.jpg').convert('L'))[150:]<128
    import scipy.ndimage as nd
    l,_=nd.label(a,np.ones((3,3)));ob=nd.find_objects(l);L=[x for x in d if x['q']==q-1];y=np.median([u[2] for x in L for u in x['parts']])
    U=2.6;big=im.crop((0,int(y-28),759,int(y+28))).resize((int(759*U),int(56*U)),Image.BICUBIC);R=np.asarray(big).astype(int);c=np.stack([R,R,R],-1)
    for x in L:
        for u,i in [(u,i) for u in x['parts'] for i in u[0]]:
            b=u[4];s=ob[i];g=np.argwhere(l[s]==i+1);X=((g[:,1]+s[1].start-b[0]-b[2]/2)/x['sx']+u[1])*U;Y=((g[:,0]+s[0].start-b[1]-b[3]/2)/x['sy']+u[2]-int(y-28))*U
            X=X.round().astype(int);Y=Y.round().astype(int);k=(X>=0)&(X<c.shape[1])&(Y>=0)&(Y<c.shape[0]);c[Y[k],X[k],0]=255;c[Y[k],X[k],1]=c[Y[k],X[k],1]*3//4
    o.append(Image.fromarray(c.clip(0,255).astype('uint8')))
O=Image.new('RGB',(o[0].width,sum(i.height+4 for i in o)));y=0
for i in o:O.paste(i,(0,y));y+=i.height+4
O.crop((200,0,1800,O.height)).save('over.png')
