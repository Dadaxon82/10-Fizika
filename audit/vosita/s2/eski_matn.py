# Eski (ovoz/t va 1.1 ning to'rtta fayli) yozuvlar ro'yxati va ularning sahifadagi hozirgi matni: s2/tinglov-t.json, s2/tinglov-t-matn.json.  python -m s2.eski_matn
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import json,os,re,collections
from s2.ovoz_farq import T,matnlar
from s2.dekod import manifest
R=(ILDIZ+'/'); LL=('uz','ru','en'); ST=r'"(?:[^"\\]|\\.)*"'
def js(x):                                                 # JS satridagi \xHH va \u{…} belgilarini JSON ko'rinishiga keltirish
    x=re.sub(r'\\x([0-9A-Fa-f]{2})',r'\\u00\1',x); return json.loads(re.sub(r'\\u\{([0-9A-Fa-f]+)\}',lambda m:json.dumps(chr(int(m[1],16)))[1:-1],x))
def uch(a): return dict(zip(LL,map(js,a)))
def matn11():
    O={}; X=json.load(open('s2/matn11-xom.json',encoding='utf-8'))
    for k,p in X.items():
        if k=='lab': continue
        for i,s in enumerate(p['shart']): O[f'{k}-{i}']=s[0]
        for i,y in enumerate(p['yor']): O[f'{k}-y{i}']=y
    s=open(R+'js/masala.js',encoding='utf-8').read()
    for m in re.finditer(rf'\b(\w+):\w+\(({ST}),({ST}),({ST})\)',s): O.setdefault('x-'+m[1],uch(m.groups()[1:]))
    l=open(R+'js/lab.js',encoding='utf-8').read(); i=l.index(',tf=[')+4; d=0; j=i
    while True:                                              # massiv oxiri (satr ichidagi qavslar hisobga olinmaydi)
        c=l[j]
        if c=='"': j=re.compile(ST).match(l,j).end(); continue
        d+=(c=='[')-(c==']'); j+=1
        if not d: break
    for a,q in enumerate(re.split(r'\{n:\w+\(',l[i:j])[1:]):
        for b,m in enumerate(re.finditer(rf'\[\w+\(({ST}),({ST}),({ST})\)',q)): O[f'lab-{a}-{b}']=uch(m.groups())
    return O
def main():
    L=[]; M={}; C=collections.Counter(); yoq=[]
    for t in T:
        MT=matn11() if t=='1-1' else matnlar(R,t)
        for l in LL:
            q=set(); f=R+f'ovoz/q/{t}-{l}.js'
            if os.path.exists(f):
                for e in manifest(f): q|=set(e['t'])
            for e in manifest(R+(f'ovoz/{l}.js' if t=='1-1' else f'ovoz/t/{t}-{l}.js')):
                for k,(a,d) in e['t'].items():
                    if k in q: C[l,'q']+=1; continue
                    x=(MT.get(k) or {}).get(l)
                    if not x: yoq.append((t,l,k)); continue
                    L.append({'src':e['src'],'a':a,'d':d,'l':l,'k':k}); M[e['src']+'|'+k]=[t,l,re.sub(r'<[^>]+>','',x)]; C[l,'matnli']+=1
    U=matn11(); n=0                                          # 1.2–8.4 uchun umumiy xabarlar
    for l in LL:
        q={k for e in manifest(R+f'ovoz/q/x-{l}.js') for k in e['t']}
        for e in manifest(R+f'ovoz/t/x-{l}.js'):
            for k,(a,d) in e['t'].items():
                if k in q: C[l,'q']+=1; continue
                x=(U.get(k) or {}).get(l)
                if not x: yoq.append(('x',l,k)); continue
                L.append({'src':e['src'],'a':a,'d':d,'l':l,'k':k}); M[e['src']+'|'+k]=['x',l,re.sub(r'<[^>]+>','',x)]; n+=1
    print('umumiy xabar',n)
    json.dump(L,open('s2/tinglov-t.json','w',encoding='utf-8'),ensure_ascii=False); json.dump(M,open('s2/tinglov-t-matn.json','w',encoding='utf-8'),ensure_ascii=False)
    print(len(L),'bo‘lak',round(sum(o['d'] for o in L)/60),'daq',dict(C),'matni topilmadi',len(yoq),yoq[:20])
if __name__=='__main__': main()
