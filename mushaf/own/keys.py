import pickle,collections,json
SL={int(k):v for k,v in json.load(open('repo/mushaf/shape_letters.json')).items()}
SL[854]='و';SL[823]='ض';SL[730]=SL[736]='Z'
T={}
for a,b in(('بتثنيYZى','ٮ'),('جحخ','ح'),('دذ','د'),('رز','ر'),('سش','س'),('صض','ص'),('طظ','ط'),('عغ','ع'),('فق','ڡ')):
    for c in a:T[c]=b
END={**dict.fromkeys('بتث','ب'),'ن':'ن',**dict.fromkeys('يىYZ','ى'),'ف':'ف','ق':'ق'}
def key(p):
    r=''.join(c for _,g in p[4] for c in SL.get(g,'').replace('a',''))
    return ''.join(T.get(c,c) for c in r[:-1])+(END.get(r[-1],T.get(r[-1],r[-1])) if r else '')   # a last letter has a shape of its own
def marks(q):return tuple(sorted(m[0] for m in q[1] if m[0][0]!='W' or m[0] in('WS','WW')))
if __name__=='__main__':
    use,M=pickle.load(open('models.pkl','rb'));D=[(tuple(key(p) for p in q[0]),marks(q)) for q in M];pickle.dump(D,open('keys.pkl','wb'))
    c=collections.Counter();parts=mk=same=0;pk=collections.Counter()
    for b in use:
        if b==10:continue
        for h,x in zip(use[10],use[b]):
            if x<0:c['no word']+=1;continue
            if D[h]==D[x]:same+=1
            elif D[h][0]==D[x][0]:mk+=1;a,z=collections.Counter(D[h][1]),collections.Counter(D[x][1]);c[(tuple((a-z).elements()),tuple((z-a).elements()))]+=1
            else:parts+=1;pk[(D[h][0],D[x][0])]+=1
    print('same',same,'marks only',mk,'letters',parts,c['no word']);print(c.most_common(30));print(len(pk),pk.most_common(45))
