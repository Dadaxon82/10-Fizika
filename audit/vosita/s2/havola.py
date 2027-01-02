# Mahalliy havolalar va resurslar: mavjudligi, harf registri (GitHub Pages registrga sezgir), #langar, til juftlari; JS/CSS ichidagi yo'llar.  python -m s2.havola
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import os,re,json,sys,collections
from urllib.parse import unquote
from bs4 import BeautifulSoup
from concurrent.futures import ProcessPoolExecutor
from s2.tuz import R,PRE,T
def fayllar():
    F=set()
    for d,D,X in os.walk(R):
        D[:]=[x for x in D if x not in('.git','graphify-out','.claude')]
        for f in X: F.add(os.path.relpath(os.path.join(d,f),R).replace('\\','/'))
    return F
def bir(f):
    so=BeautifulSoup(open(R+f,encoding='utf-8').read(),'lxml'); H=[]
    for e in so.find_all(True):
        for a in('href','src','poster','data-src','xlink:href','content'):
            v=e.get(a)
            if a=='content' and not(e.name=='meta' and str(e.get('property') or e.get('name') or '').startswith(('og:image','og:url','twitter:image'))): continue
            if v is not None: H.append((e.name,a,v,e.get('hreflang') or e.get('lang') or '',re.sub(r'\s+',' ',e.get_text(' ',strip=True))[:40]))
        for v in (e.get('srcset') or '').split(','):
            if v.strip(): H.append((e.name,'srcset',v.strip().split()[0],'',''))
    return f,H,{e['id'] for e in so.find_all(id=True)}|{e['name'] for e in so.find_all('a',attrs={'name':True})},so.html.get('lang')
if __name__=='__main__':
    F=fayllar(); past={x.lower():x for x in F}; P=sorted(f for f in F if f.endswith('.html') and '/' not in f)
    with ProcessPoolExecutor(6) as ex: S={f:(H,I,l) for f,H,I,l in ex.map(bir,P,chunksize=12)}
    C=collections.Counter(); xato=[]; tashqi=collections.Counter(); jon=collections.Counter()
    for f,(H,I,l) in S.items():
        for n,a,v,h,tx in H:
            if v.startswith(('http://','https://','//')): C['tashqi']+=1; tashqi[v]+=1; continue
            if v.startswith(('data:','mailto:','tel:','blob:')): C['boshqa']+=1; continue
            if v.startswith('javascript:'): xato.append((f,n,a,v,'javascript havola')); continue
            C['mahalliy']+=1; q,_,x=v.partition('#'); q=unquote(q.split('?')[0]); C['langar']+=bool(x)
            if q.startswith('/'): xato.append((f,n,a,v,'ildizdan boshlangan yo‘l')); continue
            y=os.path.normpath(q).replace('\\','/') if q else f
            if y=='.': y='index.html'
            if y not in F: xato.append((f,n,a,v,'registr farqi: '+past[y.lower()] if y.lower() in past else 'fayl yo‘q')); continue
            if x and y in S and x not in S[y][1] and unquote(x) not in S[y][1]: xato.append((f,n,a,v,'langar yo‘q'))
    # til juftlari: har sahifadan qolgan ikki tilning aynan shu sahifasiga havola
    tj=0
    for f in P:
        l=next((k for k in('ru','en') if f.startswith(k+'-')),'uz'); a=f[len(PRE[l]):]; h={v.split('#')[0].split('?')[0] for _,x,v,_,_ in S[f][0] if x=='href'}
        if not all((PRE[k]+a) in S for k in PRE): C['uchligi yo‘q sahifa']+=1; xato.append((f,'','','','uch tilda juftligi yo‘q')); continue
        for k in PRE:
            if k!=l:
                if PRE[k]+a in h: tj+=1
                else: xato.append((f,'a','href',PRE[k]+a,'til havolasi yo‘q'))
        if not (S[f][2] or '').startswith(l): xato.append((f,'html','lang',S[f][2],'til belgisi noto‘g‘ri'))
    # JS va CSS ichidagi yo'llar
    for f in sorted(F):
        if re.search(r'\.(js|css)$',f) and not f.startswith(('audit/',)):
            s=open(R+f,encoding='utf-8').read()
            if f.endswith('.css'):
                for v in re.findall(r'url\(\s*["\']?([^"\')]+)',s):
                    if v.startswith(('data:','http','#')): continue
                    C['css yo‘l']+=1; y=os.path.normpath(os.path.join(os.path.dirname(f),v.split('?')[0].split('#')[0])).replace('\\','/')
                    if y not in F: xato.append((f,'css','url',v,'fayl yo‘q'))
            else:
                for v in set(re.findall(r'["\'`]((?:img|ovoz|js|css|fonts|tex|3d|model|data)/[\w./-]+\.(?:webp|png|jpg|jpeg|svg|mp3|js|css|json|glb|hdr|woff2|bin))["\'`]',s)):
                    C['js yo‘l']+=1
                    if v not in F: xato.append((f,'js','satr',v,'fayl yo‘q'))
    ishl={y for H,_,_ in S.values() for _,_,v,_,_ in H for y in [os.path.normpath(unquote(v.split('#')[0].split('?')[0])).replace('\\','/')] if y in F}
    print('html',len(P),dict(C),'til havolasi',tj,'xato',len(xato)); print(collections.Counter(x[4].split(':')[0] for x in xato)); [print('  ',x) for x in xato[:20]]
    print('tashqi manzil xil',len(tashqi)); print('html havola qilinmagan',[f for f in P if f not in ishl][:10])
    json.dump(dict(son=dict(C),til=tj,xato=xato,tashqi=dict(tashqi)),open('s2/natija/havola.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
