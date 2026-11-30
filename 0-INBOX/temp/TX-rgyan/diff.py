import subprocess,re,glob,difflib,io
f=glob.glob('1-SOURCES/Commentaries/*རྣམ་པར་བཤད་པའི་རྒྱན*.md')[0].replace(chr(92),'/')
hs=subprocess.run(['git','log','--format=%H','--',f],capture_output=True,text=True).stdout.split()
cur=io.open(f,encoding='utf-8').read()
n=lambda s:re.sub(r'\s+','',s)
for h in hs[:6]:
    old=subprocess.run(['git','show',h+':'+f],capture_output=True).stdout.decode('utf-8')
    a,b=n(old),n(cur)
    ops=[o for o in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if o[0]!='equal'] if a!=b else []
    print(h[:7],'same ignoring whitespace',a==b,'lines',old.count('\n'),len(ops))
    for t,i1,i2,j1,j2 in ops[:8]: print('  ',t,repr(a[max(0,i1-20):i2+20][:80]),'->',repr(b[max(0,j1-20):j2+20][:80]))
    if len(old.split('\n'))<1500: break
