# Mavzuning yakuniy nutq matni: tayyor (avtomatik) bo'laklar + yozuvchilar matni. load(t) 1.1 dagi matn.load() bilan bir xil ko'rinishda
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import json,functools
from s2.tek import oqi,ish
LANGS=('uz','ru','en')
@functools.lru_cache(1)
def _av(): return json.load(open('s2/avto.json',encoding='utf-8'))
def load(t,qisman=False):
    if t=='1-1':
        import matn; return matn.load()
    N,x=oqi(t); assert qisman or not x,(t,x); H={(a,b):m for a,b,_,_,m in ish(t)}; hol={(a,b):h for a,b,_,h,_ in ish(t)}; out=[]
    for s in _av()[t]:
        g=[]
        for k,b in enumerate(s['b']):
            m={**H[(s['id'],k)],**N.get((s['id'],k),{})}
            if hol[(s['id'],k)]=='YOZ' and (s['id'],k) not in N:
                if qisman: continue
                raise Exception(f'{t} {s["id"]} {k}: nutq yo‘q')
            g.append({'id':f"{s['id']}-{k}",'loc':b['loc'],'t':m})
        out.append({'id':s['id'],'title':s['sar'],'segs':g})
    return out
