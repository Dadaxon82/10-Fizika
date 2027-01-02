# Qayta yozilgan bo'limlarning pauza natijasini (pauza-bayon-fq) avvalgi to'liq natijaga qo'shish; qolgan bo'limlarning manifest yozuvi o'zgarmagani tekshiriladi.  python -m s2.pauza_qosh <eski commit>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import json,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from s2.pley import manifest
from s2.tuz import R
N='s2/natija/'; J=lambda p:[json.loads(x) for x in open(p,encoding='utf-8')]; E={(o['mavzu'],o['til']):o for o in J(N+'eski/amaliydan-oldin/pauza-bayon-f.jsonl')}; Q={(o['mavzu'],o['til']):o for o in J(N+'pauza-bayon-fq.jsonl')}; F=[o for o in J(N+'pauza-bayon-f.jsonl') if (o['mavzu'],o['til']) not in Q]
assert set(E)==set(Q) and not any(o['xato'] for o in [*E.values(),*Q.values()])
def eski(k):
    s=subprocess.run(['git','-C',R[:-1],'show',f'{sys.argv[1]}:ovoz/b/{k[0]}-{k[1]}.js'],capture_output=True).stdout.decode('utf-8'); return k,{b['bolim']:b for b in json.loads('['+s[s.index('push(')+5:s.rindex(')')]+']')}
with ThreadPoolExecutor(8) as ex: M=dict(ex.map(eski,Q))
for k,q in Q.items():
    B=manifest(*k); C=[b['bolim'] for b in B if M[k][b['bolim']]!=b]; assert set(C)==set(q['bosh']),(k,C,q['bosh']); e=E[k]; es=set(e['pz']); ys=set(q['pz']); pz=[]
    for b in B:
        for x in b['t']: assert x in(ys if b['bolim'] in C else es),(k,x); pz.append(x)
    assert all(b['bolim'] in C or b['bolim'] in e['bosh'] for b in B); F.append({**q,'pz':pz,'bosh':[b['bolim'] for b in B],'kutilgan':len(pz),'bolim':len(B),'qayta_sinalgan':C})
F.sort(key=lambda o:(o['mavzu'],o['til'])); open(N+'pauza-bayon-f.jsonl','w',encoding='utf-8',newline='\n').write(''.join(json.dumps(o,ensure_ascii=False)+'\n' for o in F)); print('sahifa',len(F),'bo‘lak',sum(o['kutilgan'] for o in F),'bo‘lim',sum(o['bolim'] for o in F),'qayta sinalgan bo‘lim',sum(len(o.get('qayta_sinalgan',[])) for o in F))
