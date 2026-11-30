import sys,io
p="C:/Users/LENOVO/Obside/chos-dang-chos-nyid-rnam-byed-rails/1-SOURCES/Commentaries/ཆོས་དང་ཆོས་ཉིད་རྣམ་འབྱེད་ཀྱི་རྣམ་པར་བཤད་པའི་རྒྱན།.md"
s=open(p,encoding="utf-8").read().split("\n")
a,b=int(sys.argv[1]),int(sys.argv[2])
for i in range(a,min(b,len(s))+1):
    if s[i-1].strip(): print(f"{i}|{s[i-1]}")
