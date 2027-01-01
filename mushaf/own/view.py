"""view.py page book [scale]: a page as the app will draw it"""
import sys,pickle,zlib,json,struct,numpy as np,cv2,lab
def page(p,b,k=.055):
    a,d=pickle.load(open(f'out/{p}.pkl','rb'));a=zlib.decompress(a);d=json.loads(zlib.decompress(d));n=struct.unpack('<I',a[:4])[0];q=4
    def num():
        nonlocal q
        v=s=0
        while 1:
            c=a[q];q+=1;v|=(c&127)<<s;s+=7
            if c<128:break
        return (v>>1) if not v&1 else -((v+1)>>1)
    G=[]
    for _ in range(n):
        m=num();w=num();X=Y=0;C=[]
        for _ in range(m):
            o='MLC'[a[q]];q+=1;z=[]
            for _ in range(3 if o=='C' else 1):X+=num();Y+=num();z.append((X*4,-Y*4))
            if o=='M':C.append([])
            C[-1].append((o,z))
        G.append([lab.flat(c) for c in C if c])
    x0=d['mid']-d['w']//2-600;im=np.full((int(36500*k),int((d['w']+1200)*k),3),255,'u1');A=3
    big=np.full((im.shape[0]*A,im.shape[1]*A,3),255,'u1')
    def put(g,x,y,c):
        P=[np.round((f*[1,1]+[x-x0,y])*k*A*16).astype('i4') for f in G[g]];cv2.fillPoly(big,P,tuple(int(v) for v in c),cv2.LINE_AA,4)
    for li,(base,o) in enumerate(d['H']):
        o=d['B'].get(str(b),{}).get(str(li),o)
        for u,x in zip(o[::2],o[1::2]):
            c,m,t=d['U'][u][:3];t=list(t)
            if c==-1:
                _,cx,cy,sf=t[:4];t=t[4:];cv2.circle(big,(int((cx+x-x0)*k*A),int((cy+base)*k*A)),int(560*sf*k*A),(120,170,120),2)
            for i in range(0,len(t),4):put(t[i],t[i+1]+x,t[i+2]+base,d['sty'][t[i+3]])
    for y,g,w,h in d['heads']:cv2.rectangle(big,(int((d['mid']-9100-x0)*k*A),int((y-1190)*k*A)),(int((d['mid']+9100-x0)*k*A),int((y+1190)*k*A)),(120,170,120),2);put(g,d['mid']-w//2,y-h//2,(0,0,0))
    return cv2.resize(big,im.shape[1::-1],interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    v=[int(x) for x in sys.argv[1].split(',')];r=[page(x,b) for x in v for b in map(int,sys.argv[2].split(','))];h=max(x.shape[0] for x in r);cv2.imwrite('t.png',np.hstack([np.pad(x,((0,h-x.shape[0]),(0,8),(0,0)),constant_values=200) for x in r])[:,:,::-1])
