# which drawn words have the small bar that stands for a dropped hamza, its colour, and the letter part it stands before -> dash.pkl
import sys;sys.argv=['x']
from model import ST
import pickle
DR=pickle.load(open('drawn.pkl','rb'));_,XM,P,_=pickle.load(open('cm.pkl','rb'));D={}
for b in P:
    for w,k in P[b].items():
        if k<0 or k in D:continue
        F=[x for z in DR[b][w] for x in (z if isinstance(z[0],list) else [z])];d=[x for x in F if x[0]==512]
        if not d:continue
        XP=XM[k][1][0];Q=[(j,c[1]) for j,p in enumerate(XP) for c in p[4]];ids={g for _,g in Q};n=len([1 for x in {(x[1],x[0]) for x in F if x[0] in ids} if x[0]>d[0][1]])
        D[k]=(ST[d[0][3]][2:],Q[n][0] if n<len(Q) else -1)
pickle.dump(D,open('dash.pkl','wb'))
