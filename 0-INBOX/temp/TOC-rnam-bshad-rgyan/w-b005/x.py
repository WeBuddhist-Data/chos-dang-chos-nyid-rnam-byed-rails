import glob
src=glob.glob('1-SOURCES/Commentaries/*རྣམ་པར་བཤད་པའི་རྒྱན།.md')[0]
L=open(src,encoding='utf-8').read().split('\n')
def cut(n,a,b):
    s=L[n-1]; i=s.index(a); j=s.index(b,i)+len(b); return s[i:j]
blocks=[
 cut(1105,'བདུན་པ་ཡིད་ལ་བྱེད་པ་བཤད་པ་ནི་གཉིས་ཏེ','གོ་རིམ་དང་བཅས་པའོ། །'),
 cut(1107,'གཉིས་པ་ལ་གསུམ་སྟེ','རྟོགས་པའི་གོ་རིམ་མོ། །'),
 cut(1128,'དེའི་གོ་རིམ་བཤད་པ་ལ་ལྔ་སྟེ','ངོ་བོ་བཤད་པའོ། །'),
 cut(1189,'བརྒྱད་པ་སྦྱོར་བ་ལ་འཇུག་པ་ནི','བསྟན་བཤད་གཉིས་ལས།'),
 cut(1189,'བཤད་པ་ལ་བཞི་སྟེ','མཐར་ཕྱིན་པའོ། །'),
]
out=''.join(f'Enumeration Block {k}:\n{b.strip()}\n' for k,b in enumerate(blocks,1))
open('0-INBOX/temp/TOC-rnam-bshad-rgyan/enumerations/chunk_005.md','w',encoding='utf-8',newline='\n').write(out)
print(out)
