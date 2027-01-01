"""The words of every riwayah from the calligrapher's own strokes.

Which strokes a word needs, and where, comes from the app's own page of that riwayah compared with the app's page of Hafs.
A stroke that both have stays where he put it. One that only the other has is taken from another word of his and put where the
app's page puts it, moved by as much as his neighbouring marks stand from theirs."""
import pickle,collections,json,sys,math,numpy as np
from multiprocessing import Pool
from scipy.optimize import linear_sum_assignment as lsa
from keys import key,SL
use,M=pickle.load(open('models.pkl','rb'));META=pickle.load(open('meta.pkl','rb'));BLACK=(0,0,0)
ABOVE=-100
def cls(m):return m[0]+('v' if m[2]>ABOVE and m[0] in('F','D1','D2','HZ','SK','SH','DM') else '')
PAUSEK={'W1','W2','W3','W4','W5','W?'}
# every word of his, by its place in the Hafs count
WORD={};PAUSES={}
for p,v in META.items():
    last=None
    for r in v:
        r['p']=p
        if 'lab' in r:
            for t in r['it']:WORD[t[1]]=r
            last=r['it'][-1][1]
        elif r['k']=='waqf' and last is not None:PAUSES.setdefault(last,[]).append(r)
class W:pass
def src(w):
    """one of his words with the app's model of it"""
    r=WORD.get(w)
    if r is None or len(r['it'])>1:return None
    q=W();q.r=r;q.w=w;q.P,q.M=M[use[10][w]];q.M=[m for m in q.M]
    q.part=[[] for _ in q.P];q.mark=[None]*len(q.M);q.other=[]
    for i,l in enumerate(r['lab']):
        if l is None:
            if r['a'][i]>1.5:q.other.append(i)
        elif l[0]=='P' and l[1]<len(q.P):q.part[l[1]].append(i)
        elif l[0]=='M' and l[1]<len(q.M):q.mark[l[1]]=i
    q.key=[key(x) for x in q.P];q.own=[owner(q.P,m) for m in q.M];return q
def owner(P,m):
    if not P:return -1
    return min(range(len(P)),key=lambda j:(max(0,P[j][0]-m[1],m[1]-P[j][1]),abs((P[j][0]+P[j][1])/2-m[1])))
def anchors(p):
    out=[];n=0
    for cx,g in p[4]:
        k=len([c for c in SL.get(g,'') if c!='a'])
        if k:out.append((n+(k-1)/2,cx));n+=k
    return out,n
def link(px,ph):
    """places in part px of one drawing -> places in the same part ph of another"""
    a,n=anchors(px);b,m=anchors(ph)
    if n!=m or not a or not b:
        k=(ph[1]-ph[0])/max(px[1]-px[0],1);return lambda x:ph[0]+(x-px[0])*k
    ax=[(px[1],-1.)]+[(c,i) for i,c in a]+[(px[0],n)];bx=[(-1.,ph[1])]+[(i,c) for i,c in b]+[(n,ph[0])]
    ax=sorted(ax);xs=[q[0] for q in ax];ns=[q[1] for q in ax];nb=[q[0] for q in bx];xb=[q[1] for q in bx]
    def f(x):
        if x<=xs[0]:return ph[0]+(x-xs[0])
        if x>=xs[-1]:return ph[1]+(x-xs[-1])
        return float(np.interp(np.interp(x,xs,ns),nb,xb))
    return f
def bb(r,I):return min(r['box'][i][0] for i in I),min(r['box'][i][1] for i in I),max(r['box'][i][2] for i in I),max(r['box'][i][3] for i in I)
ZX=.0236;ZY=.0236
# ordinary marks to borrow: for each kind the few nearest to the usual size, per page
BANK={}
def bank():
    size=pickle.load(open('stat.pkl','rb'));c=collections.defaultdict(list)
    for w,r in WORD.items():
        if len(r['it'])>1:continue
        ms=M[use[10][w]][1]
        for i,l in enumerate(r['lab']):
            if l and l[0]=='M' and l[1]<len(ms) and r['s'][i]>.85:
                m=ms[l[1]];k=m[0]
                if k not in size:continue
                b=r['box'][i];h=(b[3]-b[1])/r['ky'];wd=(b[2]-b[0])/r['kx'];e=abs(math.log(wd/math.exp(size[k][0][0])))+abs(math.log(h/math.exp(size[k][0][1])))+abs(math.log(r['a'][i]/math.exp(size[k][0][2])))
                if k in('F','HK') and abs(m[3]-215)>60 and k=='F':e+=.3
                c[k,r['p']].append((e,w,i))
    for k,v in c.items():v.sort();BANK[k]=v[:4]
def borrow(k,p):
    for d in range(0,604):
        for q in(p-d,p+d):
            if BANK.get((k,q)):return BANK[k,q][0]
    return None
PARTS=collections.defaultdict(list)
def build():
    for w in WORD:
        q=src(w)
        if q is None:continue
        for j,k in enumerate(q.key):
            if len(q.part[j])>=1:PARTS[k].append((w,j))
MISSB=collections.Counter()
def marksof(q,js):return [k for k,m in enumerate(q.M) if q.own[k] in js and m[0] not in PAUSEK]
def assemble(q,js,XP,XM,p,dx,out,note):
    """parts js of his word q, dressed with the marks XM of the wanted drawing (whose parts are XP)"""
    r=q.r;kx=r['kx'];ky=r['ky'];base=r['base'];boxes=[bb(r,q.part[j]) if q.part[j] else None for j in js]
    f=[link(a,q.P[j]) for a,j in zip(XP,js)]
    def topx(j_,x):   # place in his drawing's model -> on the page
        P=q.P[js[j_]];b=boxes[j_]
        if b is None:
            k=[i for i in range(len(js)) if boxes[i]]
            if not k:return x*ZX*kx
            i=min(k,key=lambda i:abs(i-j_));P=q.P[js[i]];b=boxes[i]
        if x<P[0]:return b[0]+(x-P[0])*ZX*kx
        if x>P[1]:return b[2]+(x-P[1])*ZX*kx
        return b[0]+(x-P[0])/max(P[1]-P[0],1)*(b[2]-b[0])
    hm=marksof(q,set(js));H=[q.M[k] for k in hm];ho=[js.index(q.own[k]) for k in hm]
    xo=[owner(XP,m) for m in XM];X=[(f[o](m[1]),m[2]) for m,o in zip(XM,xo)]
    n,k=len(XM),len(H);pair={}
    if n and k:
        C=np.full((n+k,n+k),0.);C[:n,k:]=1.;C[n:,:k]=1.
        for a in range(n):
            for b in range(k):
                d=abs(X[a][0]-H[b][1])/150+abs(X[a][1]-H[b][2])/170;C[a,b]=d if cls(XM[a])==cls(H[b]) and d<1.6 else 9
        for a,b in zip(*lsa(C)):
            if a<n and b<k and C[a,b]<9:pair[a]=b
    # how his marks stand from where the model would put them
    res=[]
    for b,m in enumerate(H):
        i=q.mark[hm[b]]
        if i is None:continue
        B=r['box'][i];px,py=topx(ho[b],m[1]),base+m[2]*ZY*ky;res.append((m[1],m[2],(B[0]+B[2])/2-px,(B[1]+B[3])/2-py))
    def shift(x,y):
        s=[(math.exp(-abs(a-x)/160-abs(b-y)/260)*(1 if (b>ABOVE)==(y>ABOVE) else .05),u,v) for a,b,u,v in res];t=sum(a for a,_,_ in s)
        if t<.02:return 0,0
        t+=.15;return max(-5,min(5,sum(a*u for a,u,_ in s)/t)),max(-5,min(5,sum(a*v for a,_,v in s)/t))
    used=set();new=[]
    for j_,j in enumerate(js):
        for i in q.part[j]:out.append([r['p'],r['i'],i,dx[0],dx[1],XP[j_][5]]);used.add(i)
    for i in q.other:out.append([r['p'],r['i'],i,dx[0],dx[1],BLACK]) if not note.get('nomore') else None
    for a in range(n):
        m=XM[a];b=pair.get(a)
        if b is not None:
            i=q.mark[hm[b]]
            if i is None:note['touching']=note.get('touching',0)+1;continue      # it is part of the letter in his hand
            sx,sy=X[a][0]-H[b][1],X[a][1]-H[b][2];sx=sx if abs(sx)>45 else 0;sy=sy if abs(sy)>38 else 0
            out.append([r['p'],r['i'],i,dx[0]+sx*ZX*kx*.8,dx[1]+sy*ZY*ky*.8,m[5]]);continue
        g=borrow(m[0],r['p']) if m[0] not in('BD','RG','DI','NN','SN','SK2') else None
        px=topx(xo[a],X[a][0]);py=base+X[a][1]*ZY*ky;u,v=shift(*X[a]);px+=u+dx[0];py+=v+dx[1]
        if g:
            d=WORD[g[1]];B=d['box'][g[2]];out.append([d['p'],d['i'],g[2],px-(B[0]+B[2])/2,py-(B[1]+B[3])/2,m[5]])
        else:out.append([m[0],m[3]*ZX*kx,m[4]*ZY*ky,px,py,m[5]])
        new.append(a)
    gone=[b for b in range(k) if b not in pair.values()]
    for b in gone:
        if q.mark[hm[b]] is None and H[b][0] in('HZ','MD','SK','F','DM','SH','DA','WS'):note['stuck']=note.get('stuck',0)+1
    note['new']=note.get('new',0)+len(new);note['gone']=note.get('gone',0)+len(gone)
def donor(k,xp,xm,q,p,want):
    """one of his joined parts with these letters: near in width, with the fewest marks to change"""
    best=None;c=PARTS.get(k,())
    if len(c)>240:c=sorted(c,key=lambda a:abs(WORD[a[0]]['p']-p))[:240]
    need=collections.Counter(cls(m) for m in xm);let=[SL.get(g,'').replace('a','') for _,g in xp[4]]
    for w,j in c:
        s=src(w);b=bb(s.r,s.part[j]);mk=marksof(s,{j});have=collections.Counter(cls(s.M[i]) for i in mk);d=sum(((need-have)+(have-need)).values());st=sum(s.mark[i] is None for i in mk)
        e=d*.5+st*1.5+4*abs(math.log(max(b[2]-b[0],1)/max(want,1)))+(0 if min([s.r['s'][i] for i in s.part[j]])>.8 else .5)+abs(s.r['p']-p)*.0005
        if best is None or e<best[0]:best=(e,s,j)
    return best
def word(a):
    """-> strokes [page,group,stroke,dx,dy,colour] or a drawn dot, extent before and after, notes"""
    w,x=a;q=src(w);XP,XM=M[x];XM=[m for m in XM if m[0] not in PAUSEK];note={}
    if q is None:return a,None,None,{'none':1}
    r=q.r;XK=[key(a) for a in XP];n,k=len(XK),len(q.key);p=r['p'];out=[]
    import difflib
    ops=difflib.SequenceMatcher(None,q.key,XK,autojunk=False).get_opcodes()
    # a mark he joined to the letter has to go: take the letter from elsewhere
    def run(ops,force):
        out=[];note={};sh=0.;xo=[owner(XP,m) for m in XM];first=True
        for op,a0,a1,b0,b1 in ops:
            if op=='equal':
                js=list(range(a0,a1));note['nomore']=0 if first else 1;assemble(q,js,XP[b0:b1],[m for m,o in zip(XM,xo) if b0<=o<b1 or (o==-1)],p,(sh,0),out,note);first=False;continue
            old=[bb(r,q.part[j]) for j in range(a0,a1) if q.part[j]];X0=min(b[0] for b in old) if old else None;X1=max(b[2] for b in old) if old else None
            if X1 is None:   # nothing stood here: after the part before
                pb=[bb(r,q.part[j]) for j in range(0,a0) if q.part[j]];X1=min(b[0] for b in pb)-1.2 if pb else max(b[2] for b in r['box']);X0=X1+1.2
            cur=X1+sh;hw=(X1-X0) if old else 0
            for j in range(b0,b1):
                xp=XP[j];wd=(xp[1]-xp[0])*ZX*r['kx']
                if a1-a0==b1-b0 and q.part[a0+j-b0]:
                    hp=q.P[a0+j-b0];bw=bb(r,q.part[a0+j-b0]);wd*=max(.7,min(1.5,(bw[2]-bw[0])/max((hp[1]-hp[0])*ZX*r['kx'],1)))
                xm=[m for m,o in zip(XM,xo) if o==j];d=donor(XK[j],xp,xm,q,p,wd)
                if d is None:note['nopart']=note.get('nopart',[])+[XK[j]];continue
                _,s,sj=d;b=bb(s.r,s.part[sj])
                if j>b0:cur-=max(-9,min(9,(XP[j-1][0]-xp[1])*ZX*r['kx']))
                n2={'nomore':1};assemble(s,[sj],[xp],xm,p,(cur-b[2],r['base']-s.r['base']),out,n2);cur-=b[2]-b[0];note['parts']=note.get('parts',0)+1
                for kk,v in n2.items():
                    if kk!='nomore':note[kk]=note.get(kk,0)+v
            if b1>b0 or old:
                sh=cur-X0 if b1>b0 else sh+(X1-X0)+1.5
        return out,note
    out,note=run(ops,False)
    if note.get('stuck'):
        # only the parts with such a mark are replaced
        bad={q.own[i] for i,m in enumerate(q.M) if q.mark[i] is None and m[0] not in PAUSEK};o2=[]
        for op,a0,a1,b0,b1 in ops:
            if op!='equal':o2.append((op,a0,a1,b0,b1));continue
            i=a0
            for j in range(a0,a1):
                if j in bad:
                    if j>i:o2.append(('equal',i,j,i-a0+b0,j-a0+b0))
                    o2.append(('replace',j,j+1,j-a0+b0,j-a0+b0+1));i=j+1
            if i<a1:o2.append(('equal',i,a1,i-a0+b0,b1))
        o,n_=run(o2,True)
        if not n_.get('nopart') and n_.get('stuck',0)<note['stuck']:out,note=o,n_;note['swapped']=1
    note.pop('nomore',None);return a,out,None,note
def same(h,x):
    """drawn alike in the app: same letters, same kinds of marks in the same places, no colour"""
    if h==x:return True
    P,m=M[h];Q,n=M[x]
    if any(q[5]!=BLACK for q in Q) or any(q[5]!=BLACK for q in n):return False
    m=[a for a in m if a[0] not in PAUSEK];n=[a for a in n if a[0] not in PAUSEK]
    if len(P)!=len(Q) or len(m)!=len(n) or [key(a) for a in P]!=[key(a) for a in Q]:return False
    if sorted(map(cls,m))!=sorted(map(cls,n)):return False
    f=[link(a,b) for a,b in zip(Q,P)];A=[(cls(a),f[owner(Q,a)](a[1]) if Q else a[1],a[2]) for a in n]
    B=[(cls(a),a[1],a[2]) for a in m];left=list(B)
    for a in A:
        c=[b for b in left if b[0]==a[0]]
        b=min(c,key=lambda b:abs(b[1]-a[1])+abs(b[2]-a[2]))
        if abs(b[1]-a[1])>150 or abs(b[2]-a[2])>120:return False
        left.remove(b)
    return True
def look(a):
    w,x=a;return a,same(use[10][w],x)
