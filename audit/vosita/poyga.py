# Sahifa ochilishi bilan: Ijro -> bo'lim tanlash -> siljitish -> Pauza -> Davom ettirish. Davomdan keyin ovoz qachon siljiydi, tiqilib qolish bormi
from umumiy import *
import sys,time,ctypes
class M(ctypes.Structure): _fields_=[('n',ctypes.c_ulong),('yuk',ctypes.c_ulong)]+[(k,ctypes.c_ulonglong) for k in('jami','bosh','vj','vb','a','b','c')]
class F(ctypes.Structure): _fields_=[('l',ctypes.c_ulong),('h',ctypes.c_ulong)]
K=ctypes.windll.kernel32
def cpu():
    a,b,c=F(),F(),F(); K.GetSystemTimes(ctypes.byref(a),ctypes.byref(b),ctypes.byref(c)); g=lambda x:x.h*2**32+x.l; return g(a),g(b)+g(c)
JUR="""()=>{const L=window.__J=[],a=F10B.ovoz;for(const t of['play','playing','waiting','stalled','suspend','pause','seeking','seeked','error','emptied','loadedmetadata','canplay','abort'])a.addEventListener(t,()=>L.push([Math.round(performance.now()),t,+a.currentTime.toFixed(2),a.readyState,a.paused?'P':'-',F10B.holat().h]),{capture:true})}"""
async def bir(br,port,l,k):
    c=await ctx(br); p=await c.new_page(); await p.goto(url(port,l),wait_until='load'); await p.wait_for_function('window.F10B'); await p.evaluate(JUR); m=p.locator('.bayon [data-b=asosiy]'); r={'til':l,'k':k}; c0=cpu()
    try:
        await p.locator('.voice-btn').click(); await hol(p,'ijro'); await p.locator('[data-s=bolim]').select_option('0'); await p.wait_for_function("F10B.holat().i===0&&F10B.holat().h==='ijro'",timeout=12000)
        await p.evaluate('F10B.ovoz.currentTime=.1+.12'); await p.wait_for_function("F10B.holat().seg==='b1.1-kirish-0'&&F10B.holat().h==='ijro'",timeout=6000,polling=30)
        await m.click(); await p.wait_for_function("F10B.holat().h==='pauza'&&F10B.ovoz.paused",timeout=4000,polling=20); await p.wait_for_timeout(260); t2=await p.evaluate('F10B.ovoz.currentTime')
        b=await p.evaluate("(()=>{document.querySelector('.bayon [data-b=asosiy]').click();return performance.now()})()")
        r['ms']=await p.evaluate("([t,b])=>new Promise(ok=>{const f=()=>{if(F10B.holat().h==='ijro'&&F10B.ovoz.currentTime>=t+.1)ok(Math.round(performance.now()-b));else if(performance.now()-b>20000)ok(-1);else setTimeout(f,15)};f()})",[t2,b])
    except Exception as e: r['ms']=-2; r['x']=repr(e)[:160]
    c1=cpu(); r['cpu']=round(100*(1-(c1[0]-c0[0])/max(1,c1[1]-c0[1]))); m_=M(); m_.n=ctypes.sizeof(M); K.GlobalMemoryStatusEx(ctypes.byref(m_)); r['gb']=round(m_.bosh/2**30,1)
    r['oxir']=await p.evaluate("({...F10B.holat(),paused:F10B.ovoz.paused,rs:F10B.ovoz.readyState,ns:F10B.ovoz.networkState})"); r['J']=await p.evaluate('window.__J'); await c.close(); return r
async def main():
    n,par=int(sys.argv[1]),int(sys.argv[2]); s,port=server.start(ROOT); t=time.time()
    async with async_playwright() as pw:
        br=await launch(pw)
        if len(sys.argv)<4: await isit(br,port)
        R=await gather(par,[bir(br,port,l,k) for k in range(n) for l in PRE]); await br.close()
    R=[r for r in R if isinstance(r,dict)]; ms=sorted(r['ms'] for r in R); print(len(R),'marta |',round(time.time()-t),'s | davomdan keyin siljish, ms: eng kam',ms[0],'o‘rta',ms[len(ms)//2],'eng ko‘p',ms[-1],'| tiqilgan (-1/-2)',sum(x<0 for x in ms),'| protsessor %',min(r['cpu'] for r in R),'-',max(r['cpu'] for r in R))
    for r in R:
        if r['ms']<0 or r['ms']>1000: print('  SEKIN',r['til'],r['k'],r['ms'],'ms cpu',r['cpu'],'% bo‘sh',r['gb'],'GB',r.get('x',''),r['oxir'],'\n     ',r['J'][-14:])
asyncio.run(main())
