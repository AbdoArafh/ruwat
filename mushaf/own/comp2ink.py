import numpy as np,cv2,lab
def ink(t,pl):
    if isinstance(t[0],str):
        k,w,h,x,y=t[:5];a=np.linspace(0,6.283,24);return [np.stack([x+w/2*np.cos(a),y+h/2*np.sin(a)],1)]
    d=pl(t[0])[t[1]];c=d['cs'][t[2]];m=d['m'];o=[]
    for q in c['c']:
        f=lab.flat(q);o.append(np.stack([(f[:,0]*m[0]*3+m[2]+c['d'][0])/3+t[3],(f[:,1]*m[1]*3+m[3]+c['d'][1])/3+t[4]],1))
    return o
def lift(rest,sign,pl):
    """how far up a pause sign must go to touch nothing"""
    S=3;A=[ink(t,pl) for t in sign];x0=min(q[:,0].min() for p in A for q in p)-3;x1=max(q[:,0].max() for p in A for q in p)+3;y1=max(q[:,1].max() for p in A for q in p)+3;y0=min(q[:,1].min() for p in A for q in p)-24;W,H=int((x1-x0)*S),int((y1-y0)*S)
    z=np.zeros((H,W),'u1');s=z.copy()
    for t in rest:
        y=np.zeros((H,W),'u1')
        for n,q in enumerate(ink(t,pl)):cv2.fillPoly(y,[np.round((q-[x0,y0])*S).astype('i4')],0 if n else 1)
        z|=y
    for p in A:
        for n,q in enumerate(p):cv2.fillPoly(s,[np.round((q-[x0,y0])*S).astype('i4')],1)
    z=cv2.dilate(z,np.ones((4,4),'u1'));ys,xs=np.nonzero(s)
    for up in range(0,20*S):
        if (ys-up).min()<0:break
        if not z[ys-up,xs].any():return up/S
    return 0
