/* ---------- SIMULYATSIYA ---------- */
/* §46–§58 darslari uchun umumiy simulyatsiya to‘plami (tools/yangi_dars). Har bir simulyatsiya: K[kit](c,t,tx,v,st,o) → natija matni. */
const arw=(c,x,y,dx,dy,col)=>{const l=Math.hypot(dx,dy);if(l<3)return;c.strokeStyle=col;c.fillStyle=col;c.lineWidth=3;c.beginPath();c.moveTo(x,y);c.lineTo(x+dx,y+dy);c.stroke();const a=Math.atan2(dy,dx);c.beginPath();c.moveTo(x+dx,y+dy);c.lineTo(x+dx-9*Math.cos(a-.4),y+dy-9*Math.sin(a-.4));c.lineTo(x+dx-9*Math.cos(a+.4),y+dy-9*Math.sin(a+.4));c.closePath();c.fill()};
const fm=x=>String(x).replace('.',','),SL=(id,fn)=>{let t=0;(function f(){if(!$('#'+id).offsetParent||document.hidden){requestAnimationFrame(f);return}t+=.016;try{fn(t,getComputedStyle(document.body).color)}catch(e){}requestAnimationFrame(f)})()};
const f2=(x,d)=>{d=d==null?2:d;const a=Math.abs(x);if(a!==0&&(a<Math.pow(10,-d)||a>=1e6)){const e=Math.floor(Math.log10(a)),m=x/Math.pow(10,e);return fm(m.toFixed(2))+'·10'+String(e).replace('-','⁻').replace(/\d/g,q=>'⁰¹²³⁴⁵⁶⁷⁸⁹'[q])}return fm(+x.toFixed(d))};
const TXT=(c,s,x,y,col,f)=>{c.fillStyle=col;c.font=f||'bold 14px sans-serif';c.fillText(s,x,y)};
const RND=k=>{const x=Math.sin(k*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const DOT=(c,x,y,r,col)=>{c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,7);c.fill()};
const MAG=(c,x,y,w,h,vert)=>{c.fillStyle='#d93c3c';vert?c.fillRect(x,y,w,h/2):c.fillRect(x,y,w/2,h);c.fillStyle='#0b78d1';vert?c.fillRect(x,y+h/2,w,h/2):c.fillRect(x+w/2,y,w/2,h);c.fillStyle='#fff';c.font='bold 16px sans-serif';vert?(c.fillText('N',x+w/2-6,y+h/4+6),c.fillText('S',x+w/2-6,y+3*h/4+6)):(c.fillText('N',x+w/4-6,y+h/2+6),c.fillText('S',x+3*w/4-6,y+h/2+6))};
const BFIELD=(c,x0,y0,x1,y1,into,col)=>{c.strokeStyle=col||'rgba(11,120,209,.55)';c.fillStyle=col||'rgba(11,120,209,.55)';c.lineWidth=1.5;for(let x=x0;x<=x1;x+=40)for(let y=y0;y<=y1;y+=40){if(into){c.beginPath();c.moveTo(x-5,y-5);c.lineTo(x+5,y+5);c.moveTo(x+5,y-5);c.lineTo(x-5,y+5);c.stroke()}else DOT(c,x,y,3,c.fillStyle)}};
const K={
/* Elektroliz vannasi: o={ion,an,col,k(mg/C),gaz,raf,yuza(sm²),rho(g/sm³)} ; v.I (A) */
vanna(c,t,tx,v,st,o){const I=v.I,k=o.k||.329,T=st.T*60,q=I*T,m=k*q;
c.strokeStyle=tx;c.lineWidth=2;c.strokeRect(140,80,420,190);c.fillStyle='rgba(74,144,226,.25)';c.fillRect(141,110,418,159);
const dep=o.gaz?0:Math.min(26,m/400);c.fillStyle='#777';c.fillRect(200,60,22,190);c.fillStyle=o.raf?'#8a6a4a':'#888';c.fillRect(478,60,22,190);
if(!o.gaz){c.fillStyle=o.col||'#b87333';c.fillRect(478-dep,110,dep,140);if(o.raf){const lost=Math.min(18,m/550);c.fillStyle='#777';c.fillRect(200,110,22-lost,140)}}
TXT(c,'Anod (+)',175,52,'#d93c3c');TXT(c,'Katod (−)',455,52,'#0b78d1');c.strokeStyle=tx;c.beginPath();c.moveTo(211,60);c.lineTo(211,25);c.lineTo(489,25);c.lineTo(489,60);c.stroke();c.fillStyle=tx;c.fillRect(330,15,6,20);c.fillRect(342,20,4,10);TXT(c,'+',318,14,'#d93c3c');TXT(c,'−',350,14,'#0b78d1');
for(let i=0;i<28;i++){const plus=i%2==0,sp=(st.on?I*.012:0),y=125+RND(i)*130,ph=(RND(i+50)+t*sp*(plus?1:1))%1,x=plus?232+ph*236:468-ph*236;
DOT(c,x,y,plus?6:5,plus?(o.col||'#b87333'):'#16a34a');c.fillStyle='#fff';c.font='bold 9px sans-serif';c.fillText(plus?'+':'−',x-3,y+3)}
if(o.gaz&&st.T>0){for(let i=0;i<Math.min(40,st.T*I*4);i++){const y=250-((t*60+i*37)%140);DOT(c,470-RND(i)*10,y,3,'rgba(255,255,255,.8)');if(i%2==0)DOT(c,230+RND(i+9)*10,y,3,'rgba(255,255,255,.8)')}}
TXT(c,'● '+(o.ion||'Cu²⁺')+' → katod',150,292,o.col||'#b87333');TXT(c,'● '+(o.an||'SO₄²⁻')+' → anod',400,292,'#16a34a');
if(o.gaz){const VH=q/(2*96485)*22.4*1000;return 'q = It = '+f2(q,0)+' C → katodda H₂: '+f2(VH,1)+' ml, anodda O₂: '+f2(VH/2,1)+' ml (n.sh.). Vodorod hajmi kisloroddan 2 marta ko‘p.'}
let s='I = '+fm(I)+' A, t = '+f2(T/60,1)+' min → q = It = '+f2(q,0)+' C, m = kIt = '+f2(m,0)+' mg';if(o.yuza){const d=m/1000/(o.rho*o.yuza)*1e4;s+=', qoplama qalinligi d = m/(ρS) ≈ '+f2(d,1)+' μm'}return s+'.'},
/* Faradeyning II qonuni: ketma-ket ulangan vannalar. o.L=[[nom,M,n,rang]] ; v.I, v.t (min) */
seriya(c,t,tx,v,st,o){const q=v.I*v.t*60,F=96485,L=o.L,w=600/L.length;let s='q = '+f2(q,0)+' C; ';
L.forEach((e,i)=>{const x=50+i*w,k=e[1]/(e[2]*F),m=k*q*1000;c.strokeStyle=tx;c.lineWidth=2;c.strokeRect(x,70,w-40,120);c.fillStyle='rgba(74,144,226,.22)';c.fillRect(x+1,90,w-42,99);c.fillStyle='#777';c.fillRect(x+15,55,10,120);c.fillStyle='#888';c.fillRect(x+w-65,55,10,120);
const h=Math.min(90,m/12);c.fillStyle=e[3];c.fillRect(x+w/2-35,280-h,50,h);TXT(c,e[0]+': m = '+f2(m,0)+' mg',x,215,tx);TXT(c,'k = M/(nF) = '+f2(k*1e6,3)+' mg/C',x,235,tx,'13px sans-serif');s+=e[0]+' — '+f2(m,0)+' mg; '});
c.strokeStyle=tx;c.beginPath();c.moveTo(70,55);c.lineTo(70,30);c.lineTo(630,30);c.stroke();TXT(c,'Bir xil tok (ketma-ket ulangan)',230,22,tx);return s+'m = Mq/(nF): massalar kimyoviy ekvivalent M/n ga proporsional.'},
/* Umumiy grafik: o={x:[nom,min,max],y:[nom,min,max],L:[[f(x,v),rang,nom]],m:v=>x(marker),out:v=>matn} */
grafik(c,t,tx,v,st,o){const X0=70,Y0=260,W=590,H=220,[xn,xa,xb]=o.x,[yn,ya,yb]=o.y,px=x=>X0+(x-xa)/(xb-xa)*W,py=y=>Y0-(y-ya)/(yb-ya)*H;
c.strokeStyle=tx;c.lineWidth=1.5;c.beginPath();c.moveTo(X0,Y0-H-10);c.lineTo(X0,Y0);c.lineTo(X0+W+10,Y0);c.stroke();TXT(c,yn,X0+6,Y0-H-14,tx,'bold 13px sans-serif');TXT(c,xn,X0+W-90,Y0+32,tx,'bold 13px sans-serif');
c.font='11px sans-serif';for(let i=0;i<=4;i++){const xv=xa+(xb-xa)*i/4,yv=ya+(yb-ya)*i/4;c.fillStyle=tx;c.fillText(f2(xv,2),px(xv)-10,Y0+15);c.fillText(f2(yv,2),X0-52,py(yv)+4);c.strokeStyle='rgba(128,128,128,.25)';c.beginPath();c.moveTo(px(xv),Y0);c.lineTo(px(xv),Y0-H);c.moveTo(X0,py(yv));c.lineTo(X0+W,py(yv));c.stroke()}
o.L.forEach((L,j)=>{c.strokeStyle=L[1];c.lineWidth=3;c.beginPath();let on=false;for(let i=0;i<=300;i++){const x=xa+(xb-xa)*i/300,y=L[0](x,v);if(!isFinite(y)){on=false;continue}const Y=Math.max(Y0-H-5,Math.min(Y0,py(y)));on?c.lineTo(px(x),Y):c.moveTo(px(x),Y);on=true}c.stroke();if(L[2])TXT(c,L[2],X0+W-200,Y0-H+18+j*18,L[1],'bold 13px sans-serif')});
if(o.m){const x=o.m(v),y=o.L[0][0](x,v);if(isFinite(y)){DOT(c,px(x),Math.max(Y0-H,py(y)),7,'#e0a030');c.setLineDash([4,4]);c.strokeStyle='#e0a030';c.beginPath();c.moveTo(px(x),Y0);c.lineTo(px(x),py(y));c.lineTo(X0,py(y));c.stroke();c.setLineDash([])}}
return o.out?o.out(v):''},
/* Erkin molekulalarning ionlarga ajralishi (dissotsiatsiya); v.T (°C), v.c (nisbiy konsentratsiya) */
dissot(c,t,tx,v,st,o){const a=Math.min(.95,.25+v.T/200),n=Math.round(10+v.c*4);c.strokeStyle=tx;c.lineWidth=2;c.strokeRect(120,40,460,230);c.fillStyle='rgba(74,144,226,.2)';c.fillRect(121,41,458,228);let ion=0;
for(let i=0;i<n;i++){const x=150+((RND(i)*400+t*20*(RND(i+3)-.5)+800)%400),y=60+((RND(i+7)*190+t*15*(RND(i+11)-.5)+400)%190),sp=RND(i+20)<a;if(sp){ion++;const d=10+4*Math.sin(t*3+i);DOT(c,x-d,y,7,'#d97706');DOT(c,x+d,y,7,'#16a34a');c.fillStyle='#fff';c.font='bold 10px sans-serif';c.fillText('+',x-d-3,y+4);c.fillText('−',x+d-3,y+4)}else{DOT(c,x-5,y,7,'#d97706');DOT(c,x+5,y,7,'#16a34a')}}
TXT(c,'Na⁺ (kation)',130,290,'#d97706');TXT(c,'Cl⁻ (anion)',260,290,'#16a34a');TXT(c,'Dissotsiatsiya darajasi α ≈ '+Math.round(a*100)+'%',380,290,tx);
return 'T = '+v.T+' °C: '+n+' ta molekuladan '+ion+' tasi ionlarga ajraldi. Harorat oshsa, dissotsiatsiya kuchayadi — elektrolit qarshiligi kamayadi.'},
/* Gaz razryadi naychasi: v.U (kV), v.N (ionlovchi omil) ; o.chaqmoq */
razryad(c,t,tx,v,st,o){if(o.chaqmoq){const W=v.q*v.U*1e6;c.fillStyle='#1d2b44';c.fillRect(0,0,700,300);c.fillStyle='#64748b';c.beginPath();c.ellipse(350,40,260,40,0,0,7);c.fill();c.fillStyle='#3f6212';c.fillRect(0,270,700,30);
if((t*1.3)%3<.35){c.strokeStyle='#fde68a';c.lineWidth=4;c.beginPath();let x=350,y=75;c.moveTo(x,y);for(let i=0;i<12;i++){x+=(RND(i+Math.floor(t*1.3/3)*13)-.5)*70;y+=16;c.lineTo(x,y)}c.stroke();c.fillStyle='rgba(253,230,138,.15)';c.fillRect(0,0,700,300)}
TXT(c,'U = '+v.U+' MV, q = '+v.q+' C',20,140,'#fff');return 'Chaqmoq energiyasi W = qU = '+f2(W,0)+' J ≈ '+f2(W/3.6e6,0)+' kW·soat. Uchqun razryadi — mustaqil razryad.'}
const Uth=o.Uth||3,self=v.U>=Uth,I=self?2+(v.U-Uth)*3:Math.min(v.N,v.U/Uth*v.N);c.strokeStyle=tx;c.lineWidth=2;c.beginPath();c.ellipse(350,150,280,60,0,0,7);c.stroke();
if(self){const g=c.createLinearGradient(100,0,600,0);g.addColorStop(0,'rgba(236,72,153,.15)');g.addColorStop(.5,'rgba(236,72,153,'+Math.min(.65,.25+(v.U-Uth)*.08)+')');g.addColorStop(1,'rgba(236,72,153,.15)');c.fillStyle=g;c.beginPath();c.ellipse(350,150,270,52,0,0,7);c.fill()}
c.fillStyle='#777';c.fillRect(85,115,14,70);c.fillRect(601,115,14,70);TXT(c,'−',86,105,'#0b78d1');TXT(c,'+',603,105,'#d93c3c');
const ne=self?40:Math.round(4+v.N*2);for(let i=0;i<ne;i++){const sp=.25+v.U*.06,x=110+((RND(i)*480+t*sp*160)%480),y=105+RND(i+5)*90;DOT(c,x,y,3,'#0b78d1');DOT(c,590-((RND(i+9)*480+t*sp*50)%480),105+RND(i+13)*90,4,'#d93c3c')}
if(!self){c.strokeStyle='#e0a030';c.lineWidth=2;for(let i=0;i<5;i++){const x=150+i*90,y=40+((t*40+i*20)%20);arw(c,x,y-20,10,25,'#e0a030')}TXT(c,'ionlovchi (alanga, nurlanish)',230,20,'#e0a030')}
return 'U = '+fm(v.U)+' kV: '+(self?'mustaqil razryad — elektronlar to‘qnashib yangi ionlar hosil qiladi (zarbli ionlanish), gaz shu’lalanadi. ':'nomustaqil razryad — tok faqat tashqi ionlovchi ta’sirida bor; ionlovchi olinsa, tok to‘xtaydi. ')+'Shartli tok I ≈ '+f2(I,1)+' (nisbiy birlik).'},
/* To‘g‘ri tokning magnit maydoni (kesim): v.I (A, ishorali), v.r (cm) */
simB(c,t,tx,v,st,o){const I=v.I,r=v.r/100,B=2e-7*Math.abs(I)/r,cx=350,cy=150;for(let k=1;k<=5;k++){c.strokeStyle='rgba(11,120,209,'+(Math.min(.9,Math.abs(I)/10)*(1.1-k*.18))+')';c.lineWidth=2;c.beginPath();c.arc(cx,cy,k*26,0,7);c.stroke();if(I)arw(c,cx+k*26,cy,0,(I>0?-1:1)*12,'rgba(11,120,209,.7)')}
c.fillStyle='#b87333';c.beginPath();c.arc(cx,cy,14,0,7);c.fill();c.strokeStyle='#fff';c.lineWidth=3;if(I>0){DOT(c,cx,cy,4,'#fff')}else if(I<0){c.beginPath();c.moveTo(cx-6,cy-6);c.lineTo(cx+6,cy+6);c.moveTo(cx+6,cy-6);c.lineTo(cx-6,cy+6);c.stroke()}
const R=Math.min(140,v.r*13),ax=cx+R,ay=cy;c.save();c.translate(ax,ay);const ang=I?Math.atan2(I>0?-1:1,0)*Math.min(1,B/2e-5)+Math.PI/2*(1-Math.min(1,B/2e-5))*0:0;c.rotate(I?(I>0?-Math.PI/2:Math.PI/2)*Math.min(1,B/1e-5):0);c.fillStyle='#d93c3c';c.beginPath();c.moveTo(0,-22);c.lineTo(6,0);c.lineTo(-6,0);c.fill();c.fillStyle='#0b78d1';c.beginPath();c.moveTo(0,22);c.lineTo(6,0);c.lineTo(-6,0);c.fill();c.restore();
TXT(c,I>0?'⊙ tok bizga qarab':I<0?'⊗ tok bizdan':'tok yo‘q',20,30,tx);TXT(c,'r = '+v.r+' cm',ax-20,ay+40,tx);
return 'B = μ₀I/(2πr) = 2·10⁻⁷·'+Math.abs(I)+'/'+fm(r)+' = '+f2(B*1e6,1)+' μT. Maydon chiziqlari — konsentrik aylanalar; yo‘nalishi parma qoidasi bilan topiladi.'},
/* Solenoid yoki halqa: v.I, v.N, v.l (cm) ; o.halqa → v.R (cm) */
solenoid(c,t,tx,v,st,o){if(o.halqa){const R=v.R/100,B=4e-7*Math.PI*v.I*(v.N||1)/(2*R);c.strokeStyle='#b87333';c.lineWidth=6;c.beginPath();c.ellipse(350,150,30,Math.min(120,v.R*8),0,0,7);c.stroke();for(let k=1;k<=3;k++){c.strokeStyle='rgba(11,120,209,.6)';c.lineWidth=2;c.beginPath();c.ellipse(350,150,60+k*50,30+k*25,0,0,7);c.stroke()}arw(c,250,150,200,0,'#0b78d1');TXT(c,'B',455,140,'#0b78d1');return 'Halqa markazida B = μ₀NI/(2R) = '+f2(B*1e3,3)+' mT. O‘ng qo‘l qoidasi: barmoqlar tok bo‘ylab — bosh barmoq B yo‘nalishini ko‘rsatadi.'}
const l=v.l/100,n=v.N/l,B=4e-7*Math.PI*n*v.I,x0=180,x1=520,turns=Math.min(40,Math.round(v.N/10));c.strokeStyle='rgba(11,120,209,.55)';c.lineWidth=2;for(let k=-2;k<=2;k++){c.beginPath();c.moveTo(80,150+k*16);c.lineTo(620,150+k*16);c.stroke();arw(c,600,150+k*16,18,0,'rgba(11,120,209,.8)')}
for(let k=0;k<turns;k++){const x=x0+(x1-x0)*k/(turns-1||1);c.strokeStyle='#b87333';c.lineWidth=4;c.beginPath();c.ellipse(x,150,8,60,0,0,7);c.stroke()}
const ph=(t*Math.min(3,v.I))%1;DOT(c,x0+(x1-x0)*ph,90,5,'#e0a030');TXT(c,'S',150,155,'#0b78d1');TXT(c,'N',540,155,'#d93c3c');
return 'n = N/l = '+f2(n,0)+' 1/m; B = μ₀nI = '+f2(B*1e3,2)+' mT. Solenoid ichida maydon bir jinsli, tashqarida — tasmali magnitnikiga o‘xshash.'},
/* Amper kuchi: v.I, v.B (T), v.L (cm), v.a (°) */
amper(c,t,tx,v,st,o){const F=v.I*v.B*v.L/100*Math.sin(v.a*Math.PI/180);MAG(c,250,20,200,40,false);c.fillStyle='#0b78d1';c.fillRect(250,240,200,40);c.fillStyle='#d93c3c';c.fillRect(250,20,200,40);TXT(c,'N',340,46,'#fff');TXT(c,'S',342,266,'#fff');
for(let x=270;x<=430;x+=40){arw(c,x,68,0,160,'rgba(11,120,209,.35)')}
const sw=Math.max(-40,Math.min(40,F*8)),cx=350,cy=150;c.save();c.translate(cx+sw,cy);c.rotate(-(90-v.a)*Math.PI/180);c.fillStyle='#b87333';c.fillRect(-150,-5,300,10);if(v.I)arw(c,-100,-14,200*Math.sign(v.I),0,'#e0a030');c.restore();
if(F)arw(c,cx+sw,cy,Math.sign(F)*Math.min(140,Math.abs(F)*60+20),0,'#16a34a');TXT(c,'F',cx+sw+Math.sign(F)*Math.min(160,Math.abs(F)*60+40),cy-8,'#16a34a');TXT(c,'B ↓',460,150,'#0b78d1');TXT(c,'I',cx-120,cy-30,'#e0a030');
return 'F = IBL·sin α = '+fm(v.I)+'·'+fm(v.B)+'·'+fm(v.L/100)+'·sin '+v.a+'° = '+f2(F,3)+' N. Yo‘nalish — chap qo‘l qoidasi.'},
/* Ikki parallel tokli sim: v.I1, v.I2 (ishorali), v.d (cm) */
ikkisim(c,t,tx,v,st,o){const F=2e-7*v.I1*v.I2/(v.d/100),att=F>0,d=Math.min(260,v.d*12+40),x1=350-d/2,x2=350+d/2,sh=Math.min(10,Math.abs(F)*2e5)*(att?1:-1)*Math.abs(Math.sin(t*2));
[[x1+sh,v.I1],[x2-sh,v.I2]].forEach(([x,I])=>{c.strokeStyle='#b87333';c.lineWidth=8;c.beginPath();c.moveTo(x,40);c.quadraticCurveTo(x,150,x,260);c.stroke();if(I)arw(c,x+14,I>0?200:100,0,(I>0?-1:1)*80,'#e0a030');TXT(c,'I = '+Math.abs(I)+' A',x+22,150,'#e0a030')});
if(F){arw(c,x1+sh,150,att?50:-50,0,'#16a34a');arw(c,x2-sh,150,att?-50:50,0,'#16a34a')}
TXT(c,att?'Bir tomonga oqayotgan toklar — tortishadi':'Qarama-qarshi toklar — itarishadi',190,290,tx);
return 'F/L = μ₀I₁I₂/(2πd) = 2·10⁻⁷·'+Math.abs(v.I1)+'·'+Math.abs(v.I2)+'/'+fm(v.d/100)+' = '+f2(Math.abs(F)*1e6,2)+' μN/m ('+(att?'tortishish':'itarishish')+').'},
/* Relslardagi o‘tkazgich: v.I, v.B, v.L (cm), v.s (cm) ; o.eyuk → v.v (m/s) */
ish(c,t,tx,v,st,o){const L=v.L/100;c.fillStyle='rgba(11,120,209,.08)';c.fillRect(60,60,600,180);BFIELD(c,80,80,640,220,true);c.fillStyle='#777';c.fillRect(60,70,600,8);c.fillRect(60,222,600,8);c.fillStyle=tx;c.fillRect(60,70,8,160);
if(o.eyuk){const e=v.B*L*v.v,x=100+((t*v.v*60)%520);c.fillStyle='#b87333';c.fillRect(x,64,10,172);arw(c,x+5,150,60,0,'#16a34a');TXT(c,'v',x+70,145,'#16a34a');if(e)arw(c,x+20,200,0,-110,'#e0a030');DOT(c,40,150,10,e>.05?'#fde047':'#555');
return 'ε = BLv = '+fm(v.B)+'·'+fm(L)+'·'+fm(v.v)+' = '+f2(e,3)+' V. Induksion tok yo‘nalishi — o‘ng qo‘l qoidasi; Lens qoidasiga ko‘ra u harakatga qarshilik qiladi.'}
const s=v.s/100,F=v.I*v.B*L,A=F*s,ph=Math.min(1,(t%5)/3),x=100+ph*Math.min(480,v.s*12);c.fillStyle='#b87333';c.fillRect(x,64,10,172);arw(c,x+5,150,60,0,'#16a34a');TXT(c,'F',x+70,145,'#16a34a');arw(c,x-12,210,0,-100,'#e0a030');TXT(c,'I',x-30,170,'#e0a030');c.setLineDash([5,5]);c.strokeStyle=tx;c.strokeRect(100,85,x-100,130);c.setLineDash([]);
return 'F = IBL = '+f2(F,3)+' N; A = F·s = IBLs = '+f2(A,4)+' J; ΔΦ = BLs = '+f2(v.B*L*s,4)+' Wb, A = IΔΦ.'},
/* Magnit maydonda zaryadli zarra: v.v (10⁶ m/s), v.B (mT), v.z (0 — elektron, 1 — proton) ; o.spektr, o.spiral → v.a */
lorens(c,t,tx,v,st,o){const e=1.602e-19,m=v.z?1.673e-27:9.109e-31,B=v.B/1000,vv=v.v*1e6,r=m*vv/(e*B),T=2*Math.PI*m/(e*B);BFIELD(c,40,30,660,280,true);
if(o.spektr){const ions=[['¹H⁺',1],['²H⁺',2],['³He⁺',3],['⁴He⁺',4]];c.fillStyle=tx;c.fillRect(80,270,560,6);ions.forEach(([n,A],i)=>{const R=A*1.673e-27*vv/(e*B),px=Math.min(260,R*1200);c.strokeStyle=['#0b78d1','#16a34a','#e0a030','#d93c3c'][i];c.lineWidth=2.5;c.beginPath();c.arc(100+px,270,px,Math.PI,Math.PI+Math.PI*Math.min(1,(t%4)/2),false);c.stroke();TXT(c,n,100+2*px-10,292,c.strokeStyle)});
return 'Mass-spektrometr: r = mv/(qB) — og‘ir ion kattaroq radiusli yoy chizadi. Plastinkaga tushish nuqtasi x = 2r.'}
const R=Math.max(8,Math.min(120,r*(v.z?350:6000))),cx=350,cy=155,w=2*Math.PI/4,a=t*w;
if(o.spiral){const al=v.a*Math.PI/180,pitch=2*Math.PI*r*Math.cos(al)/Math.sin(al||1e-3);c.strokeStyle='#e0a030';c.lineWidth=2;c.beginPath();for(let k=0;k<=400;k++){const ph=k/400*6*Math.PI,x=60+k*1.45,y=cy+R*Math.sin(al)*Math.cos(ph)*.9;k?c.lineTo(x,y):c.moveTo(x,y)}c.stroke();arw(c,60,40,600,0,'#0b78d1');TXT(c,'B',640,30,'#0b78d1');
return 'v burchak α = '+v.a+'° bilan kirsa, zarra spiral chizadi: r = mv·sin α/(qB) = '+f2(r*Math.sin(al),4)+' m, qadam h = 2πmv·cos α/(qB) = '+f2(Math.abs(2*Math.PI*m*vv*Math.cos(al)/(e*B)),4)+' m.'}
c.strokeStyle='rgba(224,160,48,.6)';c.lineWidth=2;c.beginPath();c.arc(cx,cy,R,0,7);c.stroke();const sg=v.z?1:-1,px=cx+R*Math.cos(sg*a),py=cy+R*Math.sin(sg*a);DOT(c,px,py,8,v.z?'#d93c3c':'#0b78d1');c.fillStyle='#fff';c.font='bold 11px sans-serif';c.fillText(v.z?'+':'−',px-3,py+4);
arw(c,px,py,-Math.sin(sg*a)*50*sg,Math.cos(sg*a)*50*sg,'#16a34a');arw(c,px,py,(cx-px)/R*40,(cy-py)/R*40,'#d93c3c');TXT(c,'v',px-Math.sin(sg*a)*60*sg,py+Math.cos(sg*a)*60*sg,'#16a34a');TXT(c,'F',px+(cx-px)/R*50,py+(cy-py)/R*50,'#d93c3c');
return (v.z?'Proton':'Elektron')+': F = qvB = '+f2(e*vv*B,2)+' N; r = mv/(qB) = '+f2(r,4)+' m; T = 2πm/(qB) = '+f2(T,2)+' s (tezlikka bog‘liq emas).'},
/* Doimiy tok dvigateli (ramka): v.I, v.B, v.N, v.S (sm²) ; o.asbob — prujinali o‘lchov asbobi, o.nokol — kollektorsiz */
motor(c,t,tx,v,st,o){const S=v.S/1e4,Mm=v.N*v.B*v.I*(o.mA?1e-3:1)*S;st.a=st.a||0;st.w=st.w||0;
if(o.asbob){const ang=Math.max(-1.2,Math.min(1.2,Mm/(o.k||2e-4)*.02));MAG(c,150,90,400,120,false);c.fillStyle='#ddd';c.fillRect(300,110,100,80);c.strokeStyle=tx;c.lineWidth=3;c.beginPath();c.moveTo(350,150);c.lineTo(350+160*Math.sin(ang),150-160*Math.cos(ang));c.stroke();c.beginPath();c.arc(350,150,165,-Math.PI/2-1.3,-Math.PI/2+1.3);c.stroke();
return 'Magnitoelektrik asbob: tok ramkasini burovchi moment M = NBIS = '+f2(Mm,5)+' N·m prujina momenti bilan muvozanatlashadi — burilish burchagi tokka proporsional.'}
const mom=Mm*(o.nokol?Math.sin(st.a):Math.abs(Math.sin(st.a))+.05);st.w+=(mom*4000-st.w*.6)*.016;st.a+=st.w*.016;MAG(c,40,90,620,120,false);c.fillStyle='rgba(255,255,255,.0)';
const ca=Math.cos(st.a);c.strokeStyle='#b87333';c.lineWidth=6;c.strokeRect(350-110*Math.abs(ca),70,220*Math.abs(ca)+2,160);c.fillStyle=ca>0?'#e0a030':'#16a34a';c.fillRect(340,240,20,20);TXT(c,'kollektor',330,285,tx);
return 'Maksimal moment M = NBIS = '+v.N+'·'+fm(v.B)+'·'+fm(v.I)+'·'+f2(S,4)+' = '+f2(Mm,4)+' N·m. '+(o.nokol?'Kollektorsiz ramka faqat tebranadi — moment yo‘nalishi har yarim aylanishda almashadi.':'Kollektor har yarim aylanishda tok yo‘nalishini almashtirib, aylanishni uzluksiz qiladi.')},
/* Elektromagnit induksiya: magnit g‘altakka kiritiladi. v.v (m/s), v.N ; o.halqa — Lens halqasi */
induksiya(c,t,tx,v,st,o){const x=Math.sin(t*v.v)*120,dx=Math.cos(t*v.v)*v.v,e=dx*v.N*.004;
if(o.halqa){const cx=350;c.strokeStyle='#999';c.lineWidth=10;c.beginPath();c.ellipse(cx,150,12,55,0,0,7);c.stroke();const rx=cx+Math.max(0,-x*.15)*(dx<0?1:.3);MAG(c,cx-260+x,125,140,50,false);c.strokeStyle='#b87333';c.lineWidth=6;c.beginPath();c.ellipse(rx+40,150,10,45,0,0,7);c.stroke();
if(Math.abs(dx)>.2)arw(c,rx+40,90,0,dx>0?-30:30,'#e0a030');TXT(c,dx>0?'magnit yaqinlashmoqda — halqa itariladi':'magnit uzoqlashmoqda — halqa tortiladi',200,280,tx);
return 'Lens qoidasi: halqadagi induksion tok o‘z magnit maydoni bilan uni hosil qilgan magnit oqimi o‘zgarishiga qarshilik qiladi.'}
for(let k=0;k<12;k++){c.strokeStyle='#b87333';c.lineWidth=4;c.beginPath();c.ellipse(380+k*14,150,7,50,0,0,7);c.stroke()}MAG(c,120+x,128,130,44,false);
c.strokeStyle=tx;c.lineWidth=2;c.beginPath();c.arc(450,260,30,Math.PI,0);c.stroke();const ga=Math.max(-1.3,Math.min(1.3,e*3));c.beginPath();c.moveTo(450,260);c.lineTo(450+26*Math.sin(ga),260-26*Math.cos(ga));c.stroke();TXT(c,'G',443,285,tx);
return 'ε = −N·ΔΦ/Δt: magnit tezroq harakatlansa yoki o‘ramlar soni N ko‘p bo‘lsa, galvanometr ko‘proq buriladi (εmax ≈ '+f2(Math.abs(v.v*v.N*.004),2)+' V, nisbiy). Magnit to‘xtasa — tok yo‘q.'},
/* O‘zinduksiya: RL zanjir. v.L (H), v.R (Ω), v.E (V) ; o.off — uzish */
ozind(c,t,tx,v,st,o){const tau=v.L/v.R,I0=v.E/v.R,T=st.T,I=o.off?I0*Math.exp(-T/tau):I0*(1-Math.exp(-T/tau));
const X0=330,Y0=250,W=340,H=180;c.strokeStyle=tx;c.lineWidth=1.5;c.beginPath();c.moveTo(X0,Y0-H);c.lineTo(X0,Y0);c.lineTo(X0+W,Y0);c.stroke();TXT(c,'I, A',X0+5,Y0-H-5,tx);TXT(c,'t, s',X0+W-30,Y0+18,tx);
c.strokeStyle='#0b78d1';c.lineWidth=3;c.beginPath();const tm=5*tau;for(let i=0;i<=200;i++){const tt=tm*i/200,y=o.off?I0*Math.exp(-tt/tau):I0*(1-Math.exp(-tt/tau));const px=X0+i/200*W,py=Y0-y/I0*H*.9;i?c.lineTo(px,py):c.moveTo(px,py)}c.stroke();
if(!o.off){c.strokeStyle='#e0a030';c.beginPath();c.moveTo(X0,Y0-H*.9);c.lineTo(X0+W,Y0-H*.9);c.stroke()}DOT(c,X0+Math.min(1,T/tm)*W,Y0-I/I0*H*.9,7,'#d93c3c');
const lampL=I/I0,lampR=o.off?0:(T>0?1:0);DOT(c,90,110,26,'rgba(253,224,71,'+(o.off?lampL:lampL)+')');c.strokeStyle=tx;c.beginPath();c.arc(90,110,26,0,7);c.stroke();TXT(c,'L bilan',60,160,tx);
if(!o.off){DOT(c,210,110,26,'rgba(253,224,71,'+lampR+')');c.beginPath();c.arc(210,110,26,0,7);c.stroke();TXT(c,'R bilan',182,160,tx)}
return 'τ = L/R = '+f2(tau,3)+' s; I = '+f2(I,3)+' A; '+(o.off?'zanjir uzilganda o‘zinduksiya EYuK toki birdan yo‘qolishiga to‘sqinlik qiladi':'ulanganda g‘altakli tarmoqdagi lampa kechikib yonadi')+'. Magnit maydon energiyasi W = LI²/2 = '+f2(v.L*I*I/2,4)+' J.'},
/* Moddalarning magnit xossalari: v.m (0 dia, 1 para, 2 ferro), v.B0 (mT) ; o.hist — gisterezis */
ferro(c,t,tx,v,st,o){if(o.hist){const X0=350,Y0=150,Hm=v.H;c.strokeStyle=tx;c.lineWidth=1.5;c.beginPath();c.moveTo(80,Y0);c.lineTo(620,Y0);c.moveTo(X0,30);c.lineTo(X0,270);c.stroke();TXT(c,'B',X0+6,40,tx);TXT(c,'H',600,Y0-8,tx);
const br=Math.tanh(Hm/3);c.strokeStyle='#d93c3c';c.lineWidth=3;[1,-1].forEach(sg=>{c.beginPath();for(let i=0;i<=100;i++){const h=-Hm+2*Hm*i/100,B=Math.tanh((sg*h+.6*Math.min(1,Hm/3))*1.1);const px=X0+sg*h*240/10,py=Y0-B*100*br;i?c.lineTo(px,py):c.moveTo(px,py)}c.stroke()});
return 'Gisterezis halqasi (sifatiy): tashqi maydon olingach ferromagnetikda qoldiq magnitlanish qoladi. Yumshoq temir — tor halqa (transformator o‘zagi), po‘lat — keng halqa (doimiy magnit).'}
const mu=[.99995,1.0004,500][v.m],names=['Diamagnetik (mis, suv)','Paramagnetik (alyuminiy, havo)','Ferromagnetik (temir)'][v.m],B=mu*v.B0;
c.fillStyle=['#b87333','#c0c6cc','#555'][v.m];c.fillRect(280,95,140,110);for(let k=-3;k<=3;k++){const y=150+k*30,pull=v.m==2?(k*30)*(-.55):v.m==1?-k*2:k*6;c.strokeStyle='rgba(11,120,209,.7)';c.lineWidth=v.m==2&&Math.abs(k)<=2?3:1.8;c.beginPath();c.moveTo(40,y);c.bezierCurveTo(200,y,240,y+pull,350,y+pull);c.bezierCurveTo(460,y+pull,500,y,660,y);c.stroke()}
TXT(c,names,240,250,tx);return names+': μ ≈ '+fm(mu)+'; B = μB₀ = '+f2(B,v.m==2?0:4)+' mT. '+(v.m==2?'Ferromagnetik maydon chiziqlarini o‘ziga «tortadi» — maydonni yuzlab marta kuchaytiradi.':v.m==1?'Maydon juda oz kuchayadi; magnitga sust tortiladi.':'Maydon juda oz susayadi; magnitdan sust itariladi.')}
};
const SIMS=__SIMS__;
SIMS.forEach((s,i)=>{const b=document.createElement('button');b.textContent=(i+1)+'. '+s.n;b.onclick=()=>{SIMS.forEach((_,j)=>$('#s'+(j+1)).hidden=j!=i);[...$('#sn').children].forEach(z=>z.classList.toggle('on',z==b))};if(!i)b.classList.add('on');$('#sn').append(b)});
const simV=i=>{const v={};SIMS[i].p.forEach(p=>{v[p[0]]=+$('#s'+(i+1)+p[0]).value});return v};
SIMS.forEach((s,i)=>{const n=i+1,c=hd($('#c'+n)),st={on:!s.run,T:0};if(s.run){$('#go'+n).onclick=()=>{st.on=!st.on;$('#go'+n).textContent=st.on?'⏸ To‘xtatish':'▶ Boshlash'};$('#rs'+n).onclick=()=>{st.on=false;st.T=0;$('#go'+n).textContent='▶ Boshlash'}}
SL('c'+n,(t,tx)=>{const v=simV(i);s.p.forEach(p=>$('#s'+n+p[0]+'v').textContent=' '+fm(v[p[0]]));if(st.on&&st.T<(s.Tmax||600))st.T+=.016;c.clearRect(0,0,700,300);$('#o'+n).textContent=K[s.k](c,t,tx,v,st,s.o||{})})});
