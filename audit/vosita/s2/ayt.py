# Sahifadagi matnni (formula, belgi, son, birlik) taxminan og'zaki ko'rinishga keltirish. Faqat tanilgan nutq bilan SOLISHTIRISH uchun, ovoz yaratishda ishlatilmaydi.
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re,unicodedata
PAST=dict(zip('₀₁₂₃₄₅₆₇₈₉','0123456789')); UST=dict(zip('⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺','0123456789-+'))
BIR=['','bir','ikki','uch','tort','besh','olti','yetti','sakkiz','toqqiz']; ON=['','on','yigirma','ottiz','qirq','ellik','oltmish','yetmish','sakson','toqson']
def uzs(n):
    if n==0: return 'nol'
    o=[]
    for b,s in((10**9,'milliard'),(10**6,'million'),(1000,'ming')):
        if n>=b: o+=[uzs(n//b),s]; n%=b
    if n>=100: o+=[BIR[n//100] if n//100>1 else 'bir','yuz']; n%=100
    if n>=10: o.append(ON[n//10]); n%=10
    if n: o.append(BIR[n])
    return ' '.join(x for x in o if x)
def uzson(s):
    s=s.replace('.',','); a,_,b=s.partition(','); o=uzs(int(a or 0))
    return o+(' butun '+{1:'ondan',2:'yuzdan',3:'mingdan',4:'on mingdan',5:'yuz mingdan'}.get(len(b),'')+' '+uzs(int(b)) if b else '')
HARF=dict(a='a',b='be',c='se',d='de',e='e',f='ef',g='ge',h='ha',i='i',j='je',k='ka',l='el',m='em',n='en',o='o',p='pe',q='ku',r='er',s='es',t='te',u='u',v='ve',w='dubl ve',x='iks',y='igrek',z='zet')
YUN=dict(α='alfa',β='beta',γ='gamma',δ='delta',Δ='delta',ε='epsilon',η='eta',θ='teta',λ='lyambda',μ='myu',ν='nyu',π='pi',ρ='ro',σ='sigma',τ='tau',φ='fi',ω='omega')
ASOS=dict(m='metr',g='gramm',s='sekund',N='nyuton',J='joul',W='vatt',V='volt',A='amper',Ω='om',K='kelvin',Pa='paskal',l='litr',Hz='gers',mol='mol',C='kulon',F='farad',rad='radian',t='tonna',h='soat',min='minut',soat='soat',B='vatt')
OLD={'k':'kilo','c':'santi','m':'milli','μ':'mikro','µ':'mikro','n':'nano','p':'piko','M':'mega','G':'giga','':''}
BIRLIK={o+a:O+A for a,A in ASOS.items() for o,O in OLD.items() if not(a in('t','h','min','soat','rad','B') and o)}; BIRLIK.update({'%':'foiz','°C':'gradus selsiy','°':'gradus','mm':'millimetr','min':'minut','kg':'kilogramm'})
def birlik(u):
    o=[]
    for i,q in enumerate(re.split(r'([/·])',u)):
        if q=='/': o.append('bolingan')
        elif q and q!='·':
            m=re.match(r'^(.*?)([²³]|⁻¹)?$',q); w=BIRLIK.get(m[1]);
            if w is None: return None
            o.append(w+{'²':' kvadrat','³':' kub'}.get(m[2] or '',''))
    return ' '.join(o)
def uz(x):
    x=unicodedata.normalize('NFC',x).replace('µ','μ').replace('\u00a0',' ').replace('\u202f',' ').replace('−','-').replace('–','-').replace('—',' ')
    x=re.sub(r"[‘’'`ʻʼ´]",'',x); x=re.sub(r'\bsin\b','sinus',x); x=re.sub(r'\bcos\b','kosinus',x); x=re.sub(r'\btg\b|\btan\b','tangens',x)
    def bb(m):
        w=birlik(m[2]); return m[0] if w is None else m[1]+' '+w+' '
    x=re.sub(r'([\d⁰¹²³⁴⁵⁶⁷⁸⁹]) ?((?:°C|[A-Za-zμΩ%°]+[²³]?)(?:[/·][A-Za-zμΩ]+[²³]?)*)(?![A-Za-z‘’])',bb,x)
    x=re.sub(r'(\d)[ ](?=\d{3}(?!\d))',r'\1',x)
    x=re.sub(r'10([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)',lambda m:' onning '+(lambda p:('minus ' if p[0]=='-' else '')+uzs(int(p.lstrip('-')))+'inchi darajasi ')(''.join(UST[c] for c in m[1])),x)
    x=''.join(' '+PAST[c]+' ' if c in PAST else c for c in x).replace('²',' kvadrat ').replace('³',' kub ')
    x=re.sub(r'\d+(?:[.,]\d+)?',lambda m:' '+uzson(m[0])+' ',x)
    for a,b in(('√',' ildiz ostida '),('=',' teng '),('/',' bolingan '),('·',' kopaytirilgan '),('+',' plyus '),('≈',' taxminan teng '),('<',' kichik '),('%',' foiz '),('°',' gradus '),('_',' ')): x=x.replace(a,b)
    x=re.sub(r'(?<=[ (])-(?=[ \w])',' minus ',x)
    x=''.join(' '+YUN[c]+' ' if c in YUN else c for c in x)
    def harf(m):
        w=m[0]
        if len(w)==1: return ' '+HARF.get(w.lower(),w)+' '
        if len(w)<=4 and not re.search(r'[aeiouAEIOU]',w) and w not in('sm',): return ' '+' '.join(HARF.get(c.lower(),c) for c in w)+' '      # mgh -> em ge ha
        return w
    return re.sub(r'[A-Za-z]+',harf,x)
EN=dict(teng='equals',bol='over',kv='squared',kub='cubed',kop='times',ild='the square root of',min='minus',plus='plus',gr='degrees',foiz='percent',dar='to the',sin='sine',cos='cosine',tan='tangent')
RU=dict(teng='равно',bol='разделить на',kv='в квадрате',kub='в кубе',kop='умножить на',ild='корень из',min='минус',plus='плюс',gr='градусов',foiz='процентов',dar='в',sin='синус',cos='косинус',tan='тангенс')
YEN={k:{'alfa':'alpha','lyambda':'lambda','teta':'theta','nyu':'nu','myu':'mu','ro':'rho','fi':'phi'}.get(v,v) for k,v in YUN.items()}
YRU=dict(α='альфа',β='бета',γ='гамма',δ='дельта',Δ='дельта',ε='эпсилон',η='эта',θ='тэта',λ='лямбда',μ='мю',ν='ню',π='пи',ρ='ро',σ='сигма',τ='тау',φ='фи',ω='омега')
HRU=dict(a='а',b='бэ',c='цэ',d='дэ',e='е',f='эф',g='жэ',h='аш',i='и',j='жи',k='ка',l='эль',m='эм',n='эн',o='о',p='пэ',q='ку',r='эр',s='эс',t='тэ',u='у',v='вэ',w='дубль вэ',x='икс',y='игрек',z='зет')
UEN=dict(m='metres',g='grams',s='seconds',N='newtons',J='joules',W='watts',V='volts',A='amperes',Ω='ohms',K='kelvins',Pa='pascals',l='litres',Hz='hertz',mol='mole',C='coulombs',F='farads',rad='radians',t='tonnes',h='hours',min='minutes')
OEN={'k':'kilo','c':'centi','m':'milli','μ':'micro','n':'nano','p':'pico','M':'mega','G':'giga','':''}
URU={'м':'метров','г':'граммов','с':'секунд','Н':'ньютонов','Дж':'джоулей','Вт':'ватт','В':'вольт','А':'ампер','Ом':'ом','К':'кельвинов','Па':'паскалей','л':'литров','Гц':'герц','моль':'моль','Кл':'кулон','Ф':'фарад','рад':'радиан','т':'тонн','ч':'часов','мин':'минут'}
ORU={'к':'кило','с':'санти','м':'милли','мк':'микро','н':'нано','п':'пико','М':'мега','Г':'гига','':''}
BEN={o+a:O+A for a,A in UEN.items() for o,O in OEN.items() if not(a in('t','h','min','rad') and o)}; BEN.update({'%':'percent','°C':'degrees celsius','°':'degrees','min':'minutes','mm':'millimetres'})
BRU={o+a:O+A for a,A in URU.items() for o,O in ORU.items() if not(a in('т','ч','мин','рад') and o)}; BRU.update({'%':'процентов','°C':'градусов цельсия','°':'градусов','мин':'минут','мм':'миллиметров','см':'сантиметров'})
def ruen(x,l):
    """ru/en: belgi va birliklar so'z bilan, sonlar raqamligicha (tanish modeli ham raqam yozadi)"""
    W,Y,B=(EN,YEN,BEN) if l=='en' else (RU,YRU,BRU); har='A-Za-z' if l=='en' else 'А-Яа-яёЁ'
    x=unicodedata.normalize('NFC',x).replace('µ','μ').replace('\u00a0',' ').replace('\u202f',' ').replace('−','-').replace('–','-').replace('—',' ')
    def bb(m):
        o=[]
        for q in re.split(r'([/·])',m[2]):
            if q=='/': o.append('per' if l=='en' else 'на')
            elif q and q!='·':
                z=re.match(r'^(.*?)([²³])?$',q); w=B.get(z[1])
                if w is None: return m[0]
                o.append({'²':'square ','³':'cubic '}.get(z[2] or '','')+w if l=='en' else w+{'²':' в квадрате','³':' в кубе'}.get(z[2] or '',''))
        return m[1]+' '+' '.join(o)+' '
    x=re.sub(rf'([\d⁰¹²³⁴⁵⁶⁷⁸⁹]) ?((?:°C|[{har}μΩ%°]+[²³]?)(?:[/·][{har}μΩ]+[²³]?)*)(?![{har}])',bb,x)
    x=re.sub(r'(\d)[ ,](?=\d{3}(?!\d))' if l=='en' else r'(\d)[ ](?=\d{3}(?!\d))',r'\1',x); x=re.sub(r'(\d),(?=\d)',r'\1.',x)
    for a,b in (('sin',W['sin']),('cos',W['cos']),('tg',W['tan']),('tan',W['tan'])): x=re.sub(rf'\b{a}\b',' '+b+' ',x)
    x=re.sub(r'(?<=10)([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)',lambda m:' '+W['dar']+' '+''.join(UST[c] for c in m[1]).replace('-',W['min']+' ')+' ',x)
    x=''.join(' '+PAST[c]+' ' if c in PAST else c for c in x).replace('²',' '+W['kv']+' ').replace('³',' '+W['kub']+' ')
    for a,b in(('√',W['ild']),('=',W['teng']),('/',W['bol']),('·',W['kop']),('+',W['plus']),('%',W['foiz']),('°',W['gr'])): x=x.replace(a,' '+b+' ')
    x=re.sub(r'(?<=[ (])-(?=[ \w(])',' '+W['min']+' ',x); x=''.join(' '+Y[c]+' ' if c in Y else c for c in x).replace('_',' ')
    if l=='ru': x=re.sub(r'[A-Za-z]+',lambda m:' '+' '.join(HRU[c.lower()] for c in m[0])+' ' if len(m[0])<=4 else m[0],x)
    return x
def so(x,l):
    """solishtirish uchun so'zlar: uz — hamma narsa so'z bilan; ru/en — so'z va raqamlar, oraliqsiz (model so'z chegarasini ko'p adashtiradi)"""
    from s2.tinglov import oddiy
    if l=='uz': return oddiy(uz(x),'uz')
    return [''.join(re.findall(r'[^\W_]+',ruen(x,l).lower().replace('ё','е')))]
if __name__=='__main__':
    for t in('v_y = √(2gH), v₀ = v_y/sin α.','U₁ = 4,2 V, I₁ = 0,2 A. Keyin U₂ = 3,6 V, I₂ = 0,6 A.','Orbita radiusi r = 6770 km, pasayish d = 10 km. Yer massasi M = 5,97 · 10²⁴ kg.','Molekulalar konsentratsiyasini toping. k = 1,38 · 10⁻²³.','g = 9,8 N/kg','σ = 72,8 mN/m, ρ = 1000 kg/m³'): print(uz(t))
