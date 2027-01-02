# Bayon, tarjimon va qo'shimcha ovozlarni sahifalarga ulash (takror yurgizsa ham bir xil natija).
#   python -m s2.ulash mavzu 1-2 1-3 …   — dars sahifalari: data-ov, css/bayon.css, ovoz/b/{t}-{l}.js, js/bayon.js
#   python -m s2.ulash til               — til-{l}.js ulangan hamma RU/EN sahifaga js/til.js
#   python -m s2.ulash q 1-2 …           — mashq/masala/lab sahifalariga ovoz/q
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re,sys,os,glob,json
from bs4 import BeautifulSoup
from s2.tuz import R,PRE,T
from s2.nut import load,LANGS
from s2.bolak import resolve
def oqi(f): return open(R+f,encoding='utf-8',newline='').read()
def yoz(f,s,eski):
    if s!=eski: open(R+f,'w',encoding='utf-8',newline='').write(s); return 1
    return 0
def bir(raw,a,b,f):
    if b in raw: return raw
    assert raw.count(a)==1,(f,raw.count(a),a); return raw.replace(a,b)
def mavzu(t,l):
    f=f'{PRE[l]}mavzu-{t}.html'; eski=oqi(f); raw=re.sub(r' data-ov="[^"]*"','',eski); nl='\r\n' if '\r\n' in raw else '\n'; mv=t.replace('-','.')
    so=BeautifulSoup(raw,'html.parser'); off=[0]
    for x in raw.split('\n'): off.append(off[-1]+len(x)+1)
    ins={}; K=[]
    for s in load(t):
        for g in s['segs']:
            K.append(f"b{mv}-{g['id']}")
            for loc in g['loc']:
                e=resolve(so,loc); p=off[e.sourceline-1]+e.sourcepos; assert raw[p]=='<' and re.match(r'<'+e.name+r'[\s>]',raw[p:p+14]),(f,loc,raw[p:p+30]); assert p+1+len(e.name) not in ins,(f,loc); ins[p+1+len(e.name)]=f' data-ov="{K[-1]}"'
    for p in sorted(ins,reverse=True): raw=raw[:p]+ins[p]+raw[p:]
    a='<link rel="stylesheet" href="css/f10.css">'; raw=bir(raw,a,a+nl+'<link rel="stylesheet" href="css/bayon.css">',f)
    a='<script src="js/f10.js"></script>'; raw=bir(raw,a,a+nl+f'<script src="ovoz/b/{t}-{l}.js"></script>'+nl+'<script src="js/bayon.js"></script>',f)
    s=open(R+f'ovoz/b/{t}-{l}.js',encoding='utf-8').read(); M=json.loads('['+s[s.index('push(')+5:s.rindex(')')]+']'); mk=[k for e in M for k in e['t']]
    assert mk==K and len(set(K))==len(K),(f,'manifest va belgilar mos emas'); assert set(re.findall(r'data-ov="([^"]+)"',raw))==set(K); assert all(os.path.exists(R+e['src']) for e in M)
    q=re.sub(r' data-ov="[^"]*"','',raw); toza=re.sub(r' data-ov="[^"]*"','',eski)
    for z in (nl+'<link rel="stylesheet" href="css/bayon.css">',nl+f'<script src="ovoz/b/{t}-{l}.js"></script>'+nl+'<script src="js/bayon.js"></script>'): q=q.replace(z,''); toza=toza.replace(z,'')
    assert q==toza,f; return yoz(f,raw,eski),len(ins),len(K)
def til():
    n=0
    for f in sorted(os.listdir(R)):
        m=re.match(r'(ru|en)-.*\.html$',f)
        if not m: continue
        eski=oqi(f); a=f'<script src="js/til-{m[1]}.js"></script>'
        if a in eski: n+=yoz(f,bir(eski,a,a+'<script src="js/til.js"></script>',f),eski)
    print('js/til.js qo‘shildi',n)
def q(TT):
    n=0
    for l in LANGS:
        umk=set(json.loads((s:=open(R+f'ovoz/q/x-{l}.js',encoding='utf-8').read())[s.index('push(')+5:s.rindex(')')])['t'])
        for t in TT:
            p=R+f'ovoz/q/{t}-{l}.js'; K=set(json.loads((s:=open(p,encoding='utf-8').read())[s.index('push(')+5:s.rindex(')')])['t']) if os.path.exists(p) else set()
            for pg in('mashq','masala','lab'):
                f=f'{PRE[l]}{pg}-{t}.html'; eski=raw=oqi(f); pfx='lab'+t.replace('-','.')+'-' if pg=='lab' else f"T{t.replace('-','_')}{'M' if pg=='mashq' else 'P'}"
                mos=lambda S: any(k.startswith(pfx) or k.startswith('x-'+pfx) or (k=='x-bol_kop' and pg!='lab') for k in S); H=([f'ovoz/q/x-{l}.js'] if mos(umk) else [])+([f'ovoz/q/{t}-{l}.js'] if mos(K) else [])
                raw=re.sub(r'<script src="ovoz/q/[^"]+"></script>\r?\n?','',raw); nl='\r\n' if '\r\n' in raw else '\n'; a=f'<script src="ovoz/t/{"x-"+l if pg!="lab" else t+"-"+l}.js"></script>'; assert raw.count(a)==1,(f,a)
                if H: raw=raw.replace(a,''.join(f'<script src="{h}"></script>'+nl for h in H)+a)
                n+=yoz(f,raw,eski)
        # 1.1: umumiy skript xabarlaridan qayta yozilganlari (kaliti ovoz/{l}.js da ham bor bo'lsa)
        o=set(re.findall(r'"([\w.-]+)":\[',oqi(f'ovoz/{l}.js')))&umk
        for pg in('mashq','masala'):
            f=f'{PRE[l]}{pg}-1-1.html'; eski=oqi(f); raw=re.sub(r'<script src="ovoz/q/[^"]+"></script>\r?\n?','',eski); a=f'<script src="ovoz/{l}.js"></script>'; assert raw.count(a)==1,f
            if o: raw=raw.replace(a,f'<script src="ovoz/q/x-{l}.js"></script>'+a)
            n+=yoz(f,raw,eski)
        if o: print('1.1',l,sorted(o))
    print('ovoz/q ulandi/yangilandi',n)
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='til': til()
    elif a[0]=='q': q(a[1:] or [t for t in T if t!='1-1'])
    else:
        C=[0,0,0]
        for t in a[1:]:
            for l in LANGS: r=mavzu(t,l); C=[x+y for x,y in zip(C,r)]
        print('sahifa yangilandi',C[0],'belgi',C[1],'kalit',C[2])
