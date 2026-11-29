import glob,io,sys,re
sys.stdout.reconfigure(encoding='utf-8')
L=io.open(glob.glob('1-SOURCES/Commentaries/*ཡེ་ཤེས་སྣང་བ*')[0],encoding='utf-8').read().split('\n')
for i in [60,61,62,63,67,68,69,88,89,90,91,92,94]:
    print(i,len(L[i-1]),L[i-1][:200],'...',L[i-1][-250:] if len(L[i-1])>200 else '')
print('=====')
for i in range(138,151):
    if L[i-1]: print(i,len(L[i-1]),L[i-1][:350],'...',L[i-1][-350:] if len(L[i-1])>350 else '')
