from pieces import *
import sys,os,tempfile
def at(n,X,Y):   # a point of pieces.png as displayed -> pixels of the page (K times)
    p,q,x0,x1=S[n];y=lab(p)[3][q-1];f=2100/1659;w,h=(x1-x0)*K,200*K;z=min(1040/w,540/h)
    return x0*K+(X*f-(n%2)*1050)/z, y-125*K+(Y*f-(n//2)*560)/z
def ctr(p,c):
    s=lab(p)[2][c-1];return (s[1].start+s[1].stop)/2,(s[0].start+s[0].stop)/2
def off(n,c):    # height of a piece against the line it was written on
    return ctr(S[n][0],c)[1]-lab(S[n][0])[3][S[n][1]-1]
E=[]
def word(n,gone,keep_moved=(),add=(),cut={},tint=(),col=1):E.append(dict(n=n,p=S[n][0],q=S[n][1],gone=gone,moved=keep_moved,add=add,cut=cut,tint=tint,col=col))
for n,suk,dots,shad,dam,sd,big_,t,cr,cl in((0,294,332,300,292,322,340,343,266,112),(2,414,458,419,410,441,462,470,265,100),(4,659,684,657,652,674,688,694,245,100)):
    p=S[n][0];d,s0,h0=ctr(p,dots),ctr(p,shad),ctr(p,sd);dy=s0[1]-h0[1]
    fatha_gap=dy*.95;dz=325 if n==0 else 455 if n==2 else 682
    word(n,[suk],[(dam,0,fatha_gap)],[(p,shad,d[0],d[1]+dy)],{big_:[(0,at(n,cr,0)[0])],t:[(at(n,cl,0)[0],1e9)]},[dots,dam,'add',dz],2)
wy=ctr(10,761);hz=lab(12)[2][436]
word(1,[],[(724,0,-24),(739,0,-24)],[(12,437,wy[0]+16,lab(10)[2][760][0].start-(hz[0].stop-hz[0].start)/2-9)],{},[761,724,739,'add'])
word(3,[575],[],[(15,656,ctr(13,575)[0],lab(13)[3][8]+off(7,656))],{571:[(at(3,1318,0)[0],1e9)]},[550,'add'])
b=lambda n,c:lab(S[n][0])[3][S[n][1]-1]+off(8,c)
word(5,[475,478,473],[],[(15,414,*at(5,1192,1056)),(15,414,*at(5,1052,1062)),(15,584,at(5,966,0)[0],b(5,584)+12),(15,594,at(5,968,0)[0],b(5,594)+12)],{432:[(at(5,1138,0)[0],at(5,1250,0)[0]),(0,at(5,1094,0)[0])],437:[(at(5,962,0)[0],1e9)]},[468,'add'])
word(6,[595,596,593],[],[(15,549,*at(6,388,1518)),(15,549,*at(6,252,1520)),(15,584,at(6,184,0)[0],b(6,584)+12),(15,594,at(6,186,0)[0],b(6,594)+12)],{578:[(at(6,330,0)[0],1e9),(0,at(6,284,0)[0])],563:[(at(6,176,0)[0],1e9)]},[591,'add'])
word(7,[],[(638,at(7,1026,0)[0]-ctr(15,638)[0],0)],[(15,565,*at(7,1020,1500)),(15,656,at(7,1004,0)[0],lab(15)[3][9]+off(7,656)),(15,584,at(7,1052,0)[0],b(7,584)+8),(15,594,at(7,1054,0)[0],b(7,594)+8)],{612:[(at(7,985,0)[0],at(7,1050,0)[0])]},[638,'add'])
def trace(m):
    f=tempfile.mktemp();Image.fromarray(~m).convert('1').save(f+'.pbm');subprocess.run(['potrace','-s','--flat','-t','25','-a','1.1','-O','0.4','-u','2','-o',f+'.svg',f+'.pbm'],check=True)
    t=open(f+'.svg').read();os.remove(f+'.svg');os.remove(f+'.pbm');return ' '.join(re.findall(r' d="([^"]*)"',t)).replace('\n',' ')
HIT=[]
def put(m,p,c,x,y):
    s=lab(p)[2][c-1];g=lab(p)[1][s]==c;a,b_=int(round(y-g.shape[0]/2)),int(round(x-g.shape[1]/2));m[a:a+g.shape[0],b_:b_+g.shape[1]]|=g
def page(p):
    m,l,ob,pk=lab(p);base=m.copy();H=np.zeros_like(m);V=[np.zeros_like(m) for _ in range(3)]
    for e in E:
        if e['p']!=p:continue
        mv={c:(dx,dy) for c,dx,dy in e['moved']}
        for c in set(e['gone'])|set(mv)|set(e['cut'])|{t for t in e['tint'] if t!='add'}:
            g=l==c;base&=~g;H|=g
            if c in e['gone']:continue
            if c in e['cut']:
                k=np.zeros_like(m)
                for a,b_ in e['cut'][c]:k[:,int(max(0,a)):int(min(m.shape[1],b_))]=True
                V[e['col']]|=g&k;V[0]|=g&~k
            else:
                x,y=ctr(p,c);dx,dy=mv.get(c,(0,0));put(V[e['col'] if c in e['tint'] else 0],p,c,x+dx,y+dy)
        for q,c,x,y in e['add']:
            t=np.zeros_like(m);put(t,q,c,x,y);n=int((nd.binary_dilation(t,iterations=5)&(base|V[0]|V[1]|V[2])).sum());HIT.append((c,n));V[e['col']]|=t
    return dict(h=m.shape[0],w=m.shape[1],base=trace(base),hafs=trace(H) if H.any() else '',shubah=[trace(v) if v.any() else '' for v in V]),base,H,V
if __name__=='__main__':
    p=int(sys.argv[1]);d,B,H,V=page(p);json.dump(d,open(f'v{p}.json','w'));np.savez_compressed(f'm{p}.npz',H=H,V=np.array(V),B=B);print(p,len(d['base'])//1000,'KB','added pieces near other ink:',HIT)
