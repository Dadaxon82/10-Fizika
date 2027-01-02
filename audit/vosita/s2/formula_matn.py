# Izoh + formula matnini nutqqa aylantirish: nutq({'uz':..,'ru':..,'en':..}) -> {'uz':..,'ru':..,'en':..}
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re
from s2.formula import oqish
KR=re.compile(r"[A-Za-zα-ωΔ∆µ½√∛(|\d−][A-Za-zα-ωΔ∆µ½√∛()|≠≈₀-₉ₐ-ₜ₊²³′'=~+−·/⇒\d_\xa0 ]*(?:[.,]\d[A-Za-zα-ωΔ∆µ½√∛()|≠≈₀-₉ₐ-ₜ₊²³′'=~+−·/⇒\d_\xa0 ]*)*")
def bolaklar(ru):
    o=[]
    for m in KR.finditer(ru):
        x=m[0].strip(' \xa0')
        while x.endswith(')') and x.count(')')>x.count('('): x=x[:-1].strip()
        while x.startswith('(') and x.count('(')>x.count(')'): x=x[1:].strip()
        if re.search(r'[A-Za-zα-ωΔ∆½√²³\d]',x): o.append(x)
    return o
def ulan(x,q,keyin):
    if q: return x.rstrip(',')+q
    return x if x.endswith(',') and re.match(r' [^\W\d_]',keyin) else x.rstrip(',')
def nutq(d,qol={}):
    F=sorted(set(bolaklar(d['ru'])),key=len,reverse=True); o={}
    for l,t in d.items():
        t=t.replace('\xa0',' '); joy={}
        for i,f in enumerate(F):
            f=f.replace('\xa0',' '); V=[f,f.replace('tg','tan'),re.sub(r'(?<=\d),(?=\d)','.',f),f.replace('Nₐ','N_A')]
            for v in V:
                v2=re.sub(r'^\\ ','',re.escape(v)); p=re.compile(r"(?<![A-Za-zα-ω₀-₉²³_])"+v2+r"(?![A-Za-zα-ω₀-₉²³_])(?P<q> (?:ni|ga|dan|da|ning|gacha)(?![A-Za-z‘’]))?" if l=='uz' else r"(?<![A-Za-zα-ω₀-₉²³_])"+v2+r"(?![A-Za-zα-ω₀-₉²³_])")
                def al(m):
                    joy[f'\x01{i}{"abcdefgh"[len(joy)%8]}{len(joy)}\x02']=ulan(oqish(f,l,d['ru'],True),(m.groupdict().get('q') or '').strip() if l=='uz' else '',m.string[m.end():]); return list(joy)[-1]
                t,n=p.subn(al,t)
                if n: break
        for k,v in joy.items(): t=t.replace(k,v)
        t=re.sub(r'\s*[·]\s*',' ',t); t=re.sub(r'\s+',' ',t).strip(); t=re.sub(r'(^|[.!?] )([^\W\d_])',lambda m:m[1]+m[2].upper(),t); o[l]=t
    return o
