# Commitlarga begona qator tushmaganmi: bayondagi farq bitta qo'shilgan amaliy blokdan, manifestdagi farq faqat shu bo'limdan iborat bo'lishi kerak; qolgan hamma farq to'liq chiqariladi.  python -m s2.commit_toza <eski> <yangi>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import collections,json,re,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
R=ILDIZ; G=lambda *a:subprocess.run(['git','-C',R,'-c','core.quotepath=false',*a],capture_output=True).stdout.decode('utf-8',errors='replace')
def oraliq(a,b):
    """ikki matnning farq qiladigan o'rtasi (umumiy boshi va oxirisiz)"""
    k=0; n=min(len(a),len(b))
    while k<n and a[k]==b[k]: k+=1
    m=0
    while m<n-k and a[-1-m]==b[-1-m]: m+=1
    return a[k:len(a)-m],b[k:len(b)-m],k
x_boshi=lambda x:x[:x.index('.push(')]
def main(e,y):
    F=[x.split('\t') for x in G('diff','--name-status','--no-renames',e,y).splitlines()]; M=[f for s,f in F if s=='M' and not f.startswith('audit/')]
    with ThreadPoolExecutor(6) as ex: T=list(ex.map(lambda f:(f,G('show',f'{e}:{f}'),G('show',f'{y}:{f}')),M))
    K=collections.Counter(); bosh=[]
    for f,a,b in T:
        if re.match(r'(ru-|en-)?mavzu-',f):
            # amaliy savol bloki olib tashlansa va shu bo'limdagi ovoz kalitlarining tartib raqami hisobga olinmasa, sahifa eskisiga aynan teng bo'lishi kerak
            q=b.find('<div class="sub" data-key="amaliy"'); c=b
            if q>=0:
                d=0
                for m in re.finditer(r'<div\b|</div>',b[q:]):
                    d+=1 if m[0]!='</div>' else -1
                    if not d: break
                c=b[:q]+b[q+m.end():].removeprefix('\n')
            rq=lambda t:re.sub(r'(data-ov="b\d\.\d-noaniqlik-)\d+"',r'\1#"',t); x,z,k=oraliq(rq(a),rq(c))
            if q>=0 and not x and not z and b.count('data-key="amaliy"')==1: K['bayon: faqat amaliy blok']+=1
            else: bosh.append((f,q>=0,x[:420],z[:420]))
        elif re.match(r'ovoz/b/\d-\d-\w\w\.js',f):
            A,B=({o['bolim']:o for o in json.loads('['+x[x.index('.push(')+6:x.rindex(')')]+']')} for x in(a,b))
            assert x_boshi(a)==x_boshi(b),f
            K['manifest: '+(','.join(sorted(n for n in {*A,*B} if A.get(n)!=B.get(n))) or 'faqat yozilishi')]+=1
        else: K['boshqa fayl']+=1
    for k,v in sorted(K.items()): print(v,k)
    print('bayonda boshqa farq',len(bosh)); [print('  ',x) for x in bosh]
    return [f for f,_,_ in T if not re.match(r'(ru-|en-)?mavzu-|ovoz/b/',f)]
if __name__=='__main__': print(main(*sys.argv[1:3]))
