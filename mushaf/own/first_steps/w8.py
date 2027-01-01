from lib import *
S=[(8,5),(10,11),(12,7),(13,9),(14,11),(15,7),(15,9),(15,10)]
o=Image.new('L',(1654,8*185),255);c={}
for p in range(8,16):c[p]=lines(big(p));print(p,len(c[p]),[x//K for x in c[p]][:4])
for n,(p,q) in enumerate(S):
    y=c[p][q-1]//K;im=Image.open(f'p{p}.jpg').convert('L');o.paste(im.crop((0,150+y-115,1654,150+y+65)),(0,n*185))
o.save('w8.png')
