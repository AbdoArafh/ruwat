# split the sharp scan of a page into words: every piece of ink -> its word
import sys,os,json,math,collections
HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE+'/../s8');sys.path.insert(0,'.')
P_=[int(a) for a in sys.argv[1:]]
from meas import *
os.chdir(HERE)
from PIL import Image
ROWS=json.load(open('repo/mushaf/own_lines.json'))
SEEN=[]
def sharp(p):
    im=Image.open(f'p{p}.jpg').convert('L');a=np.asarray(im)[150:]<128
    r=nd.gaussian_filter1d(a.sum(1).astype(float),10);pk=[i for i in range(20,len(r)-20) if r[i]==r[max(0,i-40):i+40].max() and r[i]>r.max()*.4];assert len(pk)==15
    return a,pk
def segment(p,px):
    a,pk=sharp(p);lab,n=nd.label(a,np.ones((3,3)));ob=nd.find_objects(lab);area=nd.sum(a,lab,range(1,n+1))
    owner={};comps=[[] for _ in pk];num=[]
    for i,s in enumerate(ob):
        w,h=s[1].stop-s[1].start,s[0].stop-s[0].start
        if 95<w<145 and 88<h<135 and area[i]<.15*w*h:
            x,y=(s[1].start+s[1].stop)/2,(s[0].start+s[0].stop)/2
            inner=a[int(y)-4:int(y)+4,s[1]];
            if a[int(y),s[1].start:s[1].start+w//4].any() and (lab[s]==i+1)[h//2,w//3:2*w//3].sum()==0:num.append(i);SEEN.append((p,w,h,round(float(area[i]/w/h),2)))
    inside=set()
    nums=[]
    for i in num:
        s=ob[i];g=[j for j,t in enumerate(ob) if t[1].start>=s[1].start-3 and t[1].stop<=s[1].stop+3 and t[0].start>=s[0].start-3 and t[0].stop<=s[0].stop+3];inside|=set(g)
        q=min(range(15),key=lambda q:abs((s[0].start+s[0].stop)/2-(pk[q]-22*px/93)));nums.append((q,i,g));comps[q].append((s[1].stop,s[1].start,-60,40,'N',0,i))
    k=px/93
    for i,s in enumerate(ob):
        if i in inside or area[i]<90*k*k:continue
        best=None
        for q,b in enumerate(pk):
            on=(lab[max(0,int(b-13*k)):int(b+9*k),s[1]]==i+1).sum()
            if on>25*k*k and (best is None or on>best[0]):best=(on,q)
        if best:comps[best[1]].append((s[1].stop,s[1].start,s[0].start-pk[best[1]],s[0].stop-pk[best[1]],'B',area[i],i))
    res=[]
    for q,row in enumerate(ROWS[str(p)]):
        A,op=row if isinstance(row,list) else (row,False);nx=ROWS[str(p)][q+1] if q+1<15 else o.first['page_starts'][p];b,mv=nx if isinstance(nx,list) else (nx,False)
        its=items(A,b,op,b in o.ends and not mv);idx=[]
        # which word of the text each item is
        w=A
        for kk,t in its:
            idx.append(w if kk=='W' else None);w+=kk=='W'
        parts=[]
        for w,(kk,t) in enumerate(its):
            ps=paws(t)[1] if kk=='W' else [(0,-1000,-900,300)]
            for x in ps:parts.append((w,kk,[v*px/E for v in x]))
        C=sorted(comps[q],key=lambda s:-(s[0]*.6+s[1]*.4));P=len(parts);INF=1e9
        best=[[INF]*(len(C)+1) for _ in range(P+1)];back={};best[0][0]=0
        def cost(ps,cs):
            if any(x[1]=='N' for x in ps)!=any(x[4]=='N' for x in cs):return INF
            if ps[0][1]=='N':return 0 if len(ps)==len(cs)==1 else INF
            ex=3 if any(x[0]!=ps[0][0] for x in ps) else 0
            w=sum(x[2][0]-x[2][1] for x in ps)-6*(len(ps)-1);W=max(x[0] for x in cs)-min(x[1] for x in cs)
            g=math.log((W+8)/(w+8));t=min(x[2][2] for x in ps),max(x[2][3] for x in ps);T=min(x[2] for x in cs),max(x[3] for x in cs)
            return (g*.8 if g>0 else -g*2)+(abs(t[0]-T[0])/70+abs(t[1]-T[1])/60)/k+ex+.5*(len(ps)-1)+.5*(len(cs)-1)
        for i in range(P+1):
            for j in range(len(C)+1):
                v=best[i][j]
                if v>=INF:continue
                mvs=[]
                if j<len(C):mvs.append((i,j+1,.35+C[j][5]/900/k/k if C[j][4]=='B' else 5))
                if i<P:mvs.append((i+1,j,2.5))
                for m in(1,2,3,4):
                    for n_ in(1,2,3):
                        if (m==1 or n_==1) and i+m<=P and j+n_<=len(C):mvs.append((i+m,j+n_,cost(parts[i:i+m],C[j:j+n_])))
                for x,y,z in mvs:
                    if v+z<best[x][y]:best[x][y]=v+z;back[x,y]=(i,j)
        x,y=P,len(C);bad=[];ow={}
        while (x,y)!=(0,0):
            i,j=back[x,y]
            if x>i and y>j:
                ws={u[0] for u in parts[i:x]}
                if len(ws)>1:bad.append(('two words in one piece',sorted(ws)))
                for c in C[j:y]:ow[c[6]]=min(ws)
            elif x>i:bad.append(('part missing',parts[i][0],its[parts[i][0]][1]))
            x,y=i,j
        for i,w in ow.items():owner[i]=(q,w)
        res.append((its,idx,bad))
    # numbers bring their digits; marks go to the word whose letters they are nearest to
    for q,i,g in nums:
        for j in g:owner[j]=owner.get(i,(q,-1))
    body={i:v for i,v in owner.items() if i not in inside}
    boxes=collections.defaultdict(list)
    for i,v in body.items():boxes[v].append(ob[i])
    pts={i:np.argwhere(lab[ob[i]]==i+1)[::7]+[ob[i][0].start,ob[i][1].start] for i in body}
    for i,s in enumerate(ob):
        if i in owner or area[i]<12:continue
        y,x=(s[0].start+s[0].stop)/2,(s[1].start+s[1].stop)/2;best=None
        for j,v in body.items():
            t=ob[j]
            if t[0].start-y>75*k or y-t[0].stop>75*k or t[1].start-x>90*k or x-t[1].stop>90*k:continue
            d=pts[j]-[y,x];D=np.sqrt((d[:,1]*1.5)**2+d[:,0]**2).min()
            # a mark over a line belongs to it rather than to the tail hanging from the line above
            by=pk[v[0]];D+=15*k if y<by-95*k or y>by+62*k else 0
            if best is None or D<best[0]:best=(D,v)
        if best:owner[i]=best[1]
    if p==15:   # seen by eye: the end of li-jibril was counted with the next word
        its=[t for _,t in res[6][0]];j=next(i for i,t in enumerate(its) if 'جِبۡرِيلَ' in t)
        for i in [i for i,v in owner.items() if v==(6,j+1) and (ob[i][1].start+ob[i][1].stop)/2>912]:owner[i]=(6,j)
    return a,pk,lab,ob,area,owner,res,num
if __name__=='__main__':
    for p in P_:
        a,pk,lab,ob,area,owner,res,num=segment(p,float(os.environ.get('PX','102')))
        need=sum(k=='N' for r in res for k,_ in r[0]);print(p,'numbers',len(num),'of',need,'unowned',sum(i not in owner and area[i]>=12 for i in range(len(ob))),[ (q+1,)+b for q,r in enumerate(res) for b in r[2]])
        print(SEEN);SEEN.clear()
        rng=np.random.default_rng(1);col=np.array([(200,30,30),(20,90,200),(20,140,60),(190,110,0)]);o_=np.full(a.shape+(3,),255,'uint8')
        for i,s in enumerate(ob):
            g=lab[s]==i+1;o_[s][g]=col[owner[i][1]%4] if i in owner else (170,170,170)
        Image.fromarray(o_).save(f'sg{p}.png')
