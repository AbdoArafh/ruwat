"""does the stroke under each part's name look like that part? eyes of the letter, and widths of joined parts"""
import pages as q,pickle,collections,numpy as np,comp2 as c,lab,sheet
P=pickle.load(open('cm.pkl','rb'))[2];U=collections.defaultdict(list)
for b in P:
    for w,k in P[b].items():
        if k is not None and k>=0:U[k].append((w,b))
H={}
def holes(t):
    if t not in H:
        C=q.xf(*t)[0];a=[abs(float(np.sum(x[:,0]*np.roll(x[:,1],-1)-np.roll(x[:,0],-1)*x[:,1]))/2) for x in map(lab.flat,C)];H[t]=sum(x>a[0]*.004 for x in a[1:])
    return H[t]
N=set()
for k in U:
    for z in q.COMP[k][0] or []:
        if isinstance(z[0],int) and z[6][0]=='P' and c.key(q.XM[k][1][0][z[6][1]]) in('و','ر','A','د'):N.add(tuple(z[:3]))
for t in sorted(N):holes(t)
print(len(N),flush=True)
bad=collections.defaultdict(list);mis=collections.defaultdict(list)
for k in sorted(U,key=lambda k:q.WORD[q.XM[k][0]][0]['p'] if q.XM[k][0] in q.WORD else 0):
    C=q.COMP[k][0]
    if not C:continue
    XP,M=q.XM[k][1];have=collections.defaultdict(list)
    for z in C:
        if isinstance(z[0],int) and z[6][0]=='P':have[z[6][1]].append(z)
    for j,p in enumerate(XP):
        K=c.key(p)
        if K in('و','ر','A','د') and j in have and len(have[j])==1 and len(set(have))==len(XP):
            n=holes(tuple(have[j][0][:3]))
            if (K in('و',) and n!=1) or (K in('ر','A','د') and n>0):bad[tuple(have[j][0][:3])].append((k,j,K,n))
        if j not in have:mis[q.XM[k][0],j,K].append(k)
print(len(bad),sum(len(v) for v in bad.values()),collections.Counter(v[0][2:] for v in bad.values()))
for t,v in sorted(bad.items())[:70]:print(t,v[0],len(v),[round(x) for x in q.REC[t[:2]]['box'][t[2]]])
print(len(mis),collections.Counter(x[2] for x in mis).most_common(20))
# missing parts whose neighbours are not wide enough to hold them
o=[]
for (w,j,K),v in mis.items():
    k=v[0];XP=q.XM[k][1][0];C=q.COMP[k][0];e=[q.edge(z) for z in C if isinstance(z[0],int) and (z[6][0]=='P' or (q.REC[z[0],z[1]]['lab'][z[2]] is None and q.REC[z[0],z[1]]['box'][z[2]][3]-q.REC[z[0],z[1]]['box'][z[2]][1]>11))]
    W=sum(b-a for a,b in e)/.0325;T=sum(p[1]-p[0] for p in XP);o.append((W/T,w,j,K,k,len(v)))
o.sort(key=lambda a:a[:3]);print([(round(a[0],2),*a[1:]) for a in o[:60]]);pickle.dump((dict(bad),o),open('ht.pkl','wb'))
