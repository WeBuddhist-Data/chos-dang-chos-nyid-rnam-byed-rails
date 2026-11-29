import io,re,glob
d='0-INBOX/raw-data/ཆོས་དང་ཆོས་ཉིད་རྣམ་འབྱེད།'
t=io.open(d+'/ལྷའི་རྔ་བོ་ཆེ།-transcluded.md',encoding='utf-8').read()
root=io.open(glob.glob('1-SOURCES/Text/*.md')[0],encoding='utf-8').read()
V={}
for b in re.split(r'\n\s*\n',root):
    m=re.search(r' \^(\d+-\d+)\s*$',b)
    if m and not m.group(1).endswith('-0'):
        V[m.group(1)]=[l for l in b.split('\n') if l.strip() and not l.startswith('#')]
def bi(s):
    w=[x for x in re.split(r'[་།\s\xa0༌]+',re.sub(r'\^[\d-]+','',s)) if x]
    return {(w[i],w[i+1]) for i in range(len(w)-1)}
parts=re.split(r'((?:!\[\[[^\]]*\]\]\n)+)',t)
segs=[parts[0]]+[parts[i+1] for i in range(1,len(parts),2)]
groups=[re.findall(r'#\^([\d-]+)\]\]',parts[i]) for i in range(1,len(parts),2)]
S=[bi(s) for s in segs[1:]]
for g,ids in enumerate(groups):
    for b in ids:
        v=bi(' '.join(V[b]))
        sc=[len(v&s)/max(1,len(v)) for s in S]
        best=max(range(len(S)),key=lambda k:sc[k])
        if abs(best-g)>1 and sc[best]>sc[g]+.05: print('far',b,'at group',g,round(sc[g],2),'best',best,groups[best],round(sc[best],2))
        here=sum(1 for _ in [0])
        near=max(sc[max(0,g-1):g+2])
        if near<.2: print('weak',b,round(sc[g],2),round(near,2))
