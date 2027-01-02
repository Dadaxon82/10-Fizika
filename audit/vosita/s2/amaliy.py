# F10-159: 39 ta amaliy topshiriqni bayonlarga qo'shish (uch til).  Matnlar: s2/amaliy_matn.txt
#   python -m s2.amaliy tek      — matnlarni tekshirish (son, birlik, yechim, o'qituvchi sahifasi bilan farq)
#   python -m s2.amaliy joyla    — blokni 117 bayonga qo'yish (takror yurgizsa o'zgartirmaydi)
#   python -m s2.amaliy oqit     — o'zgargan savol matnini o'qituvchi sahifasiga ham ko'chirish
#   python -m s2.amaliy nutq     — nutq matnlariga qo'shish: callout raqami bittaga suriladi
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re,sys,json,os
from math import pi,sqrt
from s2.tuz import R,PRE
LANGS=('uz','ru','en'); NB='\u00a0'; F='s2/amaliy_matn.txt'
RU={'m/s²':'м/с²','m/s':'м/с','cm':'см','N':'Н','l/min':'л/мин','l':'л','Hz':'Гц','s':'с','mm':'мм','K':'К','kg':'кг','kPa':'кПа','ml':'мл','mg':'мг','J':'Дж','kW·h':'кВт·ч','μC':'мкКл','kW':'кВт','A':'А','V':'В','W':'Вт','Ω':'Ом','%':'%','':''}
L={'uz':('Amaliy topshiriq.','Javob','son va birlik: … ','faqat son','Tekshirish','taqribiy','Ruxsat etilgan farq ±2 %.','Yechim'),
   'ru':('Практическое задание.','Ответ','число и единица: … ','только число','Проверить','приближённо','Допустимое отклонение ±2 %.','Решение'),
   'en':('Practical task.','Answer','number and unit: … ','number only','Check','approximate','Allowed difference ±2 %.','Solution')}
def oqi():
    D={}; t=None
    for i,x in enumerate(open(F,encoding='utf-8'),1):
        x=x.rstrip('\n')
        if not x or x.startswith('#'): continue
        if x[0]=='@':
            t,u,e=[y.strip() for y in x[1:].split('|')]; assert t not in D,t; D[t]={'u':u,'v':float(f'{eval(e):.8g}'),'ifoda':e}; continue
        m=re.match(r'([QSN])(uz|ru|en): (.+)$',x); assert m and (m[1]+m[2]) not in D[t],(i,x[:60]); D[t][m[1]+m[2]]=re.sub(r'(?<! )~(?! )',NB,m[3].strip())   # " ~ " - proporsionallik belgisi, o'zgarmaydi
    for t,d in D.items(): assert all(k+l in d for k in 'QSN' for l in LANGS),t
    return D
def js(v): return str(int(v)) if v==int(v) else repr(v)
def blok(d,l):
    n,jv,pb,ps,tk,tq,fq,yc=L[l]; u=d['u']; ub=RU[u] if l=='ru' else u
    return (f'''<div class="sub" data-key="amaliy" data-ans='[[{js(d['v'])},"{u}"]]' data-tol="0.02"><p><b>{n}</b> {d['Q'+l]}</p><div class="ans-row"><input aria-label="{jv}" autocomplete="off" inputmode="{'text' if u else 'decimal'}" placeholder="{pb+ub if u else ps}" type="text">'''
            f'''<button class="primary" data-check-ans type="button">{tk}</button><span class="u"><span class="atag">{tq}</span> {fq}</span></div><div aria-live="polite" class="fbk" hidden></div><details class="sol"><summary>{yc}</summary><p>{d['S'+l]}</p></details></div>''')
def joyla(D):
    n=0
    for t,d in D.items():
        for l in LANGS:
            f=R+f'{PRE[l]}mavzu-{t}.html'; s=open(f,encoding='utf-8',newline='').read(); a=s.index('<section class="doc-sec" id="noaniqlik">'); z=s.index('</section>',a); sec=s[a:z]
            if 'data-key="amaliy"' in sec: continue
            assert L[l][0] not in s,(t,l); m=list(re.finditer(r'<div (?:data-ov="[^"]*" )?class="callout info"',sec)); assert len(m)==1 and sec[m[0].start()-1]=='\n' and '\r' not in s,(t,l,len(m)); p=a+m[0].start()
            open(f,'w',encoding='utf-8',newline='').write(s[:p]+blok(d,l)+'\n'+s[p:]); n+=1
    print('blok qo‘yildi',n)
def kalit(): return json.load(open('s2/amaliy_kalit.json',encoding='utf-8'))   # o'qituvchi sahifasining boshlang'ich qatorlari
def oqit(D):
    K=kalit(); n=0
    for l in LANGS:
        f=R+PRE[l]+'oqituvchi.html'; s0=s=open(f,encoding='utf-8',newline='').read()
        for t,d in D.items():
            q=K[l][t]; m=re.match(r'(<tr><td><b>[^<]*</b> )(.*?)(</td><td>.*</tr>)$',q,re.S); y=m[1]+d['Q'+l]+m[3]
            if y==q: assert s.count(q)==1,(t,l); continue
            if s.count(y)==1 and q not in s: continue
            assert s.count(q)==1,(t,l,s.count(q)); s=s.replace(q,y); n+=1
        if s!=s0: open(f,'w',encoding='utf-8',newline='').write(s)
    print('o‘qituvchi sahifasida yangilangan savol',n)
def nutq(D):
    n=0
    for t,d in D.items():
        f=f's2/nutq/{t}.txt'; s=open(f,encoding='utf-8').read(); yangi=f"{L['uz'][0]} {d['Nuz']}"
        if yangi in s: continue
        from bs4 import BeautifulSoup
        so=BeautifulSoup(open(R+f'mavzu-{t}.html',encoding='utf-8').read(),'html.parser'); K=[x for x in so.select_one('#noaniqlik').find_all(recursive=False)]; assert K[-2].get('data-key')=='amaliy'
        k=max(int(x) for x in re.findall(r'data-ov="b[\d.]+-noaniqlik-(\d+)"',str(K)))   # eski callout raqami = yangi topshiriq raqami
        m=re.search(rf'^@noaniqlik {k}\b(.*)$',s,re.M)
        if m: s=s[:m.start()]+f'@noaniqlik {k+1}'+m[1]+s[m.end():]; i=m.start()
        else: i=None
        b=f'@noaniqlik {k}\n'+''.join(f'{l}: {L[l][0]} {d["N"+l]}\n' for l in LANGS)
        s=s[:i]+b+s[i:] if i is not None else s.rstrip('\n')+'\n'+b
        open(f,'w',encoding='utf-8',newline='').write(s); n+=1
    print('nutq fayli',n)
def son(s): return [x.replace(',','.') for x in re.findall(r'\d+(?:[.,]\d+)?',re.sub(r'(?<=\d)[\u00a0 ](?=\d{3}\b)','',s))]
def tek(D):
    K=kalit(); x=0; print('mavzu',len(D))
    for t,d in D.items():
        for l in LANGS:
            q=re.match(r'<tr><td><b>[^<]*</b> (.*?)</td><td><b>(.*?)</b></td></tr>$',K[l][t],re.S)
            if q[1]!=d['Q'+l]: print(f'  matn farqi {t} {l}\n      eski: {q[1]}\n      yangi: {d["Q"+l]}')
            k=son(q[2])[0]; assert abs(float(k)-d['v'])<=6e-3*d['v'],(t,l,k,d['v']); ub=q[2].split(NB)[-1] if d['u'] else ''; assert ub==(RU[d['u']] if l=='ru' else d['u']),(t,l,ub)
            y=son(d['S'+l]); oxir=[float(z) for z in y]; assert any(abs(z-d['v'])<=6e-3*d['v'] for z in oxir),('yechim',t,l,y,d['v'])
            if l!='uz':
                for k_ in 'QS':
                    nolsiz=lambda z:sorted(x for x in son(z) if x!='0')      # «0 belgisi» ruscha va inglizchada so'z bilan: «нулевую отметку», «zero mark»
                    if nolsiz(d[k_+l])!=nolsiz(d[k_+'uz']): print('  sonlar farqi',t,l,k_,son(d[k_+l]),son(d[k_+'uz'])); x+=1
            for k_ in 'QS':
                z=d[k_+l]
                if l=='en' and re.search(r'\d,\d| : ',z): print('  en yozuvi',t,k_,z); x+=1
                if l!='en' and re.search(r'\d\.\d|÷',z): print('  yozuv',t,l,k_,z); x+=1
                if re.search(r'\d (?:cm|mm|m|s|N|V|A|W|kW|J|kg|g|ml|l|мм|см|м|с|Н|В|А|Вт|кВт|Дж|кг|г|мл|л|°C|%)\b',z): print('  uzilmas bo‘shliq yo‘q',t,l,k_,z); x+=1
                if l=='ru':
                    w=[y for y in re.findall(r'[A-Za-zμΩ]+',re.sub(r'«Output»','',z)) if y not in('T','R','a','g','v','l','L','F','x','Q','V','N','m','p','pV','q','qU','U','C','CU','UI','I','P','W','A','E','Pt','r','t','c','cm','gh','d','K')]
                    if w: print('  ruscha matnda lotincha',t,k_,w); x+=1
    print('kamchilik',x)
if __name__=='__main__':
    D=oqi(); {'tek':tek,'joyla':joyla,'oqit':oqit,'nutq':nutq}[sys.argv[1]](D)
