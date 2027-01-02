# Sahifadagi formulani eski yozuvlar uslubida (belgilarni chapdan o'ngga) so'z bilan yozish: eski yozuvda tushib qolgan belgini topish uchun nazorat o'qilishi
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re,unicodedata
YU={'uz':dict(α='alfa',β='beta',γ='gamma',δ='delta',Δ='delta',ε='epsilon',η='eta',θ='teta',λ='lambda',μ='myu',ν='nyu',π='pi',ρ='ro',σ='sigma',τ='tau',φ='fi',ω='omega',Ω='om'),
    'ru':dict(α='альфа',β='бета',γ='гамма',δ='дельта',Δ='дельта',ε='эпсилон',η='эта',θ='тэта',λ='лямбда',μ='мю',ν='ню',π='пи',ρ='ро',σ='сигма',τ='тау',φ='фи',ω='омега',Ω='ом'),
    'en':dict(α='alpha',β='beta',γ='gamma',δ='delta',Δ='delta',ε='epsilon',η='eta',θ='theta',λ='lambda',μ='mu',ν='nu',π='pi',ρ='rho',σ='sigma',τ='tau',φ='phi',ω='omega',Ω='ohm')}
HA={'uz':dict(a='a',b='be',c='se',d='de',e='e',f='ef',g='ge',h='ha',i='i',j='je',k='ka',l='el',m='em',n='en',o='o',p='pe',q='ku',r='er',s='es',t='te',u='u',v='ve',w='ve',x='iks',y='igrek',z='zet'),
    'ru':dict(a='а',b='бэ',c='цэ',d='дэ',e='е',f='эф',g='жэ',h='аш',i='и',j='жи',k='ка',l='эль',m='эм',n='эн',o='о',p='пэ',q='ку',r='эр',s='эс',t='тэ',u='у',v='вэ',w='вэ',x='икс',y='игрек',z='зет')}
BE={'uz':{'=':'teng','/':'bo‘lingan','·':'ko‘paytirilgan','+':'plyus','-':'minus','√':'ildiz ostida','²':'kvadrat','³':'kub','≈':'taxminan teng','>':'katta','<':'kichik','≥':'katta yoki teng','≤':'kichik yoki teng','×':'ko‘paytirilgan','½':'yarim','′':'shtrix',"'":'shtrix','sin':'sinus','cos':'kosinus','tg':'tangens','const':'konst'},
    'ru':{'=':'равно','/':'разделить на','·':'умножить на','+':'плюс','-':'минус','√':'корень из','²':'в квадрате','³':'в кубе','≈':'приблизительно равно','>':'больше','<':'меньше','≥':'больше или равно','≤':'меньше или равно','×':'умножить на','½':'одна вторая','′':'штрих',"'":'штрих','sin':'синус','cos':'косинус','tg':'тангенс','const':'конст'},
    'en':{'=':'equals','/':'over','·':'times','+':'plus','-':'minus','√':'the square root of','²':'squared','³':'cubed','≈':'is approximately equal to','>':'is greater than','<':'is less than','≥':'is at least','≤':'is at most','×':'times','½':'one half','′':'prime',"'":'prime','sin':'sine','cos':'cosine','tan':'tangent','tg':'tangent','const':'constant'}}
SO={'uz':'nol bir ikki uch to‘rt besh olti yetti sakkiz to‘qqiz'.split(),'ru':'ноль один два три четыре пять шесть семь восемь девять'.split(),'en':'zero one two three four five six seven eight nine'.split()}
IN=dict(zip('₀₁₂₃₄₅₆₇₈₉','0123456789')); SOZ={'en':{'a','i'},'uz':{'u','e','o'},'ru':set()}
T=re.compile(r"(?P<fn>\b(?:sin|cos|tg|tan|const)(?![a-z]))|(?P<lot>[A-Za-z]+(?:[‘’'][A-Za-z]+)*)|(?P<yun>[α-ωΔΩ])|(?P<ind>[₀-₉])|(?P<son>\d)|(?P<bel>[=/·+√²³≈><≥≤×½′-])|(?P<qol>.)",re.S)
def eskicha(x,l,tashla=()):
    """tashla — o'qilmay qoladigan belgilarning tartib raqamlari (matndagi o'rni)"""
    x=re.sub(r'_([A-Za-z])',r'\1',unicodedata.normalize('NFC',x)).replace('µ','μ').replace('∆','Δ').replace('\u00a0',' ').replace('\u202f',' ').replace('−','-').replace('–','-'); o=[]
    for m in T.finditer(x):
        k=m.lastgroup; s=m[0]; oldin=x[m.start()-1] if m.start() else ' '; keyin=x[m.end()] if m.end()<len(x) else ' '
        if m.start() in tashla: continue
        if k=='fn': o.append(' '+BE[l].get(s,BE[l].get('tg'))+' ')
        elif k=='lot':
            formula=l=='ru' or len(s)==1 and s.lower() not in SOZ[l] or re.match(r'[₀-₉²³√/·=]',keyin) or re.match(r'[₀-₉²³√/·\dα-ωΔ]',oldin) or len(s)<=4 and not re.search('[aeiou]',s.lower()) or re.search(r'[a-z][A-Z]',s) or len(s)==1 and s.isupper() and re.search(r'[=/·√]',x[max(0,m.start()-3):m.end()+3]) or len(s)<=3 and re.search(r'(?:[=/·√(+-]\s*)$',x[:m.start()]) and not re.match(r'\s*[a-z]{2}',x[m.end():])
            o.append(s if not formula or l=='en' and len(s)>4 else ' '+' '.join(HA[l].get(c.lower(),c) if l!='en' else c for c in s)+' ')
        elif k=='yun': o.append(' '+YU[l][s]+' ')
        elif k=='ind': o.append(' '+SO[l][int(IN[s])]+' ')
        elif k=='son': o.append(' '+SO[l][int(s)]+' ')
        elif k=='bel': o.append(s if s=='-' and oldin.isalpha() and keyin.isalpha() and oldin!=' ' else ' '+BE[l][s]+' ')
        elif s in '()': o.append(' ')
        else: o.append(s)
    r=re.sub(r'\s+',' ',''.join(o)); return re.sub(r' (?=[.,;:!?])','',r).strip()
if __name__=='__main__':
    for l,x in(('uz','T = 2π√(l/g) ni kvadratga oshiring.'),('ru','Подставьте v = A√(k/m) для обоих случаев.'),('en','Use v = A√(k/m) for both cases.'),('uz','4σ/r pufak uchun. Tomchining sirti bitta.'),('ru','x-компонента: F·cos α − μN = ma'),('uz','Bu ΔI ning U/R nisbati, g emas.'),('en','A wave travels; I = U/R.')): print(l,eskicha(x,l))
