# Bo'lim MP3 fayllari va manifestlarni yig'ish: python -m s2.yig <chiqish papkasi> mavzu...   ovoz/b/N-N/{til}-{bolim}-v1.mp3 va ovoz/b/N-N-{til}.js
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import io,json,os,re,sys,numpy as np
from concurrent.futures import ProcessPoolExecutor
from bs4 import BeautifulSoup
import yigish
yigish.BR=int(os.environ.get('BITREYT','40000'))   # 1.1 namunasi 48 kbit/s; qolgan 50 mavzu 40 kbit/s: eski fayllar bilan birga sayt 1 GB dan oshmasligi uchun
from yigish import dec,qirq,enc,SR,BOSH,ORA,OXIR
from sintez import path,VOICE
from s2.nut import load,LANGS
from s2.tuz import R,PRE
from s2.bolak import resolve
V=1; V2=set(os.environ.get('V2','').split())   # V2="1-3:n3 1-3:n4" — matni o'zgargan bo'limlar yangi versiya raqami bilan yoziladi
ver=lambda t,sid:2 if f'{t}:{sid}' in V2 else V
def nomi(so,loc):
    e=BeautifulSoup(str(resolve(so,loc)),'html.parser')
    for n in e.select('.num'): n.decompose()
    return re.sub(r'\s+',' ',e.get_text('')).strip()
def bolim(a):
    t,l,sid,segs,nom,out=a; mv=t.replace('-','.'); parts=[np.zeros(int(BOSH*SR),np.float32)]; T={}; pos=BOSH; og=[]
    for k,(gid,txt) in enumerate(segs):
        b=path(l,txt); x=dec(b+('.mp3' if os.path.exists(b+'.mp3') else '.flac')); w=json.load(open(b+'.json',encoding='utf-8'))['words']; y,_,e=qirq(x); so=w[-1][0]+w[-1][1]
        if e<so-.35: og.append(f'{t} {l} {gid}: nutq {e:.2f} s da tugagan, oxirgi so‘z {so:.2f} s')
        d=len(y)/SR; T[f'b{mv}-{gid}']=[round(pos,3),round(d,3)]; parts.append(y); pos+=d
        gap=ORA if k<len(segs)-1 else OXIR; parts.append(np.zeros(int(gap*SR),np.float32)); pos+=gap
    x=np.concatenate(parts); m=enc(x,f'{mv}. {nom}',f"{VOICE[l]} (sun'iy ovoz)"); p=f'ovoz/b/{t}/{l}-{sid}-v{ver(t,sid)}.mp3'; q=os.path.join(out,p); os.makedirs(os.path.dirname(q),exist_ok=True)
    y=dec(m); dur=len(y)/SR; last=list(T.values())[-1]; assert last[0]+last[1]<=dur+.001,(t,l,sid,last,dur); assert np.abs(x).max()<=1.0
    if os.path.exists(q) and open(q,'rb').read()!=m: raise Exception(f'{p}: boshqa mazmunli fayl bor, ustidan yozilmaydi (versiyani oshiring)')
    open(q,'wb').write(m); return t,l,sid,p,T,dur,len(m),og
def main(out,TT):
    J=[]; M={}
    for t in TT:
        L=load(t)
        for l in LANGS:
            so=BeautifulSoup(open(R+PRE[l]+f'mavzu-{t}.html',encoding='utf-8').read(),'html.parser'); gr=nomi(so,'nazariya/0')
            for k,s in enumerate(L):
                n=nomi(so,s['title']); mv=t.replace('-','.'); e={'mavzu':mv,'tur':'bayon','til':l,'bolim':s['id'],'tartib':k+1,'nomi':n}
                if s['title'].startswith('nazariya/') and s['title']!='nazariya/0': e['guruh']=gr
                M[t,l,s['id']]=(e,{f"b{mv}-{g['id']}":g['t'][l] for g in s['segs']}); J.append((t,l,s['id'],[(g['id'],g['t'][l]) for g in s['segs']],n,out))
    with ProcessPoolExecutor(int(os.environ.get("ISH","6"))) as ex: RS=list(ex.map(bolim,J,chunksize=4))
    F={}
    for t,l,sid,p,T,dur,size,og in RS:
        for o in og: print('OGOH',o)
        e,mt=M[t,l,sid]; e.update({'versiya':ver(t,sid),'ovoz':VOICE[l],'src':p,'fayl':round(dur,3),'t':T,'matn':mt}); F.setdefault((t,l),[]).append((e,size))
    for (t,l),E in F.items():
        E.sort(key=lambda z:z[0]['tartib']); js=f"/* {VOICE[l]}: sun'iy ovoz. {t.replace('-','.')}-mavzu bayoni: t = [boshlanishi, davomiyligi], s; fayl = MP3 davomiyligi, s; matn = o'qilgan nutq */\n(window.F10_OVOZ??=[]).push(\n"+',\n'.join(json.dumps(e,ensure_ascii=False,separators=(',',':')) for e,_ in E)+'\n);\n'
        open(os.path.join(out,f'ovoz/b/{t}-{l}.js'),'w',encoding='utf-8',newline='\n').write(js)
    n=len(RS); print('fayl',n,'segment',sum(len(r[4]) for r in RS),'daqiqa',round(sum(r[5] for r in RS)/60,1),'MB',round(sum(r[6] for r in RS)/1e6,1),'|',*(f"{t}: "+'/'.join(str(round(sum(e['fayl'] for e,_ in F[t,l])/60,1)) for l in LANGS) for t in TT))
if __name__=='__main__': main(sys.argv[1],sys.argv[2:])
