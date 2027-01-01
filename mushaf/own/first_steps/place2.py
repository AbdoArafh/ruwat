import sys
P0=sys.argv[1]
exec(open('place.py').read().split("if __name__=='__main__':")[0])
D=json.load(open(f'pl{P}.json'));S0=D['S'];pts={}
def groups(g,key):
    """joined parts of a word: letters with the marks nearest to them"""
    q=key;base=pk[q];B=[i for i in g if area[i]>330 and (lab[max(0,base-15):base+10,ob[i][1]]==i+1).sum()>28]
    if len(B)<2:return [g]
    r={b:[b] for b in B};co={b:np.argwhere(lab[ob[b]]==b+1)[::5]+[ob[b][0].start,ob[b][1].start] for b in B}
    for i in g:
        if i in B:continue
        y,x=(ob[i][0].start+ob[i][0].stop)/2,(ob[i][1].start+ob[i][1].stop)/2
        r[min(B,key=lambda b:np.sqrt(((co[b]-[y,x])**2*[.3,1.6]).sum(1)).min())].append(i)
    return list(r.values())
out=[];rep=[]
for q in range(15):
    L=[x for x in D['words'] if x['q']==q and x['score']]
    long=[x for x in L if x['box'][2]>150][:7] or L[:4]
    f=lambda sx,sy:np.mean([match(mask(x['g'])[0],x['x'],x['y'],sx,sy,5,3)[0] for x in long])
    sx=max(np.arange(S0-.3,S0+.31,.06),key=lambda s:f(s,S0));sy=max(np.arange(S0-.16,S0+.17,.04),key=lambda s:f(sx,s));sx=max(np.arange(sx-.04,sx+.05,.02),key=lambda s:f(s,sy))
    for x in L:
        m,x0,y0=mask(x['g']);c=match(m,x['x'],x['y'],sx,sy,6,3);c=match(m,c[1],c[2],sx,sy,1.2,1.2,6);W,h=x['box'][2:];tot=c[0];ps=[]
        G=groups(x['g'],q)
        if c[0]<.955 and len(G)>1:
            for g in G:
                m2,x2,y2=mask(g);ex=c[1]+(x2+m2.shape[1]/2-x0-W/2)/sx;ey=c[2]+(y2+m2.shape[0]/2-y0-h/2)/sy
                a0=match(m2,ex,ey,sx,sy,0,0,6);b0=match(m2,ex,ey,sx,sy,9 if m2.shape[1]>45 else 5,1.5);b0=match(m2,b0[1],b0[2],sx,sy,1.2,1.2,6)
                u=b0 if b0[0]>a0[0]+.02 else (a0[0],ex,ey);ps.append([g,float(u[1]),float(u[2]),float(u[0]),[x2,y2,m2.shape[1],m2.shape[0]]])
        else:ps=[[x['g'],float(c[1]),float(c[2]),float(c[0]),x['box']]]
        out.append(dict(q=q,w=x['w'],k=x['k'],t=x['t'],word=x['word'],sx=float(sx),sy=float(sy),parts=ps))
        rep+=[(round(u[3],2),q+1,x['t']) for u in ps]
json.dump(out,open(f'pp{P}.json','w'),ensure_ascii=False,default=int)
v=np.array([r[0] for r in rep]);print(P,'pieces',len(v),'median',np.median(v),'under .85:',sorted(r for r in rep if r[0]<.85),'scales',sorted({(round(x['sx'],2),round(x['sy'],2)) for x in out}))
