import pickle,cv2,numpy as np,put2,sys
U=3
def over(p,y0=0,y1=1100):
    ds=pickle.load(open(f'pl/{p}.pkl','rb'));a=cv2.imread(f'pr/{p}.png',0);a=cv2.resize(a,None,fx=U,fy=U,interpolation=cv2.INTER_CUBIC);z=np.zeros(a.shape,'u1')
    for d in ds:
        if 'm' not in d:continue
        for i,c in enumerate(d['cs']):
            if d['kind']=='ayah' and i not in d['digits']:continue
            for k,q in enumerate(c['c']):
                f=put2.lab.flat(q);m=d['m'];P=np.stack([f[:,0]*m[0]*U+m[2]+c['d'][0],f[:,1]*m[1]*U+m[3]+c['d'][1]],1);cv2.fillPoly(z,[np.round(P*16).astype('i4')],0 if k else 255,cv2.LINE_AA,4)
    return np.dstack([a,a,255-z])[y0*U:y1*U]
if __name__=='__main__':
    o=[]
    for q in sys.argv[2:]:
        p,a,b=map(int,q.split(','));o.append(over(p,a,b)[:,150:2200])
    im=np.vstack(o);s=float(sys.argv[1]);cv2.imwrite('t.png',cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA))
