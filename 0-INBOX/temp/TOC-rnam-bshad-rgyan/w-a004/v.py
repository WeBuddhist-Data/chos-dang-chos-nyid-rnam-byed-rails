import re
src=open('../../../1-SOURCES/Commentaries/ཆོས་དང་ཆོས་ཉིད་རྣམ་འབྱེད་ཀྱི་རྣམ་པར་བཤད་པའི་རྒྱན།.md',encoding='utf-8').read().split('\n')[880:1120]
n=lambda s:re.sub(r'\s','',s)
t=n(''.join(src))
for i,l in enumerate(open('candidates/chunk_004.md',encoding='utf-8').read().split('\n')):
    m=re.match(r'(CONTEXT|SECTION_TITLE|\d+\.):? (.*)',l)
    if m and n(m[2]) not in t: print(i+1,l)
