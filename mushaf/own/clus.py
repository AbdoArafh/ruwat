import pickle,json,numpy as np
from PIL import Image,ImageDraw
C=pickle.load(open('comps.pkl','rb'));U={int(k):v for k,v in json.load(open('uses.json')).items()}
from shp import SH,ST
print([(i,s) for i,s in enumerate(ST) if s[2:]!=(0,0,0)][:20])
S=[k for k,c in enumerate(C) if U.get(c[0]) and max(c[3].shape)<=46]
print(len(S),'small of',len(C))
def iou(a,b):
    h,w=max(a.shape[0],b.shape[0]),max(a.shape[1],b.shape[1]);r=0
    def put(m,dy,dx):
        z=np.zeros((h+2,w+2),bool);y=(h-m.shape[0])//2+dy;x=(w-m.shape[1])//2+dx;z[y:y+m.shape[0],x:x+m.shape[1]]=m;return z
    A=put(a,1,1)
    for dy in(0,1,2):
        for dx in(0,1,2):
            B=put(b,dy,dx) if dy+ (h-b.shape[0])//2+b.shape[0]<=h+2 and dx+(w-b.shape[1])//2+b.shape[1]<=w+2 else None
            if B is not None:r=max(r,(A&B).sum()/(A|B).sum())
    return r
S.sort(key=lambda k:-U[C[k][0]]);reps=[];cl={}
for k in S:
    m=C[k][3];best=max(((iou(m,C[r][3]),r) for r in reps if abs(C[r][3].shape[0]-m.shape[0])<5 and abs(C[r][3].shape[1]-m.shape[1])<5),default=(0,0))
    if best[0]>.72:cl[k]=best[1]
    else:reps.append(k);cl[k]=k
use={r:sum(U[C[k][0]] for k in cl if cl[k]==r) for r in reps};reps.sort(key=lambda r:-use[r]);print(len(reps),'kinds')
pickle.dump((cl,reps),open('cl.pkl','wb'))
W=16;o=Image.new('L',(W*92,(len(reps)//W+1)*92),255);d=ImageDraw.Draw(o)
for n,r in enumerate(reps):
    x,y=n%W*92,n//W*92;m=C[r][3];im=Image.fromarray((~m*255).astype('uint8')).resize((int(m.shape[1]*1.5),int(m.shape[0]*1.5)));o.paste(im,(x+10,y+16));d.text((x+2,y+1),f'{n}:{use[r]//1000}k' if use[r]>999 else f'{n}:{use[r]}',fill=90)
o.save('cl.png');print(o.size)
