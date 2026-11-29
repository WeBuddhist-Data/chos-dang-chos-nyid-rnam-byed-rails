import io,glob,re,sys
src=io.open(glob.glob('1-SOURCES/Commentaries/ཆོས་དང་ཆོས་ཉིད*ཡེ་ཤེས་སྣང་བ*.md')[0],encoding='utf-8').read()
norm=lambda s:re.sub(r'\s+','',s)
body=norm(''.join(src.split('\n')[:80]))
out=io.open('0-INBOX/temp/TOC-yeshe-nangwa/candidates/chunk_000.md',encoding='utf-8').read()
bad=0;n=0
for b in re.split(r'\n\n(?=CONTEXT:)',out)[1:]:
    n+=1
    c=b.split('CONTEXT:')[1].split('SECTION_TITLE:')[0]
    t=b.split('SECTION_TITLE:')[1].split('ITEMS:')[0]
    items=re.findall(r'^\d+\. (.*)$',b,re.M)
    for k,s in [('ctx',c),('title',t.strip().rstrip('་'))]+[('item',i.rstrip('་')) for i in items]:
        if norm(s) not in body: bad+=1; print(n,k,s.strip())
print('blocks',n,'bad',bad)
