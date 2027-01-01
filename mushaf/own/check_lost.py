import pickle,collections,sys
sys.argv=['x'];from model import P as PG,PAUSE
DR=pickle.load(open('drawn.pkl','rb'));_,XM,P,_=pickle.load(open('cm.pkl','rb'))
LT={g for g,v in PG.items() if any(x[0] is None for x in v)}-PAUSE
C=collections.Counter();B=collections.defaultdict(collections.Counter);ex={};T=collections.Counter()
for b in P:
    for w,k in P[b].items():
        if k<0:continue
        D=collections.Counter(x[0] for z in DR[b][w] for x in (z if isinstance(z[0],list) else [z]) if x[0] in LT);XP,M=XM[k][1]
        pg=collections.Counter(c[1] for p in XP for c in p[4]);T.update(D)
        mg=collections.Counter(g for m in M if len(m)>6 for g in (m[6] if isinstance(m[6],tuple) else ()))
        for g,n in (D-pg-mg).items():C[g]+=n;B[g][b]+=n;ex.setdefault(g,[]).append((b,w,k,[m[0] for m in M]))
for g,n in C.most_common():print(g,n,T[g],dict(B[g]),ex[g][0],ex[g][-1][:3])
pickle.dump((C,ex),open('k1.pkl','wb'))
