# 1.1 bayonining uch sahifasiga: data-ov belgilari, pleyer fayllari va shu sahifadagi til/birlik tuzatishlari. Manba: asl/ (o'zgarmagan nusxa)
import re,sys,difflib
from matn import *
KEY='b1.1-'
def apply(l):
    raw=open(S+f'asl/{PRE[l]}mavzu-1-1.html',encoding='utf-8').read(); so=BeautifulSoup(raw,'html.parser'); lines=raw.split('\n'); off=[0]
    for x in lines: off.append(off[-1]+len(x)+1)
    ins={}
    for s in load():
        for g in s['segs']:
            for loc in g['loc']:
                e=resolve(so,loc); p=off[e.sourceline-1]+e.sourcepos; assert raw[p]=='<' and re.match(r'<'+e.name+r'[\s>]',raw[p:p+12]),(l,loc,raw[p:p+30]); assert p not in ins; ins[p+1+len(e.name)]=f' data-ov="{KEY}{g["id"]}"'
    for p in sorted(ins,reverse=True): raw=raw[:p]+ins[p]+raw[p:]
    def bir(a,b):
        nonlocal raw
        assert raw.count(a)==1,(l,raw.count(a),a); raw=raw.replace(a,b)
    bir('<link rel="stylesheet" href="css/f10.css">','<link rel="stylesheet" href="css/f10.css">\n<link rel="stylesheet" href="css/bayon.css">')
    bir('<script src="js/f10.js"></script>',f'<script src="js/f10.js"></script>\n<script src="ovoz/b/1-1-{l}.js"></script>\n<script src="js/bayon.js"></script>')
    if l!='uz': bir(f'<script src="js/til-{l}.js"></script>',f'<script src="js/til-{l}.js"></script><script src="js/til.js"></script>')
    if l=='uz': bir('Chiroq osilgan simlar orasidagi osilish burchagi 30° dan 10° ga kamaydi.','Chiroq osilgan simlarning gorizont bilan burchagi 30° dan 10° ga kamaydi.')   # RU/EN matn va kalit (T ~ 1/sin α) shu burchak uchun
    if l=='ru':
        bir('ГЛАВА 1 · TEKISLIKDAGI HARAKAT','ГЛАВА 1 · ДВИЖЕНИЕ НА ПЛОСКОСТИ')
        bir('548 кН < 600 kN. Kuchning bir qismi yon tomonga «ketadi».','548 кН < 600 кН. Часть силы «уходит» вбок.')
        raw=re.sub(r'>([^<]+)<',lambda m:'>'+re.sub(r'(?<=[\d)]) N\b',' Н',m[1])+'<',raw)
    if l=='en':
        bir('CHAPTER 1 · TEKISLIKDAGI HARAKAT','CHAPTER 1 · MOTION IN A PLANE')
        bir('548 kN < 600 kN. Kuchning bir qismi yon tomonga «ketadi».','548 kN < 600 kN. Part of the force is “lost” sideways.')
        bir(r'\operatorname{tg}\alpha',r'\tan\alpha')
        raw=re.sub(r'>([^<]+)<',lambda m:'>'+re.sub(r'(?<![\d,.])(0),(\d+)(?![\d,])',r'\1.\2',re.sub(r'(?<![\d,])(\d+),(\d{1,2})(?![\d,])',r'\1.\2',m[1]))+'<',raw)
    return raw
if __name__=='__main__':
    yoz='--yoz' in sys.argv
    for l in LANGS:
        n=apply(l); a=open(S+f'asl/{PRE[l]}mavzu-1-1.html',encoding='utf-8').read()
        # nazorat: qo'shilgan atributlar olib tashlansa, qolgan farqlar faqat kutilganlar bo'lishi kerak
        t=re.sub(r' data-ov="[^"]+"','',n); fa,fb=a.split('\n'),t.split('\n'); print('=====',l,'data-ov:',len(re.findall('data-ov=',n)),'kalitlar:',len(set(re.findall(r'data-ov="([^"]+)"',n))))
        for x in difflib.ndiff(re.split(r'(?<=>)|\n',a),re.split(r'(?<=>)|\n',t)):
            if x[0] in '+-': print('  ',x[:190])
        if yoz: open(R+f'{PRE[l]}mavzu-1-1.html','w',encoding='utf-8',newline='\n').write(n)
