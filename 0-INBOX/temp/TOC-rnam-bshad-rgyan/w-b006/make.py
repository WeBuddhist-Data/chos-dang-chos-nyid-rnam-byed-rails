src=open('1-SOURCES/Commentaries/ཆོས་དང་ཆོས་ཉིད་རྣམ་འབྱེད་ཀྱི་རྣམ་པར་བཤད་པའི་རྒྱན།.md',encoding='utf-8').read().split('\n')
chunk='\n'.join(src[1320:1433])
def cut(a,b):
    i=chunk.index(a); j=chunk.index(b,i)+len(b)
    return chunk[i:j]
blocks=[cut('དགུ་པ་ཉེས་དམིག','རྒྱས་པར་བཤད་པའོ། །'),
        cut('རྒྱས་པར་བཤད་པ་ལ་བཞི་ལས','བཞི་ལས།'),
        cut('དཔེས་བཤད་ཅིང་','རྫོགས་པར་བསྟན་པའོ། །')]
out=''.join(f'Enumeration Block {n}:\n{b.strip()}\n' for n,b in enumerate(blocks,1))
open('0-INBOX/temp/TOC-rnam-bshad-rgyan/enumerations/chunk_006.md','w',encoding='utf-8',newline='\n').write(out)
print(out)
