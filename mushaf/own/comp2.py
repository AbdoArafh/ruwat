"""The words of every riwayah from the calligrapher's own strokes.

Which strokes a word needs, and where, comes from the app's own page of that riwayah compared with the app's page of Hafs.
A stroke that both have stays where he put it. One that only the other has is taken from another word of his and put where the
app's page puts it, moved by as much as his neighbouring marks stand from theirs."""
import pickle,collections,json,sys,math,numpy as np
from multiprocessing import Pool
from scipy.optimize import linear_sum_assignment as lsa
from keys import key,SL
H_,X_,PICK,OLD=pickle.load(open('cm.pkl','rb'));META=pickle.load(open('meta.pkl','rb'));BLACK=(0,0,0)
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
    q=W();q.r=r;q.w=w;q.P,q.M=H_[w];q.M=[m for m in q.M]
    q.part=[[] for _ in q.P];q.mark=[None]*len(q.M);q.other=[]
    for i,l in enumerate(r['lab']):
        if l is None:
            if r['a'][i]>1.5:q.other.append(i)
        elif l[0]=='P' and l[1]<len(OLD[w]):
            a,b=OLD[w][l[1]];S=[j for j,x in enumerate(q.P) if x[0]>=a-30 and x[1]<=b+30]
            if len(S)==1:q.part[S[0]].append(i)
            elif S:
                # one outline or several over the parts: by place inside the old part
                bx=[r['box'][k] for k,z in enumerate(r['lab']) if z and z[0]=='P' and z[1]==l[1]];u0=min(z[0] for z in bx);u1=max(z[2] for z in bx);x=a+((r['box'][i][0]+r['box'][i][2])/2-u0)/max(u1-u0,1)*(b-a);q.part[min(S,key=lambda j:abs((q.P[j][0]+q.P[j][1])/2-x))].append(i)
            else:q.other.append(i)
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
        ms=H_[w][1]
        for i,l in enumerate(r['lab']):
            if l and l[0]=='M' and l[1]<len(ms) and r['s'][i]>.85:
                m=ms[l[1]];k=m[0]
                if k not in size:continue
                b=r['box'][i];h=max(.01,(b[3]-b[1])/r['ky']);wd=max(.01,(b[2]-b[0])/r['kx']);e=abs(math.log(wd/math.exp(size[k][0][0])))+abs(math.log(h/math.exp(size[k][0][1])))+abs(math.log(max(r['a'][i],.01)/math.exp(size[k][0][2])))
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
            if q.part[j]:
                b=bb(q.r,q.part[j]);wm=(q.P[j][1]-q.P[j][0])*ZX*q.r['kx'];hm=(q.P[j][3]-q.P[j][2])*ZY*q.r['ky']
                if not(abs(b[2]-b[0]-wm)<5+wm*.6 and abs(b[3]-b[1]-hm)<4+hm*.3) or abs(b[1]-(q.r['base']+q.P[j][2]*ZY*q.r['ky']))>9:MISSB[k]+=1;continue
            if len(q.part[j])>=1:PARTS[k].append((w,j))
MISSB=collections.Counter()
def marksof(q,js):return [k for k,m in enumerate(q.M) if q.own[k] in js and m[0] not in PAUSEK]
OFF=[0]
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
        col=XP[j_][5];cs=[e for e in XP[j_][6]];spans=None
        if col!=BLACK and any(e[2]!=col for e in cs) and q.part[j]:
            spans=[]
            for n_,e in enumerate(cs):
                if e[2]==BLACK:continue
                a=e[0] if n_+1<len(cs) else None;b=e[1] if n_ else None
                spans.append([-1e9 if a is None else topx(j_,f[j_](a))+dx[0],1e9 if b is None else topx(j_,f[j_](b))+dx[0],e[2]])
        for i in q.part[j]:out.append([r['p'],r['i'],i,dx[0],dx[1],spans or col,('P',OFF[0]+j_,(XP[j_][0]+XP[j_][1])/2)]);used.add(i)
    for i in q.other:
        if not note.get('nomore'):
            j_=min([k for k in range(len(js)) if boxes[k]] or [0],key=lambda k:abs(r['box'][i][0]+r['box'][i][2]-(boxes[k][0]+boxes[k][2] if boxes[k] else 0)));out.append([r['p'],r['i'],i,dx[0],dx[1],BLACK,('M',OFF[0]+j_,(XP[j_][0]+XP[j_][1])/2)])
    for a in range(n):
        m=XM[a];b=pair.get(a)
        if b is not None:
            i=q.mark[hm[b]]
            if i is None:note['touching']=note.get('touching',0)+1;continue      # it is part of the letter in his hand
            sx,sy=X[a][0]-H[b][1],X[a][1]-H[b][2];sx=sx if abs(sx)>45 else 0;sy=sy if abs(sy)>38 else 0
            out.append([r['p'],r['i'],i,dx[0]+sx*ZX*kx*.8,dx[1]+sy*ZY*ky*.8,m[5],('M',OFF[0]+xo[a],m[1])]);continue
        if m[0]!='FT':note.setdefault('at',[]).append(len(out))
        g=SMALL.get(m[0]) if m[0] in('SN','SK2') else borrow('F',r['p']) if m[0]=='FT' else borrow(m[0],r['p']) if m[0] not in('DS','ZH','BD','RG','DI','NN','SN','SK2') else None
        px=topx(xo[a],X[a][0]);py=base+X[a][1]*ZY*ky;u,v=shift(*X[a]);px+=u+dx[0];py+=v+dx[1]
        if g:
            d=WORD[g[1]];B=d['box'][g[2]];out.append([d['p'],d['i'],g[2],px-(B[0]+B[2])/2,py-(B[1]+B[3])/2,m[5],('M',OFF[0]+xo[a],m[1])])
        else:out.append([m[0],m[3]*ZX*kx,m[4]*ZY*ky,px,py,m[5],('M',OFF[0]+xo[a],m[1])])
        new.append(a)
    gone=[b for b in range(k) if b not in pair.values()]
    for b in gone:
        if q.mark[hm[b]] is None and H[b][0] in('HZ','MD','SK','F','DM','SH','DA','WS'):note['stuck']=note.get('stuck',0)+1
    note['new']=note.get('new',0)+len(new);note['gone']=note.get('gone',0)+len(gone)
SMALL={}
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
import stitch as ST_
def word(a):
    """-> strokes [page,group,stroke,dx,dy,colour] or a drawn dot, extent before and after, notes"""
    w,x=a;q=src(w);XP,XM=X_[x][1];XM=[m for m in XM if m[0] not in PAUSEK];note={}
    if q is None:return a,None,None,{'none':1}
    r=q.r;XK=[key(a) for a in XP];n,k=len(XK),len(q.key);p=r['p'];out=[]
    import difflib
    ops=difflib.SequenceMatcher(None,q.key,XK,autojunk=False).get_opcodes()
    # a mark he joined to the letter has to go: take the letter from elsewhere
    def run(ops,force):
        out=[];note={};sh=0.;xo=[owner(XP,m) for m in XM];first=True
        for op,a0,a1,b0,b1 in ops:
            if op=='equal':
                js=list(range(a0,a1));OFF[0]=b0;note['nomore']=0 if first else 1;assemble(q,js,XP[b0:b1],[m for m,o in zip(XM,xo) if b0<=o<b1 or (o==-1)],p,(sh,0),out,note);first=False;continue
            old=[bb(r,q.part[j]) for j in range(a0,a1) if q.part[j]];X0=min(b[0] for b in old) if old else None;X1=max(b[2] for b in old) if old else None
            if X1 is None:   # nothing stood here: after the part before
                pb=[bb(r,q.part[j]) for j in range(0,a0) if q.part[j]];X1=min(b[0] for b in pb)-1.2 if pb else max(b[2] for b in r['box']);X0=X1+1.2
            cur=X1+sh;hw=(X1-X0) if old else 0
            for j in range(b0,b1):
                xp=XP[j];wd=(xp[1]-xp[0])*ZX*r['kx']
                if a1-a0==b1-b0 and q.part[a0+j-b0]:
                    hp=q.P[a0+j-b0];bw=bb(r,q.part[a0+j-b0]);wd*=max(.7,min(1.5,(bw[2]-bw[0])/max((hp[1]-hp[0])*ZX*r['kx'],1)))
                xm=[m for m,o in zip(XM,xo) if o==j];d=donor(XK[j],xp,xm,q,p,wd)
                if d is None:
                    z=ST_.stitch(XK[j],xp,xm,p,cur-(max(-9,min(9,(XP[j-1][0]-xp[1])*ZX*r['kx'])) if j>b0 else 0),r['base'],j)
                    if z is None:note['nopart']=note.get('nopart',[])+[XK[j]];continue
                    o_,cur,px_,c_=z;out+=o_;note.setdefault('don',[]).append(j);note['stitch']=round(c_,2)
                    for m in xm:
                        y_=r['base']+m[2]*ZY*r['ky'];g=SMALL.get(m[0]) if m[0] in('SN','SK2') else borrow('F' if m[0]=='FT' else m[0],r['p']) if m[0] not in('DS','ZH','BD','RG','DI','NN') else None;note.setdefault('at',[]).append(len(out))
                        if g:B=WORD[g[1]]['box'][g[2]];d_=WORD[g[1]];out.append([d_['p'],d_['i'],g[2],px_(m[1])-(B[0]+B[2])/2,y_-(B[1]+B[3])/2,m[5],('M',j,m[1])])
                        else:out.append([m[0],m[3]*ZX*r['kx'],m[4]*ZY*r['ky'],px_(m[1]),y_,m[5],('M',j,m[1])])
                    continue
                _,s,sj=d;b=bb(s.r,s.part[sj])
                if j>b0:cur-=max(-9,min(9,(XP[j-1][0]-xp[1])*ZX*r['kx']))
                n2={'nomore':1};OFF[0]=j;note.setdefault('don',[]).append(j);assemble(s,[sj],[xp],xm,p,(cur-b[2],r['base']-s.r['base']),out,n2);cur-=b[2]-b[0];note['parts']=note.get('parts',0)+1
                for kk,v in n2.items():
                    if kk=='at':note.setdefault('at',[]).extend(v)
                    elif kk!='nomore':note[kk]=note.get(kk,0)+v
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
    note.pop('nomore',None);don=note.pop('don',[]);note['spread']=space(out,XP,don) if don else 0;return a,out,None,note

import functools
@functools.lru_cache(40)
def plc(p):return pickle.load(open(f'pl/{p}.pkl','rb'))
def ink(t):
    if isinstance(t[0],str):
        k,w,h,x,y=t[:5];a=np.linspace(0,6.283,24);return [np.stack([x+w/2*np.cos(a),y+h/2*np.sin(a)],1)]
    d=plc(t[0])[t[1]];c=d['cs'][t[2]];m=d['m'];o=[]
    for q in c['c']:
        f=lab.flat(q);lo,hi=ST_.seen(t) if len(t)>5 else (-1e9,1e9);o.append(np.stack([(f[:,0]*m[0]*3+m[2]+c['d'][0])/3+t[3],(f[:,1]*m[1]*3+m[3]+c['d'][1])/3+t[4]],1));o[-1][:,0]=np.clip(o[-1][:,0],lo,hi)
    return o
import cv2,lab
def space(out,XP,don):
    """room for parts from elsewhere: the part, then all that follows it, moves left until nothing touches"""
    S=4;tot=0
    for j in sorted(set(don)):
        part=[t for t in out if t[6][:2]==('P',j)]
        if not part:continue
        own=[t for t in out if t[6][1]==j and t[6][0]=='M'];lm=[t for t in own if t[6][2]<XP[j][0]-20];rm=[t for t in own if t[6][2]>XP[j][1]+20];on=[t for t in own if t not in lm and t not in rm]
        right=[t for t in out if t[6][1]<j]+rm;left=[t for t in out if t[6][1]>j]+lm
        for mov,fix in((part,right),(part,left)):
            if not fix:continue
            A=[ink(t) for t in mov];B=[ink(t) for t in fix];al=[q for p in A+B for q in p];x0=min(q[:,0].min() for q in al)-20;y0=min(q[:,1].min() for q in al)-4;W_=int((max(q[:,0].max() for q in al)-x0+20)*S);H=int((max(q[:,1].max() for q in al)-y0+4)*S)
            def ras(L):
                z=np.zeros((H,W_),'u1')
                for p in L:
                    y=np.zeros((H,W_),'u1')
                    for n,q in enumerate(p):cv2.fillPoly(y,[np.round((q-[x0,y0])*S).astype('i4')],0 if n else 1)
                    z|=y
                return z
            a=ras(A);b=cv2.dilate(ras(B),cv2.getStructuringElement(2,(9,9)));ys,xs=np.nonzero(a);n=0;sg=-1 if fix is right else 1
            for n in range(0,57,2):
                x=xs+sg*n
                if x.min()<0 or x.max()>=W_:n=0;break
                if not b[ys,x].any():break
            else:n=0
            if n:
                for t in (part+on+left if fix is right else left):ST_.move(t,-n/S)
                tot+=n
    return tot
def clear(out,at):
    P=[ink(t) for t in out];S=4;x0=min(q[:,0].min() for p in P for q in p)-8;y0=min(q[:,1].min() for p in P for q in p)-8;W_=int((max(q[:,0].max() for p in P for q in p)-x0+8)*S);H=int((max(q[:,1].max() for p in P for q in p)-y0+8)*S)
    def ras(L,grow):
        z=np.zeros((H,W_),'u1')
        for p in L:
            y=np.zeros((H,W_),'u1')
            for n,q in enumerate(p):cv2.fillPoly(y,[np.round((q-[x0,y0])*S).astype('i4')],0 if n else 1)
            z|=y
        return cv2.dilate(z,cv2.getStructuringElement(2,(grow,grow))) if grow else z
    n=0
    for i in at:
        rest=ras([p for j,p in enumerate(P) if j!=i],5);me=ras([P[i]],0);ys,xs=np.nonzero(me)
        if not len(ys) or not rest[ys,xs].any():continue
        best=None;now=int(rest[ys,xs].sum())
        for dy in range(-28,29,2):
            for dx in range(-28,29,2):
                d=dx*dx+dy*dy
                if d>800 or best and d>=best[0]:continue
                a,b=ys+dy,xs+dx
                if a.min()<0 or b.min()<0 or a.max()>=H or b.max()>=W_:continue
                if not rest[a,b].any():best=(d,dx/S,dy/S)
        if best:
            t=out[i];k=3 if isinstance(t[0],int) else 3;t[k]+=best[1];t[k+1]+=best[2];P[i]=ink(t);n+=1
        elif now>30:n+=1000
    return n
def job(k):
    try:
        a,out,b,note=word((X_[k][0],k))
        if 'spread' in note and not note['spread']:note.pop('spread')
        if note.get('at'):
            n=clear(out,note.pop('at'))
            if n%1000:note['nudged']=n%1000
            if n>=1000:note['clash']=n//1000
        return k,out,b,note
    except Exception as e:
        import traceback;return k,None,None,{'error':traceback.format_exc()[-260:]}
def setup():
    ST_.setup(globals())
    for w,(P,ms) in enumerate(H_):
        for n,m in enumerate(ms):
            if m[0] in('SN','SK2') and w in WORD:
                for i,l in enumerate(WORD[w]['lab']):
                    if l and l[0]=='M' and l[1]==n and WORD[w]['s'][i]>SMALL.get(m[0],(0,0,0,0))[-1]:SMALL[m[0]]=(0,w,i,WORD[w]['s'][i])
    print(SMALL)
    global DEFER;DEFER=1
    import gc;bank();build();gc.freeze()
if __name__=='__main__':
    setup();n=len(X_);ks=[int(a) for a in sys.argv[1:]] or range(n);R={}
    with Pool(4) as q:
        for i,r in enumerate(q.imap_unordered(job,ks,chunksize=64)):
            R[r[0]]=r[1:]
            if i%5000==0:print(i,flush=True)
    pickle.dump(R,open('comp.pkl','wb'),4);c=collections.Counter()
    for a,b,d in R.values():
        for k,v in d.items():c[k]+=1
    print(len(R),c);print([d['error'] for a,b,d in R.values() if 'error' in d][:3])
