import io,re
d='C:/Users/LENOVO/Obside/chos-dang-chos-nyid-rnam-byed-rails/0-INBOX/raw-data/ཆོས་དང་ཆོས་ཉིད་རྣམ་འབྱེད།'
r=io.open(d+'/རྩ་བ། ལྷའི་རྔ་བོ་ཆེའི་དོན་མཚམས།.md',encoding='utf-8').read()
V={}
for b in re.split(r'\n\s*\n',r):
    m=re.search(r' \^(1-\d+)\s*$',b)
    if m and m.group(1)!='1-0': V[m.group(1)]=b[:m.start()].split('\n')
t=io.open(d+'/ལྷའི་རྔ་བོ་ཆེ།-transcluded-དོན་མཚམས།.md',encoding='utf-8').read()
for m in re.finditer(r'#\^(1-\d+)\]\]\n\n([^\n]*)',t):
    v=V[m.group(1)]
    print(m.group(1),v[0].strip(' །')[:26],'~',v[-1].strip(' །')[:26],'||',m.group(2)[:55])
