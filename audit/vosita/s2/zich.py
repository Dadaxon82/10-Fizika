# Tanlangan bo'laklarni zich yig'ib (orasiga 0,7 s jimlik) eshittirish: python -m s2.zich <royxat.json> <til> <i/n> <chiqish nomi>
# natija: s2/tr/zich/<nom>-<til>-<i>.json  {src|k: matn}
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import sys,json,os,glob,time,collections,numpy as np
os.environ['HF_HUB_OFFLINE']='1'
from s2.trans import dek,R
SR=16000
if __name__=='__main__':
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)   # past ustuvorlik: kompyuterdagi boshqa dasturlarga xalaqit bermasin
    from s2.gpu import model
    from faster_whisper import BatchedInferencePipeline
    f,l,q,nom=sys.argv[1:5]; i,n=map(int,q.split('/')); t0=time.time(); os.path.exists(f's2/tr/zich/{nom}-{l}-{i}.json') and sys.exit(f'{nom} {l} {i} tayyor edi'); B=collections.OrderedDict(); K={}
    for o in json.load(open(f,encoding='utf-8')):
        if o['l']==l: B.setdefault((o['src'],round(o['a'],2),round(o['d'],2)),[]).append(o['k'])
    A=list(B); G=[[]]; s=0
    if nom=='tb' and n==6: Q=[b for j,b in enumerate(A) if j%6]; L=A[0::6] if i==0 else Q[len(Q)*(i-1)//5:len(Q)*i//5]
    else: L=A[len(A)*i//n:len(A)*(i+1)//n]
    for b in L:
        if s+b[2]+.7>29.5 and G[-1]: G.append([]); s=0
        G[-1].append((b,s+.3)); s+=b[2]+.7
    P=[]; J=[]; pos=0; bufs=collections.OrderedDict()
    for g in G:
        w=np.zeros(30*SR,np.float32)
        for b,a in g:
            if b[0] not in bufs:
                bufs[b[0]]=dek(R+b[0])
                if len(bufs)>14: bufs.popitem(last=False)
            x=bufs[b[0]][int(b[1]*SR):int((b[1]+min(b[2],28.8))*SR)]; j=int(a*SR); w[j:j+len(x)]=x[:len(w)-j]
        P.append(w); J.append({'start':pos,'end':pos+30}); pos+=30
    x=np.concatenate(P); t1=time.time(); m=model(int(os.environ.get('IP','4'))); p=BatchedInferencePipeline(m)
    seg,_=p.transcribe(x,language=l,batch_size=int(os.environ.get('BS','8')),beam_size=1,word_timestamps=True,without_timestamps=True,clip_timestamps=J,condition_on_previous_text=False); W=[(w.start,w.end,w.word) for s in seg for w in (s.words or [])]; O={}
    for gi,g in enumerate(G):
        Q=[(a-gi*30,b-gi*30,w) for a,b,w in W if gi*30<=(a+b)/2<gi*30+30]
        for b,a in g:
            t=''.join(w for u,v,w in Q if a-.35<=(u+v)/2<a+b[2]+.35).strip()
            for k in B[b]: O[b[0]+'|'+k]=t
    os.makedirs('s2/tr/zich',exist_ok=True); json.dump(O,open(f's2/tr/zich/{nom}-{l}-{i}.json','w',encoding='utf-8'),ensure_ascii=False); print(l,i,'bo‘lak',len(L),'oyna',len(G),round(time.time()-t0),'s','| tanish',round(time.time()-t1),'s',flush=True)
