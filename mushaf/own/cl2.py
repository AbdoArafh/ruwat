import sys,pickle,json,cv2,numpy as np,clash,view
def crop(p,b,li,codes,k=.07):
    d,G=clash.read(p);base,o=d['H'][li];o=d['B'].get(str(b),{}).get(str(li),o);W=1100;Hh=240;im=np.full((Hh*2,W*2,3),255,'u1');xs=[x for u,x in zip(o[::2],o[1::2]) if d['U'][u][0] in codes]
    # middle between the two
    cs=[]
    it=list(zip(o[::2],o[1::2]))
    def box(u,x):
        t=list(d['U'][u][2]);t=t[4:] if d['U'][u][0]==-1 else t;z=np.concatenate([f+[t[i+1]+x,0] for i in range(0,len(t),4) for f in G[t[i]]]);return z[:,0].min(),z[:,0].max()
    for a,c in zip(it,it[1:]):
        if (d['U'][a[0]][0],d['U'][c[0]][0])==tuple(codes):cs.append((box(*a)[0]+box(*c)[1])/2)
    X=cs[0] if cs else 8500
    for u,x in it:
        t=list(d['U'][u][2])
        if d['U'][u][0]==-1:_,cx,cy,sf=t[:4];t=t[4:];cv2.circle(im,(int(((cx+x-X)*k+W/4)*2),int((cy*k+Hh*.62)*2)),int(560*sf*k*2),(120,170,120),3)
        for i in range(0,len(t),4):
            cv2.fillPoly(im,[np.round((f+[t[i+1]+x-X,t[i+2]])*k*32+[W/4*32,Hh*.62*32]).astype('i4') for f in G[t[i]]],tuple(int(v) for v in d['sty'][t[i+3]])[::-1],cv2.LINE_AA,4)
    im=cv2.resize(im,(W,Hh),interpolation=3)[:,:W//2].copy();cv2.putText(im,f'{p} b{b} l{li}',(4,16),0,.5,(200,0,0),1);return im
if __name__=='__main__':
    R=pickle.load(open('clash.pkl','rb'));k=sys.argv[1];a,b,s=map(int,sys.argv[2].split(':'));R=[r for r in R if r[1]==k];seen=set();Q=[]
    for r in R:
        if (r[2],r[5]) in seen:continue
        seen.add((r[2],r[5]));Q.append(r)
    print(len(Q));Q=Q[a:b:s];o=[crop(*r[2:6]) for r in Q]
    while len(o)%4:o.append(o[0]*0+255)
    cv2.imwrite('t.png',np.vstack([np.hstack(o[i:i+4]) for i in range(0,len(o),4)]))
