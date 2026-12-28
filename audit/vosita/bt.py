"""Brauzer sinovlari uchun umumiy yordamchi (Playwright + o'rnatilgan Microsoft Edge)."""
import asyncio,sys,os,json,time
sys.path.insert(0,os.path.dirname(__file__))
import server
from playwright.async_api import async_playwright
ROOT=__import__('os').path.abspath(__file__+'/../../..').replace('\\','/')   # loyiha papkasi
os.makedirs('natija/skrin',exist_ok=True); __import__('sys').stdout.reconfigure(encoding='utf-8')
MEDIA=r"""(()=>{const M=window.__media=[];const P=HTMLMediaElement.prototype,op=P.play;
const reg=el=>{if(el.__r)return el.__r;const r=el.__r={el,ev:[]};M.push(r);for(const t of['loadedmetadata','playing','pause','ended','error','seeking','seeked','waiting'])el.addEventListener(t,()=>r.ev.push([t,Math.round(performance.now()),+el.currentTime.toFixed(3)]));return r};
P.play=function(){reg(this);return op.apply(this,arguments)}})();"""
VIEWS=[(390,844),(1366,768)]
async def launch(pw): return await pw.chromium.launch(channel='msedge',headless=True)
async def ctx(br,w=1366,h=768,theme='light',mobile=None,**kw):
    mobile=(w<768) if mobile is None else mobile
    o=dict(viewport={'width':w,'height':h},locale='uz-UZ',device_scale_factor=2 if mobile else 1,is_mobile=mobile,has_touch=mobile); o.update(kw)
    c=await br.new_context(**o)
    await c.add_init_script(f"try{{if(!localStorage.getItem('yaf-theme'))localStorage.setItem('yaf-theme','{theme}')}}catch(e){{}}"); await c.add_init_script(MEDIA)
    return c
def watch(p):
    log={'console':[],'pageerror':[],'failed':[],'bad':[]}
    p.on('console',lambda m: log['console'].append(m.text[:300]) if m.type=='error' else None)
    p.on('pageerror',lambda e: log['pageerror'].append(str(e)[:300]))
    p.on('requestfailed',lambda r: log['failed'].append(r.url[-90:]+' '+str(r.failure)))
    p.on('response',lambda r: log['bad'].append(f'{r.status} {r.url[-90:]}') if r.status>=400 else None)
    return log
async def gather(n,coros):
    sem=asyncio.Semaphore(n)
    async def w(c):
        async with sem: return await c
    return await asyncio.gather(*[w(c) for c in coros],return_exceptions=True)
