"""§46–§58 interaktiv darslarini darslar/mavzu36.html shabloni asosida yaratadi.

Ishlatish:  python3 tools/yangi_dars/build.py .
Mazmun: tools/yangi_dars/mavzu_*.py (har bir mavzu — T[n] = dict(...)).
Shablondagi umumiy qismlar (ovoz, test motori, o'yinlar, reyting, kabinet, sertifikat, VR dvigateli) o'zgarmaydi;
mavzuga xos qismlar (slaydlar, simulyatsiyalar, video sahnalar, VR tajriba, test, o'yinlar, kutubxona) almashtiriladi.
"""
import json, math, os, re, sys, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from mavzu_a import T as TA  # noqa: E402
from mavzu_b import T as TB  # noqa: E402
from mavzu_c import T as TC  # noqa: E402

T = {**TA, **TB, **TC}
J = lambda x: json.dumps(x, ensure_ascii=False)
OLD = "Tok zichligi. Tokning ta'sirlari"


def VF(f, H, y):
    return eval(f, {"PI": math.pi, "H": H, "y": y})


def rng(p):
    lo, hi, st = p[3], p[4], p[5]
    n = int(round((hi - lo) / st))
    return [round(lo + i * st, 3) for i in range(n + 1)]


def cut(src, start, end, new, inclusive_end=False):
    """src dagi start..end oralig'ini new bilan almashtiradi (start kiradi, end kirmaydi)."""
    i = src.index(start)
    j = src.index(end, i + len(start))
    if inclusive_end:
        j += len(end)
    return src[:i] + new + src[j:]


def sims_html(sims):
    out = ['<h2>Simulyatsiyalar</h2><div class="row" id="sn"></div>']
    for i, s in enumerate(sims, 1):
        rows = "".join(  # «—» — yashirin (o'zgarmas) parametr
            f'<input type="hidden" id="s{i}{k}" value="{v}"><b id="s{i}{k}v" hidden></b>' if lab == "—" else
            f'<div class="row">{lab}: <input type="range" id="s{i}{k}" aria-label="{re.sub("<[^>]+>", "", lab)}" min="{a}" max="{b}" step="{st}" value="{v}"><b id="s{i}{k}v"></b></div>'
            for k, lab, a, b, st, v in s["p"])
        run = f'<div class="row"><button class="p" id="go{i}">▶ Boshlash</button> <button id="rs{i}">↺ Qaytadan</button></div>' if s.get("run") else ""
        out.append(f'<div id="s{i}"{" hidden" if i > 1 else ""}><p><b>{i}. {s["n"]}:</b> {s["d"]}</p>\n'
                   f'<canvas id="c{i}" width="700" height="300"></canvas>\n{rows}{run}<p><b id="o{i}"></b></p></div>')
    return '<section id="sim">\n' + "\n".join(out) + "\n</section>"


def sims_js(sims):
    items = []
    for s in sims:
        p = ",".join(J(list(x)) for x in s["p"])
        items.append("{n:%s,k:%s,o:%s,p:[%s]%s%s}" % (J(s["n"]), J(s["k"]), s.get("o", "{}"), p,
                                                     ",run:1" if s.get("run") else "", ",Tmax:%s" % s["Tmax"] if s.get("Tmax") else ""))
    return "[\n" + ",\n".join(items) + "]"


VIDEO = r"""const V=__V__;
const cv=hd($('#cv'));let vid=0,vs=0,vt0=0;const VD=9,vst={on:true,T:0};
function wrapT(t,x,y,mw,lh){let l='';t.split(' ').forEach(w=>{const n=l?l+' '+w:w;if(cv.measureText(n).width>mw&&l){cv.fillText(l,x,y);y+=lh;l=w}else l=n});cv.fillText(l,x,y)}
function loadT(cb,er){if(window.THREE)return cb();const s=document.createElement('script');s.src='../vendor/three/three.min.js';s.onload=cb;s.onerror=er;document.head.append(s)}
/* Video sahna: [sarlavha, matn, simulyatsiya raqami (0..3), {parametr:[boshi,oxiri]}] — simulyatsiya to'plami (K) animatsiya qilinadi */
function vframe(i,t){const sc=V[i],s=SIMS[(sc[2]!=null?+sc[2]:i)%SIMS.length],v={};s.p.forEach(p=>{v[p[0]]=p[5]});const w=sc[3]||{};
for(const k in w){const[a,b]=w[k],p=s.p.find(q=>q[0]==k);let x=a+(b-a)*Math.min(1,t/7);if(p)x=+(Math.round(x/p[4])*p[4]).toFixed(3);v[k]=x}
vst.T=Math.min(t*1.2,s.Tmax||600);cv.fillStyle='#0f2a44';cv.fillRect(0,0,700,380);cv.save();cv.translate(112,58);cv.scale(.68,.68);let r='';try{r=K[s.k](cv,t,'#e8f1ff',v,vst,s.o||{})}catch(e){}cv.restore();return r}
function vdraw(now){if(!vid)return;if(vs<0||(vdn&&now-vt0>8000)){vs++;if(vs>=V.length){vid=0;stopA();$('#vb').textContent="▶ Qayta ko'rish";$('#vp').style.width='100%';return}vdn=false;vt0=now;const k=vs;sayA('v'+k,V[k][1],()=>{if(vs==k)vdn=true});setTimeout(()=>{if(vs==k)vdn=true},25000)}
const i=vs,el=(vs+Math.min(1,(now-vt0)/8000))*VD,t=(now-vt0)/1000;vframe(i,t);
const g=cv.createLinearGradient(0,0,0,64);g.addColorStop(0,'rgba(0,0,0,.55)');g.addColorStop(1,'rgba(0,0,0,0)');cv.fillStyle=g;cv.fillRect(0,0,700,64);cv.fillStyle='#fff';cv.font='bold 26px sans-serif';cv.fillText((i+1)+'. '+V[i][0],22,40);
cv.fillStyle='rgba(8,25,45,.78)';cv.fillRect(0,266,700,114);cv.fillStyle='#fff';cv.font='19px sans-serif';wrapT(V[i][1],22,292,656,25);
$('#vp').style.width=(el/(VD*V.length)*100)+'%';requestAnimationFrame(vdraw)}
function vposter(){const g=cv.createLinearGradient(0,0,0,380);g.addColorStop(0,'#2c5d8f');g.addColorStop(1,'#0f3b63');cv.fillStyle=g;cv.fillRect(0,0,700,380);cv.font='64px sans-serif';__ICONS__cv.fillStyle='#fff';cv.font='bold 30px sans-serif';wrapT(__TITLE__,30,60,640,36);cv.fillStyle='rgba(8,25,45,.62)';cv.fillRect(0,266,700,114);cv.fillStyle='#fff';cv.font='22px sans-serif';cv.fillText('Boshlash tugmasini bosing: '+V.length+' ta animatsion sahna',26,310)}vposter();
$('#vb').onclick=()=>{vid=1;vs=-1;vdn=true;vt0=performance.now();$('#vb').textContent='⏳ Ijro etilmoqda';requestAnimationFrame(vdraw)};
"""

GLOB = r"""const VRP=__VRP__,VF=(H,y)=>{const PI=Math.PI;return __F__};
"""

APP = r"""let vg=0,vtm=0;
const AP=new T.Group();scene.add(AP);const apM={},gls=U.LM(0xcfe6ff,{transparent:true,opacity:.35}),cuM=U.LM(0xb87333,{metalness:.6,roughness:.35}),stM=U.LM(0x8a9299,{metalness:.7,roughness:.35});
if(VRP.a=='vanna'){AP.add(U.cy(.3,.3,.45,gls,0,1.01,0,24));apM.w=U.cy(.28,.28,.34,U.LM(0x4a90e2,{transparent:true,opacity:.55}),0,.96,0,24);AP.add(apM.w);AP.add(U.bx(.04,.5,.14,stM,-.16,1.1,0));apM.k=U.bx(.04,.5,.14,cuM,.16,1.1,0);AP.add(apM.k);
apM.b=[];for(let i=0;i<14;i++){const b=new T.Mesh(new T.SphereGeometry(.012,8,6),U.LM(0xffffff,{transparent:true,opacity:.8}));b.userData={x:(i%2?.16:-.16)+(Math.random()-.5)*.05,z:(Math.random()-.5)*.1,u:Math.random()};AP.add(b);apM.b.push(b)}}
else if(VRP.a=='trubka'){apM.g=U.cy(.1,.1,1.3,U.LM(0xffc0e8,{transparent:true,opacity:.45,emissive:0x000000}),0,1.1,0,24);apM.g.rotation.z=Math.PI/2;AP.add(apM.g);[-.68,.68].forEach(x=>{const e=U.cy(.06,.06,.06,stM,x,1.1,0,16);e.rotation.z=Math.PI/2;AP.add(e)});[-.5,.5].forEach(x=>AP.add(U.bx(.05,.3,.05,stM,x,.92,0)))}
else if(VRP.a=='kamera'){AP.add(U.cy(.6,.6,.04,U.LM(0x223344,{transparent:true,opacity:.55}),0,.8,0,40));apM.r=new T.Mesh(new T.TorusGeometry(.3,.008,8,64),U.LM(0xe0a030,{emissive:0x664400}));apM.r.rotation.x=Math.PI/2;apM.r.position.y=.84;AP.add(apM.r);apM.p=new T.Mesh(new T.SphereGeometry(.03,12,8),U.LM(0xd93c3c,{emissive:0x661111}));AP.add(apM.p);
[[-1,0xd93c3c],[1,0x0b78d1]].forEach(([s,c])=>AP.add(U.cy(.62,.62,.08,U.LM(c),0,.8+s*.4,0,40)))}
else if(VRP.a=='rels'){[-.22,.22].forEach(z=>AP.add(U.bx(1.6,.03,.04,stM,0,.8,z)));apM.r=U.cy(.018,.018,.56,cuM,0,.83,0,12);apM.r.rotation.x=Math.PI/2;AP.add(apM.r);
for(let x=-.7;x<=.71;x+=.28){AP.add(U.bx(.16,.05,.16,U.LM(0xd93c3c),x,1.35,0));AP.add(U.bx(.16,.05,.16,U.LM(0x0b78d1),x,.66,.42))}}
else{for(let k=0;k<10;k++){const r=new T.Mesh(new T.TorusGeometry(.14,.014,8,32),cuM);r.rotation.y=Math.PI/2;r.position.set(-.3+k*.045,1.0,0);AP.add(r)}{const c=U.cy(.05,.05,.6,stM,-.1,1.0,0,16);c.rotation.z=Math.PI/2;AP.add(c)}
apM.m=new T.Group();apM.m.add(U.bx(.2,.08,.08,U.LM(0xd93c3c),-.1,0,0));apM.m.add(U.bx(.2,.08,.08,U.LM(0x0b78d1),.1,0,0));apM.m.position.set(.55,1.0,0);AP.add(apM.m);
apM.n=U.bx(.02,.005,.16,U.LM(0xd93c3c),0,0,0);const gb=U.cy(.12,.12,.04,U.LM(0xf4f6f8),.35,.8,.35,24);AP.add(gb);apM.n.position.set(.35,.83,.35);AP.add(apM.n)}
const qPs=U.bx(.45,.3,.3,U.LM(0x333333),-.75,.93,.1);scene.add(qPs);const qTh=U.cy(.012,.012,.6,U.LM(0xeeeeee),.9,1.1,0,8);scene.add(qTh);const qCol=U.cy(.008,.008,1,U.LM(0xd93c3c),.9,.82,0,8);scene.add(qCol);
function vrAnim(dt){vtm+=dt;const g=vg,P=VRP.p,h=(H-P[0][3])/(P[0][4]-P[0][3]||1);
if(VRP.a=='vanna'){apM.k.scale.x=1+g*2.5;apM.b.forEach(b=>{const u=b.userData;u.u=(u.u+dt*(.15+g*.8))%1;b.position.set(u.x,.82+u.u*.3,u.z);b.visible=VRP.gaz||g>.02})}
else if(VRP.a=='trubka')apM.g.material.emissive.setRGB(g*.9+.05*Math.sin(vtm*20),g*.25,g*.6);
else if(VRP.a=='kamera'){const R=.08+.42*g;apM.r.scale.setScalar(R/.3);const a=vtm*(1+h*3);apM.p.position.set(R*Math.cos(a),.84,R*Math.sin(a))}
else if(VRP.a=='rels')apM.r.position.x=Math.sin(vtm*(1+h*2))*.6;
else{apM.m.position.x=.55+.22*Math.sin(vtm*(1+h*3));apM.n.rotation.y=g*1.2*Math.cos(vtm*(1+h*3))}}
"""

SYNC = r"""const RS=(v,p)=>clamp(+(Math.round(v/p[5])*p[5]).toFixed(3),p[3],p[4]),RV=x=>+x.toFixed(VRP.r[2]);
function newTarget(){const P=VRP.p,pk=p=>RS(p[3]+Math.floor(Math.random()*(Math.round((p[4]-p[3])/p[5])+1))*p[5],p);let c=0,q;do{q=RV(VF(pk(P[0]),pk(P[1])));c++}while(Math.abs(q-QQ)<1e-9&&c<300);Lt=q;hit=false;sync()}
function sync(){const P=VRP.p,R=VRP.r;H=RS(H,P[0]);y=RS(y,P[1]);QQ=RV(VF(H,y));vg=Math.min(1,QQ/VRP.mx);qCol.scale.y=.05+vg*.55;qCol.position.y=.82+qCol.scale.y/2;
$('#vrH').value=H;$('#vrY').value=y;$('#vH').textContent=fm(H);$('#vY').textContent=fm(y);
$('#vri').innerHTML=VRP.fs+' = <b>'+fm(QQ)+' '+R[1]+'</b> · 🎯 nishon: <b>'+fm(Lt)+' '+R[1]+'</b>';
const x=info.x;x.clearRect(0,0,512,200);x.fillStyle='rgba(8,25,45,.78)';x.fillRect(0,0,512,200);x.fillStyle='#fff';x.font='bold 30px sans-serif';x.textAlign='left';x.fillText(P[0][0]+' = '+fm(H)+' '+P[0][2]+'   '+P[1][0]+' = '+fm(y)+' '+P[1][2],20,55);x.fillText(R[0]+' = '+fm(QQ)+' '+R[1],20,110);x.fillStyle='#ff9a9a';x.fillText('🎯 nishon: '+R[0]+' = '+fm(Lt)+' '+R[1],20,168);info.t.needsUpdate=true;
if(!hit&&Math.abs(QQ-Lt)<1e-9){hit=true;addStar();toast('🔥 Nishonga tegdi! +1 ⭐');setTimeout(newTarget,1600)}}
"""


def fmt(x):
    s = ("%.3f" % x).rstrip("0").rstrip(".")
    return s.replace(".", ",")


def vr_parts(n, vr):
    P, f, (rs, ru, dec) = vr["p"], vr["f"], vr["r"]
    R = lambda H, y: round(VF(f, H, y), dec)
    a, b = rng(P[0]), rng(P[1])
    mx = max(R(h, w) for h in a for w in b)
    inc0 = R(a[-1], b[0]) > R(a[0], b[0])
    inc1 = R(a[0], b[-1]) > R(a[0], b[0])
    for h in a:  # o'yin uchun: boshqa parametr qat'iy bo'lganda natija qat'iy monoton bo'lishi kerak
        vals = [R(h, w) for w in b]
        assert len(set(vals)) == len(vals), (n, "p2 monoton emas", h, vals)
    for w in b:
        vals = [R(h, w) for h in a]
        assert len(set(vals)) == len(vals), (n, "p1 monoton emas", w, vals)
    spec = {"p": [list(p) for p in P], "r": [rs, ru, dec], "fs": vr["fs"], "a": vr["a"], "mx": mx, "gaz": vr.get("gaz", 0)}
    i0 = [P[0][6], P[1][6]]
    # o'yinlar (s1, s2, poyga) VR formulasidan
    import random
    rnd = random.Random(n)

    def slider(k):
        p, q = P[k], P[1 - k]
        rows = []
        while len(rows) < 5:
            v, o = rnd.choice(rng(p)), rnd.choice(rng(q))
            if v == p[3] or [o, v] in rows:
                continue
            rows.append([o, v])
        F = "VF(v,t[0])" if k == 0 else "VF(t[0],v)"
        G = "VF(t[1],t[0])" if k == 0 else "VF(t[0],t[1])"
        inc = inc0 if k == 0 else inc1
        tg_max = max(R(*( (r[1], r[0]) if k == 0 else (r[0], r[1]) )) for r in rows)
        sc = round(250 / tg_max, 4) if tg_max else 1
        return ("{n:%s,t:%s,q:t=>`%s = ${fm(t[0])} %s. %s = ${fm(+(%s).toFixed(%d))} %s bo'lishi uchun %s (%s) ni sozlang.`,min:%s,max:%s,st:%s,v0:%s,"
                "f:(t,v)=>%s,tg:t=>%s,sc:%s,vl:(t,v,y)=>`%s = ${fm(v)} %s → %s = ${fm(+y.toFixed(%d))} %s`,ans:t=>t[1],hint:t=>`%s = ${fm(t[1])} %s`,hi:%s,lo:%s}"
                % (J(p[0] + " ni sozla"), J(rows), q[0], q[2], rs, G, dec, ru, p[0], p[2], p[3], p[4], p[5], p[3],
                   F, G, sc, p[0], p[2], rs, dec, ru, p[0], p[2],
                   J(f"{rs} katta — {p[0]} ni {'kamaytiring' if inc else 'oshiring'}"),
                   J(f"{rs} kichik — {p[0]} ni {'oshiring' if inc else 'kamaytiring'}")))

    combos = []
    while len(combos) < 4:
        h, w = rnd.choice(a), rnd.choice(b)
        v = R(h, w)
        if all(abs(v - c[1]) > 1e-9 for c in combos):
            combos.append([f"{P[0][0]} = {fmt(h)} {P[0][2]}, {P[1][0]} = {fmt(w)} {P[1][2]}", v])
    vals = [c[1] for c in combos]
    order = sorted(range(4), key=lambda i: vals[i])
    Qr = [[f"Qaysi holatda {rs} eng katta?", order[-1]], [f"Qaysi holatda {rs} eng kichik?", order[0]]]
    for i in (order[1], order[2], order[0]):
        Qr.append([f"{rs} = {fmt(vals[i])} {ru} bo'lgan holat?", i])
    race = "{n:%s,C:%s,Q:%s,fmt:e=>%s+fm(e)+%s,note:%s}" % (J(vr["race"]), J(combos), J(Qr), J(rs + " = "), J(" " + ru), J(vr["fs"] + "."))
    return spec, i0, slider(0), slider(1), race


def build(root, n, D):
    src = open(os.path.join(root, "darslar/mavzu36.html"), encoding="utf-8").read()
    title, em = D["t"], D["em"]
    # 1) sarlavha, meta, favicon
    src = re.sub(r"<title>.*?</title>", f"<title>{title} — 10-sinf elektron dars</title>", src, count=1)
    src = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{title}: 10-sinf fizika elektron darsi">', src, count=1)
    src = re.sub(r"<h1>.*?</h1>", f"<h1>{em} {title} · 10-sinf</h1>", src, count=1)
    src = src.replace("%E2%9A%A1", urllib.parse.quote(em), 1)
    # 2) simulyatsiyalar
    src = cut(src, '<section id="sim">', "</section>", sims_html(D["sims"]), inclusive_end=True)
    simjs = open(os.path.join(HERE, "sim.js"), encoding="utf-8").read().replace("__SIMS__", sims_js(D["sims"]))
    src = cut(src, "/* ---------- SIMULYATSIYA ---------- */", "/* ---------- VIDEO ---------- */", simjs + "\n")
    names = J([[f"s{i}", f"{i}. {s['n']}"] for i, s in enumerate(D["sims"], 1)])
    src = src.replace('[["s1", "1. Tok zichligi"], ["s2", "2. Joul–Lens qonuni"], ["s3", "3. Elektroliz"], ["s4", "4. Ersted tajribasi"]]', names)
    # 3) taqdimot
    S = "const S=[\n" + ",\n".join(J([a, b]) for a, b in D["S"]) + "];\n"
    src = cut(src, "const S=[", "let si=0;", S)
    FIG = "const FIG={\n" + ",\n".join(f"{J(k)}:()=>{v}" for k, v in D.get("FIG", {}).items()) + "\n};\n"
    src = cut(src, "const FIG={", "\nfunction slide()", FIG)
    # 4) video
    vt = VIDEO.replace("__V__", "[\n" + ",\n".join(J(list(v)) for v in D["V"]) + "]")
    vt = vt.replace("__TITLE__", J(title)).replace("__ICONS__", "".join(f"cv.fillText({J(c)},{90 + i * 200},200);" for i, c in enumerate(D["icons"])))
    src = cut(src, "const V=[", "/* ---------- TOPSHIRIQ MOTORI", vt)
    src = re.sub(r'<section id="video"><h2>.*?</h2>', f'<section id="video"><h2>🎬 Video-dars: «{title}»</h2>', src, count=1)
    src = src.replace("Realistik 3D sahnalar ovozli tushuntirish bilan ijro etiladi (internet kerak).", "Animatsion sahnalar tushuntirish matni bilan ijro etiladi.")
    # 5) test
    Q = "const Q=[\n" + ",\n".join(J([q, o, 0, e]) for q, o, e in D["Q"]) + "];\n"
    src = cut(src, "const Q=[", "/* ---------- O'YINLAR", Q)
    # 6) VR
    vr = D["vr"]
    spec, i0, s1, s2, race = vr_parts(n, vr)
    P = vr["p"]
    src = re.sub(r'<section id="vr"><h2>.*?</h2>\n<p>.*?</p>', f'<section id="vr"><h2>🥽 VR laboratoriya: {vr["t"]}</h2>\n<p>{vr["d"]}</p>', src, count=1, flags=re.S)
    lab = lambda p, i, v: (f'<label style="display:block;margin:10px 0">{p[1]}: <b id="v{v}"></b> {p[2]}<input type="range" id="vr{v}" aria-label="{p[1][2:]}" '
                           f'min="{p[3]}" max="{p[4]}" step="{p[5]}" value="{p[6]}"></label>')
    src = re.sub(r'<label style="display:block;margin:10px 0">[^\n]*id="vrH"[^\n]*</label>\n<label[^\n]*id="vrY"[^\n]*</label>',
                 lambda m: lab(P[0], 0, "H") + "\n" + lab(P[1], 1, "Y"), src, count=1)
    src = re.sub(r"(<p><small>Barmoq bilan sudrab.*?1 soniya tikilib turing\.).*?(</small></p></section>)", lambda m: m.group(1) + " Pastdagi ⚙ Sozlama tugmasi VR sozlamalari panelini ochadi. " + vr["note"] + m.group(2), src, count=1, flags=re.S)
    src = src.replace("/* ---------- VR LABORATORIYA ---------- */", "/* ---------- VR LABORATORIYA ---------- */\n" + GLOB.replace("__VRP__", J(spec)).replace("__F__", vr["f"]), 1)
    src = cut(src, "const qJar=", "const info=", APP)
    btn = J([[P[0][1][:2] + " " + P[0][0] + " +", "H", 1], [P[0][1][:2] + " " + P[0][0] + " −", "H", -1], [P[1][1][:2] + " " + P[1][0] + " +", "y", 1], [P[1][1][:2] + " " + P[1][0] + " −", "y", -1]])
    src = re.sub(r"const B=\[\['⚡ I \+'.*?\]\],bm=\[\];", lambda m: f"const B={btn},bm=[];", src, count=1)
    src = src.replace("let H=2,y=5,Lt=27,hit=false,QQ=0;", f"let H={i0[0]},y={i0[1]},Lt=0,hit=false,QQ=-1;")
    src = cut(src, "function newTarget(){", "const act=b=>", SYNC)
    src = src.replace("if(b[1]=='H')H+=b[2];else y+=b[2];sync()", "if(b[1]=='H')H+=b[2]*VRP.p[0][5];else y+=b[2]*VRP.p[1][5];sync()")
    src = src.replace("qSp.rotation.y+=dt*(.2+H*.3);", "vrAnim(dt);")
    src = src.replace("vrI={loop};sync();", "vrI={loop};newTarget();")
    # 7) o'yinlar
    g = D["g"]
    TFs = ",".join(f"T({J(a)},{1 if b else 0})" for a, b in g["tf"])
    Gs = ("const G={\ntf:[%s],\npairsH:%s,\npairs:%s,\ncalc:[%s],\nord:{h:%s,items:%s},\ns1:%s,\nmemH:%s,\nmem:%s,\nwords:%s,\ns2:%s,\nrace:%s,\nmil:%s};\n"
          % (TFs, J(g["pairsH"]), J(g["pairs"]), ",".join(f"N({J(q)},{a})" for q, a in g["calc"]), J(g["ordH"]), J(g["ord"]), s1, J(g["memH"]), J(g["mem"]),
             J(g["words"]), s2, race, J(g["mil"])))
    src = cut(src, "const G={", "const OG=", Gs)
    # 8) kutubxona
    L = D["LB"]
    LB = "const LB=[\n" + ",\n".join(J([ic, nm, L[k]]) for ic, nm, k in [["📐", "Formulalar jadvali", "f"], ["📏", "Kattaliklar va birliklar (SI)", "u"], ["📖", "Qisqacha lug'at", "l"], ["🧑‍🔬", "Olimlar", "o"]]) + "];\n"
    src = cut(src, "const LB=[", "const ldbOpen", LB)
    # 9) mavzu nomi, kalitlar
    src = src.replace("mh36_", f"mh{n}_").replace("tok-zichligi", f"mavzu{n}")
    src = src.replace(OLD.replace("'", "\\'"), title.replace("'", "\\'")).replace(OLD, title)
    src = re.sub(r"(a\.push\(\{tab:2,ic:'🥽',t:'VR laboratoriya',x:)\"[^\"]*\"", lambda m: m.group(1) + J(vr["t"] + " " + re.sub("<[^>]+>", "", vr["d"])), src, count=1)
    return src


LEFT = ["Joul", "Ersted", "zichlik", "Tok zichligi", "qJar", "qSp", "mh36", "kalorimetr"]

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    only = [int(x) for x in sys.argv[2:]]
    for n, D in sorted(T.items()):
        if only and n not in only:
            continue
        out = build(root, n, D)
        bad = [w for w in LEFT if w in out and w not in json.dumps(D, ensure_ascii=False)]
        assert not bad, (n, "shablondan qolgan matn", bad)
        open(os.path.join(root, f"darslar/mavzu{n}.html"), "w", encoding="utf-8").write(out)
        print("OK", n, D["t"], len(out))
