F="1-SOURCES/Commentaries/ཆོས་དང་ཆོས་ཉིད་རྣམ་པར་འབྱེད་པའི་འགྲེལ་པ་ཡེ་ཤེས་སྣང་བ་རྣམ་འབྱེད།.md"
L=open(F,encoding="utf-8").read().split("\n")
# (line, start phrase, end phrase) - each block is a verbatim slice of one source line
S=[(35,"དེ་ལྟ་བུའི་བསྟན་བཅོས་ཆེན་པོ་འདི་འཆད་པ་ལ།","མཇུག་དོན་བཞི།"),
(39,"གསུམ་པ་ལ།","གཉིས་ལས།"),
(41,"གཉིས་པ་ལ།","གཅིག་ཐ་དད་བརྟག་པ་བཞི།"),
(45,"གཉིས་པ་ལ་","ཆོས་ཉིད་ཀྱི་མཚན་ཉིད་གཉིས་"),
(55,"གཉིས་པ་རྒྱས་པར་བཤད་པ་ལ།","སོ་སོར་བཤད་པ་གཉིས།"),
(57,"གཉིས་པ་སྡོམ་གྱི་དོན་","སྐབས་འདིར་བཤད་པའོ། །"),
(59,"གཉིས་པ་ལ།","རྒྱས་པར་བཤད་པ་གཉིས།"),
(71,"དྲུག་པ་ལ།","འཇུག་ཚུལ་གཉིས།")]
out=[]
for i,(n,a,b) in enumerate(S,1):
    s=L[n-1]; x=s.index(a); y=s.index(b,x)+len(b)
    out.append(f"Enumeration Block {i}:\n{s[x:y]}")
t="\n".join(out)+"\n"
open("0-INBOX/temp/TOC-yeshe-nangwa/enumerations/chunk_000.md","w",encoding="utf-8",newline="\n").write(t)
