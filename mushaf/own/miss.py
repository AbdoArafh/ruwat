import pages as q,collections,pickle,sys
P=pickle.load(open('cm.pkl','rb'))[2];use=collections.defaultdict(list)
for b in P:
    for w,k in P[b].items():
        if k is not None and k>=0:use[k].append((w,b))
def near(R,s):
    """labelled body strokes that a nameless body stroke belongs to"""
    B=R['box'];b=B[s];o=[]
    for i,l in enumerate(R['lab']):
        if l and l[0]=='P':
            a=B[i]
            if min(a[2],b[2])-max(a[0],b[0])>-2 and min(a[3],b[3])-max(a[1],b[1])>.5*(b[3]-b[1]):o.append(i)
    return o
def body(R,s):
    P_=[b for b,l in zip(R['box'],R['lab']) if l and l[0]=='P'];b=R['box'][s]
    return bool(P_) and (b[3]-b[1])>9 and (b[3]>min(x[1] for x in P_)+.5*(max(x[3] for x in P_)-min(x[1] for x in P_)))
mi=collections.defaultdict(list);le=collections.defaultdict(list)
for k,u in use.items():
    Z=[z for z in q.COMP[k][0] if tuple(z[:3]) not in q.LEFT and isinstance(z[0],int)];H={tuple(z[:3]):z for z in Z}
    for (p,i) in {t[:2] for t in H}:
        R=q.REC[p,i]
        for s,l in enumerate(R['lab']):
            if l is None and body(R,s):
                n=near(R,s);have=[x for x in n if (p,i,x) in H]
                if (p,i,s) in H and n and not have:le[p,i,s]+=u
                if (p,i,s) not in H and have:mi[p,i,s].append((u[0],len(u),[('clip' if isinstance(H[p,i,x][5],list) else 'whole') for x in have]))
if __name__=='__main__':
    print('left',len(le),sum(map(len,le.values())));[print(k,len(v),v[:2]) for k,v in le.items()]
    print('missing',len(mi),sum(x[1] for v in mi.values() for x in v));[print(k,q.REC[k[:2]]['box'][k[2]].round().tolist() if hasattr(q.REC[k[:2]]['box'][k[2]],'round') else '',v[:4]) for k,v in sorted(mi.items())]
