"""where he wrote the small meem, small noon and small zah"""
import fix,pages,comp2 as c,pickle
o=[]
for w in fix.home():
    s=c.src(w)
    if s is None:continue
    for n,m in enumerate(s.M):
        i=s.mark[n]
        if m[0] in('MM','ZH','NN') and i is not None:
            b=s.r['box'][i];o.append((m[0],float(s.r['s'][i]),s.r['p'],s.r['i'],i,b[2]-b[0],b[3]-b[1],m[1:5],w))
pickle.dump(o,open('mm.pkl','wb'));print(len(o))
