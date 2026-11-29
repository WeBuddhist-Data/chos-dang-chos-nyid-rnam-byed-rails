import sys,glob
p=glob.glob('1-SOURCES/Commentaries/*རྒྱན།.md')[0]
L=open(p,encoding='utf-8').read().split('\n')
for a in sys.argv[1:]:
    parts=a.split(':')
    s,e=map(int,parts[0].split('-'))
    n=int(parts[1]) if len(parts)>1 else 500
    for i in range(s,e+1):
        l=L[i-1].strip()
        if not l: continue
        print(i, l if len(l)<=2*n else l[:n]+' [...] '+l[-n:])
