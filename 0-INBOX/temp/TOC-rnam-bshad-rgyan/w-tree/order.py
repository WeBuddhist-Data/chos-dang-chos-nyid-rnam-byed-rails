import glob,re
s=open(glob.glob('1-SOURCES/Commentaries/*རྒྱན།.md')[0],encoding='utf-8').read()
rows=[l.split('|',1) for l in open('0-INBOX/temp/TOC-rnam-bshad-rgyan/w-tree/outline.txt',encoding='utf-8').read().split('\n') if l]
pos=0
for k,(d,t) in enumerate(rows):
    t=re.sub(r'^(དང་པོ་(?!གསུམ)|(བཅུ་)?(གཅིག་པ་|གཉིས་པ་|གསུམ་པ་)|བཞི་པ་|ལྔ་པ་|དྲུག་པ་|བདུན་པ་|བརྒྱད་པ་|དགུ་པ་|བཅུ་པ་)','',t.strip()).rstrip('་')
    sy=t.split('་')
    found=None
    for n in range(len(sy),1,-1):
        q='་'.join(sy[:n])
        i=s.find(q,pos)
        if i>=0 and (n==len(sy) or n>=3): found=(i,n);break
    if len(sy)==1:
        i=s.find(t,pos); found=(i,1) if i>=0 else None
    if found:
        line=s.count('\n',0,found[0])+1
        print(k,d,line,'' if found[1]==len(sy) else 'PARTIAL %d/%d'%(found[1],len(sy)),t[:60])
        pos=found[0]+1
    else: print(k,d,'MISSING',t)
