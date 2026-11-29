import io,re,glob,os
src=glob.glob('1-SOURCES/Commentaries/*ལྷའི་རྔ་བོ་ཆེ།.md')[0]
root=glob.glob('1-SOURCES/Text/*.md')[0].replace(chr(92),'/')
d='0-INBOX/raw-data/ཆོས་དང་ཆོས་ཉིད་རྣམ་འབྱེད།'
out=d+'/ལྷའི་རྔ་བོ་ཆེ།-transcluded.md'; rev=d+'/ལྷའི་རྔ་བོ་ཆེ།-review-notes.md'
assert not os.path.exists(out) and not os.path.exists(rev)
orig=io.open(src,encoding='utf-8',newline='').read()
nl='\r\n' if '\r\n' in orig else '\n'
L=orig.split(nl)
def R(a,b,c=1): return [f'{c}-{i}' for i in range(a,b+1)]
# (blocks, line, phrase that starts the unit or None, TOC node)
P=[(['0-1'],25,None,'1'),(['0-2'],25,'མགོན་པོ་བྱམས་པ་ལ་ཕྱག','1'),
(R(1,1),27,None,'2.1'),(R(2,2),29,None,'2.2.1'),(R(3,3),29,'འཁོར་འདས་གཉིས་ཡོད་པ་དེ་ལ་ཆོས་ཀྱིས','2.2.1'),
(R(4,5),31,None,'2.2.1'),(R(6,6),33,None,'2.2.1'),(R(7,7),35,None,'2.2.1'),(R(8,8),39,None,'2.2.1'),(R(9,9),41,None,'2.2.1'),
(R(10,11),43,None,'2.2.2.1.1'),(R(12,12),45,None,'2.2.2.1.2'),(R(13,13),45,'སྣོད་ཀྱི་ཁམས་ནི་ཆོས་ཅན','2.2.2.1.2.4'),
(R(14,15),47,'ཐུན་མོང་དང་ཐུན་མོང་མིན་པ་གཉིས་ཡོད','2.2.2.1.2.4'),(R(16,16),51,None,'2.2.2.1.2.5'),
(R(17,17),63,'དྲུག་པ་གཟུང་འཛིན་སྣང་བ་མེད','2.2.2.1.2.6'),(R(18,20),65,None,'2.2.2.1.2.6.1.2'),
(R(21,21),67,'གསུམ་པ་ནི། དོན་དམ་པར','2.2.2.1.2.6.3'),(R(22,22),74,'དོན་དམ་པར་གཟུང་འཛིན་གཉིས་མེད་ན','2.2.2.1.2.6.3'),
(R(23,23),76,None,'2.2.2.2.1'),(R(24,24),78,None,'2.2.2.2.2.1–2'),(R(25,25),80,None,'2.2.2.2.2.3'),(R(26,26),82,None,'2.2.2.2.2.4'),
(R(27,27),84,None,'2.2.2.2.2.5'),(R(28,28),86,None,'2.2.2.2.2.6.1'),(R(29,30),95,None,'2.2.2.2.2.6.2.1'),
(R(31,31),97,None,'2.2.2.2.2.6.2.2.1'),(R(32,33),97,'གཉིས་པ་དངོས་པོའམ་རྫས','2.2.2.2.2.6.2.2.2'),
(R(34,35),99,None,'2.2.2.2.2.6.2.2.3'),(R(36,37),101,None,'2.2.2.2.2.6.2.2.4'),(R(38,38),103,None,'2.2.2.2.2.6.2.2.5'),
(R(39,40),105,None,'2.2.2.2.2.6.2.2.6'),(R(41,41),105,'དེ་ལ་དང་པོ་དམིགས་པ་ཐེག་ཆེན','2.2.2.2.2.6.2.2.6.1'),
(R(42,42),107,None,'2.2.2.2.2.6.2.2.6.2'),(R(43,43),107,'འདིས་ནི་རིམ་པ་ཇི་ལྟ','2.2.2.2.2.6.2.2.6.2'),
(R(44,45),109,None,'2.2.2.2.2.6.2.2.6.3'),(R(46,46),111,None,'2.2.2.2.2.6.2.2.6.4.1'),
(R(47,48),111,'གཉིས་པ་མི་སྣང་བ་ལས','2.2.2.2.2.6.2.2.6.4.2'),(R(49,49),115,None,'2.2.2.2.2.6.2.2.6.4.3'),
(R(50,51),117,None,'2.2.2.2.2.6.2.2.6.5'),(R(52,52),119,None,'2.2.2.2.2.6.2.2.6.6'),
(R(53,54),119,'དེ་ལ་དང་པོ་གཉེན་པོ','2.2.2.2.2.6.2.2.6.6.1'),(R(55,55),121,None,'2.2.2.2.2.6.2.2.6.6.2'),
(R(56,57),123,None,'2.2.2.2.2.6.2.2.6.6.3'),(R(58,58),123,'བཞི་པ་ཡེ་ཤེས་ཀྱི་བྱེད་ལས','2.2.2.2.2.6.2.2.6.6.4'),
(R(59,60),125,None,'2.2.2.2.2.6.2.2.6.6.4'),(R(61,63),127,None,'2.2.2.2.2.6.2.2.7.1.1'),
(R(64,64),131,None,'2.2.2.2.2.6.2.2.7.1.2'),(R(65,66),131,'གཉིས་པ་གཉིས་སྣང་སྤོང','2.2.2.2.2.6.2.2.7.2'),
(R(67,67),135,None,'2.2.2.2.2.6.2.2.7.3'),(R(68,71),137,None,'2.2.2.2.2.6.2.2.8'),(R(72,73),139,None,'2.2.2.2.2.6.2.2.9'),
(R(74,74),141,None,'2.2.2.2.2.6.2.2.10'),(R(75,75),141,'གསུམ་པ་འཁོར་འདས་གཉིས་པོ་མཚོན','2.2.3'),
(['2-1','2-2'],145,None,'—')]
ids=[i for p in P for i in p[0]]
assert ids==['0-1','0-2']+R(1,75)+['2-1','2-2'],'order'
rootids=re.findall(r' \^(\d+-\d+)\r?$',io.open(root,encoding='utf-8',newline='').read(),re.M)
rootids=[x for x in rootids if not x.endswith("-0")]
assert rootids==ids,'root mismatch'
ins={}
for blocks,line,ph,node in P:
    l=L[line-1]; assert l.strip(),line
    if ph is None: col=0
    else:
        m=l.replace('\xa0',' '); assert m.count(ph)==1,(line,ph,m.count(ph)); col=m.index(ph); assert col>0
    ins.setdefault(line,[]).append((col,blocks,node))
res=[];notes=[]
def blank():
    if res and res[-1].strip(): res.append('')
for i,l in enumerate(L,1):
    if i not in ins: 
        res.append(l); continue
    items=sorted(ins[i]); cuts=[c for c,_,_ in items]+[len(l)]
    if cuts[0]>0: res.append(l[:cuts[0]].rstrip())
    for k,(col,blocks,node) in enumerate(items):
        blank(); line_no=len(res)+1
        res+= [f'![[{root}#^{b}]]' for b in blocks]; res.append('')
        seg=l[col:cuts[k+1]].rstrip(); res.append(seg)
        notes.append((blocks,node,line_no,seg[:40],col>0))
# one blank line after an embed group only
text=nl.join(res)
io.open(out,'w',encoding='utf-8',newline='').write(text)
emb=re.findall(r'!\[\[[^\]]*#\^([\d-]+)\]\]',text)
strip=lambda s:re.sub(r'\s+','',re.sub(r'!\[\[[^\]]*\]\]','',s))
print('embeds',len(emb),'in order',emb==ids,'places',len(P),'text unchanged',strip(text)==strip(orig))
r=text.split(nl); bad=[n for n,x in enumerate(r) if x.startswith('![[') and ((not r[n-1].startswith('![[') and (r[n-1].strip() or not r[n-2].strip())) or (not r[n+1].startswith('![[') and (r[n+1].strip() or not r[n+2].strip())))]
print('spacing errors',len(bad),'split lines',sum(n[4] for n in notes))
rows='\n'.join(f"| {', '.join('^'+b for b in bl)} | {node} | {no} | {seg}… |" for bl,node,no,seg,_ in notes)
io.open(rev,'w',encoding='utf-8',newline='\n').write(f"""# Transclusion review notes — ལྷའི་རྔ་བོ་ཆེ།

- Placed by reading the commentary against the root text and the TOC tree (draft). Not checked by a human.
- {len(emb)} root blocks, each once, in root order, in {len(P)} places. Commentary wording unchanged; some paragraphs broken.
- A four-line root block often runs across two commentary sections. It is placed where most of its lines are explained; on an even split, at the first.

## Check these first: block split across sections

| Block | What to check |
|---|---|
| ^1-5, ^1-11, ^1-15, ^1-24, ^1-29, ^1-37, ^1-45, ^1-51, ^1-57, ^1-64, ^1-66, ^1-74 | Part of the block is explained in the neighbouring section. |
| ^1-21 | First line belongs to the 2nd sub-topic (འཛིན་པ་མེད་པ); placed at the 3rd. |
| ^1-7, ^1-22 | Lines are spread over two or three paragraphs. |
| ^2-1, ^2-2 | Root colophons. The commentary does not explain them; placed after the end of the exposition. |

Many other blocks also have their first or last line explained next door; the list above is not exhaustive.

## All placements

`Line` is the line in the transcluded file.

| Block | TOC node | Line | Commentary after the embed |
|---|---|---|---|
{rows}
""")
