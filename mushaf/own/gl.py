import json,sys
from shp import *
U={int(k):v for k,v in json.load(open('uses.json')).items()};SL={int(k):v for k,v in json.load(open('repo/mushaf/shape_letters.json')).items()}
sel=sorted([g for g in U if not SL.get(g)],key=lambda g:-U[g]);print(len(sel))
a,b=int(sys.argv[1]),int(sys.argv[2]);W=20;G=sel[a:b];o=Image.new('L',(W*74,(len(G)-1)//W*84+84),255);d=ImageDraw.Draw(o)
for n,g in enumerate(G):
    q=draw(g,70);x,y=n%W*74,n//W*84;d.text((x+2,y),f'{g}:{U[g]//1000}k' if U[g]>999 else f'{g}:{U[g]}',fill=80);d.line((x,y+62,x+70,y+62),fill=215)
    if q is None:continue
    m,x0,y0=q;im=Image.fromarray((~m*255).astype('uint8'));o.paste(im,(x+max(2,36-m.shape[1]//2),y+62+y0),Image.fromarray((m*255).astype('uint8')))
o.save('gl.png');print(o.size)
