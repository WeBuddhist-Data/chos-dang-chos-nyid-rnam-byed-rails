import re,sys,glob
p=glob.glob('1-SOURCES/Commentaries/*རྒྱན།.md')[0]
L=open(p,encoding='utf-8').read().split('\n')
pat=re.compile(r'(དང་པོ|དང་བོ|གཉིས་པ|གསུམ་པ|བཞི་པ|ལྔ་པ|དྲུག་པ|བདུན་པ|བརྒྱད་པ|དགུ་པ|བཅུ་པ|བཅུ་[^་]+་པ)[^།]{0,60}?(ནི|ལ|ལས|ཏེ|སྟེ)[་།]|(གཉིས|གསུམ|བཞི|ལྔ|དྲུག|བདུན|བརྒྱད|དགུ|བཅུ)་(ཏེ|སྟེ|ལས)།|(བཤད་པ|འཇུག་པ|བསྟན་པ)་ནི།|བཤད་ཟིན')
for i,l in enumerate(L,1):
    last=-100
    for m in pat.finditer(l):
        if m.start()<last: continue
        s=max(0,m.start()-60); e=min(len(l),m.end()+50); last=e
        print(i,l[s:e])
