import pickle,collections,numpy as np,lab,valign as V
from PIL import Image,ImageDraw
R=pickle.load(open('valign.pkl','rb'));c=collections.Counter();ex={}
for r in R:
    if len(set(r[5]))>1 or r[0]%5:continue
    G=V.groups(r[0])
    for k,it,js,cc in r[2]:
        if k=='waqf':
            g=G[js[0]];s=g['s']/.00063197;b=g['b'];q=lab.comps(g['C']);key=(len(q),round((b[2]-b[0])/s),round((b[3]-b[1])/s));c[key]+=1;ex.setdefault(key,g)
K=[k for k,_ in c.most_common(48)];print(sum(c.values()),c.most_common(60));o=Image.new('L',(12*100,4*100),255);d=ImageDraw.Draw(o)
for n,k in enumerate(K):
    x,y=n%12*100,n//12*100;g=ex[k];b=g['b'];d.text((x+2,y),f'{k}:{c[k]}',fill=90)
    F=sorted((lab.flat(q) for q in g['C']),key=lambda f:-abs(f[:,0].max()-f[:,0].min()));
    for q in lab.comps(g['C']):
        for i,cc in enumerate(q['c']):d.polygon([(x+8+(a-b[0])*5,y+18+(e-b[1])*5) for a,e in lab.flat(cc)],fill=0 if i==0 else 255)
o.save('t.png')
