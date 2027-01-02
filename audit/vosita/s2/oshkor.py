# So'ralgan kattalikni sahna asbobi yoki surgichi boshlang'ich holatda ko'rsatib qo'ygan masalalar.  python -m s2.oshkor <sahna natijasi nomi>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re,json,sys
from s2.ovoz_farq import yukla,T,R
G={}
def g(n,**u):
    for k,v in u.items(): G[k]=(n,v)
for n,u in {'p':{'kPa':1e3,'Pa':1,'MPa':1e6,'GPa':1e9},'T':{'K':1},'tC':{'°C':1},'V':{'l':1e-3,'ml':1e-6,'m³':1,'cm³':1e-6},'L':{'mm':1e-3,'cm':1e-2,'m':1,'km':1e3,'μm':1e-6,'nm':1e-9},'t':{'s':1,'ms':1e-3,'min':60,'soat':3600},'m':{'g':1e-3,'kg':1,'t':1e3,'mg':1e-6},'U':{'V':1,'kV':1e3,'mV':1e-3},'I':{'A':1,'mA':1e-3},'nu':{'Hz':1,'kHz':1e3},'F':{'N':1,'kN':1e3,'mN':1e-3,'μN':1e-6},'E':{'kV/m':1e3,'V/m':1},'C':{'μF':1e-6,'nF':1e-9,'pF':1e-12},'R':{'Ω':1,'kΩ':1e3,'mΩ':1e-3},'q':{'nC':1e-9,'μC':1e-6},'M':{'N·m':1},'al':{'°':1},'v':{'m/s':1,'cm/s':1e-2,'km/soat':1/3.6,'km/h':1/3.6},'M2':{'g/mol':1}}.items():
    for k,v in u.items(): G[k]=(n,v)
def f(nom):
    Y={o['id']:o.get('yoz0',o.get('yoz',[])) for o in map(json.loads,open(f's2/natija/sahna-{nom}.jsonl',encoding='utf-8'))}; out=[]
    for t in T:
        if t=='1-1': continue
        N={r['id']:r for r in json.load(open(f'fiz/natija/{t}.json',encoding='utf-8')) if r['tur']=='masala' or r['sahifa'] in('mashq','masala')}
        for pg in('mashq','masala'):
            for p in yukla(f'{R}js/p-{t}-{pg}.js'):
                k=p['id'].split('_')[-1]; k=re.sub(r'^\d+','',k); r=N.get(k) or N.get(p['id'])
                if not r: print('natija yo‘q',p['id']); continue
                u=p['m']['top']['u'];
                if u not in G: continue
                n,z=G[u]; jav=r['kutilgan']*z; H=[]
                for x in Y.get(p['id'],[]):
                    m=re.fullmatch(r'(?:y = )?(−?[\d]+(?:,(\d+))?) (\S+)',x)
                    if m and m[3] in G and G[m[3]][0]==n and abs(float(m[1].replace(',','.').replace('−','-'))*G[m[3]][1]-abs(jav))<=.51*10**-len(m[2] or '')*G[m[3]][1]: H.append('asbob '+x)
                for b in p['sahna'].get('boshq',[]):
                    v=p['sahna']['q'].get('a' if b['k']=='ab' else b['k'])
                    if b['u'] in G and G[b['u']][0]==n and v is not None and abs(v*G[b['u']][1]-abs(jav))<=.006*abs(jav): H.append(f"surgich {b['k']}={v} {b['u']}")
                if H: out.append((p['id'],p['sahna']['t'],p['m']['top']['s'],r['kutilgan'],u,H,{'yopiq':p['sahna']['q'].get('yopiq'),'mYop':p['sahna']['q'].get('mYop')},[b['k'] for b in p['sahna'].get('boshq',[])]))
    return out
if __name__=='__main__':
    O=f(sys.argv[1]); print(len(O)); print(*O,sep='\n')
