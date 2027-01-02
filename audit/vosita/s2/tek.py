# Nutq matnlarini tekshirish: python -m s2.tek 7-3 [7-4 ...]   XATO = tuzatish shart, OGOH = ko'rib chiqish kerak
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re,sys,json,os
from decimal import Decimal as D
from s2.son import solishtir,nutq_son,sahifa_son
LANGS=('uz','ru','en')
def oqi(t):
    """s2/nutq/{t}.txt -> {(bolim,n):{til:matn}}"""
    o={}; cur=None; xato=[]
    p=f's2/nutq/{t}.txt'
    if not os.path.exists(p): return o,[f'{p} yo‘q']
    for i,ln in enumerate(open(p,encoding='utf-8'),1):
        ln=ln.rstrip('\n').rstrip()
        if not ln.strip() or ln.startswith('#') or ln.startswith('='): continue
        m=re.match(r'^@([\w-]+) (\d+)\s*(?:\|.*)?$',ln)
        if m:
            cur=(m[1],int(m[2]))
            if cur in o: xato.append(f'{i}-qator: takror {ln}')
            o[cur]={}; continue
        m=re.match(r'^\s*(uz|ru|en): (.+)$',ln)
        if not m or cur is None: xato.append(f'{i}-qator tushunarsiz: {ln[:80]}'); continue
        if m[1] in o[cur]: xato.append(f'{i}-qator: til takror')
        o[cur][m[1]]=m[2].strip()
    return o,xato
def ish(t):
    """s2/ish/{t}.txt -> [(bolim,n,tur,holat,{til:matn})]"""
    o=[]
    for ln in open(f's2/ish/{t}.txt',encoding='utf-8'):
        ln=ln.rstrip('\n'); m=re.match(r'^@([\w-]+) (\d+) \| (\S+) \| (YOZ|TAYYOR)$',ln)
        if m: o.append((m[1],int(m[2]),m[3],m[4],{})); continue
        m=re.match(r'^  (uz|ru|en): (.*)$',ln)
        if m: o[-1][4][m[1]]=m[2]
    return o
P=r"\s.,:;!?()«»“”„—–…-"
RUXSAT={'uz':re.compile(r"[A-Za-z‘’"+P+"]"),'ru':re.compile(r"[А-Яа-яЁё"+P+"]"),'en':re.compile(r"[A-Za-zé’‘"+P+"]")}
def til_tek(l,s):
    X=[];O=[]
    b=sorted({c for c in s if not RUXSAT[l].match(c)})
    if b: X.append('ruxsat etilmagan belgi: '+' '.join(b))
    if '–' in s: O.append('en-tire (–): ayirish yoki oraliq so‘z bilan aytilsin')
    if not re.search(r'[.!?…]["»”)]*$',s): X.append('oxirida tinish belgisi yo‘q')
    if re.search(r'\s{2,}|\s[,.;:!?]',s): O.append('ortiqcha bo‘shliq')
    if l=='uz':
        for m in re.findall(r"(?<![\w‘’-])([A-Za-z])(?![\w‘’-])",s):
            if m.lower() not in 'aeiou': X.append(f'yolg‘iz harf «{m}»: nomi bilan yozing (ef, te, em…)')
        for m in re.findall(r'\b[A-Z]{2,}\b',s): X.append(f'qisqartma «{m}»: talaffuzi yozilsin')
        for m in re.findall(r"\b\w*(?:w|c(?!h))\w*\b",s,re.I): O.append(f'o‘zbekcha talaffuz qilinmaydigan yozuv «{m}»')
        if re.search(r"[og]’|[og]'",s): X.append('o‘ / g‘ noto‘g‘ri apostrof bilan')
    if l=='ru':
        for m in re.findall(r'(?<![\w-])([А-Яа-яЁё])(?![\w-])',s):
            if m.lower() not in 'авикосуяеоэ': X.append(f'одиночная буква «{m}»: напишите название (эф, тэ, эм…)')
        for m in re.findall(r'\b[А-ЯЁ]{2,}\b',s): X.append(f'аббревиатура «{m}»: напишите произношение')
    if l=='en':
        for m in re.findall(r'\b[A-Z]{2,}\b',s): X.append(f'abbreviation «{m}»: write spoken form')
        if re.search(r'\b[aA] (equals|is equal|divided|times|squared|sub|over|and)\b|\b(the|acceleration|amplitude|equals|times|by|m) [aA]\b(?! [a-z])|, a[,.]',s): O.append('lone symbol a/A: name the quantity instead')
        if re.search(r'point (?:ten|eleven|twelve|\w+teen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)\b',s): X.append('decimals digit by digit (point four five)')
    if re.search(r'\\|\{|\}|\$|_|\^|[=+*/<>%°]',s): X.append('formula belgisi qolgan')
    return X,O
def tek(t,chop=True):
    I=ish(t); N,xato=oqi(t); X=[('fayl','',x) for x in xato]; O=[]; K={(a,b) for a,b,*_ in I}
    for k in N:
        if k not in K: X.append((f'{k[0]} {k[1]}','','ish faylida bunday bo‘lak yo‘q'))
    for a,b,tur,hol,man in I:
        i=f'{a} {b}'; n=N.get((a,b))
        if hol=='YOZ' and not n: X.append((i,'','yozilmagan')); continue
        n=n or man
        L={}
        for l in LANGS:
            s=n.get(l)
            if not s: X.append((i,l,'til yo‘q')); continue
            x,o=til_tek(l,s); X+=[(i,l,z) for z in x]; O+=[(i,l,z) for z in o]
            y,z=solishtir(man[l],s,l)
            y1=[v for v in y if not(D(v)<=3 and D(v)==int(D(v)))];
            if y1: O.append((i,l,'sahifada bor, nutqda topilmagan son: '+', '.join(f'{D(v):f}' for v in y1)+' | nutq: '+s[:160]))
            if z: O.append((i,l,'nutqda bor, sahifada yo‘q son: '+', '.join(f'{D(v):f}' for v in z)+' | nutq: '+s[:160]))
            L[l]=nutq_son(s,l)
        if len(L)==3 and hol=='YOZ':
            q=[sorted(v for v in L[l] if v>3 or v!=int(v)) for l in LANGS]
            if not q[0]==q[1]==q[2]: O.append((i,'uch til','sonlar tillarda farqli: uz '+','.join(map(str,q[0]))+' | ru '+','.join(map(str,q[1]))+' | en '+','.join(map(str,q[2]))))
            ln=[len(n[l]) for l in LANGS]
            if max(ln)>2.1*min(ln) and max(ln)>60: O.append((i,'uch til',f'uzunliklari juda farqli {ln}'))
    if chop:
        for w,L_ in(('XATO',X),('OGOH',O)):
            for i,l,z in L_: print(f'{w} {t} {i} {l}: {z}')
        print(f'== {t}: yozilgan {len(N)}, kerak {sum(h=="YOZ" for *_,h,_ in I)}, XATO {len(X)}, OGOH {len(O)}')
    return X,O
if __name__=='__main__':
    for t in sys.argv[1:]: tek(t)
