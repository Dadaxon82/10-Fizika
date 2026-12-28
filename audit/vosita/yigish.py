# Bo'laklardan bo'lim MP3 fayllari va manifest yig'ish: ovoz/b/1-1/{til}-{bolim}-v1.mp3, ovoz/b/1-1-{til}.js
import io,json,os,re,sys,av,numpy as np
from concurrent.futures import ThreadPoolExecutor
from matn import *
from sintez import path,VOICE
SR=24000; BOSH,ORA,OXIR=.10,.50,.35; V=1; MAVZU='1.1'; FN='1-1'; BR=48000
def dec(src):
    c=av.open(io.BytesIO(src) if isinstance(src,bytes) else src); r=av.AudioResampler('flt','mono',SR); o=[]
    for f in c.decode(audio=0):
        for g in r.resample(f): o.append(g.to_ndarray().ravel())
    return np.concatenate(o)
def qirq(x,win=240,old=.06,ket=.12):
    n=len(x)//win; e=np.sqrt((x[:n*win].reshape(n,win)**2).mean(1)+1e-12); th=max(e.max()*10**(-45/20),1e-4); i=np.where(e>th)[0]; a,b=i[0]*win/SR,(i[-1]+1)*win/SR
    return x[int(max(0,a-old)*SR):int(min(len(x)/SR,b+ket)*SR)],a,b
def enc(x,title,izoh):
    o=io.BytesIO(); c=av.open(o,'w',format='mp3'); c.metadata['title']=title; c.metadata['comment']=izoh
    st=c.add_stream('libmp3lame',rate=SR,options={'compression_level':'2'}); st.layout='mono'; st.bit_rate=BR
    fr=av.AudioFrame.from_ndarray((np.clip(x,-1,1)*32767).astype(np.int16)[None,:],format='s16p',layout='mono'); fr.rate=SR
    rs=av.AudioResampler(format=st.format,layout='mono',rate=SR,frame_size=st.codec_context.frame_size or 576)
    for g in rs.resample(fr)+rs.resample(None):
        for p in st.encode(g): c.mux(p)
    for p in st.encode(None): c.mux(p)
    c.close(); return o.getvalue()
def bolim(l,s,nom,outdir):
    parts=[np.zeros(int(BOSH*SR),np.float32)]; t={}; pos=BOSH; ogoh=[]
    for k,g in enumerate(s['segs']):
        b=path(l,g['t'][l]); x=dec(b+'.mp3'); w=json.load(open(b+'.json',encoding='utf-8'))['words']; y,a,e=qirq(x)
        sozoxir=w[-1][0]+w[-1][1]      # xizmat bergan oxirgi so'z tugash vaqti
        if e<sozoxir-.35: ogoh.append(f"{l} {g['id']}: nutq {e:.2f} s da tugagan, oxirgi so'z {sozoxir:.2f} s")
        d=len(y)/SR; t[f'b{MAVZU}-{g["id"]}']=[round(pos,3),round(d,3)]; parts.append(y); pos+=d
        gap=ORA if k<len(s['segs'])-1 else OXIR; parts.append(np.zeros(int(gap*SR),np.float32)); pos+=gap
    x=np.concatenate(parts); m=enc(x,f'{MAVZU}. {nom}',f'{VOICE[l]} (sun\'iy ovoz)'); p=f'ovoz/b/{FN}/{l}-{s["id"]}-v{V}.mp3'
    open(os.path.join(outdir,p),'wb').write(m); y=dec(m); return p,t,len(y)/SR,len(m),float(np.abs(x).max()),ogoh
def main(l,outdir):
    os.makedirs(os.path.join(outdir,f'ovoz/b/{FN}'),exist_ok=True); secs=load(); so=BeautifulSoup(open(R+PRE[l]+f'mavzu-{FN}.html',encoding='utf-8').read(),'html.parser')
    def nom(s):
        e=BeautifulSoup(str(resolve(so,s['title'])),'html.parser')
        for n in e.select('.num'): n.decompose()
        return re.sub(r'\s+',' ',e.get_text(' ',strip=True)).strip()
    gr=nom({'title':'nazariya/0'}); N=[nom(s) for s in secs]
    with ThreadPoolExecutor(4) as ex: res=list(ex.map(lambda z:bolim(l,z[0],z[1],outdir),zip(secs,N)))
    M=[]
    for k,(s,n,(p,t,dur,size,peak,og)) in enumerate(zip(secs,N,res)):
        for o in og: print('OGOH',o)
        last=list(t.values())[-1]; assert last[0]+last[1]<=dur+.001,(l,s['id'],last,dur); assert peak<=1.0,(l,s['id'],peak)
        e={'mavzu':MAVZU,'tur':'bayon','til':l,'bolim':s['id'],'tartib':k+1,'nomi':n}
        if s['title'].startswith('nazariya/'): e['guruh']=gr
        e.update({'versiya':V,'ovoz':VOICE[l],'src':p,'fayl':round(dur,3),'t':t,'matn':{f'b{MAVZU}-{g["id"]}':g['t'][l] for g in s['segs']}}); M.append(e)
    js=f"/* {VOICE[l]}: sun'iy ovoz. {MAVZU}-mavzu bayoni: t = [boshlanishi, davomiyligi], s; fayl = MP3 davomiyligi, s; matn = o'qilgan nutq */\n(window.F10_OVOZ??=[]).push(\n"+',\n'.join(json.dumps(e,ensure_ascii=False,separators=(',',':')) for e in M)+'\n);\n'
    open(os.path.join(outdir,f'ovoz/b/{FN}-{l}.js'),'w',encoding='utf-8',newline='\n').write(js)
    print(l,'fayllar',len(M),'segmentlar',sum(len(e['t']) for e in M),'jami',round(sum(e['fayl'] for e in M)/60,2),'daqiqa',round(sum(r[3] for r in res)/1e6,2),'MB, manifest',round(len(js.encode())/1024,1),'KB, eng katta cho‘qqi',round(max(r[4] for r in res),2))
if __name__=='__main__': main(sys.argv[1],sys.argv[2])
