import numpy as np,subprocess,re
from PIL import Image,ImageDraw
from scipy import ndimage as nd
K=3
def big(p):
    im=Image.open(f'p{p}.jpg').convert('L');im=im.crop((0,150,im.width,im.height))
    return np.asarray(im.resize((im.width*K,im.height*K),Image.LANCZOS))<128
def lines(m):
    r=nd.gaussian_filter1d(m.sum(1).astype(float),10*K);pk=[i for i in range(20*K,len(r)-20*K) if r[i]==r[max(0,i-40*K):i+40*K].max() and r[i]>r.max()*.4];return pk
