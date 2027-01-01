"""printed ink that no word covers"""
import pickle,sys,numpy as np,cv2
from multiprocessing import Pool
from refit import *
def work(p):
    cv2.setNumThreads(1);ds,I,T,W=load(p);tw=[d for d in W if d['kind']in('one','two','split')]
    if p==31:return []
    x0=min(d['G'][1] for d in tw);x1=max(d['G'][1]+d['G'][0].shape[1] for d in tw);r=(I>.55)&(cv2.dilate((T>.25).astype('u1'),np.ones((9,9)))==0);r=cv2.morphologyEx(r.astype('u1'),cv2.MORPH_OPEN,np.ones((2,2)));r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((9,9)));M=np.zeros_like(r)
    for l in {d['line'] for d in tw}:
        q=[d['y']*d['m'][1]*3+d['m'][3] for d in tw if d['line']==l];y=int(np.median(q));M[max(0,y-85):y+35,x0:x1]=1
    for d in ds:
        if d['kind']=='ayah' and 'frame' in d:cv2.circle(M,(int(d['frame'][0]*3),int(d['frame'][1]*3)),62 if p>2 else 48,0,-1)
    n,_,s,c=cv2.connectedComponentsWithStats(r*M);return [(int(s[i][4]),p,int(c[i][0]),int(c[i][1]),int(s[i][2]),int(s[i][3])) for i in range(1,n) if s[i][4]>60]
if __name__=='__main__':
    with Pool(4) as P:R=sorted((x for r in P.imap_unordered(work,range(1,605),chunksize=4) for x in r),reverse=True)
    pickle.dump(R,open('gapink.pkl','wb'));print(len(R));print(R[:60])
