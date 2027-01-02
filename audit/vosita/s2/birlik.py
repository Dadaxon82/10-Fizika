# Birliklar: SI ga o'tkazish koeffitsiyentlari, ruscha birliklarni lotinchaga o'tkazish, masala kalitini mustaqil hisoblash
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re,math
P={'':1,'G':1e9,'M':1e6,'k':1e3,'d':1e-1,'c':1e-2,'m':1e-3,'μ':1e-6,'n':1e-9,'p':1e-12,'f':1e-15,'a':1e-18}
B={'m':1,'s':1,'N':1,'J':1,'W':1,'Pa':1,'V':1,'A':1,'Ω':1,'C':1,'F':1,'Hz':1,'mol':1,'K':1,'g':1e-3,'l':1e-3,'eV':1.602e-19,'rad':1}
X={'':1,'%':1e-2,'°':1,'t':1e3,'h':3600.0,'min':60.0,'kg':1,'ml':1e-6,'1':1,'soat':3600.0,'ayl':1,'atm':101325.0,'T':1}
def bir1(u):
    if u in X: return X[u]
    if u in B: return B[u]
    if u[:1] in P and u[1:] in B: return P[u[0]]*B[u[1:]]
    raise KeyError(u)
SUP=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻','0123456789-')
def koef(u):
    """birlik -> SI ga ko'paytuvchi; g/mol -> kg/mol, mm² -> 1e-6, 1/m³ ..."""
    u=u.replace('µ','μ').replace(' ',''); k=1.0; s=1
    if u in X: return X[u]
    for part in re.split(r'(/)',u):
        if part=='/': s=-1; continue
        for z in part.strip('()').split('·'):
            m=re.match(r'^(.*?)([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]*)$',z); e=int(m[2].translate(SUP)) if m[2] else 1
            k*=bir1(m[1])**(e*s)
    return k
D=math.radians
FN=dict(sqrt=math.sqrt,sin=lambda x:math.sin(D(x)),cos=lambda x:math.cos(D(x)),tan=lambda x:math.tan(D(x)),tg=lambda x:math.tan(D(x)),arcsin=lambda x:math.degrees(math.asin(x)),arccos=lambda x:math.degrees(math.acos(x)),arctg=lambda x:math.degrees(math.atan(x)),ln=math.log,exp=math.exp,abs=abs)
def ifoda(e,q):
    e=e.replace('^','**').replace('·','*').replace('√','sqrt'); e=re.sub(r'(?<=[\d)])(?=[A-Za-zα-ωΑ-Ω(])(?!e[-+\d])','*',e) if False else e
    return eval(e,{'__builtins__':{}},{**FN,'π':math.pi,'pi':math.pi,**q})
def kalit(m,vals=None):
    """model -> (javob top.u birligida, SI dagi qiymatlar)"""
    q={}
    q.update(m.get('doim') or {})
    for b in m['ber']: q[b['s'].split('@')[0]]=b['v']*koef(b['u'])
    if vals: q.update({k.split('@')[0]:v for k,v in vals.items()})
    for k,v in (m.get('oraliq') or {}).items():
        try: q.setdefault(k.split('@')[0],ifoda(v,q))
        except Exception: pass
    y=ifoda(m['ifoda'],q); return y/koef(m['top'].get('u','')),q
# agent yechimi uchun ifodalar
AG=dict(sqrt=math.sqrt,sin=math.sin,cos=math.cos,tan=math.tan,sind=lambda x:math.sin(D(x)),cosd=lambda x:math.cos(D(x)),tand=lambda x:math.tan(D(x)),asind=lambda x:math.degrees(math.asin(x)),acosd=lambda x:math.degrees(math.acos(x)),atand=lambda x:math.degrees(math.atan(x)),atan2d=lambda y,x:math.degrees(math.atan2(y,x)),pi=math.pi,exp=math.exp,log=math.log,log10=math.log10,abs=abs,min=min,max=max,round=round)
def hisob(e): return float(eval(e.replace('^','**'),{'__builtins__':{}},AG))
RU={'кг':'kg','г':'g','мг':'mg','мкг':'μg','т':'t','м':'m','см':'cm','мм':'mm','км':'km','мкм':'μm','нм':'nm','дм':'dm','с':'s','мс':'ms','мкс':'μs','нс':'ns','мин':'min','ч':'h','Н':'N','кН':'kN','МН':'MN','мН':'mN','мкН':'μN','нН':'nN','фН':'fN','Па':'Pa','кПа':'kPa','МПа':'MPa','ГПа':'GPa','Дж':'J','кДж':'kJ','МДж':'MJ','ГДж':'GJ','мДж':'mJ','мкДж':'μJ','нДж':'nJ','эВ':'eV','кэВ':'keV','МэВ':'MeV','ГэВ':'GeV','Вт':'W','кВт':'kW','МВт':'MW','ГВт':'GW','мВт':'mW','В':'V','кВ':'kV','МВ':'MV','мВ':'mV','А':'A','мА':'mA','мкА':'μA','кА':'kA','Ом':'Ω','кОм':'kΩ','МОм':'MΩ','мОм':'mΩ','Кл':'C','нКл':'nC','мкКл':'μC','мКл':'mC','пКл':'pC','кКл':'kC','аКл':'aC','Ф':'F','мкФ':'μF','нФ':'nF','пФ':'pF','мФ':'mF','Гц':'Hz','кГц':'kHz','МГц':'MHz','ГГц':'GHz','К':'K','моль':'mol','ммоль':'mmol','л':'l','мл':'ml','рад':'rad','атм':'atm','сут':'day'}
def ru_lat(s):
    return re.sub(r'(?<![А-Яа-яЁё])('+'|'.join(sorted(map(re.escape,RU),key=len,reverse=True))+r')(?![А-Яа-яЁё])',lambda m:RU[m[1]],s)
if __name__=='__main__':
    import json
    from s2.tuz import T
    n=er=0; O={}
    for t in T:
        for q in json.load(open(f'fiz/kalit/{t}.json',encoding='utf-8'))['savol']:
            if q['tur']!='masala': continue
            n+=1
            try:
                y,_=kalit(q['model']); assert math.isfinite(y); ch=[]
                for v in q['model'].get('yangi') or []:
                    try: z=kalit(q['model'],v)[0]; ch.append(z); assert math.isfinite(z)
                    except Exception as e: print('yangi variant',t,q['id'],v,repr(e)[:90])
                for x in q['model'].get('xato') or []:
                    try: z=ifoda(x['i'],kalit(q['model'])[1])/koef(q['model']['top'].get('u',''))
                    except Exception as e: continue
                    if abs(z-y)<=.02*abs(y): print('xato ifoda to‘g‘risi bilan bir xil:',t,q['id'],x,y,z)
            except Exception as e: er+=1; print('XATO',t,q['id'],q['model']['ifoda'],q['model']['ber'],q['model'].get('doim'),repr(e)[:120])
    print('hisoblangan',n,'xato',er)
