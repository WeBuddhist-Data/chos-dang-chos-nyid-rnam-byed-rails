import glob,io
f=glob.glob('1-SOURCES/Commentaries/*ཡེ་ཤེས་སྣང་བ་རྣམ་འབྱེད།.md')[0]
L=io.open(f,encoding='utf-8-sig').read().split('\n')
def cut(n,s,e):
    t=L[n-1]; i=t.index(s); j=t.index(e,i)+len(e); return t[i:j]
blocks=[
 [cut(150,'ལྔ་པ་མི་རྟོག','རྣམ་པ་བཞི་སྟེ།')],
 [cut(152,'དྲུག་པ་ཡེ་ཤེས','དང་བཞིའོ། །').rstrip(), cut(154,'གཉིས་པ་རྒྱས་བཤད','བཞི་ལས།')],
 [cut(158,'གཉིས་པ་མི་རྟོག','སྒོ་ནས་བསྟན་ཏེ།')],
 [cut(176,'བརྒྱད་པ་ཡེ་ཤེས','ཤེས་པར་བྱ་སྟེ།')],
 [cut(178,'དགུ་པ་ཉེས་དམིགས','ཤེས་པར་བྱའོ། །')],
 [cut(188,'བཅུ་པ་ནི','ཤེས་པར་བྱ་སྟེ།')],
]
out=''.join('Enumeration Block %d:\n%s\n'%(k+1,'\n'.join(b)) for k,b in enumerate(blocks))
io.open('0-INBOX/temp/TOC-yeshe-nangwa/enumerations/chunk_002.md','w',encoding='utf-8',newline='\n').write(out)
