import glob,io
f=glob.glob('1-SOURCES/Commentaries/ཆོས་དང་ཆོས་ཉིད་རྣམ་འབྱེད་ཀྱི་རྣམ་པར་བཤད་པའི་རྒྱན།.md')[0]
L=io.open(f,encoding='utf-8-sig').read().split('\n')
spec=[(32,'འདི་ལ་གཉིས་ཏེ།','བསྟན་ཆོས་དངོས་སོ། །'),
(38,'བསྟན་བཅོས་དངོས་ལ་གསུམ་སྟེ།','དཔེ་དོན་བསྡུ་བའོ། །'),
(47,'ཚིགས་བཅད་གཅིག་པོ་འདི་ཡང་','དང་བཞི་སྟེ།'),
(68,'དོན་དངོས་ལ་ཡང་མདོར་','ཁས་མི་བླང་བའོ། །'),
(146,'གསུམ་པ་ཆོས་ཀྱི་མཚན་ཉིད་བཤད་པ་ལའང་','གསུམ་གྱིས་སྟོན་ཏོ། །'),
(212,'ལྔ་པ་འཁྲུལ་བའི་ཚུལ་ནི།','ཚུལ་གསུམ་གྱིས་གསུངས་ཏེ།')]
out=[]
for i,(n,a,b) in enumerate(spec,1):
    s=L[n-1]; x=s.index(a); y=s.index(b,x)+len(b)
    out+=['Enumeration Block %d:'%i,s[x:y]]
t='\n'.join(out)+'\n'
io.open('0-INBOX/temp/TOC-rnam-bshad-rgyan/enumerations/chunk_000.md','w',encoding='utf-8',newline='\n').write(t)
