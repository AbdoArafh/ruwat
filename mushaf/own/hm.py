# smaller files: the Hafs models alone, and where ayat end
import pickle,json,numpy as np
import diff
use,M=pickle.load(open('models.pkl','rb'))
H=[M[i] for i in use[10]];pickle.dump(H,open('hafs.pkl','wb'))
ends=set();n=0
for s,v,k,w in diff.H:
    i=diff.ay[(s,int(v))];ends.add(diff.start[i+1])
pickle.dump(dict(ends=ends,start=diff.start,ay=[(s,k) for s,v,k,w in diff.H]),open('ends.pkl','wb'));print(len(H),len(ends))
