# audit/ dagi hisobotlarda nomi keltirilgan har bir dalil, rasm va havola haqiqatan bormi.  python -m s2.dalil_tek
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import glob,json,os,re,sys,zipfile,fnmatch
A=os.environ.get('F10_AUDIT',(ILDIZ+'/audit/')); Z=zipfile.ZipFile(A+'natija.zip').namelist() if os.path.exists(A+'natija.zip') else []; yoq=[]; n=0
for h in('issues.md','pilot.md','summary.md'):
    if not os.path.exists(A+h): print('hisobot yo‘q',h); continue
    s=open(A+h,encoding='utf-8').read()
    for m in re.finditer(r'\]\(((?!https?:)[^)#]+)\)',s):
        n+=1; p=os.path.normpath(A+m[1])
        if not os.path.exists(p): yoq.append((h,'havola',m[1]))
    for x in set(re.findall(r'`((?:dalil|natija|skrin)/[^`\s]+|[\w.-]+\.(?:csv|jsonl?|md))`',s)):
        if x in('README.md','package.json'): continue            # dalil emas, loyihada yo'q fayllarning nomi
        n+=1; ok=bool(glob.glob(A+x)) or any(fnmatch.fnmatch(z,x) or fnmatch.fnmatch(z,'natija/'+x) for z in Z) or os.path.exists(A+'dalil/'+x)
        if not ok: yoq.append((h,'dalil',x))
print('tekshirildi',n,'yo‘q',len(yoq)); [print(' ',*y) for y in yoq]
