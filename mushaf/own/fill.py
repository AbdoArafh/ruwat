# the private trial's upload folder, from the built app
import os,re,glob
O='upload';ch=[]
for f in glob.glob('own/*.*'):
    d=open(f,'rb').read();t=f"{O}/{os.path.basename(f)}"
    if f.endswith('app.js'):d=re.sub(rb'mushaf/p/(\d+)-[0-9a-f]{8}\.bin',rb'p/\1.bin',d)
    if not os.path.exists(t) or open(t,'rb').read()!=d:open(t,'wb').write(d);ch.append(t[len(O)+1:])
for f in glob.glob('own/mushaf/p/*.bin'):
    i=re.search(r'/(\d+)-',f)[1];t=f'{O}/p/{i}.bin';d=open(f,'rb').read()
    if open(t,'rb').read()!=d:open(t,'wb').write(d);ch.append(f'p/{i}.bin')
print(len(ch),[c for c in ch if c[0]!='p'])
