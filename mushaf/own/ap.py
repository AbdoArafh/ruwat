import pickle,sys,numpy as np,cv2,re
s=open('sheet.py').read();i=s.index('draw_=shp.draw');exec(s[:i+len('draw_=shp.draw')])
import inspect
if 'ST' not in globals():
    for l in s.split('\n'):
        if l.startswith('ST='):exec(l)
DR=pickle.load(open("drawn.pkl","rb"));C=pickle.load(open('comp.pkl','rb'));R=[]
for a in sys.argv[1:]:
    b,w=map(int,a.split(','));k=PICK[b].get(w)
    H,B=cell(k,C) if k not in(None,-1) else (np.full((300,420,3),200,'u1'),)*2
    A=appcell(b,w) if DR is None or DR[b][w] else np.full((300,420,3),200,"u1");cv2.putText(A,f'{b},{w} {k}',(4,14),0,.45,(120,0,0),1);R.append(np.hstack([A,H,B]))
if len(R)%2:R.append(R[-1]*0+255)
cv2.imwrite('t.png',np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]))
