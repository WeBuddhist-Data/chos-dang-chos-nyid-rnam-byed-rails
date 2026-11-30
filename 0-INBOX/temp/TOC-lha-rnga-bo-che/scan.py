import re,glob,io,sys
sys.stdout.reconfigure(encoding='utf-8')
f=glob.glob('1-SOURCES/Commentaries/*ལྷའི་རྔ་བོ་ཆེ*.md')[0]
pat=re.compile(r'(དང་པོ|གཉིས་པ|གསུམ་པ|བཞི་པ|ལྔ་པ|དྲུག་པ|བདུན་པ|བརྒྱད་པ|དགུ་པ|བཅུ་པ|གཉིས་པོ|གཉིས་ཏེ|གཉིས་ལས|གསུམ་སྟེ|བཞི་སྟེ|དྲུག་ཏུ|མདོར་བསྟན|རྒྱས་པར་བཤད)')
for n,l in enumerate(io.open(f,encoding='utf-8'),1):
    last=-100
    for m in pat.finditer(l):
        if m.start()-last>60:
            print(n,m.start(),l[max(0,m.start()-50):m.start()+110].strip().replace('\n',' '))
            last=m.start()
