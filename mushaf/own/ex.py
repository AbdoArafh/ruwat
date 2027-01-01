import pymupdf,sys
d=pymupdf.open('../kf1/old.pdf');a,b=int(sys.argv[1]),int(sys.argv[2])
for p in range(a,b):
    x=d[p+2].get_images()[0][0];pymupdf.Pixmap(pymupdf.csRGB,pymupdf.Pixmap(d,x)).save(f'pr/{p}.png')
