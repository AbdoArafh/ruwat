import copy
from refit import *
I558=None
def t(a):
    cv2.setNumThreads(1);global I558
    if I558 is None:
        ds,I,T,W=load(558);d=[d for d in W if d['kind']=='basmala'][0];put(T,d['G'],-1);I558=np.clip(I-T,0,1)
    o=[]
    for n in pickle.load(open(f'pl/{a}.pkl','rb')):
        if n['kind']!='basmala' or a<3:continue
        for c in n['cs']:c['F']=[lab.flat(q) for q in c['c']]
        z=draw((3300,2277),n)[0];r=cv2.matchTemplate(I558[385:640].astype('f4'),z,cv2.TM_CCORR_NORMED);j,i=np.unravel_index(r.argmax(),r.shape);o.append((round(float(r.max()),3),a,n['line'],z.shape,int(i),int(j)+385))
    return o
if __name__=='__main__':
    P=[596]
    with Pool(3) as q:L=sorted((x for l in q.imap_unordered(t,P) for x in l),reverse=True)
    print(L[:6]);s,p,l,_,i,j=L[0]
    ds,I,T,W=load(558);k=next(k for k,d in enumerate(ds) if d['kind']=='basmala');d=ds[k];n=[n for n in pickle.load(open(f'pl/{p}.pkl','rb')) if n['kind']=='basmala' and n['line']==l][0]
    for c in n['cs']:c['F']=[lab.flat(q) for q in c['c']]
    _,x,y=draw((3300,2277),n);n['m']=[*n['m'][:2],n['m'][2]+i-x,n['m'][3]+j-y];n['line']=d['line'];n['page']=558;n['score']=s;ds[k]=n
    for e in ds:
        e.pop('G',None)
        for c in e['cs']:c.pop('F',None)
    if s>.65:pickle.dump(ds,open('pl/558.pkl','wb'),4)
