"""Sharp page -> joined parts of words. Line breaks are found, not given."""
import sys,pickle,json,math,collections,os,numpy as np
from PIL import Image
from scipy import ndimage as nd
B_='../'
H=pickle.load(open(B_+'kq/hafs.pkl','rb'));E=pickle.load(open(B_+'kq/ends.pkl','rb'))
K=json.load(open(B_+'qtext/data/mushaf/hafs.json'));PS=K['page_starts']+[len(K['words'])];SU=set(K['surah_starts']);RUB=set(K['rubu_al_hizb_starts'])
STAR={x[0] for x in K['marks'] if K['mark_types'][x[1]]['sign']=='۞'};SAJ={x[0] for x in K['marks'] if K['mark_types'][x[1]]['kind']=='sajdah'}
SUN={s:i+1 for i,s in enumerate(K['surah_starts'])}
Z=.1
def load(p):
    for f in(B_+f'kf2/all/{p}.jpg',B_+f'kf2/p{p}.jpg'):
        if os.path.exists(f):break
    im=Image.open(f).convert('L');return np.asarray(im)[150:]<128
def prep(a):
    lab,n=nd.label(a,np.ones((3,3)));ob=nd.find_objects(lab);area=np.bincount(lab.ravel(),minlength=n+1)[1:]
    return lab,ob,area
def grid(a,ob,area,n=15):
    """baselines of the 15 lines: regular, fitted to the ink"""
    q=a.copy()
    for i,s in enumerate(ob):
        if s[1].stop-s[1].start>700 or s[0].stop-s[0].start>260:q[s]=False
    r=nd.gaussian_filter1d(q.sum(1).astype(float),7);return r
def fitgrid(r,pitch=None):
    best=None
    for d in np.arange(168,186,.5) if pitch is None else [pitch]:
        for y in np.arange(60,260,2.):
            at=(y+d*np.arange(15)).astype(int)
            if at[-1]>=len(r):continue
            v=np.minimum(r[at],np.median(r[at])*1.5).sum()
            if best is None or v>best[0]:best=(v,y,d)
    _,y,d=best;out=[]
    for k in range(15):
        c=int(y+d*k);w=range(max(0,c-14),min(len(r),c+15));out.append(max(w,key=lambda i:r[i]))
    return out,(y,d)

INF=1e9
def items(p):
    """what stands on a page in order: [kind, word number, text parts]"""
    out=[]
    for w in range(PS[p-1],PS[p]):
        if w in SU:
            out.append(('H',SUN[w]))
            if SUN[w] not in(1,9):out+=[('B',k) for k in range(4)]
        if w in STAR:out.append(('S',w))
        out.append(('W',w))
        if w in SAJ:out.append(('J',w))
        if w+1 in E['ends']:out.append(('N',w))
    return out
def isnum(lab,ob,area,i,a):
    s=ob[i];w,h=s[1].stop-s[1].start,s[0].stop-s[0].start
    if not(95<w<145 and 88<h<135 and area[i]<.17*w*h):return False
    y=(s[0].start+s[0].stop)//2;return a[y,s[1].start:s[1].start+w//4].any() and (lab[s]==i+1)[h//2,w//3:2*w//3].sum()==0
def segment(p,Z=Z,a=None,trace=False):
    a=load(p) if a is None else a;lab,ob,area=prep(a);r=grid(a,ob,area);pk,g=fitgrid(r);n=len(ob);k=1.1
    num=[i for i in range(n) if isnum(lab,ob,area,i,a)];inside={};wide=[];frame=set()
    for i,s in enumerate(ob):
        w,h=s[1].stop-s[1].start,s[0].stop-s[0].start
        if w>700 and h<330:wide.append(i)
        elif w>1000:frame.add(i)
    comps=[[] for _ in pk];near=lambda y:min(range(15),key=lambda q:abs(y-pk[q]))
    for i in num:
        s=ob[i]
        for j,t in enumerate(ob):
            if t[1].start>=s[1].start-3 and t[1].stop<=s[1].stop+3 and t[0].start>=s[0].start-3 and t[0].stop<=s[0].stop+3:inside[j]=i
        q=near((s[0].start+s[0].stop)/2+24);comps[q].append((s[1].stop,s[1].start,-60,40,'N',0,i))
    heads={}
    for i in wide:
        s=ob[i];q=near((s[0].start+s[0].stop)/2+30);heads.setdefault(q,[]).append(i)
        for j,t in enumerate(ob):
            if t[1].start>=s[1].start and t[1].stop<=s[1].stop and t[0].start>=s[0].start-2 and t[0].stop<=s[0].stop+2:inside[j]=i
    body={}
    for i,s in enumerate(ob):
        if i in inside or i in frame or area[i]<100:continue
        best=None
        for q,b in enumerate(pk):
            if s[0].start>b+12 or s[0].stop<b-16:continue
            on=(lab[max(0,b-14):b+10,s[1]]==i+1).sum()
            if on>28 and (best is None or on>best[0]):best=(on,q)
        if best and best[1] not in heads:
            q=best[1];body[i]=q;comps[q].append((s[1].stop,s[1].start,s[0].start-pk[q],s[0].stop-pk[q],'B',int(area[i]),i))
    its=items(p);parts=[]
    for t,(kd,w) in enumerate(its):
        if kd in'WB':
            for x in H[w][0]:parts.append((t,kd,((x[1]-x[0])*Z,x[2]*Z,x[3]*Z)))
        else:parts.append((t,kd,(100,-90,30)))
    P=len(parts);ws=[i for i in range(P) if i==0 or parts[i][0]!=parts[i-1][0]]+[P];ws=set(ws)
    best=collections.defaultdict(lambda:INF);back={};best[0,0,0]=0;starts={0:0.}
    def cost(ps,cs):
        kd=ps[0][1]
        if any(x[1] in'HNSJ' for x in ps) or cs[0][4]=='N' or cs[-1][4]=='N':
            if len(ps)!=1:return INF
            c=cs[0]
            if kd=='N':return 0 if len(cs)==1 and c[4]=='N' else 7
            if any(x[4]=='N' for x in cs):return INF
            if kd in'SJ':
                W=max(x[0] for x in cs)-min(x[1] for x in cs);hh=max(x[3] for x in cs)-min(x[2] for x in cs)
                return .3+abs(W-105)/40+abs(hh-105)/40
            return INF
        ex=3 if ps[-1][0]!=ps[0][0] else 0
        w=sum(x[2][0] for x in ps)-6*(len(ps)-1);W=max(x[0] for x in cs)-min(x[1] for x in cs);g=math.log((W+8)/(w+8))
        t=min(x[2][1] for x in ps),max(x[2][2] for x in ps);T=min(x[2] for x in cs),max(x[3] for x in cs)
        return (g*.8 if g>0 else -g*2)+(abs(t[0]-T[0])/70+abs(t[1]-T[1])/60)/k+ex+.5*(len(ps)-1)+.5*(len(cs)-1)
    CS=[]
    for q in range(15):
        if q in heads:
            CS.append([]);new={}
            for s0,v in starts.items():
                if s0<P and parts[s0][1]=='H':new[s0+1]=v;back[q,s0+1]=(s0,None)
                else:
                    if v+25<new.get(s0,INF):new[s0]=v+25;back[q,s0]=(s0,None)
            starts=new;continue
        C=sorted(comps[q],key=lambda s:-(s[0]*.6+s[1]*.4));CS.append(C);J=len(C);v0=min(starts.values());st={s:v for s,v in starts.items() if v<v0+22}
        lo,hi=min(st),min(P,max(st)+J*2+6);b={};bk={}
        for s0,v in st.items():b[s0,0]=v
        for i in range(lo,hi+1):
            for j in range(J+1):
                v=b.get((i,j),INF)
                if v>=INF:continue
                mv=[]
                if j<J:mv.append((i,j+1,.35+C[j][5]/1000 if C[j][4]=='B' else 6))
                if i<P and parts[i][1]!='H':mv.append((i+1,j,2.5 if parts[i][1]!='J' else .8))
                if i<P and parts[i][1]!='H':
                    for m in(1,2,3,4):
                        if i+m>P or parts[i+m-1][1]=='H':break
                        for l in(1,2,3) if m==1 else (1,):
                            if j+l<=J:mv.append((i+m,j+l,cost(parts[i:i+m],C[j:j+l])))
                for x,y,z in mv:
                    if v+z<b.get((x,y),INF):b[x,y]=v+z;bk[x,y]=(i,j)
        starts={}
        for i in range(lo,hi+1):
            if i in ws and b.get((i,J),INF)<INF:starts[i]=b[i,J]
        for i in starts:
            back[q,i]=('line',bk)
    end=min(starts,key=lambda i:starts[i]+(0 if i==P else 4*abs(P-i)));tot=starts[end];owner={};rows=[];bad=[]
    if end!=P:bad.append(('page ends early',P-end))
    x=end
    for q in range(14,-1,-1):
        f=back[q,x]
        if f[0]!='line':
            if x!=f[0]:owner.update({j:(q,parts[f[0]][0]) for j,i in inside.items() if i in heads[q]})
            else:bad.append(('heading not expected',q))
            rows.append((f[0],x));x=f[0];continue
        bk=f[1];i,j=x,len(CS[q])
        while (i,j) in bk and (j>0 or (i,j) in bk):
            i2,j2=bk[i,j]
            if i>i2 and j>j2:
                own={u[0] for u in parts[i2:i]}
                if len(own)>1:bad.append(('two words in one piece',q+1,sorted(own)))
                for n_,c in enumerate(CS[q][j2:j]):owner[c[6]]=(q,parts[i2][0]);
            elif i>i2:bad.append(('part missing',q+1,its[parts[i2][0]]))
            elif CS[q][j2][5]>330 or CS[q][j2][4]=='N':bad.append(('piece without word',q+1,CS[q][j2][:4]))
            i,j=i2,j2
        rows.append((i,x));x=i
    rows=rows[::-1]
    for j,i in inside.items():
        if i in owner:owner[j]=owner[i]
    return dict(a=a,lab=lab,ob=ob,area=area,pk=pk,its=its,parts=parts,rows=[[parts[u][0] if u<P else len(its) for u in r] for r in rows],owner=owner,bad=bad,cost=tot,num=num,inside=inside,heads=heads,body=body,frame=frame)
if __name__=='__main__':
    import time
    R0=json.load(open('repo/mushaf/own_lines.json'))
    for p in map(int,sys.argv[1:]):
        t=time.time()
        if os.environ.get('SC'):print(p,[(z,round(segment(p,z)['cost'],1)) for z in np.arange(.085,.12,.005).round(3)]);continue
        S=segment(p);first=[next((w for kd,w in S['its'][u:] if kd=='W'),None) for u,_ in S['rows']]
        ok=''
        if str(p) in R0:ok=[(x[0] if isinstance(x,list) else x)==f for x,f in zip(R0[str(p)],first)];ok='lines right %d'%sum(ok)
        print(p,'cost',round(S['cost'],1),ok,S['bad'][:6],round(time.time()-t,1),'s')
