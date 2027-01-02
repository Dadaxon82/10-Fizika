# Loyihadagi hamma MP3 ni to'liq dekodlash va manifestdagi har bir segmentni tekshirish: 0 <= bosh < oxir <= davomiylik, ustma-ust tushmaydi, ichida nutq bor, chekkalari jim (jumla qirqilmagan).
# python -m s2.dekod <nom> [mavzu…]   ISH=jarayonlar soni
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import glob,json,os,re,sys,time,collections
import numpy as np
from concurrent.futures import ProcessPoolExecutor
R=(ILDIZ+'/')
def manifest(f):
    s=open(f,encoding='utf-8').read(); o=[]; d=json.JSONDecoder()
    for m in re.finditer(r'\.push\(|F10_OVOZ\s*=\s*\[',s):
        i=m.end()
        while True:
            while s[i] in ' \n\r\t,': i+=1
            if s[i]!='{': break
            e,i=d.raw_decode(s,i); o.append(e)
    return o
def fayl(a):
    import av
    src,E=a; p=R+src; r={'src':src,'xato':[]}
    try:
        with av.open(p) as c:
            st=c.streams.audio[0]; r.update(sr=st.rate,kanal=st.channels,kodek=st.codec_context.name); x=np.concatenate([f.to_ndarray().mean(axis=0) if f.format.is_planar else f.to_ndarray().reshape(-1,st.channels).mean(axis=1) for f in c.decode(st)]).astype(np.float32)
        if np.abs(x).max()>4: x=x/32768
    except Exception as e: r['xato'].append('dekod: '+repr(e)[:200]); return r
    sr=r['sr']; D=len(x)/sr; r.update(d=round(D,3),bayt=os.path.getsize(p),cho=round(float(np.abs(x).max()),3)); cs=np.concatenate([[0],np.cumsum(x.astype(np.float64)**2)])
    def db(a,b):
        i=max(0,round(a*sr)); j=min(len(x),round(b*sr)); return round(10*np.log10((cs[j]-cs[i])/(j-i)+1e-12),1) if j>i else None
    S=[]
    for e in E:
        if 'fayl' in e and abs(e['fayl']-D)>.06: r['xato'].append(f"davomiylik {D:.2f}, manifestda {e['fayl']}")
        S+=[(a,q,k,e.get('matn',{}).get(k)) for k,(a,q) in e['t'].items()]
    S.sort(key=lambda z:z[:3]); pe=0; G=[]; ol=None; umum=0
    for i,(a,q,k,m) in enumerate(S):
        b=a+q; g={'k':k,'a':round(a,3),'b':round(b,3),'db':db(a,b),'bosh':db(a,a+.03),'oxir':db(b-.04,b)}; G.append(g)
        if not(0<=a<b<=D+.03): r['xato'].append(f'{k}: chegara {a} {b} / {D:.2f}')
        if ol==(a,q): umum+=1     # bir xil matn: bitta yozuvga ikki kalit ishora qiladi
        elif a<pe-.011: r['xato'].append(f'{k}: ustma-ust {a} < {pe:.2f}')
        pe=b; ol=(a,q)
        if g['db'] is None or g['db']<-38: r['xato'].append(f"{k}: ovoz deyarli yo‘q {g['db']} dB")
    r['seg']=G; r['umumiy']=umum; return r
def royxat(TT=None):
    F=collections.OrderedDict(); kal=collections.defaultdict(list)
    for tur,q in(('bayon','ovoz/b/*.js'),('mashq','ovoz/*.js'),('mashq','ovoz/t/*.js'),('mashq','ovoz/q/*.js')):
        for f in sorted(glob.glob(R+q)):
            t=os.path.basename(f)[:-3]
            if TT and not any(t.startswith(x) for x in TT): continue
            for e in manifest(f): F.setdefault(e['src'],(tur,f[len(R):].replace('\\','/'),[]))[2].append(e); [kal[(f,k)].append(e['src']) for k in e['t']]
    return F,{k:v for k,v in kal.items() if len(v)>1}
if __name__=='__main__':
    nom=sys.argv[1]; t0=time.time(); F,tk=royxat(sys.argv[2:]); bor={os.path.relpath(f,R).replace('\\','/') for f in glob.glob(R+'ovoz/**/*.mp3',recursive=True)}
    with ProcessPoolExecutor(int(os.environ.get('ISH','6'))) as ex: Z=list(ex.map(fayl,[(s,v[2]) for s,v in F.items()],chunksize=4))
    for z in Z: z['tur'],z['man']=F[z['src']][:2]
    json.dump(Z,open(f's2/natija/dekod-{nom}.json','w',encoding='utf-8'),ensure_ascii=False);
    for tur in('bayon','mashq'):
        Y=[z for z in Z if z['tur']==tur]; print(tur,'fayl',len(Y),'segment',sum(len(z.get('seg',[])) for z in Y),'daqiqa',round(sum(z.get('d',0) for z in Y)/60),'MB',round(sum(z.get('bayt',0) for z in Y)/1e6,1),'xatoli fayl',sum(bool(z['xato']) for z in Y),{(z.get('kodek'),z.get('sr'),z.get('kanal')) for z in Y},'oxiri baland',sum(g['oxir'] is not None and g['oxir']>-38 for z in Y for g in z.get('seg',[])),'umumiy yozuvli kalit',sum(z.get('umumiy',0) for z in Y),'boshi baland',sum(g['bosh'] is not None and g['bosh']>-38 for z in Y for g in z.get('seg',[])))
    print('takroriy kalit',len(tk),list(tk.items())[:3]);
    if not sys.argv[2:]: print('manifestda yo‘q MP3',sorted(bor-set(F))[:10],'diskda yo‘q',sorted(set(F)-bor)[:10])
    for z in Z:
        for x in z['xato'][:6]: print(z['src'],x)
    print(round(time.time()-t0),'s')
