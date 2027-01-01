"""target signs with no ink near where they should stand"""
import pages as q,collections,pickle,numpy as np
P=pickle.load(open('cm.pkl','rb'))[2];U=collections.defaultdict(list)
for b in P:
    for w,k in P[b].items():
        if k is not None and k>=0:U[k].append((w,b))
def bx(z):
    if isinstance(z[0],str):return [z[3]-z[1]/2,z[4]-z[2]/2,z[3]+z[1]/2,z[4]+z[2]/2]
    b=q.REC[z[0],z[1]]['box'][z[2]];return [b[0]+z[3],b[1]+z[4],b[2]+z[3],b[3]+z[4]]
def miss(k):
    C=q.COMP[k][0];M=q.XM[k][1][1];PP=q.XM[k][1][0];o=[]
    T=[(z,bx(z)) for z in C];tag=[(z,b) for z,b in T if z[6][0]=='M' and len(z[6])>2]
    for m in M:
        if m[0] not in('DM','SH','SK','WS','F','DA','ZR','HK','D1','D2','DT','FT','MD','SN','RG') or any(abs(z[6][2]-m[1])<1 for z,_ in tag):continue
        # where it should stand: shifted from signs of its own word
        pts=[]
        for z,b in tag:
            t=min(M,key=lambda y:abs(y[1]-z[6][2]))
            if abs(t[1]-z[6][2])<1:pts.append((t[1]+t[3]/2,(b[0]+b[2])/2))
        for j,p in enumerate(PP):
            e=[b for z,b in T if z[6][:2]==('P',j)]
            if e:pts.append((p[0],min(x[0] for x in e)));pts.append((p[1],max(x[2] for x in e)))
        if not pts:o.append((m,None));continue
        pts.sort(key=lambda a:abs(a[0]-m[1]-m[3]/2));c=m[1]+m[3]/2;n=pts[:3];ex=np.average([y+(c-x)*.0285 for x,y in n],weights=[1/(20+abs(c-x)) for x,y in n])
        d=min([max(0,b[0]-ex,ex-b[2]) for z,b in T if z[6][0]=='M' and (bool(m[2]+m[4]/2<-250)==bool((b[1]+b[3])/2<q.REC[C[0][0],C[0][1]]['base']-8 if isinstance(C[0][0],int) else True))] or [99])
        o.append((m,round(float(d),1)))
    return o
if __name__=='__main__':
    R=collections.defaultdict(list)
    for k,u in U.items():
        if q.COMP[k][0]:
            for m,d in miss(k):R[m[0]].append((d,k,len(u),u[0],bool([y for y in q.XM[k][1][1] if y[0]=='MD' and abs(y[1]-m[1])<300])))
    pickle.dump(dict(R),open('mk.pkl','wb'))
    for c,v in R.items():
        a=np.array([x[0] if x[0] is not None else 99 for x in v]);print(c,len(v),[(t,int((a>t).sum())) for t in(1,3,5,8,12)],'md near',sum(x[4] for x in v))
    print([x for x in R['DA'] if not x[4]][:8])
