# Uch bayonni blokma-blok solishtirish: teg tuzilmasi, sonlar ketma-ketligi, javob kalitlari, LaTeX formulalar
import re,sys,html
from bs4 import BeautifulSoup,NavigableString
R=__import__('os').path.abspath(__file__+'/../../..').replace('\\','/')+'/'; P={'uz':'','ru':'ru-','en':'en-'}
D={l:BeautifulSoup(open(R+f'{x}mavzu-1-1.html',encoding='utf-8').read(),'html.parser') for l,x in P.items()}
M={l:d.find('main') for l,d in D.items()}
BL='h1 h2 h3 h4 p li td th figcaption summary label text button dt dd'.split()
def bl(m): return [e for e in m.find_all(BL) if not e.find(BL)]
def son(e):
    t=e.get_text(' ',strip=True).replace('−','-').replace('\xa0',' '); t=re.sub(r'(?<=\d),(?=\d)','.',t); t=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','',t); return re.findall(r'\d+(?:\.\d+)?',t)
B={l:bl(m) for l,m in M.items()}; print('bloklar',{l:len(b) for l,b in B.items()}); S={l:[e.name for e in m.find_all(True)] for l,m in M.items()}; print('teglar',{l:len(s) for l,s in S.items()},'tuzilma teng:',S['uz']==S['ru']==S['en'])
A={l:[(e.name,[e.get(k) for k in('data-a','data-ans','data-tol','data-correct','data-right','data-self') if e.get(k)]) for e in m.find_all(True) if any(e.get(k) for k in('data-a','data-ans','data-tol','data-correct','data-right'))] for l,m in M.items()}
print('javob kalitlari',{l:len(a) for l,a in A.items()},'teng:',A['uz']==A['ru']==A['en'])
F={l:[re.sub(r'\s+','',x) for x in re.findall(r'\\\((.+?)\\\)|\\\[(.+?)\\\]',m.get_text(),re.S) for x in x if x] for l,m in M.items()}; print('formulalar',{l:len(f) for l,f in F.items()})
nf=lambda x:x.replace('{,}','.').replace(',','.').replace(r'\operatorname{tg}',r'\tan')
for i,(a,b,c) in enumerate(zip(*[F[l] for l in P])):
    if not nf(a)==nf(b)==nf(c): print('  formula farqi',i,a,'|',b,'|',c)
n=0
if len({len(b) for b in B.values()})==1:
    for a,b,c in zip(*[B[l] for l in P]):
        x,y,z=son(a),son(b),son(c)
        if not x==y==z:
            n+=1; sec=a.find_parent('section'); print(f'  sonlar farqi [{sec.get("id") if sec else "-"}] <{a.name}>'); [print('     ',l,'|',e.get_text(' ',strip=True)[:210]) for l,e in zip(P,(a,b,c))]
print('sonlari farqli bloklar:',n)
