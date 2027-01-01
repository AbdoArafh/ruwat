"""after prune.py: stray pieces of the app's pages that are not part of the word"""
import pickle
H,X,PICK,OLD=pickle.load(open('cm.pkl','rb'));MOD=[];JUNK={20,149,123,65,151,137,304,306,303,157,264,950,986};n=0
for k,(w,(P,M)) in enumerate(X):
    z=[]
    for m in M:
        if m[0][:2]=='S?':
            g=m[6]
            if any(a in JUNK for a in g):continue
            if g[0] in(683,767,853):continue   # the dot of the small noon, which is there already
            m=[{664:'W5',903:'W2',802:'BD',915:'BD',920:'F',990:'BD',985:'ZR',914:'SN'}.get(g[0],'??'),*m[1:6]]
            if m[0]=='??':print('unknown',w,g);continue
        z.append(m)
    if w==75687 and any(823 in [g for _,g in q[4]] for q in P):q=[q for q in P if any(g==823 for _,g in q[4])][0];e=q[6][[g for _,g in q[4]].index(823)];z.append(['ZH',(e[0]+e[1])/2,-760,260,260,e[2]])
    fixed=z!=M;M=z;bad=[q for q in P if any(g in JUNK for _,g in q[4])];two=[]
    for q in P:
        if q not in bad and any(o is not q and o[:2]==q[:2] and [g for _,g in o[4]]==[g for _,g in q[4]] for o in two):bad.append(q)
        two.append(q)
    sn=[q for q in P if [g for _,g in q[4]] in([900],[966],[512])]
    if not bad and not sn and not fixed:continue
    n+=1;MOD.append(k);M=[m for m in M if not(m[0]=='BD' and any(q[0]-30<=m[1]<=q[1]+30 for q in bad if any(g in JUNK for _,g in q[4])))]
    for q in sn:M.append(['SN' if q[4][0][1]==900 else 'DS',(q[0]+q[1])/2,(q[2]+q[3])/2,q[1]-q[0],q[3]-q[2],q[5]])
    X[k]=(w,([q for q in P if not any(q is b for b in bad) and not any(q is b for b in sn)],M));print(w,[[g for _,g in q[4]] for q in bad+sn],[m[0] for m in M])
# Bazzi 75:1 is one shape over two words there. He reads it as Qunbul does, whose page has the words apart
k=PICK[4][74536];w,(P,M)=X[k];f=[m for m in M if m[0]=='F'][0]
q=[q for q in P if q[3]<-330][0];P.remove(q);M.append(['ZR',(q[0]+q[1])/2,(q[2]+q[3])/2,q[1]-q[0],q[3]-q[2],q[5]])
MOD.append(k);PICK[3][74536]=k;PICK[3].pop(74537,None);print('75:1',P,M)
pickle.dump((H,X,PICK,OLD),open('cm.pkl','wb'),4);pickle.dump(MOD,open('mod.pkl','wb'));print(n)
