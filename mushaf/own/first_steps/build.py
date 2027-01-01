import sys
P0=int(sys.argv[1])
import make as MK, json, numpy as np, re
from pieces import lab as LAB, K
from PIL import Image
from scipy import ndimage as nd
import glob
pp=json.load(open(f'pp{P0}.json'));M=4.0      # drawing units in one print pixel
base,l3,ob3,_=LAB(P0)
a1=np.asarray(Image.open(f'p{P0}.jpg').convert('L'))[150:]<128;l1,n1=nd.label(a1,np.ones((3,3)));ob1=nd.find_objects(l1)
# piece of the fine drawing for each piece of the scan
s1=ob1;fine={}
for i,s in enumerate(ob1):
    y,x=np.argwhere(l1[s]==i+1).T if False else (None,None)
    g=np.argwhere(l1[s]==i+1);u=l3[(g[:,0]+s[0].start)*K+1,(g[:,1]+s[1].start)*K+1];u=u[u>0]
    fine[i]=set(np.unique(u)) if len(u) else set()
def tr(m):
    """trace a mask; path in fine pixels with y down"""
    t=MK.trace(m);H=m.shape[0];o=[];
    return t,H
def piece(ids,box,cx,cy,sx,sy,mask=None):
    y0,x0=int((box[1]-6)*K),int((box[0]-6)*K);y1,x1=int((box[1]+box[3]+6)*K),int((box[0]+box[2]+6)*K);y0,x0=max(0,y0),max(0,x0)
    m=np.isin(l3[y0:y1,x0:x1],list(ids)) if mask is None else mask[y0:y1,x0:x1]
    d,H=tr(m);a,b=M/(sx*K),M/(sy*K)
    # fine pixel (X,Y) of the crop -> print pixel: (x0+X)/K - middle of box, scaled, + place
    tx=(x0/K-box[0]-box[2]/2)/sx*M+cx*M;ty=(y0/K-box[1]-box[3]/2)/sy*M+cy*M
    # potrace gives units of half a pixel with y up
    return [d,round(tx,1),round(ty+H*b,1),round(a/2,4),round(-b/2,4)]
ed={(e['q']-1):e for e in MK.E if e['p']==P0};_,_,H_,V_=MK.page(P0)
out=[]
for x in pp:
    q=x['q'];ids_all=set().union(*[fine[i] for u in x['parts'] for i in u[0]]);e=ed.get(q)
    touched=e and (ids_all&(set(e['gone'])|set(e['cut'])|{c for c in e['tint'] if c!='add'}))
    w=dict(line=q,word=x['word'],text=x['t'],kind=x['k'])
    if touched: print("  edit",P0,q+1,x["t"],sorted(int(v) for v in touched))
    if touched:
        bx=[u[4] for u in x['parts']];X0,Y0=min(b[0] for b in bx),min(b[1] for b in bx);B=[X0,Y0,max(b[0]+b[2] for b in bx)-X0,max(b[1]+b[3] for b in bx)-Y0]
        c=[np.average([u[k]-((u[4][j]+u[4][j+2]/2)-(B[j]+B[j+2]/2))/s for u in x['parts']],weights=[u[4][2] for u in x['parts']]) for k,j,s in((1,0,x['sx']),(2,1,x['sy']))]
        B2=[B[0]-8,B[1]-45,B[2]+16,B[3]+90];c2=[c[0]+((B2[0]+B2[2]/2)-(B[0]+B[2]/2))/x['sx'],c[1]+((B2[1]+B2[3]/2)-(B[1]+B[3]/2))/x['sy']]
        own=np.isin(l3,list(ids_all));gone=set(e['gone'])|set(e['cut'])|{t for t in e['tint'] if t!='add'}|{m[0] for m in e['moved']}
        keep=own&~np.isin(l3,list(gone))
        yy=slice(max(0,(B[1]-45)*K),(B[1]+B[3]+45)*K);xx=slice(max(0,(B[0]-8)*K),(B[0]+B[2]+8)*K)
        near=np.zeros_like(own);near[yy,xx]=True
        w['hafs']=[[*piece(None,B2,*c2,x['sx'],x['sy'],own),0]]
        sh=[keep|(V_[0]&near),V_[1]&near,V_[2]&near];w['shubah']=[[*piece(None,B2,*c2,x['sx'],x['sy'],v),k] for k,v in enumerate(sh) if v.any()]
    else:
        w['all']=[[*piece(set().union(*[fine[i] for i in u[0]]),u[4],u[1],u[2],u[5] if len(u)>5 else x['sx'],x['sy']),0] for u in x['parts']]
    out.append(w)
# ayah numbers: his frame at its printed place, with the digits of the sharp scan
pl=json.load(open(f'pl{P0}.json'));fr=[f for f in json.load(open('frames.json')) if f[0]==P0];S=pl['S'];nn=[x for x in pl['words'] if x['k']=='N']
for q in range(15):
    F_=sorted((f for f in fr if f[1]==q),key=lambda f:-f[2]);N_=sorted((x for x in nn if x['q']==q),key=lambda x:x['w']);assert len(F_)==len(N_)
    for f,x in zip(F_,N_):
        g=[i for i in x['g'] if 14<ob1[i][0].start-x['box'][1] and ob1[i][0].stop<x['box'][1]+x['box'][3]-14 and ob1[i][1].start>x['box'][0]+16 and ob1[i][1].stop<x['box'][0]+x['box'][2]-16]
        b0=[min(ob1[i][1].start for i in g),min(ob1[i][0].start for i in g)];b=[*b0,max(ob1[i][1].stop for i in g)-b0[0],max(ob1[i][0].stop for i in g)-b0[1]]
        out.append(dict(line=q,kind='N',text=x['t'],frame=[round(f[3]*M,1),round(f[4]*M,1)],all=[[*piece(set().union(*[fine[i] for i in g]),b,f[3]+.56,f[4]+1.75,S,S),0]]))
used=[i for x in pp for u in x['parts'] for i in u[0]];nums={i for x in nn for i in x['g']}
lost=[i for i in range(n1) if i not in set(used) and i not in nums and (l1[ob1[i]]==i+1).sum()>=12]
json.dump(out,open(f'b{P0}.json','w'),ensure_ascii=False,separators=(',',':'))
print(P0,'objects',len(out),'ink used twice',len(used)-len(set(used)),'ink lost',len(lost),'edited',[w['text'] for w in out if 'hafs' in w],len(json.dumps(out))//1000,'KB')
