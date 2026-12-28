# Avtomatik transkripsiya (faster-whisper tiny, mahalliy): til aniqlash va har bir bo'lakdagi mazmunli so'zlarning topilish ulushi. Tinglash o'rnini bosmaydi.
import sys,json,re,glob,os,time
os.environ['HF_HUB_OFFLINE']='1'
from faster_whisper import WhisperModel
R=__import__('os').path.abspath(__file__+'/../../..').replace('\\','/')+'/'; l=sys.argv[1]; q=int(sys.argv[2]); n=int(sys.argv[3])
mp=os.environ['WHISPER_TINY']   # faster-whisper tiny modeli papkasi
s=open(R+f'ovoz/b/1-1-{l}.js',encoding='utf-8').read(); E=json.loads('['+s[s.index('(',s.index('push'))+1:s.rindex(')')]+']') if False else None
import subprocess
# manifestni JSON sifatida o'qish: push(...) ichidagi obyektlar
i=s.index('.push(')+6; body=s[i:s.rindex(')')]
try: E=json.loads('['+body.rstrip().rstrip(',')+']')
except Exception: E=json.loads('['+re.sub(r'([{,]\s*)([A-Za-zÀ-ʯ_]\w*):',r'\1"\2":',body).rstrip().rstrip(',')+']')
m=WhisperModel(mp,device='cpu',compute_type='int8',cpu_threads=2); W=lambda t:[w for w in re.findall(r"[^\W\d_]+(?:[’‘'`ʻʼ][^\W\d_]+)*",t.lower().replace('ё','е')) if len(w)>=4]
import av,numpy as np
def oqi(f):
    r=av.AudioResampler(format='s16',layout='mono',rate=16000); X=[]
    with av.open(f) as c:
        for fr in c.decode(audio=0): X+=[y.to_ndarray() for y in r.resample(fr)]
        X+=[y.to_ndarray() for y in r.resample(None)]
    return np.concatenate(X,axis=1)[0].astype(np.float32)/32768
O=[]
for e in E[q::n]:
    if os.path.exists(f'natija/tr/{l}-{e["bolim"]}.json'): continue
    t0=time.time(); f=oqi(R+e['src']); _,inf=m.transcribe(f,beam_size=1,vad_filter=False); seg,_=m.transcribe(f,language=l,beam_size=1,word_timestamps=True,condition_on_previous_text=False); ws=[(w.start,w.end,w.word) for x in seg for w in x.words]
    r=dict(bolim=e['bolim'],til_aniqlandi=inf.language,ehtimol=round(inf.language_probability,2),bolak=[])
    for k,(a,d) in e['t'].items():
        h=W(' '.join(w for s0,s1,w in ws if s1>a-.6 and s0<a+d+.6)); ref=W(e['matn'][k]); H=set(h); top=[w for w in ref if w in H]; r['bolak'].append(dict(k=k,soz=len(ref),topildi=len(top),ulush=round(len(top)/max(1,len(ref)),2),eshitildi=' '.join(w.strip() for s0,s1,w in ws if s1>a-.3 and s0<a+d+.3)[:400]))
    json.dump(r,open(f'natija/tr/{l}-{e["bolim"]}.json','w',encoding='utf-8'),ensure_ascii=False); print(l,e['bolim'],inf.language,round(inf.language_probability,2),'ulush',round(sum(b['topildi'] for b in r['bolak'])/max(1,sum(b['soz'] for b in r['bolak'])),2),f'{time.time()-t0:.0f}s',flush=True)
