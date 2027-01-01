import fitz,re,sys,collections,numpy as np
import warnings;warnings.filterwarnings('ignore')
DOC=None
def page(p):
    """-> list of groups: dict(m=[a,d,e,f], rgb, C=[contour...]) contour = list of (op, pts) in group units"""
    global DOC
    DOC=DOC or fitz.open('../kf2/full.pdf')
    t=DOC[p-1].read_contents().decode().split();st=[];M=(1.,0,0,1.,0,0);rgb=(0,0,0);out=[];cur=[];n=[];stack=[]
    def mul(a,b):return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3],a[4]*b[0]+a[5]*b[2]+b[4],a[4]*b[1]+a[5]*b[3]+b[5])
    C=[]
    for x in t:
        if x[0] in'-.0123456789':n.append(float(x));continue
        if x=='q':stack.append((M,rgb))
        elif x=='Q':M,rgb=stack.pop()
        elif x=='cm':M=mul(n,M)
        elif x in('rg','RG'):
            if x=='rg':rgb=tuple(n)
        elif x=='m':C.append([('M',n)])
        elif x=='l':C[-1].append(('L',n))
        elif x=='c':C[-1].append(('C',n))
        elif x=='v' or x=='y':raise 1
        elif x=='re':a,b,w,h=n;C.append([('M',[a,b]),('L',[a+w,b]),('L',[a+w,b+h]),('L',[a,b+h])])
        elif x in('f','S','f*','B','n'):out.append(dict(m=M,rgb=rgb,op=x,C=C));C=[]
        n=[]
    return out
if __name__=='__main__':
    sig=collections.Counter();tot=0
    for p in(3,8,50,300):
        g=page(p);big=[x for x in g if abs(x['m'][0]-.00063197)<1e-6 or len(x['C'])>40];print(p,len(g),'groups',[(round(x['m'][0],7),round(x['m'][4],1),round(x['m'][5],1),len(x['C']),x['op'],x['rgb']) for x in big][:4])
        for x in big:
            for c in x['C']:
                f=c[0][1];k=tuple(round(v-f[i%2]) for o,q in c for i,v in enumerate(q));sig[k]+=1;tot+=1
    print('contours',tot,'different',len(sig),sig.most_common(3)[0][1],[v for _,v in sig.most_common(30)])
