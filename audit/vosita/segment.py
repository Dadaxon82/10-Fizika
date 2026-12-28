# Har bir MP3 brauzerda yuklanadi va dekodlanadi; har bir segment: 0 <= start < end <= duration, ichida nutq bor, chegaralarida jimlik (jumla qirqilmagan)
from umumiy import *
JS="""async(l)=>{const ax=new OfflineAudioContext(1,24000,24000),out=[];for(const e of F10_OVOZ.filter(x=>x.tur==='bayon')){const r=await fetch(e.src),b=await r.arrayBuffer(),n=b.byteLength,u=new URL(e.src,location.href).pathname;
 const md=await new Promise(q=>{const a=new Audio();a.preload='metadata';a.onloadedmetadata=()=>q(a.duration);a.onerror=()=>q(null);a.src=e.src});
 const d=await ax.decodeAudioData(b),x=d.getChannelData(0),sr=d.sampleRate,db=(a,b)=>{let s=0,i0=Math.max(0,Math.round(a*sr)),i1=Math.min(x.length,Math.round(b*sr));for(let i=i0;i<i1;i++)s+=x[i]*x[i];return i1>i0?+(10*Math.log10(s/(i1-i0)+1e-12)).toFixed(1):null};
 const T=Object.entries(e.t);out.push({til:l,bolim:e.bolim,tartib:e.tartib,src:e.src,url:u,status:r.status,bayt:n,media:md,dekod:d.duration,fayl:e.fayl,ovoz:e.ovoz,seg:T.map(([k,[a,q]],j)=>({k,a,b:+(a+q).toFixed(3),matn:e.matn[k],nutq:db(a,a+q),bosh:db(a,a+.03),oxir:db(a+q-.05,a+q),keyin:db(a+q,j+1<T.length?T[j+1][1][0]:d.duration)}))})}return out}"""
async def one(br,port,l):
    c=await ctx(br); p=await c.new_page(); await p.goto(url(port,l),wait_until='load'); r=await p.evaluate(JS,l); await c.close(); return r
async def main():
    s,port=server.start(ROOT)
    async with async_playwright() as pw:
        br=await launch(pw); R=await gather(3,[one(br,port,l) for l in PRE]); await br.close()
    allk={}
    for l,r in zip(PRE,R):
        if isinstance(r,Exception): print(l,'XATO',repr(r)[:500]); continue
        bad=[]; n=0; prev=None
        for f in r:
            if abs(f['media']-f['fayl'])>.05 or abs(f['dekod']-f['fayl'])>.05 or f['status']!=200: bad.append(('davomiylik',f['src'],f['media'],f['dekod'],f['fayl']))
            pe=0
            for g in f['seg']:
                n+=1
                if not(0<=g['a']<g['b']<=f['media']): bad.append(('chegara',g['k']))
                if g['a']<pe: bad.append(('ustma-ust',g['k']))
                pe=g['b']
                if g['nutq']<-35: bad.append(('jim',g['k'],g['nutq']))
                if g['oxir']>-40: bad.append(('oxiri qirqilgan?',g['k'],g['oxir']))
                if g['bosh']>-40: bad.append(('boshi qirqilgan?',g['k'],g['bosh']))
                if g['keyin']>-60: bad.append(('tanaffusda ovoz',g['k'],g['keyin']))
                if not g['matn']: bad.append(('matn yo‘q',g['k']))
        allk[l]=[g['k'] for f in r for g in f['seg']]
        print(l,'fayl',len(r),'segment',n,'takroriy kalit',n-len(set(allk[l])),'media/manifest farqi eng ko‘pi',round(max(abs(f['media']-f['fayl']) for f in r),3),'s; nutq darajasi',min(g['nutq'] for f in r for g in f['seg']),'…',max(g['nutq'] for f in r for g in f['seg']),'dB | muammo:',bad or 'yo‘q')
    print('uch tilda kalitlar bir xil va bir tartibda:',allk['uz']==allk['ru']==allk['en']); json.dump(R,open('natija/segment.json','w',encoding='utf-8'),ensure_ascii=False)
asyncio.run(main())
