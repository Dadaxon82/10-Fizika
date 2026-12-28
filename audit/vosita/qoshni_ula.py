# 1.1 ning RU/EN laboratoriya va mashq sahifalariga tarjimonni ulash (asl nusxadan qayta-qayta bir xil natija beradi)
import sys
R=__import__('os').path.abspath(__file__+'/../../..').replace('\\','/')+'/'; A='asl/'
def alm(s,a,b,n):
    assert s.count(a)==n,(a[:60],s.count(a)); return s.replace(a,b)
def yoz(p,s):
    b=s.encode('utf-8'); eski=open(R+p,'rb').read()
    if b!=eski: open(R+p,'wb').write(b)
    print(p,len(open(A+p,'rb').read()),'->',len(b),'bayt')
o=lambda p:open(A+p,'rb').read().decode('utf-8')
for l in('ru','en'):
    q=f'<script src="js/til-{l}.js"></script>'; y=q+'<script src="js/til.js"></script>'
    yoz(f'{l}-lab-1-1.html',alm(o(f'{l}-lab-1-1.html'),q,y,1))
    s=alm(o(f'{l}-mashq-1-1.html'),q,y,1); s=alm(s,'<p>To‘g‘ri javob: <b>',{'ru':'<p>Правильный ответ: <b>','en':'<p>Correct answer: <b>'}[l],4); s=alm(s,'>≈ 0,5 N</text>',{'ru':'>≈ 0,5 Н</text>','en':'>≈ 0.5 N</text>'}[l],1); yoz(f'{l}-mashq-1-1.html',s)
a='aria-label="${xt(["m\\u2083","\\u03B8\\u2083","F\\u2083","F hisob"][n])}, ${e+1}-tajriba"'
b='aria-label="${xt(["m\\u2083","\\u03B8\\u2083","F\\u2083","F hisob"][n]+`, ${e+1}-tajriba`)}"'
yoz('js/lab.js',alm(o('js/lab.js'),a,b,1))
