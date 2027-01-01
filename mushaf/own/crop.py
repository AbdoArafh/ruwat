import sys,selfout,pickle,cv2,numpy as np
"""crop.py word,book ...: one word with its line, as drawn"""
import view
M=pickle.load(open('meta.pkl','rb'));o=[]
for a in sys.argv[1:]:
    w,b=map(int,a.split(','));p=int([p for p in range(1,605) if any(u[1]==0 and 0 for u in [])] or 0) if 0 else None
    for p in PG[w] if 0 else [int(x) for x in [__import__('json').load(open('wp.json'))[str(w)]]]:
        G,d=selfout.load(p);k=.055
        for li,(y,H) in enumerate(d['H']):
            L=d['B'].get(str(b),{}).get(str(li),H)
            for u,x in zip(L[::2],L[1::2]):
                if d['U'][u][0]==w:
                    im=view.page(p,b);x0=d['mid']-d['w']//2-600;cx=int((x+(d['U'][u][3]+d['U'][u][4])/2-x0)*k);cy=int(y*k);t=im[max(0,cy-75):cy+55,max(0,cx-170):cx+170];t=cv2.copyMakeBorder(t,0,130-t.shape[0],0,340-t.shape[1],cv2.BORDER_CONSTANT,value=(230,)*3);cv2.putText(t,f'{w} b{b} p{p}',(3,12),0,.4,(200,0,0),1);o.append(t)
while len(o)%4:o.append(np.full((130,340,3),255,'u1'))
cv2.imwrite('t.png',np.vstack([np.hstack(o[i:i+4]) for i in range(0,len(o),4)])[:,:,::-1])
