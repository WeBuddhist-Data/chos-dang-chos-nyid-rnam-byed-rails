import json,re
C='1-SOURCES/Commentaries/ཆོས་དང་ཆོས་ཉིད་རྣམ་པར་འབྱེད་པའི་འགྲེལ་པ་ཡེ་ཤེས་སྣང་བ་རྣམ་འབྱེད།.md'
R='1-SOURCES/Text/ཆོས་དང་ཆོས་ཉིད་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུར་བྱས་པ།.md'
L=open(C,encoding='utf-8').read().split('\n')
U=[]
def u(a,b,line,toc,note='',phrase=None):
    U.append(dict(first=a,last=b,line=line,phrase=phrase,toc=toc,note=note))
A='3.2.2.1.2.2'; B='3.2.2.2.2'; D=B+'.6.2.2'; E=D+'.6.2'
u('1.1','1.4',39,'3.1')
u('2.1','2.4',41,'3.2.1.1')
u('3.1','3.4',43,'3.2.1.1')
u('4.1','5.3',45,'3.2.1.2.1')
u('5.4','6.3',47,'3.2.1.2.2')
u('6.4','7.3',47,'3.2.1.3',"7.2-7.3 are explained by the example at the start of line 49.",'གསུམ་པ་དོན་ལ་མེད་བཞིན་དུ')
u('7.4','8.3',49,'3.2.1.3',"Explanation continues through line 51.",'ཇི་སྐད་བཤད་པ་དེ་ལྟ་བུ་ཡིན་པ་དེའི་ཕྱིར')
u('8.4','9.3',53,'3.2.1.4')
u('9.4','11.2',55,'3.2.2.1.1',"The six-item list is the only explanation of these lines here.")
u('11.3','12.1',57,'3.2.2.1.2.1')
u('12.2','12.4',59,A+'.1.1')
u('13.1','13.4',61,A+'.1.1')
u('14.1','15.2',63,A+'.1.2.1',"Item-by-item elaboration in lines 65-67; line 65 is an alternative start.")
u('15.3','16.3',69,A+'.1.2.2')
u('16.4','17.1',71,A+'.2.1.1',"17.1 closes the thesis begun by 16.4; line 71 argues it as one syllogism.")
u('17.2','17.4',73,A+'.2.1.1',"Elaboration in line 75. Could be read as one argument with 16.4-17.1.")
u('18.1','19.2',77,A+'.2.1.2')
u('19.3','20.3',79,A+'.2.1.2',"Objections and replies follow in lines 81-88.")
u('20.4','21.1',90,A+'.2.2',"Line 92 comments further on the same lines.")
u('21.2','22.3',94,A+'.2.2',"One continuous argument with two objections. 21.4 holds the end of one clause and the start of the next.")
u('22.4','24.1',96,'3.2.2.2.1')
u('24.2','24.2',98,B+'.1')
u('24.3','24.4',98,B+'.2','','གཉིས་པ་གནས་ནི་བརྗོད་བྱ')
u('25.1','25.4',100,B+'.3')
u('26.1','26.4',102,B+'.4')
u('27.1','27.4',104,B+'.5')
u('28.1','29.2',106,B+'.6.1',"The end of 29.2 (rnam pa bcus) is construed with 29.3-29.4 in line 108.")
u('29.3','29.4',108,B+'.6.2.1')
u('30.1','30.4',110,B+'.6.2.1')
u('31.1','32.1',112,D+'.1')
u('32.2','34.1',114,D+'.2',"Elaboration in lines 116-118.")
u('34.2','35.3',120,D+'.3')
u('35.4','37.2',122,D+'.4')
u('37.3','38.3',124,D+'.5')
u('38.4','39.1',126,D+'.6.1.1',"Line 126 also reaches the first word of 39.2.")
u('39.2','40.2',128,D+'.6.1.1')
u('40.3','41.3',130,E+'.1')
u('41.4','42.4',132,E+'.2')
u('43.1','43.4',132,E+'.2',"Direct gloss here; line 134 elaborates the same lines at length (alternative start).",'མཚན་མ་བཞི་སྤངས་པ་འདིས་ནི')
u('44.1','45.2',136,E+'.3')
u('45.3','45.4',138,E+'.4')
u('46.1','46.3',138,E+'.4.1','','དང་པོ་ཆོས་ཐམས་ཅད་ཀྱི་ཆོས་ཉིད')
u('46.4','47.3',140,E+'.4.2')
u('47.4','49.1',142,E+'.4.2',"Elaboration (digression) in lines 144-146.")
u('49.2','50.1',148,E+'.4.3')
u('50.2','51.2',150,E+'.5')
u('51.3','52.4',152,E+'.6.1')
u('53.1','54.3',154,E+'.6.2.1',"54.2-54.3 are explained in line 156, which completes the sentence of line 154.")
u('54.4','54.4',158,E+'.6.2.2',"Line 158 is a general statement that also anticipates 55.")
u('55.1','55.4',160,E+'.6.2.2',"Detailed explanation of the five in lines 160-164; line 160 reaches only the start of 55.1, so no finer cut.")
u('56.1','57.2',166,E+'.6.2.3')
u('57.3','60.3',168,E+'.6.2.4')
u('60.4','63.1',170,D+'.7')
u('63.2','64.4',172,D+'.7')
u('65.1','67.3',174,D+'.7')
u('67.4','68.4',176,D+'.8')
u('69.1','69.3',176,D+'.8','','ཆོས་ཉིད་ཀྱི་དོན་དོན་སྤྱི་ཙམ་དུ་མ་ཡིན་པར')
u('69.4','70.3',176,D+'.8','','རྟོགས་ཟིན་དེ་ཉིད་ཡང་ཡང་བསྒོམས་པས')
u('70.4','71.4',176,D+'.8','','མཐར་ཕྱིན་པའི་ས་ལ་སྦྱོར་བས་ནི')
u('72.1','72.4',178,D+'.9',"Line 178 first lists all four faults (72.1-74.1); the detail of the first fault runs from later in line 178 through line 180.")
u('73.1','73.1',182,D+'.9',"Detailed explanation of the second fault.")
u('73.2','73.3',182,D+'.9',"Third fault, through line 184.",'ཡང་གནས་ཡོངས་སུ་གྱུར་པ་མེད་ན་མྱང་འདས')
u('73.4','74.1',186,D+'.9',"Fourth fault.")
u('74.2','74.3',188,D+'.10')
u('74.4','75.1',190,'3.2.3')
u('75.2','75.3',192,'3.2.3')
json.dump(U,open('0-INBOX/temp/TOC-yeshe-nangwa/units.json','w',encoding='utf-8',newline='\n'),ensure_ascii=False,indent=1)

# verse lines from the root
seq=[]; buf=[]
for l in open(R,encoding='utf-8').read().split('\n'):
    s=l.strip()
    if not s or s.startswith('#'):
        continue
    m=re.search(r'\^(\d+)-(\d+)$',s)
    buf.append(s)
    if m:
        if m[1]=='1': seq+=[f'{m[2]}.{i}' for i in range(1,len(buf)+1)]
        buf=[]
bad=[]; i=0; prev=(0,-1)
for x in U:
    if x['first'] not in seq or x['last'] not in seq: bad.append(('id',x['first'])); continue
    a,b=seq.index(x['first']),seq.index(x['last'])
    if a!=i or b<a: bad.append(('gap',x['first']))
    i=b+1
    l=L[x['line']-1]
    if not l.strip(): bad.append(('empty',x['first']))
    pos=0
    if x['phrase'] is not None:
        pos=l.find(x['phrase'])
        if l.count(x['phrase'])!=1 or pos<=0: bad.append(('phrase',x['first'],l.count(x['phrase']),pos))
    if (x['line'],pos)<=prev: bad.append(('order',x['first']))
    prev=(x['line'],pos)
tree=open('0-INBOX/raw-data/ཆོས་དང་ཆོས་ཉིད་རྣམ་པར་འབྱེད་པ་/ཡེ་ཤེས་སྣང་བ། TOC Tree.md',encoding='utf-8').read()
tocs=set(re.findall(r'^\s*\* ([\d.]+?)\.? ',tree,re.M))
bad+=[('toc',x['first'],x['toc']) for x in U if x['toc'] not in tocs]
print('verse lines',len(seq),'covered',i,'units',len(U),bad)
