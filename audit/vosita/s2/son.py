# Nutqdagi son so'zlarini va sahifadagi raqamlarni qiymatga aylantirish (uz, ru, en)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re
from decimal import Decimal as D
UZ1={'nol':0,'bir':1,'ikki':2,'uch':3,'to‘rt':4,'besh':5,'olti':6,'yetti':7,'sakkiz':8,'to‘qqiz':9}
UZ10={'o‘n':10,'yigirma':20,'o‘ttiz':30,'qirq':40,'ellik':50,'oltmish':60,'yetmish':70,'sakson':80,'to‘qson':90}
UZK={'yuz':100,'ming':1000,'million':10**6,'milliard':10**9,'trillion':10**12}
UZALL={**UZ1,**UZ10,**UZK}
UZS=r'(?:inchi|nchi|tala|ala|lab|ta|lik)?(?:si|lari|i)?(?:ning|ni|gacha|ga|dagi|dan|da|cha|gina|dir|dek|day|mi|ka|lar|larda|larga|lardan)*'
UZR=re.compile(r'^('+'|'.join(sorted(UZALL,key=len,reverse=True))+')('+UZS+')$')
UZX=re.compile(r'^(uchi|uchida|uchidan|uchiga|uchini|uchining|uchidagi|uchun|birlik\w*|birga|birgalikda|birdan|biri|birini|birining|biriga|birida|biridan|birdaniga|bir-biri\w*|yuzi|yuzida|yuziga|yuzini|yuzidan|yuzining|yuzidagi|ikkala\w*|uchala\w*)$')
def f(st,ends): return [st+e for e in ends.split('|')]
ADJ='ый|ая|ое|ого|ой|ому|ым|ом|ую|ые|ых|ыми'; RU={}
def add(v,words):
    for w in words: RU[w]=v
add(0,['ноль','нуль','нуля','нулю','нулём','нуле','нулевой','нулевая','нулевую'])
add(1,['один','одна','одно','одного','одной','одному','одним','одном','одну']+f('перв',ADJ)); add(2,['два','две','двух','двум','двумя']+f('втор',ADJ.replace('ый','ой')))
add(3,['три','трёх','трем','трём','трех','тремя','третий','третья','третье','третьего','третьей','третьему','третьим','третьем','третью','третьи']); add(4,['четыре','четырёх','четырём','четырьмя']+f('четвёрт',ADJ))
for v,s,o in[(5,'пят','пят'),(6,'шест','шест'),(7,'сем','седьм'),(9,'девят','девят'),(10,'десят','десят'),(11,'одиннадцат','одиннадцат'),(12,'двенадцат','двенадцат'),(13,'тринадцат','тринадцат'),(14,'четырнадцат','четырнадцат'),(15,'пятнадцат','пятнадцат'),(16,'шестнадцат','шестнадцат'),(17,'семнадцат','семнадцат'),(18,'восемнадцат','восемнадцат'),(19,'девятнадцат','девятнадцат'),(20,'двадцат','двадцат'),(30,'тридцат','тридцат')]:
    add(v,[s+'ь',s+'и',s+'ью']+f(o,ADJ.replace('ый','ой')if v in(6,7)else ADJ)+[o+'ый'])
add(8,['восемь','восьми','восемью','восьмью']+f('восьм',ADJ.replace('ый','ой')))
add(40,['сорок','сорока']+f('сороков',ADJ.replace('ый','ой'))); add(90,['девяносто','девяноста']+f('девяност',ADJ)); add(100,['сто','ста']+f('сот',ADJ))
for v,a in[(50,'пят'),(60,'шест'),(70,'сем'),(80,'восем')]: add(v,[a+'ьдесят',{'пят':'пятидесяти','шест':'шестидесяти','сем':'семидесяти','восем':'восьмидесяти'}[a],a+'ьюдесятью']+f({'пят':'пятидесят','шест':'шестидесят','сем':'семидесят','восем':'восьмидесят'}[a],ADJ))
add(200,['двести','двухсот','двумстам','двумястами','двухстах','двухсотый','двухсотая']); add(300,['триста','трёхсот','тремстам','тремястами','трёхстах']); add(400,['четыреста','четырёхсот','четырёмстам','четырьмястами','четырёхстах'])
for v,a,g in[(500,'пятьсот','пяти'),(600,'шестьсот','шести'),(700,'семьсот','семи'),(800,'восемьсот','восьми'),(900,'девятьсот','девяти')]: add(v,[a,g+'сот',g+'стам',g+'стах',{'пяти':'пятьюстами','шести':'шестьюстами','семи':'семьюстами','восьми':'восемьюстами','девяти':'девятьюстами'}[g]])
RUK={**{w:1000 for w in['тысяча','тысячи','тысяч','тысяче','тысячу','тысячей','тысячам','тысячами','тысячах']},**{'миллион'+e:10**6 for e in['','а','ов','у','ом','е','ы','ам','ами','ах']},**{'миллиард'+e:10**9 for e in['','а','ов','у','ом','е','ы','ам','ами','ах']},**{'триллион'+e:10**12 for e in['','а','ов']}}
RUD=[(re.compile(r'^десятитысячн'+'(ая|ых|ые|ой|ым|ыми|ую)$'),10**4),(re.compile(r'^стотысячн(ая|ых|ые|ой|ым|ыми|ую)$'),10**5),(re.compile(r'^десят(ая|ых|ые|ой|ым|ыми|ую)$'),10),(re.compile(r'^сот(ая|ых|ые|ой|ым|ыми|ую)$'),100),(re.compile(r'^тысячн(ая|ых|ые|ой|ым|ыми|ую)$'),1000),(re.compile(r'^миллионн(ая|ых|ые|ой|ым|ыми|ую)$'),10**6)]
EN1={w:i for i,w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split())}
EN1.update({'first':1,'second':2,'third':3,'fourth':4,'fifth':5,'sixth':6,'seventh':7,'eighth':8,'ninth':9,'tenth':10,'eleventh':11,'twelfth':12,'thirteenth':13,'fourteenth':14,'fifteenth':15,'sixteenth':16,'seventeenth':17,'eighteenth':18,'nineteenth':19})
EN10={w:(i+2)*10 for i,w in enumerate('twenty thirty forty fifty sixty seventy eighty ninety'.split())}; EN10.update({w[:-1]+'ieth':v for w,v in list(EN10.items())})
ENK={'hundred':100,'thousand':1000,'million':10**6,'billion':10**9,'trillion':10**12,'hundredth':100,'thousandth':1000}
def soz(t): return re.findall(r"[^\W\d_]+(?:[‘’'-][^\W\d_]+)*|[.,;:!?()]",t.lower())
def butun(L,i,l):
    """i dan boshlab bitta butun son: (qiymat, keyingi indeks) yoki None"""
    tot=cur=0; j=i; oxir=10**15; any_=False
    while j<len(L):
        w=L[j]; ord_=False
        if l=='uz':
            if UZX.match(w): break
            m=UZR.match(w)
            if not m: break
            v=UZALL[m[1]]; ord_=bool(m[2]); k=m[1] in UZK
        elif l=='ru':
            if w in RUK: v=RUK[w]; k=True
            elif w in RU: v=RU[w]; k=False
            else: break
        else:
            if w in EN1: v=EN1[w]; k=False
            elif w in EN10: v=EN10[w]; k=False
            elif w in ENK: v=ENK[w]; k=True
            elif w=='and' and any_ and j+1<len(L) and (L[j+1] in EN1 or L[j+1] in EN10) and L[j-1] in ENK: j+=1; continue
            else: break
        if k:
            if l!='ru' and v==100:
                if cur>=10 : break
                cur=max(cur,1)*100
            else:
                if not any_: cur=1
                tot+=max(cur,1)*v if cur or not tot else v; cur=0;
        else:
            r=cur%100 if cur%100 else (cur%1000 if v>=100 else 0)
            if v==0 and any_: break
            if v<10 and (cur%10 or (l!='uz' and cur%100>=10 and cur%100<20)): break
            if 10<=v<100 and cur%100: break
            if v>=100 and cur: break
            cur+=v
        any_=True; j+=1
        if ord_: break
    return (tot+cur,j) if any_ else None
def nutq_son(t,l):
    """nutqdagi sonlar ketma-ketligi (Decimal)"""
    t=t.replace('ʻ','‘').replace("'",'’').lower()
    if l=='en': t=re.sub(r'(?<=[a-z])-(?=[a-z])',' ',t)
    if l=='uz': t=t.replace('o’','o‘')
    L=soz(t); o=[]; i=0
    while i<len(L):
        w=L[i]
        if l=='uz' and w.startswith('yarim'):
            if o and i and nxt==i: o[-1]+=D('0.5')
            else: o.append(D('0.5'))
            i+=1; continue
        if l=='ru' and w in('половина','половину','половины','половине','полов'): o.append(D('0.5')); i+=1; continue
        if l=='ru' and re.match(r'полтор(а|ы)$',w): o.append(D('1.5')); i+=1; continue
        if l=='en' and w=='half':
            if i>=2 and L[i-1]=='a' and L[i-2]=='and' and o: o[-1]+=D('0.5')
            else: o.append(D('0.5'))
            i+=1; continue
        r=butun(L,i,l)
        if not r: i+=1; continue
        v,j=r; v=D(v); nxt=j
        if l=='uz' and j<len(L) and L[j]=='butun':
            den=1; k=j+1; q=[]
            while k<len(L) and L[k] in('o‘n','yuz') : q.append(L[k]); k+=1
            m={'o‘ndan':10,'yuzdan':100,'mingdan':1000,'milliondan':10**6}.get(L[k]) if k<len(L) else None
            if m:
                for z in q: m*={'o‘n':10,'yuz':100}[z]
                r2=butun(L,k+1,l)
                if r2: v+=D(r2[0])/D(m); j=r2[1]
        elif l=='ru':
            if j<len(L) and re.match(r'цел(ых|ая|ой|ую|ым|ыми)$',L[j]):
                r2=butun(L,j+1,l);
                if r2:
                    k=r2[1]; num=r2[0]; de=next((d for q,d in RUD if k<len(L) and q.match(L[k])),None)
                    if de: v+=D(num)/D(de); j=k+1
                    else:
                        # "целых пять десятых": butun() "десятых"ni son deb yutmasligi uchun qayta tekshirish
                        for k in range(j+2,r2[1]+1):
                            de=next((d for q,d in RUD if q.match(L[k-1])),None)
                            if de and k-1>j+1: r3=butun(L[:k-1],j+1,l); v+=D(r3[0])/D(de); j=k; break
            else:
                for k in range(i+1,min(len(L),j+1)):
                    de=next((d for q,d in RUD if q.match(L[k])),None)
                    if de and L[k] not in('десятой','сотой') or (de and k-1>=i and L[k-1] in('одной','одна')):
                        r3=butun(L[:k],i,l)
                        if r3: v=D(r3[0])/D(de); j=k+1; break
        elif l=='en':
            if j<len(L) and L[j]=='point':
                k=j+1; s=''
                while k<len(L) and L[k] in EN1 and EN1[L[k]]<10: s+=str(EN1[L[k]]); k+=1
                if s: v+=D('0.'+s); j=k
            elif v in(18,19,20,21) and j<len(L):
                r2=butun(L,j,l)
                if r2 and 10<=r2[0]<=99: v=v*100+r2[0]; j=r2[1]
                elif L[j]=='hundred': pass
        o.append(v); nxt=j; i=max(j,i+1)
    return o
UST=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻','0123456789-'); OST=str.maketrans('₀₁₂₃₄₅₆₇₈₉','0123456789')
def sahifa_son(t):
    """sahifadagi raqamlar: (asosiy sonlar, daraja/indeks sonlari)"""
    t=re.sub(r'\\[,;:!]|\{,\}',lambda m:',' if m[0]=='{,}' else ' ',t); t=t.replace('\xa0',' ').replace('\u2009',' ').replace('\u202f',' ')
    past=[];
    def ol(m): past.append(D(re.sub(r'[^\d]','',m[0].translate(UST).translate(OST)) or 0)); return ' '
    t=re.sub(r'[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+',ol,t); t=re.sub(r'[₀₁₂₃₄₅₆₇₈₉]+',ol,t); t=re.sub(r'\^\{?[-−]?\d+\}?',ol,t); t=re.sub(r'_\{?\d+\}?',ol,t)
    t=re.sub(r'(?<=\d)[ ](?=\d{3}(?!\d))','',t); asos=[D(x.replace(',','.')) for x in re.findall(r'\d+(?:[.,]\d+)?',t)]
    return asos,past
def solishtir(sah,nut,l):
    """(sahifada bor-u nutqda yo'q, nutqda bor-u sahifada yo'q)"""
    from collections import Counter
    a,p=sahifa_son(sah); n=nutq_son(nut,l); A=Counter(x.normalize() for x in a); P=Counter(x.normalize() for x in p); N=Counter(x.normalize() for x in n)
    yoq=[x for x in (A-N).elements()]; ort=[x for x in (N-A-P).elements()]
    # nutqda ming/million so'zi bilan aytilgan butun sonlar va kichik sonlar yumshoq
    return [str(x) for x in yoq],[str(x) for x in ort if not(x<=3 and x==int(x))]
if __name__=='__main__':
    T=[('uz','uch ming yetti yuz chiqadi. O‘ttiz to‘rt butun o‘ndan olti va nol butun mingdan olti yuz to‘qson uch, ikki ming yigirma oltinchi yil uchinchi noyabr; o‘nning beshinchi darajasi; bir yarim; bir ming to‘rt yuz yigirma'),
       ('ru','три тысячи семьсот; тридцать четыре целых шесть десятых; двум сотым; двадцать восьмого сентября две тысячи двадцать пятого года; десять в пятой степени; тысяча четыреста двадцать; шестьдесят одна сотая; три целых шестьдесят одна сотая; двухстах сорока пяти; ноль целых шестьсот девяносто три тысячных; полтора; одна десятая; сто двадцать'),
       ('en','three thousand seven hundred; thirty-four point six; twenty twenty-six; the twenty-eighth of September, twenty twenty-five; two point four five; ten to the power of five; one thousand four hundred and twenty; nineteen ninety-four; one and a half; one hundred and eighty; two thousand and nine')]
    for l,t in T: print(l,[str(x) for x in nutq_son(t,l)])
