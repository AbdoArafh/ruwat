"""a tanwin has two hooks and a damma one: words where the count is wrong"""
import pages as q,fix,pickle
def run(ks):
    o=[]
    for k in ks:
        D=sum({'DM':1,'DT':2}.get(m[0],0) for m in q.XM[k][1][1])
        n=0;s=[]
        for z in q.close(k):
            if not isinstance(z[0],int) or z[6][0]!='M':continue
            r=q.REC[z[0],z[1]];b=r['box'][z[2]];c=fix.cls(k,z);h=6<b[2]-b[0]<14.5 and 6<b[3]-b[1]<14.5
            if c&{'DM','DT'} and not c&{'HZ','MM','SK'}:
                if b[3]-b[1]>8.4:n+=2 if b[2]-b[0]>14.5 else 1
            elif h and b[3]-b[1]>8.4 and b[2]-b[0]>7.5 and not c:n+=1;s.append((tuple(z[:3]),r['lab'][z[2]]))
        if n!=D:o.append((k,q.XM[k][0],D,n,s))
    return o
if __name__=='__main__':
    from multiprocessing import Pool
    ks=sorted({k for v in q.PICK.values() for k in v.values() if k!=-1},key=lambda k:q.XM[k][0]);R=[]
    with Pool(4) as p:
        for r in p.imap(run,[ks[i:i+300] for i in range(0,len(ks),300)]):R+=r
    g={}
    for r in R:g.setdefault((r[1],r[2],r[3]),r)
    print(len(R),len(g));pickle.dump(list(g.values()),open('hooks.pkl','wb'))
    for r in list(g.values())[:70]:print(r)
    print('DONE')
