# sahna ekranidagi sonlar: javob ko'rinib qoladimi, berilganlarga zidmi.  python -m s2.sahna_tahlil <nom>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import json,re,sys,collections,math
from s2.ovoz_farq import yukla,R
from s2.birlik import koef
O=[json.loads(x) for x in open(f's2/natija/sahna-{sys.argv[1]}.jsonl',encoding='utf-8')]
P={}
for f in {(o['mavzu'],o['sahifa']) for o in O if o['mavzu']!='1-1'}:
    for p in yukla(f'{R}js/p-{f[0]}-{f[1]}.js'): P[p['id']]=p
N={r['id']:r for t in {o['mavzu'] for o in O} for r in json.load(open(f'fiz/natija/{t}.json',encoding='utf-8')) if r.get('sahifa') in('mashq','masala')} if False else {}
def son(x):
    m=re.match(r'^[−-]?(\d+(?:[.,]\d+)?)\s*(.*)$',x.replace('\xa0',' ').strip()); return (float(m[1].replace(',','.')),len(re.split('[.,]',m[1])[1]) if re.search('[.,]',m[1]) else 0,m[2]) if m else None
KO=collections.defaultdict(list); ZID=collections.defaultdict(list)
import importlib; M=importlib.import_module('s2.masq') if False else None
def natija():
    J={}
    for t in {o['mavzu'] for o in O}:
        try:
            for r in json.load(open(f'fiz/natija/{t}.json',encoding='utf-8')):
                if isinstance(r.get('kutilgan'),(int,float)) and r.get('sahifa') in('mashq','masala'): J[f"T{t.replace('-','_')}{r['id']}"]=r['kutilgan']
        except FileNotFoundError: pass
    return J
J=natija()
for o in O:
    if 'yoz' not in o or o['id'] not in P: continue
    p=P[o['id']]; m=p['m']; a=J.get(o['id']); u=m['top']['u']; ber=[(b['v'],b['u']) for b in m['ber']]
    # kamera moslanayotganda harakat 12 bo'lakda hisoblab ko'riladi (f10kam), bu yozuvlar ekranga chiqmaydi
    ich={f"{(o.get('vaqt') or 0)*i/12:.2f} s".replace('.',',') for i in range(1,12)}-{f"{(o.get('vaqt') or 0)*f:.2f} s".replace('.',',') for f in(.35,.7)}
    for x in o.get('yoz0',o['yoz']):
        if x in ich: continue
        s=son(x)
        if not s: continue
        v,d,un=s; h=.5*10**-d+1e-12
        gi=any(isinstance(b,(int,float)) and any(abs(abs(b)*k-v)<=h for k in(1,1e3,1e-3)) for b,_ in ber) or (un=='K' and any(b[1]=='°C' and abs(b[0]+273-v)<=h for b in ber))
        ja=isinstance(a,(int,float)) and any(abs(abs(a)*k-v)<=h and (abs(a)*k>=1 or d>=2) for k in(1,1e3,1e-3))
        if not ja and not gi and un: ZID[p['sahna']['t']].append((o['id'],x))
        if ja and not gi: KO[p['sahna']['t']].append((o['id'],x,f"{m['top']['s']}={a}{u}"))
# sahna yozuvlari sahifa tilidami: ruschada lotincha birlik, inglizchada vergulli son yoki o'zbekcha so'z (F10-117, F10-190)
RX={'p','V','T','U','C','A','E','r','R','σ','ε','φ','E, r','+','−','x','t'}
def til(l,e):
    e=e.replace('\xa0',' ').strip()
    if l=='ru': return bool(re.search(r'[A-Za-zμ]',e)) and e not in RX and not re.fullmatch(r'M = \S+ г/моль|y = [−\d,]+ мм|[−\d,]+ °C|([A-Z][a-z]?[₀-₉]*)+',e)
    if l=='en': return bool(re.search(r'\d,\d|KITOB|[А-Яа-я]',e))
    return bool(re.search(r'\d\.\d|[А-Яа-я]',e))
TL=collections.defaultdict(lambda:collections.defaultdict(list))
for o in O:
    for e in {*o.get('yoz',[]),*o.get('yoz0',[])}:
        if til(o.get('til','uz'),e): TL[o.get('til','uz')][(o['mavzu'],o['sahifa'],o['id'])].append(e)
for l,v in TL.items(): print('YOZUV TILI',l,len(v),'karta',len({k[:2] for k in v}),'sahifa',[(k[2],x[:3]) for k,x in list(v.items())[:6]])
if not TL: print('YOZUV TILI 0')
json.dump({l:{'karta':len(v),'sahifa':sorted({'|'.join(k[:2]) for k in v}),'misol':[[k[2],x[:4]] for k,x in list(v.items())[:12]]} for l,v in TL.items()},open(f's2/natija/sahna-til-{sys.argv[1]}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('javob yo‘q',[i for i in P if i not in J][:10]); print('JAVOB KO‘RINADI',sum(len(v) for v in KO.values()),'masala',len({z[0] for v in KO.values() for z in v}))
for t,v in sorted(KO.items(),key=lambda z:-len(z[1])): print(t,len(v),v[:12])

if '--zid' in sys.argv:
    print('BERILGAN HAM, JAVOB HAM EMAS',sum(len(v) for v in ZID.values()))
    for t,v in sorted(ZID.items(),key=lambda z:-len(z[1])):
        g=collections.defaultdict(list)
        for i,x in v: g[i].append(x)
        print(t,len(g),{k:x[:5] for k,x in list(g.items())[:int(sys.argv[3]) if len(sys.argv)>3 else 6]})
