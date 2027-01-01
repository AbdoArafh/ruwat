from lib import *
from PIL import ImageFont
import json
# page, line, x range of the crop
S=[(8,5,960,1300),(10,11,1420,1620),(12,7,1370,1620),(13,9,780,1060),(14,11,1270,1620),(15,7,900,1190),(15,9,40,300),(15,10,1330,1620),(15,9,560,960),(8,4,900,1600)]
F=ImageFont.load_default(20);o=Image.new('RGB',(2100,5*560),'white');dr=ImageDraw.Draw(o)
import functools
@functools.cache
def lab(p):
    m=big(p);l,n=nd.label(m,np.ones((3,3)));return m,l,nd.find_objects(l),lines(m)
if __name__=='__main__':
    for n,(p,q,x0,x1) in enumerate(S):
        m,l,ob,pk=lab(p);y=pk[q-1];a=l[y-125*K:y+75*K,x0*K:x1*K];X,Y=(n%2)*1050,(n//2)*560
        im=Image.fromarray(np.where(a>0,170,255).astype('uint8'));z=min(1040/im.width,540/im.height);im=im.resize((int(im.width*z),int(im.height*z)));o.paste(im,(X,Y));dr.text((X+4,Y+4),f'{n}: page {p} line {q}',fill='blue',font=F)
        for i in np.unique(a[a>0]):
            ys,xs=np.where(a==i)
            if len(ys)>40:dr.text((X+xs.mean()*z-12,Y+ys.mean()*z-10),str(i),fill='red',font=F)
    o.save('pieces.png')
