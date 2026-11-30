b='0-INBOX/temp/'
rows=[l.split('|',1) for l in open(b+'TOC-rnam-bshad-rgyan/w-tree/outline.txt',encoding='utf-8').read().split('\n') if l]
c=[];out=['## དཀར་ཆག / Table of Contents','']
for d,t in rows:
    d=int(d)
    assert d<=len(c)
    if d==len(c): c.append(1)
    else:
        del c[d+1:]; c[d]+=1
    n='.'.join(map(str,c))+('.' if d==0 else '')
    out.append('   '*d+'* '+n+' '+t.strip())
open(b+'toc-tree-rnam-bshad-rgyan.md','w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
print(len(rows))
