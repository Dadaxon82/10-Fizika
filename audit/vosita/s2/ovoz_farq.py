# Mashq/masala/lab ovozlarida matni mazmunan o'zgargan kalitlar: asl2/ (yozuvlar shu matndan) va hozirgi matn.  python -m s2.ovoz_farq [--hammasi]
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re,json,glob,os,sys,collections
R=(ILDIZ+'/'); A='asl2/'
from s2.tuz import T
KIR={'м':'m','с':'s','кг':'kg','г':'g','мг':'mg','мкг':'μg','т':'t','Н':'N','кН':'kN','МН':'MN','мН':'mN','мкН':'μN','нН':'nN','пН':'pN','фН':'fN','Дж':'J','кДж':'kJ','МДж':'MJ','ГДж':'GJ','мДж':'mJ','мкДж':'μJ','нДж':'nJ','Вт':'W','кВт':'kW','МВт':'MW','мВт':'mW','Па':'Pa','кПа':'kPa','МПа':'MPa','ГПа':'GPa','В':'V','кВ':'kV','МВ':'MV','мВ':'mV','А':'A','мА':'mA','мкА':'μA','Кл':'C','мКл':'mC','мкКл':'μC','нКл':'nC','пКл':'pC','Ф':'F','мФ':'mF','мкФ':'μF','нФ':'nF','пФ':'pF','Ом':'Ω','мОм':'mΩ','кОм':'kΩ','Гц':'Hz','кГц':'kHz','МГц':'MHz','К':'K','л':'l','мл':'ml','моль':'mol','ммоль':'mmol','ч':'h','мин':'min','мс':'ms','нс':'ns','км':'km','см':'cm','мм':'mm','мкм':'μm','нм':'nm','рад':'rad','эВ':'eV','кэВ':'keV','МэВ':'MeV','СИ':'SI'}
def norm(t,l):
    t=t.replace('\xa0',' ').replace('Nₐ','NA').replace('_','')
    if l=='ru': t=re.sub(r'(?<![А-Яа-яЁё])[А-Яа-яЁё]+(?![А-Яа-яЁё])',lambda m:KIR.get(m[0],m[0]) if not (m[0] in('с','т','г','к','А','В','К','м','л','ч') and not re.search(r'[\d)/·²³]\s?$|[)/·]$',t[:m.start()])) else m[0],t)
    if l=='en': t=t.replace('÷',':'); t=re.sub(r'\b(arc)?tan\b',r'\1tg',t)
    if l=='uz': t=t.replace('km/soat','km/h')
    t=t.replace('₀','0').replace('₁','1').replace('₂','2').replace('₃','3')
    return re.sub(r'[\s«»“”"„‘’\'.,;:!?()—–-]+','',t).lower()
def yukla(f):
    s=open(f,encoding='utf-8').read(); return json.loads(s[s.index('=')+1:].strip().rstrip(';'))
def matnlar(ild,t):
    """{(fayl turi, kalit): {til: matn}} — ovozi bor kalitlar"""
    o={}
    if t!='1-1':
        for pg in('mashq','masala'):
            for p in yukla(f'{ild}js/p-{t}-{pg}.js'):
                for i,s in enumerate(p['shart']): o[f"{p['id']}-{i}"]=s[0]
                for i,y in enumerate(p['yor']): o[f"{p['id']}-y{i}"]=y
                for k,v in (p.get('x') or {}).items(): o['x-'+k]=v
        d=yukla(f'{ild}js/l-{t}.js')
        for n,q in enumerate(d['demo']):
            for b,z in enumerate(q['b']): o[f"lab{t.replace('-','.')}-{n}-{b}"]=z['m']
    return o
def kalitlar(t,l):
    """manifestdagi bor yozuvlar: kalit -> [boshi, davomiyligi]"""
    s=open(f'{R}ovoz/t/{t}-{l}.js',encoding='utf-8').read(); return json.loads(s[s.index('push(')+5:s.rindex(')')])['t']
def farqlar():
    F=collections.OrderedDict()
    for t in T:
        a,b=matnlar(A,t),matnlar(R,t)
        for k,m in b.items():
            for l in('uz','ru','en'):
                if k not in a: F[(t,k,l)]=('YANGI',None,m[l]); continue
                x,y=a[k][l],m[l]
                if norm(x,l)!=norm(y,l): F[(t,k,l)]=('FARQ',x,y)
    return F
if __name__=='__main__':
    F=farqlar(); print(len(F),collections.Counter((k[2],v[0]) for k,v in F.items())); print(collections.Counter('lab' if k[1].startswith('lab') else 'x' if k[1].startswith('x-') else 'yordam' if re.search(r'-y\d+$',k[1]) else 'shart' for k in F))
    json.dump([[*k,*v] for k,v in F.items()],open('s2/ovoz_farq.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
    if '--hammasi' in sys.argv:
        for k,v in F.items(): print(*k,v[0],'|',(v[1] or '')[:200],'→',v[2][:220])
