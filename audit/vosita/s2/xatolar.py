# Yakuniy sinovlardagi konsol xatolari, muvaffaqiyatsiz so'rovlar va media xatolarini alohida sanash.  python -m s2.xatolar <nom>  -> s2/natija/xatolar-<nom>.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import glob,json,os,re,sys,collections
def yassi(x):
    if isinstance(x,str): yield x
    elif isinstance(x,dict):
        for v in x.values(): yield from yassi(v)
    elif isinstance(x,(list,tuple)):
        if x and all(isinstance(y,(str,int,float)) for y in x) and any(isinstance(y,str) for y in x) and len(x)<=4 and not all(isinstance(y,str) for y in x): yield ' '.join(map(str,x))
        else:
            for v in x: yield from yassi(v)
def tur(s):
    if 'ERR_ABORTED' in s: return 'bekor qilingan so‘rov (sahifadan chiqishda, xato emas)'
    if re.search(r'MEDIA|media|NotSupportedError|audio',s) and not re.search(r'\.js',s): return 'media xatosi'
    if re.search(r'net::|ERR_|Failed to load|HTTP [45]\d\d|40[34]|requestfailed',s): return 'muvaffaqiyatsiz so‘rov'
    return 'konsol / JS xatosi'
def yozuv(k,o):
    """(nechta sahifa ochildi, konsol va sahifa xatolari); tugma sinovlarida konsol yozuvi alohida maydonda turadi"""
    if k=='tasodif': return 1,[y for x in o['xato'] if x[0]=='konsol' for y in x[1]]
    if k=='erta-bosish': return len(o['R']),[y for r in o['R'].values() if len(r)>3 for y in r[3]]
    if k in('ikki-bosish','chekka-ovoz','chekka-bayon'): return 1,(o['R'].get('konsol') or [1,[]])[1]
    return 1,o.get('log') if 'log' in o else o.get('xato') if o.get('id')=='KONSOL' else []
def main(n):
    P={'kor':f'kor-{n}.jsonl','bosh':f'bosh-{n}.jsonl','til':f'til-{n}.jsonl','tilotish':f'tilotish-{n}.jsonl','masq-mashq':f'masq-mashq-{n}.jsonl','masq-masala':f'masq-masala-{n}.jsonl','lab':f'lab-{n}.jsonl','sahna':f'sahna-{n}-??.jsonl','pley':f'pley-{n}.jsonl','segm':f'segm-{n}.jsonl','qov':f'qov-{n}.jsonl','qtugma':f'qtugma-{n}.jsonl','pauza':f'pauza-*-{n}.jsonl','webglsiz':f'webglsiz-{n}.jsonl','surgich':f'surgich-{n}.jsonl','demo1x':f'demo1x-{n}.jsonl','ichma':f'ichma-{n}.jsonl','dars-mavzu':f'dars-mavzu-{n}-?.json','dars-mashq':f'dars-mashq-{n}-?.json','qayta2':f'qayta2-{n}*-*.jsonl','qatoroq':'qatoroq-q*-[123].jsonl','blok':'blok-q*.jsonl','umum':f'umum-{n}.json','asbob':f'asbob-{n}.jsonl','kamera':f'kamera-sub-{n}*.jsonl','harakat-yonalishi':f'yonalish-{n}.jsonl','tasodif':f'tasodif-{n}.jsonl','ikki-bosish':f'ikki-bosish-{n}.jsonl','erta-bosish':f'erta-bosish-{n}.jsonl','chekka-ovoz':f'chekka-ovoz-{n}.jsonl','chekka-bayon':f'chekka-bayon-{n}.jsonl'}
    O={}; J=collections.Counter(); M=collections.defaultdict(list); oc=0
    for k,p in P.items():
        C=collections.Counter(); z=0; F=sorted(glob.glob('s2/natija/'+p))
        for f in F:
            if f.endswith('.jsonl'): Q=[json.loads(x) for x in open(f,encoding='utf-8')]
            else:
                d=json.load(open(f,encoding='utf-8')); Q=d['Z'] if isinstance(d,dict) and 'Z' in d else d if isinstance(d,list) else list(d.values()) if isinstance(d,dict) else []
            for o in Q:
                if not isinstance(o,dict): continue
                if o.get('id') in('SUDRASH','VAQT'): continue
                dz,lg=yozuv(k,o); z+=dz
                for s in yassi(lg):
                    t=tur(s); C[t]+=1
                    if 'bekor' not in t and len(M[k])<6: M[k].append(s[:180])
        O[k]=dict(fayl=[os.path.basename(f) for f in F],ochilgan=z,**C); oc+=z; J+=C
    o=dict(sinovlar=O,jami_ochilish=oc,jami=dict(J),namuna=dict(M)); json.dump(o,open(f's2/natija/xatolar-{n}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); return o
if __name__=='__main__':
    o=main(sys.argv[1])
    for k,v in o['sinovlar'].items(): print(k,{a:b for a,b in v.items() if a!='fayl'},len(v['fayl']))
    print('JAMI',o['jami_ochilish'],o['jami']); print(json.dumps(o['namuna'],ensure_ascii=False)[:1500])
