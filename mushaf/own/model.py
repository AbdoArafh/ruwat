"""Word models: every word of every mushaf as joined parts and marks, in the app's page units (1/50 pt)."""
import pickle,json,collections,numpy as np,sys
from multiprocessing import Pool
from scipy import ndimage as nd
from shp import SH,ST,R
C=pickle.load(open('comps.pkl','rb'));cl,reps=pickle.load(open('cl.pkl','rb'))
NAME={}
for n,l in dict(F=[0,5,17,49,62,70,74,93],D1=[1],D2=[2],DM=[3,29],SK=[4,33],SH=[7,16],HZ=[8,18,50,75],WS=[9],DA=[13,24,76,77,96],ZR=[15,59],KF=[20],MD=[21,39,45,48,72],WW=[27,30,88],YY=[36,63],MM=[46,73],HK=[44],BD=[40,60],RG=[57],SN=[81],NN=[85,94],SK2=[86],DI=[87],DT=[32],MA=[52]).items():
    for k in l:NAME[k]=n
PAUSE={82,87,167,389,475,490,514,527,556,589,737,829};PN={82:'W1',475:'W1',527:'W1',829:'W1',87:'W2',167:'W3',589:'W3',389:'W4',490:'W5',737:'W5'}
SL={int(k):v for k,v in json.load(open('repo/mushaf/shape_letters.json')).items()}
OV={347:'MM',846:'MM',705:'DA',60:'F',712:'F',781:'F',902:'F',830:'F',419:'YY',677:'YY',822:'YY',336:'WW',119:'WW',431:'WW',740:'WW',567:'WW',769:'WW',810:'WW'}
BAR={14,56,64,67,101,83,90,95,103}
P=collections.defaultdict(list)
for k,(g,x,y,m) in enumerate(C):
    n=NAME.get(reps.index(cl[k])) if k in cl else None
    if n=='MA':
        h=next((r for r in range(2,m.shape[0]) if not m[r].any()),m.shape[0]*36//100);P[g]+=[('MD',x,y,m[:h]),('DA',x+m.shape[1]//2-2,y+h,m[h:,m.shape[1]//2-2:])];continue
    if n is None and g in OV and not(k in cl and reps.index(cl[k]) in BAR):n=OV[g]
    P[g].append((n,x,y,m))
def model(w):
    """w: tuple of (glyph,x,y,style). -> parts [[x0,x1,y0,y1,letters]], marks [[class,cx,cy,w,h,colour]] (y down, from the baseline), right to left"""
    if not w:return [],[]
    by=sorted(q[2] for q in w)[len(w)//2];L=[];M=[]
    for g,x,y,s in w:
        k=ST[s][0]/2/R;col=ST[s][2:]
        if g in PAUSE:
            a=[(px*k+x,py*k+y-by,px*k+x+m.shape[1]*k,py*k+y-by+m.shape[0]*k) for _,px,py,m in P[g]]
            if a:b=min(q[0] for q in a),min(q[1] for q in a),max(q[2] for q in a),max(q[3] for q in a);M.append([PN.get(g,'W?'),(b[0]+b[2])/2,(b[1]+b[3])/2,b[2]-b[0],b[3]-b[1],col])
            continue
        for n,px,py,m in P[g]:
            if n:M.append([n,x+(px+m.shape[1]/2)*k,y-by+(py+m.shape[0]/2)*k,m.shape[1]*k,m.shape[0]*k,col])
            else:L.append((g,x+px*k,y-by+py*k,m,k,col))
    parts=[]
    if L:
        u=8.;X0=min(l[1] for l in L);Y0=min(l[2] for l in L);X1=max(l[1]+l[3].shape[1]*l[4] for l in L);Y1=max(l[2]+l[3].shape[0]*l[4] for l in L)
        z=np.zeros((int((Y1-Y0)/u)+3,int((X1-X0)/u)+3),bool);pos=[]
        for g,x,y,m,k,col in L:
            q=np.argwhere(m);a=((q[:,0]+.5)*k+y-Y0)/u;b=((q[:,1]+.5)*k+x-X0)/u;a,b=a.astype(int),b.astype(int);z[a,b]=True;pos.append((g,a,b,x,m,k,col))
        z=np.pad(z,2);l,n=nd.label(nd.binary_closing(z,np.ones((3,3))),np.ones((3,3)));l=l[2:-2,2:-2];z=z[2:-2,2:-2];G=collections.defaultdict(list)
        for g,a,b,x,m,k,col in pos:G[np.bincount(l[a,b]).argmax()].append((x+m.shape[1]*k/2,g,col,round(x),round(x+m.shape[1]*k)))
        for j,s in enumerate(nd.find_objects(l)):
            if j+1 not in G:continue
            c=collections.Counter(col for _,_,col,_,_ in G[j+1] if col!=(0,0,0)).most_common(1)
            parts.append([X0+s[1].start*u,X0+s[1].stop*u,Y0+s[0].start*u,Y0+s[0].stop*u,[(round(cx),g) for cx,g,*_ in sorted(G[j+1],reverse=True)],c[0][0] if c else (0,0,0),[(a,b,col) for _,_,col,a,b in sorted(G[j+1],reverse=True)]])
    parts=[q for q in parts if any(SL.get(g) for _,g in q[4]) or q[3]-q[2]>110 or len(parts)==1]
    parts.sort(key=lambda q:-q[1]);M.sort(key=lambda q:-q[1]);return parts,M
def norm(ws):
    """drawn pieces of a word -> canonical key and offset"""
    w=[tuple(q) for p in ws for q in p]
    if not w:return None
    x=min(q[1] for q in w);x-=0;y=sorted(q[2] for q in w)[len(w)//2];return tuple((g,a-x,b-y,s) for g,a,b,s in w)
def job(k):return model(k)
if __name__=='__main__':
    D=pickle.load(open('drawn.pkl','rb'));ids={};use={}
    for b in D:use[b]=[(ids.setdefault(k,len(ids)) if k else -1) for k in map(norm,D[b])]
    print('distinct drawings',len(ids))
    with Pool(4) as p:M=p.map(job,list(ids),chunksize=500)
    pickle.dump((use,M),open('models.pkl','wb'),4);c=collections.Counter(m[0] for q in M for m in q[1]);print(c)
