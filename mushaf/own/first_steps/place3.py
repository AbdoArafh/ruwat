import sys
P0=sys.argv[1]
exec(open('place.py').read().split("if __name__=='__main__':")[0])
pp=json.load(open(f'pp{P}.json'));U=3;Hh,Ww=old.shape
def paint(c,ids,box,cx,cy,sx,sy):
    for i in ids:
        g=np.argwhere(lab[ob[i]]==i+1);X=((g[:,1]+ob[i][1].start-box[0]-box[2]/2)/sx+cx)*U;Y=((g[:,0]+ob[i][0].start-box[1]-box[3]/2)/sy+cy)*U
        c[Y.round().astype(int).clip(0,c.shape[0]-1),X.round().astype(int).clip(0,c.shape[1]-1)]=True
WX=lambda x,u:u[5] if len(u)>5 else x['sx']
def cover(skip=()):
    c=np.zeros((Hh*U,Ww*U),bool)
    for n,x in enumerate(pp):
        for m,u in enumerate(x['parts']):
            if (n,m) not in skip:paint(c,u[0],u[4],u[1],u[2],WX(x,u),x['sy'])
    return nd.binary_dilation(c,iterations=3)
B=lambda ids:(lambda y0,y1,x0,x1:[int(x0),int(y0),int(x1-x0),int(y1-y0)])(min(ob[i][0].start for i in ids),max(ob[i][0].stop for i in ids),min(ob[i][1].start for i in ids),max(ob[i][1].stop for i in ids))
log=[]
for x in pp:
    t=x['t'].rstrip('ۚۖۗۘۙۛٓ')
    if not t.endswith(('ۥ','ۦ')):continue
    ids=[i for u in x['parts'] for i in u[0]];b=pk[x['q']]
    c=[i for i in ids if 10<ob[i][1].stop-ob[i][1].start<52 and 10<ob[i][0].stop-ob[i][0].start<52 and -62<(ob[i][0].start+ob[i][0].stop)/2-b<45]
    # the small letter is the leftmost of the small pieces beside the line, left of the letter before it
    s=min(c,key=lambda i:ob[i][1].start+ob[i][1].stop);h=[i for i in ids if area[i]>330 and i!=s and ob[i][1].start>ob[s][1].start]
    if 'ٓ' in x['t'][-3:]:
        up=[i for i in ids if i!=s and ob[i][0].stop<ob[s][0].start and abs((ob[i][1].start+ob[i][1].stop)/2-(ob[s][1].start+ob[s][1].stop)/2)<26 and ob[i][0].stop-ob[i][0].start<26];g=[s]+up[:1]
    else:g=[s]
    u=next(u for u in x['parts'] if s in u[0]);nb=B(g)
    ex=u[1]+((nb[0]+nb[2]/2)-(u[4][0]+u[4][2]/2))/x['sx'];ey=u[2]+((nb[1]+nb[3]/2)-(u[4][1]+u[4][3]/2))/x['sy']
    rest=[i for i in u[0] if i not in g]
    if rest:
        rb=B(rest);cx=u[1]+((rb[0]+rb[2]/2)-(u[4][0]+u[4][2]/2))/x['sx'];cy=u[2]+((rb[1]+rb[3]/2)-(u[4][1]+u[4][3]/2))/x['sy'];u[:]=[rest,float(cx),float(cy),u[3],rb]
    else:x['parts'].remove(u)
    x['parts'].append([g,float(ex),float(ey),0,nb]);x['_s']=len(x['parts'])-1
keep=old
sk={(n,x['_s']) for n,x in enumerate(pp) if '_s' in x};c=cover(sk).reshape(Hh,U,Ww,U).mean((1,3));res_=np.where(c>.5,0,old)
for n,x in enumerate(pp):
    if '_s' not in x:continue
    u=x['parts'][x.pop('_s')];m=mask(u[0])[0];old=res_
    r=match(m,u[1],u[2],x['sx'],x['sy'],11,3,3);r=match(m,r[1],r[2],x['sx'],x['sy'],1,1,6)
    if r[0]>.6:log.append((x['t'],round(r[1]-u[1],1),round(r[2]-u[2],1),round(r[0],2)));u[1],u[2],u[3]=float(r[1]),float(r[2]),float(r[0])
    else:log.append((x['t'],'NOT FOUND',round(r[0],2)))
old=keep
# any other mark that does not lie on printed ink
def on(ids,box,cx,cy,sx,sy):
    z=np.zeros((Hh*U,Ww*U),bool);paint(z,ids,box,cx,cy,sx,sy);yy,xx=np.where(z);return float(old[(yy//U).clip(0,Hh-1),(xx//U).clip(0,Ww-1)].mean())
loose=[]
for n,x in enumerate(pp):
    for m,u in enumerate(list(x['parts'])):
        if len(u[0])<2:continue
        for i in list(u[0]):
            if area[i]<60 or (lab[max(0,pk[x['q']]-15):pk[x['q']]+10,ob[i][1]]==i+1).sum()>28 and area[i]>330:continue
            nb=B([i]);ex=u[1]+((nb[0]+nb[2]/2)-(u[4][0]+u[4][2]/2))/x['sx'];ey=u[2]+((nb[1]+nb[3]/2)-(u[4][1]+u[4][3]/2))/x['sy'];v=on([i],nb,ex,ey,x['sx'],x['sy'])
            if v<.62:loose.append((n,m,i,nb,ex,ey,v))
c=np.zeros((Hh*U,Ww*U),bool);skip={i for _,_,i,*_ in loose};marks=[]
for x in pp:
    for u in x['parts']:paint(c,[i for i in u[0] if i not in skip],u[4],u[1],u[2],x['sx'],x['sy'])
def best(t):
    global old
    n,m,i,nb,ex,ey,v=t;x=pp[n];old=res_;r=match(mask([i])[0],ex,ey,x['sx'],x['sy'],9,6,2);r=match(mask([i])[0],r[1],r[2],x['sx'],x['sy'],1,1,6);old=keep
    return r[0]-.03*np.hypot(r[1]-ex,r[2]-ey),r
todo=list(loose);res_=np.where(nd.binary_dilation(c,iterations=3).reshape(Hh,U,Ww,U).mean((1,3))>.5,0,keep);B_={t[2]:best(t) for t in todo}
while todo:   # the surest mark first; its place is then taken
    t=max(todo,key=lambda t:B_[t[2]][0]);todo.remove(t);n,m,i,nb,ex,ey,v=t;x=pp[n];r=B_[i][1];w=on([i],nb,r[1],r[2],x['sx'],x['sy']);good=r[0]>.72 and w>v+.02
    marks.append((x['q']+1,x['t'],round(float(r[1]-ex),1),round(float(r[2]-ey),1),round(r[0],2),good));at=(r[1],r[2]) if good else (ex,ey)
    if good:
        u=next(u for u in x['parts'] if i in u[0]);rest=[j for j in u[0] if j!=i];rb=B(rest)
        cx=u[1]+((rb[0]+rb[2]/2)-(u[4][0]+u[4][2]/2))/x['sx'];cy=u[2]+((rb[1]+rb[3]/2)-(u[4][1]+u[4][3]/2))/x['sy'];u[:]=[rest,float(cx),float(cy),u[3],rb];x['parts'].append([[i],float(r[1]),float(r[2]),float(r[0]),nb])
    one=np.zeros_like(c);paint(one,[i],nb,*at,x['sx'],x['sy']);res_=np.where(nd.binary_dilation(one,iterations=3).reshape(Hh,U,Ww,U).mean((1,3))>.5,0,res_)
    for k in todo:
        if abs(k[4]-at[0])<30 and abs(k[5]-at[1])<14:B_[k[2]]=best(k)
# letters that still match badly: marks go to their own places, the letters may have their own width
wide=[]
for x in pp:
    for u in list(x['parts']):
        big=[i for i in u[0] if area[i]>330]
        if len(big)!=1 or u[4][2]<60:continue
        nb=B(big);ex=u[1]+((nb[0]+nb[2]/2)-(u[4][0]+u[4][2]/2))/x['sx'];ey=u[2]+((nb[1]+nb[3]/2)-(u[4][1]+u[4][3]/2))/x['sy'];m0=mask(big)[0]
        z=match(m0,ex,ey,x['sx'],x['sy'],0,0,6)[0]
        if z>.86:continue
        R=max(((match(m0,ex,ey,x['sx']+d,x['sy'],7,1.5,2),x['sx']+d) for d in np.arange(-.3,.55,.05)),key=lambda t:t[0][0]);r=match(m0,R[0][1],R[0][2],R[1],x['sy'],1,1,6)
        if r[0]<z+.04:continue
        small=[i for i in u[0] if i not in big];x['parts'].remove(u);x['parts'].append([big,float(r[1]),float(r[2]),float(r[0]),nb,float(R[1])]);wide.append((x['q']+1,x['t'],round(z,2),round(r[0],2),round(R[1]/x['sx'],2)))
        for i in small:
            b=B([i]);px,py=u[1]+((b[0]+b[2]/2)-(u[4][0]+u[4][2]/2))/x['sx'],u[2]+((b[1]+b[3]/2)-(u[4][1]+u[4][3]/2))/x['sy'];x['parts'].append([[i],float(px),float(py),0,b])
print(P,'own width',wide)
print(P,'marks moved',sum(k[-1] for k in marks),'far',[k for k in marks if k[-1] and abs(k[2])+abs(k[3])>7])
json.dump(pp,open(f'pp{P}.json','w'),ensure_ascii=False,default=int)
# what is printed and we do not cover, and what we draw where nothing is printed
c=cover().reshape(Hh,U,Ww,U).mean((1,3));y0,y1,x0,x1=int(1100*.112),int(1100*.898),int(759*(l+.008)),int(759*(l+.735))
miss=(old>.55)&(c<.3);col=np.asarray(Image.open(f'../s8/n{P}.png').convert('RGB')).astype(int);miss[:y0]=miss[y1:]=False;miss[:,:x0]=miss[:,x1:]=False
for f in json.load(open('frames.json')):
    if f[0]==P:miss[int(f[4])-26:int(f[4])+30,int(f[3])-22:int(f[3])+24]=False
L,n=nd.label(nd.binary_dilation(miss),np.ones((3,3)));A=[(int((miss&(L==i+1)).sum()),int(np.mean(np.where(L==i+1)[0])),int(np.mean(np.where(L==i+1)[1]))) for i in range(n)]
near=lambda y,xx:min(((abs(u[2]-y)*2+max(0,abs(u[1]-xx)-u[4][2]/2/x['sx'])),x['q']+1,x['t']) for x in pp for u in x['parts'])[1:]
print(P,'UNCOVERED',sorted([(a,)+near(y,xx) for a,y,xx in A if a>=7],reverse=True))
if P==14:   # by eye: the first waw of the page stands 2.6 further right
    x=next(x for x in pp if x['q']==0);u=max((u for u in x['parts'] if any(area[i]>330 for i in u[0])),key=lambda u:u[1]);u[1]+=2.6;json.dump(pp,open('pp14.json','w'),ensure_ascii=False,default=int);print('moved',x['t'],u[4])
