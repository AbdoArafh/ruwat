import pickle,collections,json,os
res,st=pickle.load(open('lab.pkl','rb'));P=collections.defaultdict(list);os.makedirs('pg',exist_ok=True)
for r in res:
    for d in r:
        if d['kind']=='miss':print('miss',d);continue
        if d['kind']=='one' and d['items'][0][0]=='N':d['kind']='ayah'
        for c in d['cs']:c['b']=tuple(map(float,c['b']));c['a']=float(c['a']);c['c']=[[(o,[(round(float(x),3),round(float(y),3)) for x,y in v]) for o,v in q] for q in c['c']]
        P[d['page']].append(d)
for p,d in P.items():pickle.dump(d,open(f'pg/{p}.pkl','wb'),4)
pickle.dump(st,open('stat.pkl','wb'));print(len(P))
