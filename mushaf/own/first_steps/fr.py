import numpy as np,json
from PIL import Image
import make as MK
a=np.asarray(Image.open('frame.png').resize((1088,1088),Image.LANCZOS)).astype(int);r,g,b=a[...,0],a[...,1],a[...,2];mx=a.max(2)
yy,xx=np.mgrid[:1088,:1088];cx,cy=554,570;inner=(abs(xx-cx)<175)&(abs(yy-cy)<120);far=(abs(xx-cx)>325)|(abs(yy-cy)>400)
gr=(g-r>18)&~far;dk=(mx<112)&~far&~inner;gold=((r-b>45)&(mx<215)|dk)&~far&~inner&~gr
json.dump(dict(size=1088,unit=68/1088,cx=cx,cy=cy,green=MK.trace(gr),gold=MK.trace(gold),black=MK.trace(dk)),open('fr.json','w'));print(cx,cy,np.argwhere(dk).min(0),np.argwhere(dk).max(0))
