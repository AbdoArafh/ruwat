import pages as q,pickle,fix,collections,cv2,numpy as np,sheet
R=pickle.load(open('h2.pkl','rb'));hd=fix.heads()
a={x[0] for s,v in R.items() if s in hd for x in v if 'HZ' not in x[2] and 'WS' not in x[2]}
def wid(s,k=4):
    P=sheet.pts(*s);c=np.concatenate(P);a=c.min(0);h,w=((c.max(0)-a)*k).astype(int)[::-1]+3;m=np.zeros((h,w),'u1')
    for n,p in enumerate(P):cv2.fillPoly(m,[np.round((p-a)*k+1).astype('i4')],0 if n else 1)
    W=m.sum(1);n=len(W);return W[:n//3].max()/k,np.median(W[n//3:2*n//3])/k,W[-n//3:].max()/k,h/k
b=collections.defaultdict(list)
L=[s for s,v in R.items() if any(x[1]=='A' for x in v)]
for s in sorted(L):
    t,m,u,h=wid(s)
    kind='top' if t>m*1.6 else 'foot' if u>m*1.6 else 'short' if h<14 else ''
    for x in R[s]:
        if x[1]=='A':b[kind,x[2],x[3]].append((x[0],s,x[4]))
pickle.dump((sorted(a),dict(b)),open('h3.pkl','wb'))
for key,v in sorted(b.items(),key=lambda x:-len(x[1])):
    hz='HZ' in key[1] or 'WS' in key[1] or 'ZR' in key[1]
    if key[0] and not hz:print(key,len(v),len({x[1] for x in v}),[x[:2] for x in v[:2]])
print('---- hamza in the app, plain stroke',collections.Counter((key[2],'HZ' in key[1]) for key,v in b.items() for _ in v if not key[0] and ('HZ' in key[1] or key[2] in(18,40))).most_common(12),flush=True)
ks=sorted(a);sheet.sheet(ks,{k:(q.close(k),) for k in ks},'h3.png',5);print('DONE')
