import pickle,collections,pages as q
P=pickle.load(open('cm.pkl','rb'))[2];use=collections.defaultdict(list)
for b in P:
    for c,k in P[b].items():
        if k is not None and k>=0:use[k].append((b,c))
bb=lambda z:(lambda r:(float(r[0])+z[3],float(r[1])+z[4],float(r[2])+z[3],float(r[3])+z[4]))(q.REC[z[0],z[1]]['box'][z[2]])
def ov(a,b):
    w=min(a[2],b[2])-max(a[0],b[0]);h=min(a[3],b[3])-max(a[1],b[1]);return max(w,0)*max(h,0)/max(1,min((a[2]-a[0])*(a[3]-a[1]),(b[2]-b[0])*(b[3]-b[1])))
A={};B={}
for k,u in use.items():
    Z=[z for z in q.COMP[k][0] if isinstance(z[0],int)];lab=lambda z:q.REC[z[0],z[1]]['lab'][z[2]]
    for i,z in enumerate(Z):
        for o in Z:
            if o is z:continue
            if lab(z) is None and lab(o) and o[:2]!=z[:2] and ov(bb(z),bb(o))>.3:A.setdefault((u[0][1],tuple(z[:3]),tuple(o[:3])),[round(ov(bb(z),bb(o)),2),lab(o),len(u),k])
        for o in Z[:i]:
            d=[x-y for x,y in zip(bb(o),bb(z))]
            if o[:3]==z[:3] and z[6][0]=='M' and abs(d[0])<5 and abs(d[1])<5 and ov(bb(z),bb(o))>.3:B.setdefault((u[0][1],tuple(z[:3]),tuple(round(x,1) for x in d[:2])),[round(z[6][2]-o[6][2]),len(u),k])
if __name__=='__main__':
    print(len(A),len(B))
    for x in sorted(A.items()):print('A',*x)
    for x in sorted(B.items()):print('B',*x)
