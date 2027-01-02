# Teskari sinov: pauza va davom ettirish ataylab buzilganda s2.pauza, s2.qtugma va s2.webglsiz buni ko'rishi kerak.  python -m s2.pauza_teskari   -> s2/natija/pauza-teskari.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json
import server
from umumiy import *
from s2 import pauza,qtugma,webglsiz
ASL=ctx
BUZ={"pauza: har 5-chaqiruv bajarilmaydi":"(()=>{const P=HTMLMediaElement.prototype,p=P.pause;let n=0;P.pause=function(){if(!this.paused&&++n%5===0){__buzildi(n);return}return p.call(this)}})()",
     "davom: har 6-chaqiruvda ovoz 5 s orqaga qaytadi":"(()=>{const P=HTMLMediaElement.prototype,p=P.play;let n=0;P.play=function(){if(this.currentTime>6&&++n%6===0){__buzildi(n);this.currentTime-=5}return p.call(this)}})()"}
async def main():
    s,port=server.start(ROOT); O=[]
    async with async_playwright() as pw:
        br=await launch(pw)
        for nom,js in BUZ.items():
            for tur in('bayon','lab','qtugma'):
                L=[]
                async def buz(*a,**k):
                    c=await ASL(*a,**k); await c.expose_function('__buzildi',lambda n:L.append(n)); await c.add_init_script(js); return c
                M=qtugma if tur=='qtugma' else pauza; M.ctx=buz
                try: r=await (qtugma.one(br,port,'1-1','mashq','uz') if tur=='qtugma' else pauza.one(br,port,tur,'1-1','uz'))
                finally: M.ctx=ASL
                x=[y for y in r['xato'] if y[0]!='soni']; O.append(dict(buzish=nom,sinov=tur,buzilgan=len(L),xato=len(x),namuna=[str(y)[:160] for y in x[:3]],topdi=bool(L and x))); print(json.dumps(O[-1],ensure_ascii=False)[:420],flush=True)
        await br.close()
    json.dump(O,open('s2/natija/pauza-teskari.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('hammasi topildi' if all(o['topdi'] for o in O) else 'DIQQAT: topilmagani bor')
if __name__=='__main__': asyncio.run(main())
