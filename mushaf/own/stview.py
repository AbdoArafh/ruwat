import pickle,re,numpy as np,cv2
src_=open('sheet.py').read();i=src_.index('draw_=shp.draw');exec(src_[:i+len('draw_=shp.draw')])
DR=pickle.load(open('drawn.pkl','rb'))
import os
B=pickle.load(open('comp.pkl','rb'))
if len(B)<5000:
    A=pickle.load(open('compA.pkl','rb'));A.update(B);pickle.dump(A,open('compB.pkl','wb'),4);pickle.dump(B,open('compS.pkl','wb'),4)
else:B=pickle.load(open('compS.pkl','rb'))
W={}
for b,v in PICK.items():
    for x,k in v.items():W.setdefault(k,(b,x))
print([(k,X_[k][0],v[2]['nopart'],W[k]) for k,v in B.items() if v[2].get('nopart')])
seen=set();R=[]
for k,v in sorted(B.items()):
    if v[2].get('stitch') is None or X_[k][0] in seen:continue
    seen.add(X_[k][0]);b,x=W[k];a=appcell(b,x);h,c=cell(k,B);cv2.putText(a,f'{k} {v[2]["stitch"]}',(4,54),0,.6,(150,0,0),1);R.append(np.hstack([a[40:260],c[40:260]]))
print(len(R));R+=[R[0]*0+255]*(-len(R)%3);im=np.vstack([np.hstack(R[i:i+3]) for i in range(0,len(R),3)]);im=cv2.resize(im,None,fx=.7,fy=.7,interpolation=3);n=im.shape[0]//2//154*154;cv2.imwrite('t1.png',im[:n]);cv2.imwrite('t2.png',im[n:]);print(im.shape)
