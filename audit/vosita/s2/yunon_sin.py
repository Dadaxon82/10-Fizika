ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,io,json,sys,av,numpy as np,edge_tts
OV={'ru':'ru-RU-SvetlanaNeural','uz':'uz-UZ-SardorNeural','en':'en-GB-RyanNeural'}
async def s(l,x,f):
    c=edge_tts.Communicate(x,OV[l],rate='-6%')
    with open(f,'wb') as g:
        async for z in c.stream():
            if z['type']=='audio': g.write(z['data'])
def nutq(y,sr):
    """jimliksiz nutq uzunligi: birinchi va oxirgi tovushli kadr orasi, s"""
    n=int(sr*.01); e=np.sqrt(np.add.reduceat(y*y,np.arange(0,len(y)-len(y)%n,n))/n); k=np.where(e>.01)[0]; return (k[-1]-k[0]+1)*.01 if len(k) else 0
def oqi(f):
    y=[]; c=av.open(f); r=av.AudioResampler('flt','mono',16000)
    for fr in c.decode(audio=0): y+=[q.to_ndarray()[0] for q in r.resample(fr)]
    return np.concatenate(y)
