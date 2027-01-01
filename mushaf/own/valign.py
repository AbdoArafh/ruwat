"""Outline groups of the 1405 page -> words, pause signs, ayah markers."""
import hashlib,pickle,json,math,collections,sys,numpy as np
from multiprocessing import Pool
B_='../'
from seg2 import H,E,K,PS,SU,STAR,SAJ,SUN,items
def groups(p):
    out=[]
    for g in pickle.load(open(B_+f'kf2/v/{p}.pkl','rb')):
        a=g['m']
        if not(.0005<a[0]<.0008) or g['op']!='f' or not g['C']:continue
        C=[];
        for c in g['C']:
            q=[(o,[(v[i]*a[0]+a[4],-(v[i+1]*a[3]+a[5])) for i in range(0,len(v),2)]) for o,v in c];C.append(q)   # pt, y down
        P=np.array([z for c in C for _,v in c for z in v]);out.append(dict(C=C,y=-a[5],s=a[0],b=(P[:,0].min(),P[:,1].min(),P[:,0].max(),P[:,1].max())))
    return out
def align(pq):
    a_,b_=pq;p=a_;G=[]
    for p_ in range(a_,b_+1):
        for g in groups(p_):g['p']=p_;g['y']+=1000*(p_-a_);g['b']=(g['b'][0],g['b'][1]+1000*(p_-a_),g['b'][2],g['b'][3]+1000*(p_-a_));G.append(g)
    ys=sorted({round(g['y'],1) for g in G});its=[t for p_ in range(a_,b_+1) for t in items(p_) if t[0] not in'HBS' or t==('B',0)];n,m=len(its),len(G)
    # baseline: the box of a full word sits at a fixed place under the group's own origin; learned from ayah markers
    def wid(t):
        k,w=t
        if k!='W':return None
        P=H[w][0];return (max(x[1] for x in P)-min(x[0] for x in P))
    b=[g['b'] for g in G];W=[q[2]-q[0] for q in b];hh=[q[3]-q[1] for q in b]
    line=[min(range(len(ys)),key=lambda i:abs(ys[i]-g['y'])) for g in G]
    mid=[np.median([ (b[i][1]+b[i][3])/2 for i in range(m) if line[i]==q]) for q in range(len(ys))]
    nc=[len(g['C']) for g in G]
    small=[hh[i]<11 and W[i]<16 and (b[i][1]+b[i][3])/2<mid[line[i]]-4 for i in range(m)]
    sig=lambda g:hashlib.md5(''.join(o for o,_ in max(g['C'],key=len)).encode()).hexdigest()[:5];sc=[g['s']/.00063197 for g in G];num=[sig(g) in('92273','61b6a') for g in G];star=[16.8<W[i]/sc[i]<19.5 and 20.3<hh[i]/sc[i]<23.2 and .8<W[i]/hh[i]<.865 and nc[i]>=9 and max(len(q) for q in G[i]['C'])<56 and not num[i] for i in range(m)];per=collections.Counter(line)
    Z=.0236;INF=1e9
    best=np.full((n+1,m+1),INF);back={};best[0,0]=0
    for i in range(n+1):
        for j in range(max(0,i-25),min(m,i+90+(b_-a_)*12)+1):
            v=best[i,j]
            if v>=INF:continue
            mv=[]
            if j<m:mv.append((i,j+1,.05 if small[j] else .1 if star[j] else 4,'waqf' if not star[j] else 'star'))
            if i<n:mv.append((i+1,j,4 if its[i][0]!='J' else 1,'miss'))
            if i<n and j<m:
                k=its[i][0]
                if k=='B':
                    if per[line[j]]<=4 and (j==0 or line[j-1]!=line[j]):mv.append((i+1,j+per[line[j]],0,'basmala'))
                    c=9
                elif k=='W':c=6 if small[j] else (1.5 if num[j] else 0)+2*abs(math.log((W[j]+3)/(wid(its[i])*Z+3)))
                elif k=='N':c=0 if num[j] else 6
                elif k=='S':c=1 if not num[j] and abs(W[j]-hh[j])<4 else 5
                else:c=.6 if W[j]<30 and not small[j] and not num[j] else 4
                mv.append((i+1,j+1,c,'one'))
                if k=='W' and i+1<n and its[i+1][0]=='W' and not small[j]:mv.append((i+2,j+1,2.5+2*abs(math.log((W[j]+3)/((wid(its[i])+wid(its[i+1]))*Z+5))),'two'))
                if k=='W' and j+1<m and not small[j] and not small[j+1] and line[j]==line[j+1]:mv.append((i+1,j+2,2.5+2*abs(math.log((b[j][2]-b[j+1][0]+3)/(wid(its[i])*Z+3))) if b[j][2]>b[j+1][0] else INF,'split'))
            for x,y,c,k in mv:
                if v+c<best[x,y]:best[x,y]=v+c;back[x,y]=(i,j,k,c)
    x,y=n,m;out=[];odd=[]
    while (x,y)!=(0,0):
        i,j,k,c=back[x,y];out.append((k,its[i:x],list(range(j,y)),round(float(c),2)))
        if k in('waqf','star','basmala') and c<1:continue_=1
        elif k in('miss','two','split') or c>1.3:odd.append((k,its[i:x],[(round(W[u],1),round(hh[u],1),nc[u]) for u in range(j,y)],round(float(c),2)))
        x,y=i,j
    return p,float(best[n,m]),out[::-1],odd[::-1],line,[g['p'] for g in G]
if __name__=='__main__':
    RUN=[(119,124),(143,146),(530,535),(563,604)];pp=[(int(x),int(x)) for x in sys.argv[1:]] or RUN[::-1]+[(p,p) for p in range(1,605) if not any(a<=p<=b for a,b in RUN)]
    with Pool(4) as P:R=P.map(align,pp,chunksize=1)
    if len(sys.argv)<2:pickle.dump(R,open('valign.pkl','wb'))
    print('median cost',np.median([r[1] for r in R]),'odd',sum(len(r[3]) for r in R))
    c=collections.Counter(o[0]+':'+''.join(t[0] for t in o[1]) for r in R for o in r[3]);print(c)
    n=0
    for r in R:
        for o in r[3]:
            if n<90 and (o[0]!='one' or o[3]>2.2):print(r[0],o[0],o[1],[tuple(map(float,q)) for q in o[2]],o[3]);n+=1
