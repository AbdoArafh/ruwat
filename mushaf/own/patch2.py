s=open('prune.py').read()
s=s.replace("H=[M[i] for i in use[10]]","""
NJ=set('Aدذرزوة')
def split(P):
    out=[]
    for p in P:
        g=[];n=len(p[4])
        for i,((cx,k),e) in enumerate(zip(p[4],p[6])):
            g.append((cx,k,e));L=[a for a in c.SL.get(k,'') if a!='a']
            if L and L[-1] in NJ and any(c.key([0,0,0,0,[q]]) for q in p[4][i+1:]):out.append(mk(p,g));g=[]
        if g:out.append(mk(p,g))
    return out
def mk(p,g):
    if len(g)==len(p[4]):return [*p[:5],p[5],p[6],True]
    cs=collections.Counter(e[2] for _,_,e in g if e[2]!=(0,0,0)).most_common(1)
    return [min(e[0] for _,_,e in g),max(e[1] for _,_,e in g),p[2],p[3],[(a,b) for a,b,_ in g],cs[0][0] if cs else (0,0,0),[e for _,_,e in g],False]
def small(P,M_):
    # a small letter written over or under another letter is a sign, not a part of the word
    out=[];m=list(M_)
    for p in P:
        if len(P)>1 and (p[3]<-330 or p[2]>120) and p[3]-p[2]<900 and c.key(p) in('س','ص','ں','ٮ','ه',''):m.append(['SS' if c.key(p)=='س' else 'S?'+c.key(p),(p[0]+p[1])/2,(p[2]+p[3])/2,p[1]-p[0],p[3]-p[2],p[5],tuple(k for _,k in p[4])]);ODD[tuple(k for _,k in p[4]),c.key(p),p[2]>0]+=1
        else:out.append(p)
    return out,m
ODD=collections.Counter()
old=[[len(q[0]) for q in []]]
OLDH=[M[i] for i in use[10]]
for i,q in enumerate(M):
    P,m=small(q[0],q[1]);M[i]=(split(P),m)
print('signs',ODD.most_common(20),'split',sum(len(a[0])!=len(b) for a,b in zip([M[i] for i in use[10]],[q[0] for q in OLDH])),flush=True)
H=[M[i] for i in use[10]]""")
s=s.replace("(c.key(p),p[0]//8,p[1]//8,p[5])","(c.key(p),p[0]//8,p[1]//8,tuple(e[2] for e in p[6]))").replace("m[5]) for m in q[1])","m[5]) for m in q[1])").replace("pickle.dump((H,X,pick)","pickle.dump((H,X,pick,[[p[:2] for p in q[0]] for q in OLDH])")
s=s.replace("c.M,c.","c.M,c.")
open('prune.py','w').write(s)
s=open('comp2.py').read()
s=s.replace("H_,X_,PICK=pickle.load(open('cm.pkl','rb'))","H_,X_,PICK,OLD=pickle.load(open('cm.pkl','rb'))")
s=s.replace("        elif l[0]=='P' and l[1]<len(q.P):q.part[l[1]].append(i)","""        elif l[0]=='P' and l[1]<len(OLD[w]):
            a,b=OLD[w][l[1]];S=[j for j,x in enumerate(q.P) if x[0]>=a-30 and x[1]<=b+30]
            if len(S)==1:q.part[S[0]].append(i)
            elif S:
                # one outline or several over the parts: by place inside the old part
                bx=[r['box'][k] for k,z in enumerate(r['lab']) if z and z[0]=='P' and z[1]==l[1]];u0=min(z[0] for z in bx);u1=max(z[2] for z in bx);x=a+((r['box'][i][0]+r['box'][i][2])/2-u0)/max(u1-u0,1)*(b-a);q.part[min(S,key=lambda j:abs((q.P[j][0]+q.P[j][1])/2-x))].append(i)
            else:q.other.append(i)""")
# colours: only the letters that the app colours
s=s.replace("        for i in q.part[j]:out.append([r['p'],r['i'],i,dx[0],dx[1],XP[j_][5]]);used.add(i)","""        col=XP[j_][5];cs=[e for e in XP[j_][6]];spans=None
        if col!=BLACK and any(e[2]!=col for e in cs) and q.part[j]:
            spans=[]
            for n_,e in enumerate(cs):
                if e[2]==BLACK:continue
                a=e[0] if n_+1<len(cs) else None;b=e[1] if n_ else None
                spans.append([-1e9 if a is None else topx(j_,f[j_](a))+dx[0],1e9 if b is None else topx(j_,f[j_](b))+dx[0],e[2]])
        for i in q.part[j]:out.append([r['p'],r['i'],i,dx[0],dx[1],spans or col]);used.add(i)""")
s=s.replace("        g=borrow(m[0],r['p']) if m[0] not in(","        note.setdefault('at',[]).append(len(out))\n        g=smallS(m,r['p']) if m[0]=='SS' else borrow(m[0],r['p']) if m[0] not in(")
s=s.replace("def donor(","""def smallS(m,p):return SMALL.get('SS')
SMALL={}
def donor(""")
s=s.replace("    for kk,v in n2.items():\n                    if kk!='nomore'","    for kk,v in n2.items():\n                    if kk=='at':note.setdefault('at',[]).extend(v)\n                    elif kk!='nomore'")
open('comp2.py','w').write(s)
