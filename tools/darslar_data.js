// Ishlatish: node tools/darslar_data.js gen/data/darslar.json darslar/*.html
// Dars ilovalaridan S (taqdimot), Q (test), LB (kutubxona) massivlarini ajratadi. Fayl kodi ishga tushirilmaydi: faqat literal vm ichida baholanadi.
const fs=require('fs'),vm=require('vm');
function lit(js,name){const m=new RegExp('(?:const|let|var) '+name+'\\s*=\\s*\\[').exec(js);if(!m)return null;
 let i=m.index+m[0].length-1,d=0,q=null,esc=false;for(let k=i;k<js.length;k++){const c=js[k];
  if(q){if(esc)esc=false;else if(c=='\\')esc=true;else if(c==q)q=null;continue}
  if(c=='"'||c=="'"||c=='`'){q=c;continue}if(c=='[')d++;else if(c==']'){d--;if(d==0){return vm.runInNewContext('('+js.slice(i,k+1)+')',{},{timeout:500})}}}return null}
const out={};
for(const f of process.argv.slice(3)){const s=fs.readFileSync(f,'utf8');const js=[...s.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]).sort((a,b)=>b.length-a.length)[0]||'';
 const n=+(f.match(/mavzu(\d+)\.html/)||[])[1];const r={file:f.split('/').pop()};for(const k of ['S','Q','LB']){try{r[k]=lit(js,k)}catch(e){r[k+'_err']=String(e)}}
 const sims=[...s.matchAll(/<div id="s(\d)"[^>]*>\s*<p>([\s\S]*?)<\/p>/g)].map(m=>m[2]);r.sims=sims;out[n]=r}
fs.writeFileSync(process.argv[2],JSON.stringify(out,null,1));
