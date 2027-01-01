"""Printed surah headings: where each stands, the averaged ornament, and the title from the sharp file placed on the print."""
import pickle,cv2,numpy as np,sys
from multiprocessing import Pool
def gold(p):
    a=cv2.imread(f'pr/{p}.png').astype('f4');return a
def cand(p):
    v=pickle.load(open(f'../kf2/v/{p}.pkl','rb'));T=[g for g in v if abs(g['m'][0]-.003794)<2e-5 or abs(g['m'][0]-.004747)<2e-5];return p,[(tuple(g['m']),g['C']) for g in T]
if __name__=='__main__':
    with Pool(2) as q:R=[r for r in q.map(cand,range(1,605),chunksize=20) if r[1]]
    import collections
    print(len(R),sum(1 for _,t in R for m,_ in t if abs(m[0]-.004747)<2e-5));print([(p,collections.Counter(round(m[5]) for m,_ in t)) for p,t in R[:6]])
    print([(tuple(round(x,3) for x in m),len(C)) for m,C in R[2][1]])
    pickle.dump(R,open('heads.pkl','wb'))
