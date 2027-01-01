"""Draws all the letters in sheet.png, to look at them. Needs numpy, shapely and opencv-python."""
import cv2,numpy as np,sys,letters
from pen import ink
W,H,Z,A=420,420,34,3;N=letters.ORDER;o=[]
for n in N:
    g=ink(letters.L[n]);x0,_,x1,_=g.bounds;im=np.full((H*A,W*A),255,np.uint8);cx=W/2-(x0+x1)/2*Z
    cv2.line(im,(0,int(250*A)),(W*A,int(250*A)),225,A)
    for p in getattr(g,'geoms',[g]):
        f=lambda r:np.array([((cx+x*Z)*A,(250-y*Z)*A) for x,y in r.coords]).round().astype(np.int32)
        cv2.fillPoly(im,[f(p.exterior)]+[f(r) for r in p.interiors],20)
    o.append(cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA))
c=7
while len(o)%c:o.append(o[0]*0+255)
cv2.imwrite('sheet.png',cv2.resize(np.vstack([np.hstack(o[i:i+c][::-1]) for i in range(0,len(o),c)]),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
