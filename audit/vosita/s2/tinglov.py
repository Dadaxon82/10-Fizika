# Yangi ovozlarning HAMMA bo'lagini nutqni tanish dasturi bilan matnga solishtirish (faster-whisper tiny, mahalliy). Odam tinglashi EMAS.
#   python -m s2.tinglov royxat              -> s2/tinglov-b.json (bayon), s2/tinglov-q.json (mashq, masala, tajriba uchun qayta yozilganlar)
#   python -m s2.zich s2/tinglov-b.json ru 0/4 tb     (har til uchun 0/4…3/4)
#   python -m s2.tinglov tahlil <tb|tq> [til…]
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import json,re,sys,os,glob,collections,unicodedata
from s2.ovoz_farq import T
from s2.dekod import manifest as yukla
from s2.qyig import UM,QO
R=(ILDIZ+'/')
def royxat(faqat_q=False):
    B=[];M={}
    for t in([] if faqat_q else T):
        for l in('uz','ru','en'):
            for e in yukla(R+f'ovoz/b/{t}-{l}.js'):
                s=e['src'] if e['src'].startswith('ovoz') else e['fayl']
                for k,(a,d) in e['t'].items(): B.append({'src':s,'a':a,'d':d,'l':l,'k':k}); M[s+'|'+k]=[t,l,e['matn'][k]]
    if B: json.dump(B,open('s2/tinglov-b.json','w',encoding='utf-8'),ensure_ascii=False); json.dump(M,open('s2/tinglov-b-matn.json','w',encoding='utf-8'),ensure_ascii=False); print('bayon',len(B),round(sum(b['d'] for b in B)/60),'daq')
    H={(o[0],o[1],o[2]):o[4] for o in json.load(open('s2/nq_hammasi.json',encoding='utf-8'))}; B=[];M={};yoq=0;kor=set()
    for f in sorted(glob.glob(R+'ovoz/q/*.js')):
        m=re.match(r'(.+)-(uz|ru|en)\.js$',os.path.basename(f)); t,l=m.groups()
        for e in yukla(f):
            s=e.get('src') or f'ovoz/q/{t}-{l}.mp3'; s=s if s.startswith('ovoz') else f'ovoz/q/{t}-{l}.mp3'
            for k,(a,d) in e['t'].items():
                x=H.get((t,k,l))
                if x is None:
                    x=QO.get(l,{}).get(k) or UM[l][1]                 # umumiy yordam gapi: bitta yozuv, ko'p kalit
                    if (s,a) in kor: continue
                    kor.add((s,a)); yoq+=1
                B.append({'src':s,'a':a,'d':d,'l':l,'k':k}); M[s+'|'+k]=[t,l,x]
    json.dump(B,open('s2/tinglov-q.json','w',encoding='utf-8'),ensure_ascii=False); json.dump(M,open('s2/tinglov-q-matn.json','w',encoding='utf-8'),ensure_ascii=False); print('q',len(B),round(sum(b['d'] for b in B)/60),'daq; umumiy gap',yoq)
def oddiy(x,l):
    x=unicodedata.normalize('NFC',x.lower()).replace('ё','е'); x=re.sub(r"[‘’'`ʻʼ´]",'',x)
    if l=='uz':
        x=''.join(KIR.get(c,c) for c in x); x=unicodedata.normalize('NFD',x); x=''.join(c for c in x if not unicodedata.combining(c)).replace('ı','i').replace('ə','a')
        for a,b in(('sh','s'),('ch','c'),('gʻ','g'),('q','k'),('x','h'),('w','v'),('j','c'),('y','i')): x=x.replace(a,b)
    return re.findall(r'[^\W\d_]+',x)
KIR=dict(zip('абвгдежзийклмнопрстуфхцчшщъыьэюяқғҳўәөүңһі',['a','b','v','g','d','e','j','z','i','y','k','l','m','n','o','p','r','s','t','u','f','x','c','ch','sh','sh','','i','','e','yu','ya','q','g','h','o','a','o','u','n','h','i']))
def gr(w):
    z=' '.join(w); return collections.Counter(z[i:i+3] for i in range(len(z)-2))
def osh(a,b):                                            # uch harfli bo'laklar bo'yicha o'xshashlik (Dice)
    n=sum(a.values())+sum(b.values()); return 2*sum((a&b).values())/n if n else 0.
def ulush(t,h):                                          # matndagi mazmunli so'zlarning topilgan ulushi
    import difflib
    t=[w for w in t if len(w)>3]; H=set(h)
    return (sum(w in H or bool(difflib.get_close_matches(w,H,1,.74)) for w in t)/len(t)) if t else None
def tahlil(nom,LL):
    M=json.load(open('s2/tinglov-'+{'tb':'b','tq':'q','tt':'t','sinov':'b'}[nom]+'-matn.json',encoding='utf-8')); Z={}
    for l in LL:
        H={}
        for f in sorted(glob.glob(f's2/tr/zich/{nom}-{l}-*.json')): H.update(json.load(open(f,encoding='utf-8')))
        H={k:h for k,h in H.items() if k in M}      # keyin almashtirilgan yozuvlar hisobga olinmaydi
        G=collections.defaultdict(list)
        for k in H: G[M[k][0]].append(k)
        B=[];bosh=0
        for t,K in G.items():
            X={k:oddiy(M[k][2],l) for k in K}; GX={k:gr(w) for k,w in X.items()}; kb={}                       # bir xil matnlar bitta hisob
            for k in K: kb.setdefault(' '.join(X[k]),k)
            for k in K:
                h=oddiy(H[k],l); g=gr(h); o=osh(GX[k],g); eng=max(((osh(GX[j],g),j) for m,j in kb.items() if m!=' '.join(X[k])),default=(0,None)); n=len(' '.join(X[k])); B.append([k,t,round(o,3),round(eng[0],3),eng[1],None if l=='uz' else ulush(X[k],h),n,H[k]])
        B.sort(key=lambda b:b[2]); q=[b for b in B if b[6]>=12]; u=[b[5] for b in B if b[5] is not None]
        sh=[b for b in q if b[3]>b[2]-.02 or b[2]<{'uz':.18,'ru':.35,'en':.35}[l]]
        print(l,'bo‘lak',len(B),'| o‘z matni birinchi:',sum(b[2]>b[3] for b in q),'/',len(q),'(12 harfdan uzun)',f"{sum(b[2]>b[3] for b in B)}/{len(B)} (hammasi)",'| o‘rtacha o‘xshashlik',round(sum(b[2] for b in B)/max(1,len(B)),3),'| so‘z ulushi',round(sum(u)/len(u),3) if u else 'N/A','| bo‘sh',sum(not b[7] for b in B),'| ko‘rib chiqiladigan',len(sh)); Z[l]={'B':B,'shubha':[b[0] for b in sh]}
    json.dump(Z,open(f's2/natija/tinglov-{nom}.json','w',encoding='utf-8'),ensure_ascii=False); return Z
def qayta(nom,LL):
    """shubhali bo'laklarni yakka-yakka, kengroq qidiruv bilan qayta eshittirish (zich usulda model ba'zan bir bo'g'inni takrorlab qoladi): s2/tr/zich/<nom>-<til>-q.json"""
    import numpy as np
    from s2.trans import dek
    from s2.gpu import model
    r={'tb':'b','tq':'q','tt':'t'}[nom]; J=json.load(open(f's2/tinglov-{r}.json',encoding='utf-8')); M=json.load(open(f's2/tinglov-{r}-matn.json',encoding='utf-8')); Z=json.load(open(f's2/natija/tinglov-{nom}.json',encoding='utf-8')); m=model(int(os.environ.get('IP','4')))
    for l in LL:
        # TOR=1: faqat o'z matni 1-o'rinda chiqmagan, 12+ harfli bo'laklar
        past={'uz':.3,'ru':.55,'en':.6}[l]; K={b[0] for b in Z[l]['B'] if (b[2]<=b[3] and b[6]>=12 if os.environ.get('TOR') else b[2]<=b[3] or b[2]<past or len(b[7])>2.2*len(M[b[0]][2])+40)}; f=f's2/tr/zich/{nom}-{l}-q.json'; O=json.load(open(f,encoding='utf-8')) if os.path.exists(f) else {}; buf={}; n=0
        for o in sorted(J,key=lambda o:(o['src'],o['a'])):
            k=o['src']+'|'+o['k']
            if o['l']!=l or k not in K or k in O: continue
            if o['src'] not in buf: buf={o['src']:dek(R+o['src'])}
            x=buf[o['src']][int(o['a']*16000):int((o['a']+o['d'])*16000)]; x=np.concatenate([np.zeros(4800,np.float32),x,np.zeros(4800,np.float32)]); g,_=m.transcribe(x,language=l,beam_size=5,condition_on_previous_text=False,temperature=[0,.2,.4],without_timestamps=True); O[k]=' '.join(y.text.strip() for y in g); n+=1
        json.dump(O,open(f,'w',encoding='utf-8'),ensure_ascii=False); print(l,'yakka qayta eshitildi',n,'/',len(K))
if __name__=='__main__':
    if sys.argv[1]=='qayta': qayta(sys.argv[2],sys.argv[3:] or ['uz','ru','en'])
    if sys.argv[1]=='tahlil':
        M=json.load(open('s2/tinglov-'+{'tb':'b','tq':'q','tt':'t','sinov':'b'}[sys.argv[2]]+'-matn.json',encoding='utf-8')); N=int(os.environ.get('N','25'))
        for l,z in tahlil(sys.argv[2],sys.argv[3:] or ['uz','ru','en']).items():
            for b in [b for b in z['B'] if b[0] in set(z['shubha'])][:N]: print('  ',l,b[0].replace('ovoz/b/','').replace('.mp3',''),b[2],b[3],'| matn:',M[b[0]][2][:110],'| eshitildi:',b[7][:110])
    elif sys.argv[1]=='royxat': royxat('q' in sys.argv[2:])
