import struct,zlib,re,numpy as np,pickle,sys
from PIL import Image,ImageDraw
from scipy import ndimage as nd
raw=open('repo/shared/mushaf.bin','rb').read();nb,np_=struct.unpack_from('<HH',raw,4);off=struct.unpack_from(f'<{np_+2}I',raw,8+nb)
b=zlib.decompress(raw[off[0]:off[1]]);at=0
def vi():
    global at;r=s=0
    while 1:
        c=b[at];at+=1;r|=(c&127)<<s;s+=7
        if c<128:return r
def sg():
    v=vi();return v>>1^-(v&1)
SH=[];ST=[]
for _ in range(vi()):
    u=vi();adv=sg();c=vi();ops=b[at:at+c];at+=c;x=y=0;d=[]
    for o in ops:
        p=[]
        for _ in range({77:1,76:1,81:2,67:3,90:0}[o]):x+=sg();y+=sg();p.append((x,y))
        d.append((chr(o),p))
    SH.append((u*2,adv,d))
for _ in range(vi()):
    s,w=vi(),vi();ST.append((s,w,b[at],b[at+1],b[at+2]));at+=3
def polys(d):
    out=[];cur=[]
    for o,p in d:
        if o=='M':
            if len(cur)>2:out.append(cur)
            cur=[p[0]]
        elif o=='L':cur.append(p[0])
        elif o=='Q':
            a=cur[-1];cur+=[((1-t)**2*a[0]+2*t*(1-t)*p[0][0]+t*t*p[1][0],(1-t)**2*a[1]+2*t*(1-t)*p[0][1]+t*t*p[1][1]) for t in(.2,.4,.6,.8,1)]
        elif o=='C':
            a=cur[-1];cur+=[((1-t)**3*a[0]+3*t*(1-t)**2*p[0][0]+3*t*t*(1-t)*p[1][0]+t**3*p[2][0],(1-t)**3*a[1]+3*t*(1-t)**2*p[0][1]+3*t*t*(1-t)*p[1][1]+t**3*p[2][1]) for t in(.14,.28,.42,.57,.71,.85,1)]
    if len(cur)>2:out.append(cur)
    return out
R=100   # pixels per em
def draw(i,R=R):
    """mask of a shape; pixel (0,0) stands for the em point returned"""
    u,adv,d=SH[i];P=[[(x/u*R,-y/u*R) for x,y in p] for p in polys(d)]
    if not P:return None
    xs=[x for p in P for x,_ in p];ys=[y for p in P for _,y in p];x0,y0=int(min(xs))-3,int(min(ys))-3
    m=np.zeros((int(max(ys))-y0+4,int(max(xs))-x0+4),int)
    for p in P:   # nonzero winding
        im=Image.new('1',(m.shape[1],m.shape[0]));ImageDraw.Draw(im).polygon([(x-x0,y-y0) for x,y in p],fill=1)
        A=sum(p[k-1][0]*p[k][1]-p[k][0]*p[k-1][1] for k in range(len(p)));m+=np.asarray(im)*(1 if A>0 else -1)
    return m!=0,x0,y0
if __name__=='__main__':
    print(len(SH),len(ST),ST[:40]);C=[]
    for i in range(len(SH)):
        q=draw(i)
        if q is None:continue
        l,n=nd.label(q[0],np.ones((3,3)))
        for k,s in enumerate(nd.find_objects(l)):
            m=l[s]==k+1
            if m.sum()<6:continue
            C.append((i,q[1]+s[1].start,q[2]+s[0].start,m))
    pickle.dump(C,open('comps.pkl','wb'));print('pieces',len(C))
