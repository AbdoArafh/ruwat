import put2,lab
from refit import *
def fr(p):
    cv2.setNumThreads(1);ds,I,T,W=load(p);log=[];dirty=False;low=[d for d in ds if d['kind']=='ayah' and d.get('fs',0)<.8 and p>3]
    if low:
        A=put2.BL(p);nw=np.zeros(I.shape,'f4')
        for d in W:
            if d['kind']!='ayah':put(nw,d['G'],1)
        A=np.clip(A-nw,0,1);used=[d['frame'] for d in ds if d['kind']=='ayah' and d not in low]
        for d in low:
            h,w=put2.FR.shape;x,y=d['frame'][0]*3,d['frame'][1]*3;r=put2.find(A,put2.FR,x-w/2,y-h/2,130,24);r0=put2.find(A,put2.FR,x-w/2,y-h/2,1,1);nf=[(r[1]+w/2)/3,(r[2]+h/2)/3]
            mv=abs(nf[0]-d['frame'][0])+abs(nf[1]-d['frame'][1]);o=(round(float(d['fs']),2),round(r0[0],2),round(r[0],2),round(mv,1))
            if r[0]>r0[0]+.03 and mv>1.5 and all(abs(u[0]-nf[0])+abs(u[1]-nf[1])>30 for u in used):
                used.append(nf);d['frame']=nf;d['fs']=r[0];g=[d['cs'][i] for i in d['digits']];dirty=True;new=None
                if g:
                    if 'G' in d:put(T,d['G'],-1)
                    res=np.clip(I-T,0,1);L=[e for e in W if e['line']==d['line'] and e['kind']=='one'];sx,sy=np.median([e['m'][0] for e in L]),np.median([e['m'][1] for e in L]);t,x0,y0,m=put2.tmpl(g,sx,sy);q=put2.find(res,t,nf[0]*3+1.5-t.shape[1]/2,nf[1]*3+5-t.shape[0]/2,12,12);d['m']=[sx,sy,q[1]+m-x0*sx*3,q[2]+m-y0*sy*3];d['score']=q[0]
                    for c in d['cs']:c['d']=[0.,0.]
                    d['G']=draw(I.shape,d,g);put(T,d['G'],1);new=round(own(I,T,d['G']),2)
                log.append((p,d['items'][0][1],*o,new))
            elif r[0]<.75:log.append((p,d['items'][0][1],*o,'kept'))
    for d in ds:
        for k in('G','own'):d.pop(k,None)
        for c in d['cs']:c.pop('F',None)
    if dirty:pickle.dump(ds,open(f'pl/{p}.pkl','wb'),4)
    return log
if __name__=='__main__':
    with Pool(4) as P:L=[x for l in P.imap_unordered(fr,range(1,605),chunksize=4) for x in l]
    print(len(L));print(*L,sep='\n')
