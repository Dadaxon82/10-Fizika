# Har bir nutq bo'lagini edge-tts bilan sintez qilish (kesh, qayta urinish)
import asyncio,hashlib,json,os,sys,time
import edge_tts
from matn import load,S
VOICE={'uz':'uz-UZ-SardorNeural','ru':'ru-RU-SvetlanaNeural','en':'en-GB-RyanNeural'}; RATE='-6%'
def key(l,t): return hashlib.sha256(f'{VOICE[l]}|{RATE}|{t}'.encode()).hexdigest()[:20]
def path(l,t): return S+f'kesh/{l}-{key(l,t)}'
async def one(l,t,tries=40):
    p=path(l,t)
    if os.path.exists(p+'.json'): return 0
    err=None
    for k in range(tries):
        try:
            a=b''; w=[]
            c=edge_tts.Communicate(t,VOICE[l],rate=RATE,boundary='WordBoundary')
            async for ch in c.stream():
                if ch['type']=='audio': a+=ch['data']
                elif ch['type']=='WordBoundary': w.append([ch['offset']/1e7,ch['duration']/1e7,ch['text']])
            if a and w:
                open(p+'.mp3','wb').write(a); json.dump({'text':t,'voice':VOICE[l],'rate':RATE,'words':w,'tries':k+1},open(p+'.json','w',encoding='utf-8'),ensure_ascii=False); return k+1
        except Exception as e: err=repr(e)[:120]
        await asyncio.sleep(min(0.3+0.2*k,2))
    return 'XATO '+str(err)
async def main(l,conc,limit):
    T0=time.time(); sem=asyncio.Semaphore(conc); jobs=[(g['id'],g['t'][l]) for s in load() for g in s['segs']]; res={}
    async def w(i,t):
        async with sem:
            if time.time()-T0>limit: res[i]='vaqt'; return
            res[i]=await one(l,t)
    await asyncio.gather(*[w(*j) for j in jobs])
    bad={i:r for i,r in res.items() if isinstance(r,str)}; tr=[r for r in res.values() if isinstance(r,int) and r>1]
    print(l,'jami',len(jobs),'xato/qolgan',len(bad),'qayta urinishli',len(tr),'eng ko‘p urinish',max(tr or [1]),round(time.time()-T0,1),'s',dict(list(bad.items())[:5]))
if __name__=='__main__': asyncio.run(main(sys.argv[1],int(sys.argv[2]),float(sys.argv[3])))
