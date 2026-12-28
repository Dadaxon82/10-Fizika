from bt import *
PRE={'uz':'','ru':'ru-','en':'en-'}
NOM={'uz':dict(ijro='Ijro',pauza='Pauza',davom='Davom ettirish',bosh='Boshidan tinglash',qayta='Qayta urinish',old='Oldingi bo‘lim',key='Keyingi bo‘lim',yop='Pleyerni yopish',nom='Ovozli bayon'),
     'ru':dict(ijro='Воспроизвести',pauza='Пауза',davom='Продолжить',bosh='Слушать сначала',qayta='Повторить попытку',old='Предыдущий раздел',key='Следующий раздел',yop='Закрыть плеер',nom='Озвученный урок'),
     'en':dict(ijro='Play',pauza='Pause',davom='Resume',bosh='Listen from the start',qayta='Try again',old='Previous section',key='Next section',yop='Close player',nom='Narrated lesson')}
def url(port,l,pg='mavzu-1-1'): return f'http://localhost:{port}/10-Fizika/{PRE[l]}{pg}.html'
H='F10B.holat()'
async def hol(p,h,t=15000): await p.wait_for_function(f"F10B.holat().h==={h!r}",timeout=t)
async def osish(p,ms=700):
    a=await p.evaluate('F10B.ovoz.currentTime'); await p.wait_for_timeout(ms); return round(await p.evaluate('F10B.ovoz.currentTime')-a,3)
async def yorliq(p): return await p.evaluate("[document.querySelector('.voice-btn').textContent.trim(),document.querySelector('.bayon .main').getAttribute('aria-label'),document.querySelector('.bayon .main').title]")
KOR="""(()=>{const s=F10B.holat().seg,e=[...document.querySelectorAll('.reading')],h=document.querySelector('.site-header').getBoundingClientRect(),q=document.querySelector('.bayon').getBoundingClientRect();const r=e.map(x=>x.getBoundingClientRect());return {seg:s,mos:e.length>0&&e.every(x=>x.dataset.ov===s),soni:e.length,korinadi:r.length>0&&Math.min(...r.map(x=>x.top))>=h.bottom-1&&Math.max(...r.map(x=>x.bottom))<=q.top+1,y:[Math.round(Math.min(...r.map(x=>x.top))),Math.round(Math.max(...r.map(x=>x.bottom)))],bosh:Math.round(h.bottom),pleyer:Math.round(q.top)}})()"""

async def isit(br,port):
    """Yangi ochilgan brauzerda ovoz tizimi birinchi marta ~0,5 s kechikib ishga tushadi. O'lchovdan oldin bir marta ovoz chiqarib olinadi; natijaga kirmaydi."""
    c=await ctx(br); p=await c.new_page(); await p.goto(url(port,'uz'),wait_until='load'); await p.wait_for_function('window.F10B'); await p.locator('.voice-btn').click(); await hol(p,'ijro'); await p.wait_for_function('F10B.ovoz.currentTime>1',timeout=15000); await c.close()
