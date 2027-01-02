# 3D sahna ochilganda asboblar ko'rsatgan sonlar masala shartidagi (yoki javobdagi) sonlarga zid emasmi.
# Brauzer kerak emas: sahna sinovining natijasi (yoz0) va masala ma'lumotidan hisoblaydi.  python -m s2.sahna_shart <sahna natijasi nomi, masalan f-uz>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import json,re,sys
from s2.oshkor import G
from s2.ovoz_farq import yukla,T,R
U2={'мм²':('S',1e-6)}
def son(x): return float(x.replace('\u2212','-').replace('−','-').replace(' ','').replace('\u00a0','').replace(',','.'))
RX=re.compile(r'([−-]?\d[\d  ]*(?:,\d+)?)\s*(km/soat|km/h|m/s|cm/s|kPa|MPa|GPa|Pa|kN|mN|μN|N·m|N|kV/m|V/m|kV|mV|V|mA|A|kΩ|mΩ|Ω|kHz|Hz|μF|nF|pF|nC|μC|g/mol|kg|mg|g|t|km|cm|mm|μm|nm|m³|cm³|ml|l|m|ms|s|min|soat|K|°C|°)(?![A-Za-z²³/·^])')
def qiym(x):
    o=[]
    for a,u in RX.findall(x):
        if u in G: n,z=G[u]; o.append((n,son(a)*z,len(a.split(',')[1]) if ',' in a else 0,z,a.strip()+' '+u))
    return o
def f(nom):
    Y={o['id']:o for o in map(json.loads,open(f's2/natija/sahna-{nom}.jsonl',encoding='utf-8')) if o.get('id') not in('SUDRASH','VAQT','KONSOL')}; out=[]; n=0
    for t in T:
        if t=='1-1': continue
        N={r['id']:r for r in json.load(open(f'fiz/natija/{t}.json',encoding='utf-8')) if r['tur']=='masala' or r['sahifa'] in('mashq','masala')}
        for pg in('mashq','masala'):
            for p in yukla(f'{R}js/p-{t}-{pg}.js'):
                o=Y.get(p['id']);
                if not o: print('natija yo‘q',p['id']); continue
                n+=1; M=p['m']; B=[]; mt=' '.join(s[0]['uz'] for s in p['shart'])
                B+=qiym(mt)
                for b in M['ber']:
                    if b['u'] in G: k,z=G[b['u']]; B.append((k,b['v']*z,3,z,f"{b['s']}={b['v']} {b['u']}"))
                r=N.get(re.sub(r'^\d+','',p['id'].split('_')[-1])) or N.get(p['id']);
                if r and M['top']['u'] in G: k,z=G[M['top']['u']]; B.append((k,r['kutilgan']*z,3,z,f"JAVOB {M['top']['s']}={r['kutilgan']:.4g} {M['top']['u']}"))
                X=[]
                for x in o['yoz0']:
                    for k,v,d,z,a in qiym(x):
                        if v==0 or k=='t': continue
                        S=[b for b in B if b[0]==k or {b[0],k}=={'T','tC'}]
                        if not S: continue
                        if any(abs(abs(v)-abs(b[1] if b[0]==k else b[1]+(273.15 if k=='T' else -273.15)))<=max(.51*10**-d*z,.006*abs(v)) for b in S): continue
                        X.append((x,[b[4] for b in S]))
                if X: out.append((p['id'],p['sahna']['t'],X,p['sahna']['q'],mt))
    print('karta',n,'zid nomzod',len(out)); return out
if __name__=='__main__':
    for o in f(sys.argv[1]): print(o[0],o[1],'|',' ; '.join(f"{a} ↔ {', '.join(dict.fromkeys(b))}" for a,b in o[2]),'|',json.dumps(o[3],ensure_ascii=False),'|',o[4][:260])
