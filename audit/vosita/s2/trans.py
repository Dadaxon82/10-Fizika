# Hamma ovozni avtomatik matnga o'girish (faster-whisper tiny, mahalliy). Ketma-ket bo'laklar 30 s gacha guruhlanadi, so'zlar vaqti bo'yicha bo'lakka taqsimlanadi. Tinglash o'rnini BOSMAYDI.
# python -m s2.trans <bayon|mashq> <i/n> [CHEGARA s]   natija: s2/tr/<tur>/<fayl>.json (borlari o'tkazib yuboriladi)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import sys,json,os,glob,time,re,av,numpy as np
os.environ['HF_HUB_OFFLINE']='1'
R=(ILDIZ+'/')
def dek(f):
    c=av.open(f); rs=av.AudioResampler(format='flt',layout='mono',rate=16000); o=[]
    for fr in c.decode(audio=0):
        for g in rs.resample(fr): o.append(g.to_ndarray()[0])
    for g in rs.resample(None): o.append(g.to_ndarray()[0])
    c.close(); return np.concatenate(o)
def guruh(S,L=29.):
    G=[];
    for g in S:
        if G and g['b']-G[-1][0]['a']<=L and g['a']>=G[-1][-1]['a']: G[-1].append(g)
        else: G.append([g])
    return G
def til(src): return re.search(r'(?:^|[/-])(uz|ru|en)(?=[-.])',src).group(1)
if __name__=='__main__':
    from faster_whisper import WhisperModel,BatchedInferencePipeline
    tur=sys.argv[1]; i,n=map(int,sys.argv[2].split('/')); ch=float(sys.argv[3]) if len(sys.argv)>3 else 1e9; t0=time.time(); os.makedirs(f's2/tr/{tur}',exist_ok=True)
    Z=[z for z in json.load(open(os.environ.get('DEKOD','s2/natija/dekod-y.json'),encoding='utf-8')) if z['tur']==tur and til(z['src']) in os.environ.get('TIL','uz ru en').split()]; Z.sort(key=lambda z:-z.get('d',0)); Z=Z[i::n]
    mp=os.environ['WHISPER_TINY']; m=WhisperModel(mp,device='cpu',compute_type='int8',cpu_threads=int(os.environ.get('IP','4'))); p=BatchedInferencePipeline(m); q=0; au=0
    for z in Z:
        f=f"s2/tr/{tur}/"+z['src'].replace('/','_')+'.json'
        if os.path.exists(f): continue
        if time.time()-t0>ch: q+=1; continue
        l=til(z['src']); x=dek(R+z['src']); S=[]; seen={}
        for g in sorted(z['seg'],key=lambda g:(g['a'],g['b'])):
            if (g['a'],g['b']) in seen: seen[(g['a'],g['b'])].append(g['k'])
            else: seen[(g['a'],g['b'])]=[g['k']]; S.append(g)
        G=guruh([g for g in S if g['b']-g['a']>.25]); W=[]
        seg,inf=p.transcribe(x,language=l,batch_size=8,beam_size=1,word_timestamps=True,without_timestamps=True,clip_timestamps=[{'start':g[0]['a'],'end':min(g[-1]['b'],len(x)/16000)} for g in G],condition_on_previous_text=False)
        for s in seg: W+=[(w.start,w.end,w.word) for w in (s.words or [])]
        _,_,pr=m.detect_language(x[:16000*30]); o={}
        for g in S:
            t=''.join(w for a,b,w in W if g['a']-.15<=(a+b)/2<g['b']+.15).strip()
            for k in seen[(g['a'],g['b'])]: o[k]=t
        json.dump({'src':z['src'],'til':l,'aniq':[(a,round(b,2)) for a,b in pr[:3]],'t':o},open(f,'w',encoding='utf-8'),ensure_ascii=False); au+=z['d']
    print(tur,i,'audio',round(au/60),'daqiqa,',round(time.time()-t0),'s, qolgan',q)
