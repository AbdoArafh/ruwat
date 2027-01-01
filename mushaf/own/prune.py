"""Which word drawings differ from Hafs at all, each distinct difference once."""
import pickle,collections,gc
gc.disable()
import compose as c
use,M=c.use,c.M;
NJ=set('Aدذرزوة')
def split(P):
    out=[]
    for p in P:
        g=[];n=len(p[4])
        for i,((cx,k),e) in enumerate(zip(p[4],p[6])):
            g.append((cx,k,e));L=[a for a in c.SL.get(k,'') if a!='a']
            if L and L[-1] in NJ and any(c.key([0,0,0,0,[q]]) for q in p[4][i+1:]):out.append(mk(p,g));g=[]
        if g:out.append(mk(p,g))
    return out
def mk(p,g):
    if len(g)==len(p[4]):return [*p[:5],p[5],p[6],True]
    cs=collections.Counter(e[2] for _,_,e in g if e[2]!=(0,0,0)).most_common(1)
    return [min(e[0] for _,_,e in g),max(e[1] for _,_,e in g),p[2],p[3],[(a,b) for a,b,_ in g],cs[0][0] if cs else (0,0,0),[e for _,_,e in g],False]
def small(P,M_):
    # a small letter written over or under another letter is a sign, not a part of the word
    out=[];m=list(M_)
    for p in P:
        for (cx,k),e in zip(p[4],p[6]):
            if k==547:m.append(['FT',e[0]+(e[1]-e[0])*.56,p[2]+(p[3]-p[2])*.33,(e[1]-e[0])*.8,150,e[2]]);ODD['naql']+=1
    for p in P:
        if len(P)>1 and p[3]<-250 and c.key(p) in('ص','صط') and p[4][0][1] in(641,798,823) and any(o is not p and o[0]-20<(p[0]+p[1])/2<o[1]+20 for o in P):
            if not any(a[0]=='SN' for a in m):m.append(['SN',(p[0]+p[1])/2,(p[2]+p[3])/2,300,230,p[5]]);ODD['small seen']+=1
        elif len(P)>1 and (p[3]<-330 or p[2]>120) and p[3]-p[2]<900 and c.key(p) in('س','ص','ں','ٮ','ب','ن','ى','ه',''):m.append(['SS' if c.key(p)=='س' else 'S?'+c.key(p),(p[0]+p[1])/2,(p[2]+p[3])/2,p[1]-p[0],p[3]-p[2],p[5],tuple(k for _,k in p[4])]);ODD[tuple(k for _,k in p[4]),c.key(p),p[2]>0]+=1
        else:out.append(p)
    return out,m
ODD=collections.Counter()
old=[[len(q[0]) for q in []]]
OLDH=[M[i] for i in use[10]]
for i,q in enumerate(M):
    P,m=small(q[0],q[1]);M[i]=(split(P),m)
print('signs',ODD.most_common(20),'split',sum(len(a[0])!=len(b) for a,b in zip([M[i] for i in use[10]],[q[0] for q in OLDH])),flush=True)
H=[M[i] for i in use[10]];ids={};X=[];pick={};lost=collections.Counter();same=collections.Counter()
def sig(q):return (tuple((c.key(p),p[0]//8,p[1]//8,tuple(e[2] for e in p[6])) for p in q[0]),tuple((m[0],round(m[1]/12),round(m[2]/12),m[5]) for m in q[1]))
def norm(q):
    # places counted from the right edge of the word
    r=max(p[1] for p in q[0]) if q[0] else 0;return r
seen={}
for b in use:
    if b==10:continue
    out={}
    for w,x in enumerate(use[b]):
        if x<0:out[w]=-1;lost[b]+=1;continue
        k=(w,x)
        if k not in seen:
            if c.same(use[10][w],x):seen[k]=None
            else:
                s=(w,sig(M[x]))
                if s not in ids:ids[s]=len(X);X.append((w,M[x]))
                seen[k]=ids[s]
        if seen[k] is None:same[b]+=1
        else:out[w]=seen[k]
    pick[b]=out
pickle.dump((H,X,pick,[[p[:2] for p in q[0]] for q in OLDH]),open('cm.pkl','wb'),4);print(len(X),{b:len(v) for b,v in pick.items()},dict(lost))
