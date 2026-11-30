import glob
src=open(glob.glob('1-SOURCES/Commentaries/ཆོས་དང་ཆོས་ཉིད་རྣམ་འབྱེད་ཀྱི་རྣམ་པར་བཤད་པའི་རྒྱན།.md')[0],encoding='utf-8').read().split('\n')
def cut(n,a,b):
    l=src[n-1]; i=l.index(a); j=l.index(b,i)+len(b); return l[i:j]
blocks=[
 cut(300,'རྒྱས་པར་བཤད་པ་ལ་གཉིས་ཏེ།','རྒྱས་བཤད་གཉིས་ལས།'),
 cut(302,'རྒྱས་པར་བཤད་པ་ལ།','འཇུག་པ་བཤད་པ་ལས།'),
 cut(304,'ཆོས་ཀྱི་གནས་ལ་ཡང་','གཉིས་ལས'),
 cut(314,'རྒྱས་བཤད་ལ་ཐུན་མོང་','གཉིས་ལས།'),
 cut(322,'སྣང་བ་མེད་པ་ལ་འཇུག་པའི་ཚུལ་གཉིས','འཇུག་པ་ནི།'),
 cut(387,'གཉིས་པ་ཆོས་ཉིད་ལ་འཇུག་པ་ལས།','རྒྱས་བཤད་གཉིས་ལས'),
 cut(387,'རྒྱས་པར་བཤད་པ་ལ་བདུན་སྟེ།','གནས་འགྱུར་བཤད་པའོ། །'),
]
out=''.join(f'Enumeration Block {k}:\n{b}\n' for k,b in enumerate(blocks,1))
open('0-INBOX/temp/TOC-rnam-bshad-rgyan/enumerations/chunk_001.md','w',encoding='utf-8',newline='\n').write(out)
print(out)
