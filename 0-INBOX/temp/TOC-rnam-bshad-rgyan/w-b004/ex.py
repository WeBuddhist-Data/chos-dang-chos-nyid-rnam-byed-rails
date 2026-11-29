import glob,io
src=glob.glob('1-SOURCES/Commentaries/*རྣམ་པར་བཤད་པའི་རྒྱན།.md')[0]
L=io.open(src,encoding='utf-8-sig').read().split('\n')
text='\n'.join(L[880:1120])
spans=[('དེ་ལ་མཚན་མ་སྤང་པ་ལ་འཇུག་པ་ཡང་','རྟོགས་པར་བྱའོ། །'),
('དེ་ལ་ཡང་དག་པའི་སྦྱོར་བ་ལ་འཇུག་པ་ནི་','མི་དམིགས་པ་དམིགས་པའི་སྦྱོར་བའོ་'),
('ད་ནི་རྣམ་པར་མི་རྟོག་པའི་མཚན་ཉིད་བཤད་པ་','སྣང་བའི་མཚན་ཉིད་དོ། །'),
('ཕན་ཡོན་ལ་འཇུག་པ་བཞི་བཤད་པ་ནི།','ཉིད་ཐོབ་པའོ། །'),
('ཡོངས་སུ་ཤེས་པ་ལ་འཇུག་པ་ལ་ཡང་ལྔ་','ལས་ཡོངས་སུ་ཤེས་པའོ། །'),
('བདུན་པ་ཡིད་ལ་བྱེད་པ་བཤད་པ་ནི་','གོ་རིམ་དང་བཅས་པའོ། །'),
('གཉིས་པ་ལ་གསུམ་སྟེ། ཀུན་གཞི་','རྟོགས་པའི་གོ་རིམ་མོ། །')]
out=[];pos=0
for n,(a,b) in enumerate(spans,1):
    i=text.index(a,pos); j=text.index(b,i)+len(b); pos=j
    s=text[i:j]; print(n,len(s)); out.append('Enumeration Block %d:\n%s'%(n,s))
d='0-INBOX/temp/TOC-rnam-bshad-rgyan/enumerations/chunk_004.md'
io.open(d,'w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
