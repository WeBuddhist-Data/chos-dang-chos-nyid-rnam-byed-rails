import re,glob,io,sys
sys.stdout.reconfigure(encoding='utf-8')
f=glob.glob('1-SOURCES/Commentaries/*ཡེ་ཤེས་སྣང་བ*')[0]
L=io.open(f,encoding='utf-8').read().split('\n')
pat=re.compile(r'(?:(?<=།)|(?<=། )|(?<=༎)|^)[\s།]*((?:དང་པོ|གཉིས་པ|གསུམ་པ|བཞི་པ|ལྔ་པ|ལྔ་བ|དྲུག་པ|བདུན་པ|བརྒྱད་པ|དགུ་པ|བཅུ་པ|གཉིས་བ)(?![ོ]))')
for i,l in enumerate(L,1):
    for m in pat.finditer(l):
        s=m.start(1)
        print(i,s,l[max(0,s-60):s].replace('\n',' '),'||',l[s:s+170])
