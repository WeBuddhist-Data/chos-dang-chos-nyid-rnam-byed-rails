import io,glob,re
L=io.open(glob.glob('1-SOURCES/Commentaries/*ཡེ་ཤེས་སྣང་བ*.md')[0],encoding='utf-8').read().split('\n')
for i in [138,140,142,144,146,148]:
    print(f'[{i}]',L[i-1][:700])
for key in ['ལྔ་བ་','གཉིས་བརློམ་','བརྒྱད་པ་ཡེ་ཤེས་དེ','དགུ་པ་ཉེས་དམིགས','བཅུ་པ་ནི']:
    for i,l in enumerate(L,1):
        p=l.find(key)
        if p>=0 and i>95:
            print('==',key,i,l[max(0,p-100):p+(1500 if key[0] in 'བད' else 500)])
            break
