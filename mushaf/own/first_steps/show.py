from pieces import *
o=Image.new('RGB',(1700,1300),'white')
for n,(p,q,x0,x1) in enumerate(S[:8]):
    z=np.load(f'm{p}.npz');y=lab(p)[3][q-1];s=np.s_[y-125*K:y+75*K,x0*K:x1*K]
    for k in(0,1):
        a=np.full(z['B'][s].shape+(3,),255,'uint8');a[z['B'][s]]=(20,20,20)
        if k==0:a[z['H'][s]]=(20,20,20)
        else:
            for v,c in zip(z['V'],((20,20,20),(255,0,255),(0,0,255))):a[v[s]]=c
        im=Image.fromarray(a);f=min(410/im.width,310/im.height);o.paste(im.resize((int(im.width*f),int(im.height*f))),((n%2)*850+k*425,n//2*325))
o.save('show.png')
