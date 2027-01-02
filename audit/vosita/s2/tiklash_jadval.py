# tiklash-<til>.json jadvali.  python -m s2.tiklash_jadval <til> [eng kam ustunlik]
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import json,sys,collections
b=lambda q: q[3]+.3*abs(q[0]-q[1])
def tur(a):
    if '→' in a: return 'birlik'
    if 'xom' in a: return 'xom'
    if 'nomma' in a: return 'nomma-nom'
    return 'tushgan'
if __name__=='__main__':
    l=sys.argv[1]; ch=float(sys.argv[2]) if len(sys.argv)>2 else .05; O=json.load(open(f's2/natija/tiklash-{l}.json',encoding='utf-8')); G=collections.defaultdict(list)
    for m,o in O.items():
        if not o['var']: continue
        a,q=o['var'][0]; f=b(o['toliq'])-b(q); G['—' if f<ch else '+'.join(sorted({tur(x) for x in a.split(' + ')}))].append((f,m,a,q,o))
    for t,v in G.items():
        print('=====',t,len(v),'yozuv',sum(len(x[4]['kalit']) for x in v))
        for f,m,a,q,o in sorted(v,key=lambda x:-x[0]):
            T=o['toliq']
            if t=='—' and not(T[3]>=.4 or T[4]>=.1): continue
            print(f"  {m[:64]:64} ×{len(o['kalit'])} [{a}] d {q[3]} {q[0]}/{q[1]} | to‘liq d {T[3]} /{T[1]} | keyingi {o['var'][1][0] if len(o['var'])>1 else ''} {o['var'][1][1][3] if len(o['var'])>1 else ''}")
