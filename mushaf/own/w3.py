"""every sign of the app's word is in the drawn word, and every letter part"""
import pages as q,collections,pickle
P=pickle.load(open('cm.pkl','rb'))[2];U=collections.defaultdict(list)
for b in P:
    for w,k in P[b].items():
        if k is not None and k>=0:U[k].append((w,b))
S=collections.Counter();L=collections.Counter();ex=collections.defaultdict(list)
for k,u in U.items():
    C=q.COMP[k][0]
    if C is None:S['none']+=len(u);continue
    X=[z[6][2] for z in C if z[6][0]=='M' and len(z[6])>2]
    for m in q.XM[k][1][1]:
        if not any(abs(x-m[1])<1 for x in X):S[m[0]]+=len(u);ex[m[0]].append(u[0])
    have={z[6][1] for z in C if z[6][0]=='P'}
    for j in range(len(q.XM[k][1][0])):
        if j not in have:L[len(u)]+=1;ex['part'].append((u[0],j,k))
print(S);print(sum(L.values()),sum(a*b for a,b in L.items()));print({a:b[:12] for a,b in ex.items()})
pickle.dump(ex['part'],open('w3.pkl','wb'))
# distinct words, by sign, with whether a merged print stroke could hold it
D=collections.defaultdict(list)
for k,u in U.items():
    C=q.COMP[k][0]
    if C is None:continue
    X=[z[6][2] for z in C if z[6][0]=='M' and len(z[6])>2]
    for m in q.XM[k][1][1]:
        if m[0] in('DM','SH','SK','WS','F','DA','ZR','HK','D1','D2','DT','FT','MD','SN','RG') and not any(abs(x-m[1])<1 for x in X):
            near=sorted((round(abs(x-m[1])),) for x in X)[:1];D[m[0]].append((u[0],len(u),near,str(m[5])))
pickle.dump(dict(D),open('w3m.pkl','wb'));print({a:len(b) for a,b in D.items()})
for a in D:print(a,D[a][:5])
