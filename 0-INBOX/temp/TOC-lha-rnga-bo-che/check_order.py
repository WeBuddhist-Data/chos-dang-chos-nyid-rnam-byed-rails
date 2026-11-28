import io,re,glob
src=glob.glob('1-SOURCES/Commentaries/*ལྷའི་རྔ་བོ་ཆེ།.md')[0]
L=io.open(src,encoding='utf-8').read().split('\n')
n=lambda s:re.sub(r'[\s\xa0་༌།༎]+','',s)
T='';ln=[]
for i,l in enumerate(L,1):
    x=n(l);T+=x;ln+=[i]*len(x)
ordr=r'^(དང་པོ|གཉིས་པ|གསུམ་པ|བཞི་པ|ལྔ་པ|དྲུག་པ|བདུན་པ|བརྒྱད་པ|དགུ་པ|བཅུ་པ)་'
cur=0
for line in io.open('0-INBOX/temp/toc-tree-lha-rnga-bo-che.md',encoding='utf-8'):
    m=re.match(r'\s*\* ([\d.]+?)\.? (.+)',line.rstrip())
    if not m: continue
    num,t=m.groups()
    full=n(t); core=n(re.sub(ordr,'',t))
    p=T.find(full,cur); how='full'
    if p<0: p=T.find(core,cur); how='no-ordinal'
    if p<0:
        q=T.find(core); print(num,t,'NOT FOUND in order; first at line',ln[q] if q>=0 else None); continue
    print(num,'line',ln[p],how); cur=p+1
