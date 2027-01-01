import pickle,collections,numpy as np,itertools
R=pickle.load(open('j1.pkl','rb'));XM=pickle.load(open('cm.pkl','rb'))[1]
G=collections.defaultdict(list)
for r in R:
    if r[1] and r[1][0]!='-':G[r[1]].append((np.log(max(r[3],1)),r[4],r[5]))
S={}
for g,v in G.items():
    a=np.array(v,float);m=np.median(a,0);d=np.median(abs(a-m),0)*1.5+np.array([.18,1.6,1.6]);S[g]=(m,d,len(v))
def c(f,g):
    m,d,_=S[g];return float(np.minimum(abs((np.array(f)-m)/d),12).sum())
W=collections.defaultdict(list)
for r in R:
    if r[1] and r[1][0]!='-':W[r[0]].append(r)
out=collections.OrderedDict();L=[]
for k,v in W.items():
    F=[(np.log(max(r[3],1)),r[4],r[5]) for r in v];K=[r[1] for r in v]
    base=sum(c(f,g) for f,g in zip(F,K));best=base;bp=None
    for i,j in itertools.combinations(range(len(v)),2):
        if K[i]==K[j]:continue
        b=base-c(F[i],K[i])-c(F[j],K[j])+c(F[i],K[j])+c(F[j],K[i])
        if b<best:best,bp=b,(i,j)
    if base-best>4:L.append((round(base-best,1),XM[k][0],k,[K[i] for i in bp]))
    for f,g,r in zip(F,K,v):
        m,d,n=S[g]
        if n>20 and (f[0]<m[0]-.8 and r[3]<r[6]*.6 or max(abs(f[1]-m[1])/d[1],abs(f[2]-m[2])/d[2])>9):out.setdefault((XM[k][0],g),[]).append((k,r[3],r[6],[round(x,1) for x in f],[round(x,1) for x in m]))
L.sort(reverse=True);U=collections.OrderedDict()
for x in L:U.setdefault(x[1],x)
print('swap',len(L),len(U));[print(x) for x in list(U.values())[:60]]
print('odd',len(out));[print(a,len(v),v[0]) for a,v in list(out.items())[:70]]
pickle.dump((list(U.values()),out),open('j3.pkl','wb'))
