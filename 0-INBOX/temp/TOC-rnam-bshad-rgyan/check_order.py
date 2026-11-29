import io,re,glob
L=io.open(glob.glob('1-SOURCES/Commentaries/*རྣམ་པར་བཤད་པའི་རྒྱན*.md')[0],encoding='utf-8').read().split('\n')
n=lambda s:re.sub(r'[\s\xa0་༌།༎]+','',s)
T='';ln=[]
for i,l in enumerate(L,1):
    x=n(l);T+=x;ln+=[i]*len(x)
ordr=r'^(དང་པོ|གཉིས་པ|གསུམ་པ|བཞི་པ|ལྔ་པ|ལྔ་བ|དྲུག་པ|བདུན་པ|བརྒྱད་པ|དགུ་པ|བཅུ་པ)་(ནི་)?'
cur=0;ok=0;tot=0
for line in io.open('0-INBOX/temp/toc-tree-rnam-bshad-rgyan.md',encoding='utf-8'):
    m=re.match(r'\s*\* ([\d.]+?)\.? (.+)',line.rstrip())
    if not m: continue
    num,t=m.groups();tot+=1
    full=n(t);core=n(re.sub(ordr,'',t))
    p=T.find(full,cur)
    if p<0: p=T.find(core,cur)
    if p<0:
        q=T.find(core);print(num,'NOT in order; first line',ln[q] if q>=0 else None);continue
    ok+=1;cur=p+1
print('matched in order',ok,'of',tot)
