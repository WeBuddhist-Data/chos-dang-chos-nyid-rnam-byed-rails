import io,re,glob,os
src=glob.glob('1-SOURCES/Commentaries/*རྣམ་པར་བཤད་པའི་རྒྱན*.md')[0].replace(chr(92),'/')
out='0-INBOX/raw-data/ཆོས་དང་ཆོས་ཉིད་རྣམ་པར་འབྱེད་པའི་འགྲེལ་པ་ཡེ་ཤེས་སྣང་བ་རྣམ་འབྱེད།/རྣམ་བཤད་རྒྱན། TOC Tree.md'
assert not os.path.exists(out)
def shad(t):
    t=t.strip().rstrip('་༌།')
    last=t.split('་')[-1]
    base=re.sub(r'[\u0f71-\u0f84]+$','',last)
    if base.endswith('ང'): return t+'༌།'
    if base.endswith(('ཀ','ག','ཤ')): return t+' །'
    return t+'།'
body=[]
for l in io.open('0-INBOX/temp/toc-tree-rnam-bshad-rgyan.md',encoding='utf-8').read().splitlines():
    m=re.match(r'(\s*\* [\d.]+?\.? )(.+)',l)
    body.append(m.group(1)+shad(m.group(2)) if m else l)
while body and not body[0].startswith('## '): body.pop(0)
fm=f'''---
registered_id: rnam-bshad-rgyan
source_file: {src}
stage: toc-tree
date: 2026-11-29
status: draft
---

'''
io.open(out,'w',encoding='utf-8',newline='\n').write(fm+'\n'.join(body).rstrip()+'\n')
e=[l for l in body if re.match(r'\s*\* ',l)]
print('entries',len(e),'with shad',sum(l.rstrip().endswith('།') for l in e),'max depth',max(l.split()[1].rstrip('.').count('.')+1 for l in e))
for l in e:
    if l.rstrip().endswith(' །') or l.endswith('༌།'): print(l.strip())
