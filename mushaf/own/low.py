import pickle,os,collections,sys
from multiprocessing import Pool
def f(p):
    ds=pickle.load(open(f'pl/{p}.pkl','rb'));L=collections.defaultdict(list);out=[];n=0
    for d in ds:
        if d['kind']=='ayah':
            if d.get('fs',0)<.5 or 'digits' not in d or not d['digits']:out.append((p,d['line'],'frame',round(float(d.get('fs',0)),2)))
        elif 'm' not in d:out.append((p,d['line'],d['kind'],'unplaced'))
        else:L[d['line']].append(float(d['score']));n+=1;
    for l,v in L.items():
        v.sort()
        if v[len(v)//2]<.65:out.append((p,l,'line',round(v[len(v)//2],2)))
        else:
            b=[x for x in v if x<.5]
            if b:out.append((p,l,'words',len(b),round(b[0],2)))
    return n,out
if __name__=='__main__':
    P=sorted(int(x[:-4]) for x in os.listdir('pl'))
    with Pool(2) as q:R=q.map(f,P,chunksize=8)
    o=[x for r in R for x in r[1]];print(len(P),sum(r[0] for r in R),collections.Counter(x[2] for x in o))
    print("lines",[x[:2]+x[3:] for x in o if x[2]=="line"]);print("words",sum(x[2]=="words" for x in o),[x for x in o if x[2]=="words" and x[4]<.4]);print("frame",[x for x in o if x[2]=="frame"][:30]);print([x for x in o if x[-1]=="unplaced"][:20])
