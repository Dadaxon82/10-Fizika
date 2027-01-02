# Formulani uch tilda so'z bilan o'qish (bayon uslubida): oqish("v = 2πR/T", 'uz') -> "ve teng ikki pi er taqsim te"
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re
YUN={'uz':dict(α='alfa',β='beta',γ='gamma',δ='delta',Δ='delta',ε='epsilon',η='eta',θ='teta',λ='lyambda',μ='myu',ν='nyu',π='pi',ρ='ro',σ='sigma',τ='tau',φ='fi',ω='omega'),
     'ru':dict(α='альфа',β='бета',γ='гамма',δ='дельта',Δ='дельта',ε='эпсилон',η='эта',θ='тэта',λ='лямбда',μ='мю',ν='ню',π='пи',ρ='ро',σ='сигма',τ='тау',φ='фи',ω='омега'),
     'en':dict(α='alpha',β='beta',γ='gamma',δ='delta',Δ='delta',ε='epsilon',η='eta',θ='theta',λ='lambda',μ='mu',ν='nu',π='pi',ρ='rho',σ='sigma',τ='tau',φ='phi',ω='omega')}
LOT={'uz':dict(a='a',b='be',c='se',d='de',e='e',f='ef',g='ge',h='ha',i='i',j='jey',k='ka',l='el',m='em',n='en',o='o',p='pe',q='ku',r='er',s='es',t='te',u='u',v='ve',w='dubl ve',x='iks',y='igrek',z='zet'),
     'ru':dict(a='а',b='бэ',c='цэ',d='дэ',e='е',f='эф',g='жэ',h='аш',i='и',j='жи',k='ка',l='эль',m='эм',n='эн',o='о',p='пэ',q='ку',r='эр',s='эс',t='тэ',u='у',v='вэ',w='дубль вэ',x='икс',y='игрек',z='зет'),
     'en':{c:c for c in 'bcdefghijklmnopqrstuvwxyz'}|{'a':'A'}}
SON={'uz':'nol bir ikki uch to‘rt besh olti yetti sakkiz to‘qqiz o‘n'.split(),'ru':'ноль один два три четыре пять шесть семь восемь девять десять'.split(),'en':'zero one two three four five six seven eight nine ten'.split()}
FN={'uz':{'sin':'sinus','cos':'kosinus','tan':'tangens','tg':'tangens'},'ru':{'sin':'синус','cos':'косинус','tan':'тангенс','tg':'тангенс'},'en':{'sin':'sine','cos':'cosine','tan':'tangent','tg':'tangent'}}
RUG={'синус':'синуса','косинус':'косинуса','тангенс':'тангенса'}
W={'uz':{'=':'teng','~':'~','+':'qo‘shuv','-':'ayiruv','·':'karra','/':'taqsim','q':'qavs ichida','2':'kvadrat','3':'kub','√':'kvadrat ildiz ostida','∛':'kub ildiz ostida','|':'moduli',"'":'shtrix','⇒':'demak','≠':'teng emas','≈':'taxminan teng'},
   'ru':{'=':'равно','~':'пропорционально','+':'плюс','-':'минус','·':'умножить на','/':'разделить на','q':'в скобках','2':'в квадрате','3':'в кубе','√':'корень квадратный из','∛':'корень кубический из','|':'модуль',"'":'штрих','⇒':'значит','≠':'не равно','≈':'приблизительно равно'},
   'en':{'=':'equals','~':'is proportional to','+':'plus','-':'minus','·':'times','/':'over','q':'in brackets','2':'squared','3':'cubed','√':'the square root of','∛':'the cube root of','|':'the size of',"'":'prime','⇒':'so','≠':'is not equal to','≈':'is approximately equal to'}}
SUB=str.maketrans('₀₁₂₃₄₅₆₇₈₉','0123456789'); G=''.join(YUN['en'])
TOK=re.compile(rf"\s*(?:(?P<son>½|\d+(?:[.,]\d+)?)|(?P<fn>sin|cos|tan|tg)(?=[\s²(]|\d*[{G}]|\b)|(?P<sym>[A-Za-z{G}])(?P<ind>[₀-₉ₐₑₖₙₜₘ₊]+|_[A-Za-z]+)?(?P<pr>[′'])?|(?P<dar>[²³])|(?P<op>[=~≠≈+·/()|√∛⇒<>-]))")
def tok(s):
    s=s.replace('\xa0',' ').replace('−','-').replace('∆','Δ').replace('µ','μ').strip(); o=[]; i=0
    while i<len(s):
        m=TOK.match(s,i)
        if not m or m.end()==i: raise ValueError(f'tushunarsiz: {s!r} @ {s[i:i+8]!r}')
        d=m.groupdict(); i=m.end(); k=next(k for k in('son','fn','sym','dar','op') if d[k]); o.append((k,d[k],d['ind'],d['pr']))
    return o
class P:
    def __init__(s,t): s.t=t; s.i=0
    def k(s,j=0): return s.t[s.i+j] if s.i+j<len(s.t) else (None,None,None,None)
    def ol(s): s.i+=1; return s.t[s.i-1]
    def rel(s):
        r=['rel',s.sum()]
        while s.k()[0]=='op' and s.k()[1] in '=~≠≈⇒<>': r+= [s.ol()[1],s.sum()]
        return r if len(r)>2 else r[1]
    def sum(s):
        T=[]; z='+'
        if s.k()[:2]==('op','-'): s.ol(); z='-'
        T.append((z,s.kop()))
        while s.k()[0]=='op' and s.k()[1] in '+-': z=s.ol()[1]; T.append((z,s.kop()))
        return ['sum',T] if len(T)>1 or T[0][0]=='-' else T[0][1]
    def kop(s):
        L=[('·',s.jux())]
        while s.k()[0]=='op' and s.k()[1] in '·/': o=s.ol()[1]; L.append((o,s.jux()))
        return ['kop',L] if len(L)>1 else L[0][1]
    def bosh(s): return s.k()[0] in('son','fn','sym') or s.k()[0]=='op' and s.k()[1] in '(√∛'
    def jux(s):
        L=[s.un()]
        while s.bosh() or s.k()[:2]==('op','|') and not s.ich: L.append(s.un())
        return ['jux',L] if len(L)>1 else L[0]
    ich=0
    def un(s):
        t=s.ol()
        if t[0]=='son': b=['son',t[1]]
        elif t[0]=='sym':
            b=['sym',t[1],t[2],t[3]]
            if t[1]=='Δ' and not t[2] and s.k()[0]=='sym': b=['del',s.un()]; return b
        elif t[0]=='fn':
            d=s.ol()[1] if s.k()[0]=='dar' else None; L=[s.un()]
            if L[0][0]=='son' and s.k()[0]=='sym': L.append(s.un())
            return ['fn',t[1],d,['jux',L] if len(L)>1 else L[0]]
        elif t[1]=='(': b=['q',s.rel()]; assert s.ol()[1]==')'
        elif t[1]=='|': s.ich=1; b=['abs',s.sum()]; s.ich=0; assert s.ol()[1]=='|'
        elif t[1] in '√∛': a=s.un(); return ['ild',t[1],a[1] if a[0]=='q' else a]
        else: raise ValueError(t)
        if s.k()[0]=='dar': b=['dar',s.ol()[1],b]
        return b
def tek(n): return n[0] in('son','sym','del') or n[0]=='dar' and tek(n[2]) or n[0]=='q' and tek(n[1])
def yig(n): return n[0]=='sum' or n[0]=='rel'
def kopq(n): return n[0]=='q' and n[1][0]=='kop' and any(o=='·' for o,_ in n[1][1])
def soz(n,l,kat):
    w=W[l]; f=lambda x:soz(x,l,kat); k=n[0]
    if k=='son':
        if n[1]=='½': return {'uz':'yarim','ru':'одна вторая','en':'one half'}[l]
        a=re.split('[.,]',n[1])
        if len(a)==1: return SON[l][int(a[0])] if int(a[0])<=10 else a[0]
        return n[1] if l!='en' else a[0]+'.'+a[1]
    if k=='sym':
        c=n[1]; b=YUN[l].get(c) or LOT[l][c.lower()]
        if c in kat: b={'uz':'katta '+b,'ru':b+' большое','en':'capital '+c}[l]
        elif l=='en' and c.isalpha() and c.isupper() and c!='A' and c not in YUN[l]: b=c
        i=n[2]
        if i:
            z={'ₑ':{'uz':'e','ru':'е','en':'sub e'},'ₐ':{'uz':'a','ru':'а','en':'sub A'},'ₖ':{'uz':'ka','ru':'ка','en':'sub k'}}
            if i[0]=='_': b+=' '+({'en':'sub '+i[1:]}.get(l) or LOT[l].get(i[1:].lower(),i[1:]))
            else: b+=''.join(' '+(z[x][l] if x in z else SON[l][int(x.translate(SUB))]) for x in i)
        return b+(' '+w["'"] if n[3] else '')
    if k=='del': return YUN[l]['Δ']+' '+f(n[1])
    if k=='dar':
        d=w['2' if n[1]=='²' else '3']; b=n[2]
        if b[0]=='q' and not tek(b):
            x=f(b[1]).rstrip(','); return {'uz':f'qavs ichida {x}, hammasi {d}da,','ru':f'в скобках {x}, всё {d},','en':f'in brackets {x}, all {d},'}[l]
        return f(b)+' '+d
    if k=='fn':
        d=(' '+w['2' if n[2]=='²' else '3']) if n[2] else ''; return FN[l][n[1]]+d+' '+f(n[3])
    if k=='ild':
        kasr=n[2][0]=='kop' and any(o=='/' for o,_ in n[2][1]); return w[n[1]]+(' дроби' if l=='ru' and kasr else '')+' '+f(n[2]).rstrip(',')+(',' if not tek(n[2]) else '')
    if k=='abs':
        x=f(n[1])
        return {'uz':x+' moduli','ru':'модуль '+' '.join(RUG.get(q,q) for q in x.split()),'en':'the absolute value of '+x}[l]
    if k=='q': return f"{w['q']} {f(n[1]).rstrip(',')}," if yig(n[1]) or kopq(n) else f(n[1])
    if k=='jux':
        o=''
        for j,x in enumerate(n[1]):
            y=f(x); kq=lambda z:z[0]=='q' and not tek(z) or z[0]=='dar' and z[2][0]=='q' and not tek(z[2]); oldq=j and (kq(n[1][j-1]) or n[1][j-1][0] in('ild','abs'))
            o+=(y if not j else (f" {w['·']}, {y}" if kq(x) else f" {w['·']} {y}" if oldq or x[0] in('abs','ild') else ' '+y))
        return o
    if k=='kop':
        o=f(n[1][0][1]); bol=False
        for op,x in n[1][1:]:
            y=f(x); qk=x[0]=='q' and (yig(x[1]) or kopq(x)) or x[0]=='dar' and x[2][0]=='q' and not tek(x[2]); murak=x[0]=='dar' and qk or x[0]=='q' and yig(x[1]) or x[0]=='ild' or o.endswith(',') or '|' in str(x)
            z=w[op]
            if op=='/' and l=='en' and (murak or ' over ' in o or ' in brackets' in o): z='divided by'
            o=o.rstrip(',')+(', ' if op=='/' and (murak or len(o.split())>4) or op=='·' and (o.endswith(',') or bol) else ' ')+z+(', ' if qk else ' ')+y; bol=op=='/'
        return o
    if k=='sum':
        o=''
        for j,(z,x) in enumerate(n[1]):
            y=f(x); kasr=j and n[1][j-1][1][0]=='kop' and any(q=='/' for q,_ in n[1][j-1][1][1]); o+=({'uz':'minus ','ru':'минус ','en':'minus '}[l]+y if z=='-' else y) if not j else f"{',' if kasr and not o.endswith(',') else ''} {w[z]} {y}"
        return o
    if k=='rel':
        o=f(n[1]); kv=re.compile(r'(hammasi kvadratda|всё в квадрате|all squared),$')
        for j in range(2,len(n),2):
            if kv.search(o): o=o+'\x03'
            r=n[j+1]; tes=n[j]=='~' and r[0]=='kop' and r[1][0][1]==['son','1'] and len(r[1])==2 and r[1][1][0]=='/'; y=f(r[1][1][1] if tes else r)
            if n[j]=='~' and l=='uz': o=f"{o.rstrip(',')} {y.rstrip(',')}ga {'teskari ' if tes else ''}proporsional"
            elif tes: o=f"{o.rstrip(',')} {'обратно пропорционально' if l=='ru' else 'is inversely proportional to'} {y}"
            else: o=f"{o}{',' if n[j]=='⇒' and not o.endswith(',') else ''} {w[n[j]]} {y}"
        return o
    raise ValueError(n)
def oqish(s,l,matn=None,dum=False):
    p=P(tok(s)); n=p.rel()
    if p.i<len(p.t): raise ValueError(f'ortib qoldi: {s!r} {p.t[p.i:]}')
    h={c for c in re.sub(r'sin|cos|tg|tan',' ',matn or s) if re.match('[A-Za-z]',c)}; kat={c for c in h if c.isupper() and c.lower() in h}
    x=soz(n,l,kat)
    if l=='ru': x=re.sub(r'(равно|пропорционально) корень (квадратный|кубический)',lambda m:f"{m[1]} корню {'квадратному' if m[2][0:2]=='кв' else 'кубическому'}",x)
    x=x.replace(',\x03',', '); v=x.rstrip().endswith(',')
    return re.sub(r'\s+([,.])',r'\1',re.sub(r',\s*(?=[,.]|$)','',re.sub(r'\s+',' ',x))).strip()+(',' if dum and v else '')
if __name__=='__main__':
    for s in ['v = 2πR/T','a = ω²R = 4π²ν²R','mg·tg α = 4π²mr/T²','M = ρ · 4πR³/3','a = 4πGρR/3','T₁² = 4π²m₀/k','T₂² = 4π²(m₀+m)/k','P = ½μA²ω²v'.replace('½','1/2·'),'d = ∛(M/(ρN_A))','Q = ΔU + A = 3νRΔT/2 + νRΔT','h = 2σ|cos θ|/(ρgr)','l = g(t/N)²/(4π²)','E ~ A²','ν₀ ~ 1/√m','A = −ΔU = 3νR(T₁ − T₂)/2','E = 2kₑq/(d/2)² = 8kₑq/d²','ΔU = A′ = 5νRΔT/2','Mv²/2 = 3RΔT/2','E = σ(N · 4πr² − 4πR²)','νₙ₊₁ − νₙ = v/(2L)','m₀ = kT₁²/(4π²)','v = 2πR·cos φ/T','F₁ = kₑq₁q₃/r₁²','W = q²/(2C) ~ d']:
        try: print(s); [print('   ',l,oqish(s,l)) for l in('uz','ru','en')]
        except Exception as e: print('   XATO',repr(e)[:200])
