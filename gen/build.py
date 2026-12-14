"""Fizika 10 elektron darsligi sahifalarini generatsiya qilish:  python gen/build.py .
Dizayn va tuzilma: «Umumiy fizika» interaktiv elektron darsligi (github.com/Dadaxon82/Umumiy-fizika) asosida."""
import os, sys, re, random
sys.path.insert(0, os.path.dirname(__file__))
from common import *
from mavzular import BOBLAR, MAVZULAR, REJA, VIDEO
import json
from alifbo import html_to_new

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
NM = len(MAVZULAR)
BOB = {k: (r, name, intl, phet) for r, name, k, intl, phet in BOBLAR}
MAV = {m["n"]: m for m in MAVZULAR}


# ---------------- Yordamchi funksiyalar («Umumiy fizika» generatoridan) ----------------
def fix_math(html):
    f = lambda m: m.group(0).replace("<", "\\lt ")
    html = re.sub(r"\\\(.*?\\\)", f, html, flags=re.S)
    return re.sub(r"\$\$.*?\$\$", f, html, flags=re.S)


PROTECT = re.compile(r"<script\b.*?</script>|<style\b.*?</style>|<pre\b.*?</pre>|<code\b.*?</code>|<textarea\b.*?</textarea>|<[^>]+>|\$\$.*?\$\$|\\\(.*?\\\)", re.S)
PLAIN_SUB = re.compile(r"(?<![\\A-Za-z])([A-Za-zΑ-Ωα-ω])_(?:\{([^{}<>]+)\}|([A-Za-z0-9À-ž‘’ʻ]+))")


def plain_subs(html):
    rep = lambda m: f"{m.group(1)}<sub>{m.group(2) or m.group(3)}</sub>"
    out, pos = [], 0
    for m in PROTECT.finditer(html):
        out.append(PLAIN_SUB.sub(rep, html[pos:m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(PLAIN_SUB.sub(rep, html[pos:]))
    return "".join(out)


SCRIPT_RE = re.compile(r"(<script\b.*?</script>|<style\b.*?</style>)", re.S)


def esc_bare_lt(html):
    parts = SCRIPT_RE.split(html)
    return "".join(p if i % 2 else re.sub(r"<(?=[\s\d=])", "&lt;", p) for i, p in enumerate(parts))


def write(name, html):
    html = html_to_new(plain_subs(esc_bare_lt(fix_math(html))))
    path = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)


def strip_tags(s):
    return re.sub(r"<[^>]+>|\\\(|\\\)|\\[a-zA-Z]+|[{}$]", "", s)


def pager(prev, nxt):
    p = card_link(prev[0], "← Oldingi", prev[1], "") if prev else "<span></span>"
    n = card_link(nxt[0], "Keyingi →", nxt[1], "").replace('class="card"', 'class="card next"') if nxt else "<span></span>"
    return f'<nav class="pager" aria-label="Sahifalar">{p}{n}</nav>'


HERE = os.path.dirname(__file__)
DARS = {int(k): v for k, v in json.load(open(os.path.join(HERE, "data", "darslar.json"), encoding="utf-8")).items()}
REJA_D = {d["n"]: d for d in json.load(open(os.path.join(HERE, "data", "reja.json"), encoding="utf-8"))}
LABS = [m for m in MAVZULAR if m["lab"]]


def todo(what):
    """Hali yozilmagan bo‘lim uchun belgi."""
    return f'<div class="callout info"><b>Tayyorlanmoqda</b>{what}</div>'


def intl_line(bob):
    i = BOB[bob][2]
    return f'Cambridge International AS &amp; A Level Physics (9702): {i["cam"]} · IB DP Physics: {i["ib"]} · NGSS: {i["ngss"]}'


def phet_list(bob):
    return ul([f'<a href="https://phet.colorado.edu/en/simulations/{slug}" target="_blank" rel="noopener"><span lang="en">{name}</span></a>' for name, slug in BOB[bob][3]])


def tbl(h):
    """Dars ilovasidagi jadvallarni darslik uslubiga o‘tkazish."""
    return re.sub(r"<table[^>]*>", '<div class="tw"><table class="t">', h).replace("</table>", "</table></div>")


def kind(title):
    t = title.lower().replace("‘", "'").replace("’", "'")
    for k, pre in [("reja", ("dars rejasi",)), ("misol", ("masala",)), ("formula", ("asosiy formulalar",)), ("xulosa", ("xulosa",)),
                   ("savol", ("nazorat savollari",)), ("oqituvchi", ("o'qituvchi uchun",)), ("uy", ("uyda",)),
                   ("hayot", ("hayotdagi", "hayotdan", "tabiatda", "turmushda", "texnikada"))]:
        if t.startswith(pre):
            return k
    return "tarix" if "tarixiy" in t else "nazariya"


def slides_by_kind(S):
    out = {}
    for x in S:
        out.setdefault(kind(x[0]), []).append((x[0], tbl(x[1])))
    return out


def shuffled_quiz(items, seed):
    """Manba testlarida to‘g‘ri javob ko‘pincha birinchi — variantlar barqaror tartibda aralashtiriladi."""
    rnd = random.Random(seed); out = []
    for q, opts, a, ex in items:
        idx = list(range(len(opts))); rnd.shuffle(idx)
        out.append((q, [opts[i] for i in idx], idx.index(a), ex))
    return out


def goal_of(n):
    """Kartochka uchun dars maqsadi (dars rejasidagi «Maqsad:» qatori)."""
    if n not in DARS:
        R = REJA_D[REJA[n]]
        return (R.get("x") or {}).get("key") or R["k"]
    t = re.sub(r"<[^>]+>", " ", DARS[n]["S"][0][1])
    m = re.search(r"Maqsad:\s*(.+?)(?:\s{2,}|$)", t)
    g = re.sub(r"\s+", " ", m.group(1) if m else "").strip()
    return g[:120].rsplit(" ", 1)[0] + "…" if len(g) > 120 else g


def blocks(items, n=None):
    return "".join(f"<h3>{f'{n}.{k+1}. ' if n else ''}{h}</h3>{b}" for k, (h, b) in enumerate(items))


SAFETY = ["Asboblarni faqat o‘qituvchi ruxsati bilan ishlating; ish tugagach dastlabki holatiga qaytaring.",
          "Otilayotgan, tebranayotgan yoki aylanayotgan jism yo‘nalishida turmang.",
          "Elektr zanjirini manba o‘chirilgan holda yig‘ing; ampermetrni ketma-ket, voltmetrni parallel ulang.",
          "Shisha idish va qizigan jismlar bilan ehtiyot bo‘ling; shikastlangan simdan foydalanmang."]
LESSON45 = table(["Vaqt", "Bosqich", "Faoliyat"], [
    ["0–5", "Qiziqtirish", "Muammoli savol yoki qisqa tajriba; oldingi mavzu bilan bog‘lash"],
    ["5–20", "Yangi bilim", "Taqdimot va 3D video: asosiy qonun va formulalar, birliklar"],
    ["20–30", "Tadqiqot", "Simulyatsiya va VR laboratoriya: avval bashorat, so‘ng tekshirish"],
    ["30–40", "Mustahkamlash", "Ishlangan masala, test va o‘yinlar"],
    ["40–45", "Refleksiya", "Xulosa, uy vazifasi (A/B/C darajalar)"]])


def lib_html(LB):
    """Dars ilovasining kutubxonasi: formulalar, birliklar, lug‘at, olimlar."""
    return "".join(f"<h3>{title}</h3>{ul(items)}" for _, title, items in (LB or []))


# ---------------- Mavzu sahifalari ----------------
def mavzu_page(M):
    n, bob = M["n"], M["bob"]
    r, bname = BOB[bob][:2]
    D = DARS.get(n)
    S, toc = [], []

    def add(sid, title, body, short=None):
        toc.append((sid, short or title)); S.append(sec(sid, len(S) + 1, title, body))

    intl = f'<p class="muted" style="font-size:.85rem">Xalqaro muvofiqlik: {intl_line(bob)}.</p>'
    if D:
        K = slides_by_kind(D["S"])
        add("reja", "Dars rejasi va maqsad", (K.get("reja", [("", "")])[0][1]) + intl)
        add("nazariya", "Laboratoriya ishi" if M["lab"] else "Nazariy qism", blocks(K.get("nazariya", []), n))
        if K.get("misol"):
            add("misol", "Ishlangan masalalar", "".join(f'<div class="example"><div class="ex-h">{h}</div><div class="ex-b">{b}</div></div>' for h, b in K["misol"]) + '<div class="callout info"><b>Mustaqil tekshiring</b>Avval masalani o‘zingiz yeching, so‘ng javobni interaktiv darsdagi simulyatsiya bilan tekshiring.</div>')
        sims = "".join(f"<li>{p}</li>" for p in D.get("sims", []))
        add("interaktiv", "Interaktiv dars: simulyatsiya, VR laboratoriya, 3D video va o‘yinlar",
            f'<p>Mavzu bo‘yicha to‘liq interaktiv dars: taqdimot (ovozli o‘qish bilan), simulyatsiyalar, VR laboratoriya (Cardboard ko‘zoynagi bilan ham ishlaydi), 3D animatsion video, test, 10 ta o‘yin, reyting va sertifikatlar.</p>'
            f'<p><a class="primary" href="darslar/mavzu{n}.html" target="_blank" rel="noopener">Interaktiv darsni yangi oynada ochish ↗</a></p>'
            f'<div class="sim3d-stage" style="aspect-ratio:auto;height:min(80vh,760px)"><iframe src="darslar/mavzu{n}.html" loading="lazy" title="{esc(strip_tags(M["title"]))} — interaktiv dars" allow="fullscreen; xr-spatial-tracking" allowfullscreen style="width:100%;height:100%;border:0"></iframe></div>'
            + (f"<h3>Simulyatsiyalar</h3><ol>{sims}</ol>" if sims else "") + f"<h3>Qo‘shimcha virtual laboratoriya (PhET)</h3>{phet_list(bob)}", "Interaktiv dars")
        if n in VIDEO:
            add("video", "Video dars", f'<video controls preload="metadata" style="width:100%;border-radius:12px;background:#000" src="video/mavzu{n}.mp4"></video><p class="muted" style="font-size:.85rem">Videoni ko‘rishdan oldin mavzu savollarini o‘qing; ko‘rgach, testni bajaring.</p>')
        hayot = K.get("hayot", []) + K.get("uy", [])
        if hayot:
            add("hayot", "Fizika hayotda va uyda tajribalar", blocks(hayot), "Fizika hayotda")
        if K.get("tarix"):
            add("tarix", "Tarixiy ma’lumot", blocks(K["tarix"]))
        add("formulalar", "Formulalar, birliklar va lug‘at", blocks(K.get("formula", [])) + lib_html(D.get("LB")), "Formulalar va lug‘at")
        if D.get("Q"):
            add("test", f"Nazorat testi ({len(D['Q'])} savol)", quiz(shuffled_quiz([tuple(q) for q in D["Q"]], 1000 + n), f"m{n}"), "Nazorat testi")
        yak = blocks(K.get("xulosa", []) + K.get("savol", []))
        if yak:
            add("yakun", "Xulosa, nazorat savollari va uy vazifasi", yak, "Xulosa va savollar")
        if M["lab"]:
            add("xavfsizlik", "Xavfsizlik texnikasi", ul(SAFETY) + '<p class="muted">Hisobot va xatoliklarni hisoblash qoidalari: <a href="laboratoriya.html">laboratoriya ishlariga kirish</a>.</p>')
        teacher = "".join(b for _, b in K.get("oqituvchi", []))
    else:
        R = REJA_D[REJA[n]]
        X = R.get("x") or {}
        add("reja", "Maqsad va tayanch tushunchalar", f'<p><b>Tayanch tushunchalar:</b> {X.get("key") or R["k"]}</p>' + intl)
        add("nazariya", "Nazariy qism", ul(R["th"]) + f'<div class="f">{R["f"]}</div>' + todo("Batafsil taqdimot, simulyatsiya, VR laboratoriya va 3D video bilan interaktiv dars tayyorlanmoqda."))
        if X.get("ex"):
            add("misol", "Ishlangan masala", f'<div class="example"><div class="ex-h">Masala</div><div class="ex-b"><p><b>Shart.</b> {X["ex"][0]}</p><details><summary>Yechimni ko‘rsatish</summary><p>{X["ex"][1]}</p></details></div></div>')
        add("model", "Tajriba va virtual laboratoriya", f'<p><b>Namoyish tajribasi:</b> {R["y"]}.</p><p><b>Faol metod:</b> {R["m"]}.</p><h3>Virtual laboratoriya (PhET)</h3>{phet_list(bob)}', "Tajriba")
        if X.get("life"):
            add("hayot", "Fizika hayotda", f'<p>{X["life"]}</p>')
        qs = [(q, o.split("|"), a, "") for q, o, a in R["q"] + X.get("q", [])]
        if qs:
            add("test", f"Nazorat testi ({len(qs)} savol)", quiz(shuffled_quiz(qs, 1000 + n), f"m{n}"), "Nazorat testi")
        add("yakun", "Uy vazifasi", f'<p>{R["u"]}.</p>')
        teacher = ""
    add("adabiyot", "Manbalar", ul([INTL["openstax_hs"], INTL["openstax"], INTL["hewitt"], INTL["giancoli"]]) + '<p class="muted" style="font-size:.85rem">Xalqaro darsliklar (ingliz tilida) mavzuni chuqurlashtirish uchun tavsiya etiladi; OpenStax darsliklari internetda bepul.</p>')
    S.append(f'<section class="doc-sec teacher-note" id="oqituvchi"><h2>O‘qituvchi uchun</h2><h3>45 daqiqalik dars rejasi</h3>{LESSON45}{("<h3>Metodik tavsiyalar</h3>" + teacher) if teacher else ""}<p class="muted">Batafsil: <a href="oqituvchi.html">o‘qituvchi qo‘llanmasi</a>.</p></section>')
    toc.append(("oqituvchi", "O‘qituvchi uchun"))
    prev = (f"mavzu{n-1}.html", f"{n-1}-mavzu") if n > 1 else ("annotatsiya.html", "Darslik haqida")
    nxt = (f"mavzu{n+1}.html", f"{n+1}-mavzu") if n < NM else ("laboratoriya.html", "Laboratoriya ishlariga kirish")
    chips = [("c", f"§{n}"), ("v", f"{r}. {bname}"), ("", "45 daqiqa")] + ([("a", "Laboratoriya ishi")] if M["lab"] else []) + ([("g", "Video dars")] if n in VIDEO else [])
    badge = f"{r} bob · {n}-mavzu" + (" · laboratoriya ishi" if M["lab"] else "")
    body = (head(f"{n}-mavzu: {strip_tags(M['title'])}", f"10-sinf fizika: {strip_tags(M['title'])}") + header("index.html#mavzular") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("index.html#mavzular", "Mavzular"), ("", f"{n}-mavzu")], badge, M["title"], "", chips, read="reja,nazariya,misol")
            + doc(toc, S, pager(prev, nxt)) + "</main>" + footer())
    write(f"mavzu{n}.html", body)


def lab_intro_page():
    toc = [("xavfsizlik", "Xavfsizlik qoidalari"), ("ishlar", "Laboratoriya ishlari"), ("xatolik", "O‘lchash xatoliklari"), ("grafik", "Grafik qurish"), ("hisobot", "Hisobot talablari")]
    S = [sec("xavfsizlik", 1, "Laboratoriyada xavfsizlik qoidalari", ul(SAFETY)),
         sec("ishlar", 2, "Darslikdagi laboratoriya ishlari", ul([f'<a href="mavzu{m["n"]}.html">§{m["n"]}. {m["title"]}</a>' for m in LABS])),
         sec("xatolik", 3, "O‘lchash xatoliklari", ul(["<b>Absolyut xatolik</b> \\(\\Delta x=|x_i-\\bar x|\\); o‘rtacha absolyut xatolik — barcha o‘lchashlar bo‘yicha o‘rtacha.", "<b>Nisbiy xatolik</b> \\(\\varepsilon=\\Delta x/\\bar x\\cdot100\\%\\).", "<b>Asbob xatoligi</b> — odatda bo‘linma qiymatining yarmi.", "Natija \\(x=\\bar x\\pm\\Delta x\\) ko‘rinishida, birligi bilan yoziladi."])),
         sec("grafik", 4, "Grafik qurish va natijani tahlil qilish", ul(["O‘qlarga kattalik nomi va birligini yozing; masshtabni nuqtalar maydonni to‘ldiradigan qilib tanlang.", "Nuqtalar orasidan eng yaxshi to‘g‘ri chiziq (yoki egri chiziq) o‘tkazing; qiyalikni chiziqdagi ikki uzoq nuqta bo‘yicha toping.", "Grafikni Excel, Google Sheets yoki GeoGebra’da ham qurish mumkin."])),
         sec("hisobot", 5, "Hisobot talablari", ul(["Ish nomi va maqsadi", "Asbob va jihozlar", "Sxema va formulalar", "O‘lchash jadvali (birliklari bilan)", "Hisoblash va xatolik", "Xulosa"], True))]
    body = (head("Laboratoriya ishlariga kirish", "Xavfsizlik, o‘lchash xatoliklari, grafik va hisobot talablari") + header("index.html#laboratoriya") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("index.html#laboratoriya", "Laboratoriya"), ("", "Kirish")], f"Laboratoriya praktikumi · {len(LABS)} ta ish", "Laboratoriya ishlariga kirish", "Xavfsizlik qoidalari, o‘lchash xatoliklari, grafik qurish va hisobot talablari.", [("c", f"{len(LABS)} ta ish")], read="xavfsizlik")
            + doc(toc, S, pager((f"mavzu{NM}.html", f"{NM}-mavzu"), (f"mavzu{LABS[0]['n']}.html", "1-laboratoriya ishi"))) + "</main>" + footer())
    write("laboratoriya.html", body)


# ---------------- Bosh sahifa ----------------
_IC = '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
FEAT_IC = {
    "lec": _IC + '<path d="M24 7 41 14.5 24 22 7 14.5Z"/><path d="M7 14.5V19L24 26.5 41 19v-4.5"/><path d="M7 23.5V28L24 35.5 41 28v-4.5"/><path d="M7 32.5V37L24 44.5 41 37v-4.5"/></svg>',
    "lab": _IC + '<path d="M18 6h12M20.5 6v13L9.6 37.4A3.8 3.8 0 0 0 12.9 43h22.2a3.8 3.8 0 0 0 3.3-5.6L27.5 19V6"/><path d="M13.6 31h20.8"/><circle cx="20" cy="36.6" r="1.7" fill="currentColor" stroke="none"/><circle cx="27.6" cy="35" r="1.3" fill="currentColor" stroke="none"/><circle cx="24.4" cy="39.7" r="1.1" fill="currentColor" stroke="none"/></svg>',
    "mt": _IC + '<rect x="9" y="6" width="30" height="37" rx="4.5"/><path d="M15.5 16.5l2.6 2.6 4.6-5M27 16.5h6"/><path d="M15.5 26.5l2.6 2.6 4.6-5M27 26.5h6"/><path d="M16 36h17"/></svg>',
    "sim": _IC + '<rect x="4.5" y="7" width="39" height="27" rx="3.5"/><path d="M17 42h14M24 34v8"/><path d="M10 21c2.5 0 3.2-7 6.4-7s3.9 14 7.6 14 4.4-14 7.6-14 3.6 7 6.4 7"/></svg>',
}
JSONLD_BOOK = ('<script type="application/ld+json">{"@context": "https://schema.org", "@type": "Book", "name": "Fizika 10: interaktiv elektron darslik", '
               '"bookFormat": "https://schema.org/EBook", "inLanguage": "uz", "author": {"@type": "Person", "name": "' + AUTHOR + '"}, "datePublished": "2026", '
               '"educationalLevel": "10-sinf (umumiy o‘rta ta’lim)", "learningResourceType": "Elektron darslik", "about": "Fizika", "isAccessibleForFree": true, '
               '"license": "https://creativecommons.org/licenses/by-nc-sa/4.0/", "url": "https://dadaxon82.github.io/10-Fizika/", '
               '"accessMode": ["textual", "visual", "auditory"], "accessibilityFeature": ["MathML", "structuralNavigation", "tableOfContents", "readingOrder"]}</script>\n')


def index_page():
    mods = ""
    for r, name, k, intl, _ in BOBLAR:
        ms = [m for m in MAVZULAR if m["bob"] == k]
        cards = "".join(card_link(f"mavzu{m['n']}.html", f"§{m['n']}" + (" · Lab" if m["lab"] else "") + (" · Video" if m["n"] in VIDEO else ""), m["title"], goal_of(m["n"])) for m in ms)
        mods += f'<h3 class="mod-h" style="margin:1.6rem 0 .8rem">{r}. {name} <span class="muted" style="font-weight:500;font-size:.9rem">· §{ms[0]["n"]}–§{ms[-1]["n"]}</span></h3><div class="grid grid-3">{cards}</div>'
    lab_cards = card_link("laboratoriya.html", "Kirish", "Xavfsizlik, o‘lchash va xatoliklar", "Laboratoriya ishlaridan oldin o‘qiladi: xatoliklar, grafik, hisobot.")
    lab_cards += "".join(card_link(f"mavzu{b['n']}.html", f"§{b['n']}", b["title"], BOB[b['bob']][1]) for b in LABS)
    steps = [("1", "Motivatsiya", "Muammoli savol yoki qisqa tajriba bilan mavzuga qiziqish uyg‘otish."),
             ("2", "Nazariya", "Asosiy qonunlar, formulalar va SI birliklari; qo‘llanish chegaralari."),
             ("3", "Interaktiv model", "Bashorat qil → kuzat → tushuntir: parametrni o‘zgartirib, qonunni sinab ko‘rish."),
             ("4", "Masala", "Ishlangan misollar, tipik xatolar tahlili va A/B/C darajadagi topshiriqlar."),
             ("5", "Laboratoriya", "O‘lchash, xatolikni baholash, grafik qurish va xulosa chiqarish."),
             ("6", "STEAM va loyiha", "Fizikaning hayot va texnikadagi qo‘llanilishi; kichik tadqiqot loyihalari.")]
    st = "".join(f'<article class="card"><span class="badge">QADAM {a}</span><h3>{b}</h3><p class="muted">{c}</p></article>' for a, b, c in steps)
    feats = [("lec", "#mavzular", "01", f"{NM} ta mavzu", f"{len(BOBLAR)} bob: nazariya, ishlangan misollar, ovozli o‘qish va test."),
             ("lab", "#laboratoriya", "02", f"{len(LABS)} ta laboratoriya ishi", "Asboblar, ish tartibi, o‘lchash jadvali, xatolik hisobi va virtual laboratoriya."),
             ("mt", "standartlar.html", "03", "Xalqaro standartlar", "Cambridge, IB DP, NGSS va PISA ilmiy savodxonlik mezonlariga muvofiqlik."),
             ("sim", "#mavzular", "04", f"{len(DARS)} ta interaktiv dars", "Simulyatsiya, VR laboratoriya, 3D video, test, o‘yinlar va reyting.")]
    fc = "".join(f'<a class="card feat" href="{h}"><span class="feat-ic">{FEAT_IC[i]}</span><div class="feat-head"><div class="feat-n">{n}</div><h3>{t}</h3></div><p>{d}</p></a>' for i, h, n, t, d in feats)
    phet_all = []
    for _, name, k, _, ph in BOBLAR:
        for pn, slug in ph:
            if slug not in [s for _, s, _ in phet_all]:
                phet_all.append((pn, slug, name))
    phet_cards = "".join(f'<a class="card" href="https://phet.colorado.edu/en/simulations/{slug}" target="_blank" rel="noopener"><span class="badge">PhET</span><h3 lang="en">{pn}</h3><p class="muted">{bn}</p></a>' for pn, slug, bn in phet_all)
    html = head("Bosh sahifa", f"Fizika 10 — umumta’lim maktablarining 10-sinfi uchun xalqaro talablar asosidagi interaktiv elektron darslik: {NM} mavzu, {len(LABS)} laboratoriya ishi.", body_cls="home").replace("</head>", JSONLD_BOOK + "</head>", 1) + header() + f"""<main id="main">
<section class="hero-lab"><div class="hero-photo" aria-hidden="true"><img src="img/hero-lab.webp" alt="" width="882" height="392" fetchpriority="high"></div><div class="container"><div class="eyebrow">Umumiy o‘rta ta’lim · 10-sinf · Fizika</div><h1>Tabiat qonunlarini kashf eting, o‘lchang va modellashtiring.</h1></div></section>
<section class="intro"><div class="container"><p class="lead">Kinematikadan elektr tokigacha — xalqaro ta’lim talablari asosida tuzilgan ochiq interaktiv elektron darslik: har bir mavzu ovozli o‘qiladi, formulalar so‘z bilan aytiladi, har bir qonunni brauzerdagi modelda sinab ko‘rish va laboratoriyada tekshirish mumkin.</p>
<div class="grid grid-4 feat-cards">{fc}</div></div></section>
<section id="darslik" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Darslik haqida</div><h2>Annotatsiya, standartlar va ilovalar</h2><p class="muted">Darslik O‘zbekiston umumiy o‘rta ta’lim fizika dasturi va xalqaro ta’lim mezonlariga muvofiq tuzilmoqda.</p></div><div class="grid grid-3">
{card_link("annotatsiya.html", "Kirish", "Annotatsiya va mundarija", "Darslik maqsadi, tuzilishi, foydalanish tavsiyalari va to‘liq mundarija.")}
{card_link("standartlar.html", "Standartlar", "Xalqaro talablarga muvofiqlik", "Har bir bobning Cambridge, IB DP va NGSS dasturlaridagi mosligi; PISA kompetensiyalari.")}
{card_link("oqituvchi.html", "O‘qituvchi", "O‘qituvchi uchun qo‘llanma", "45 daqiqalik dars rejasi, laboratoriyani tashkil etish va baholash bo‘yicha tavsiyalar.")}
{card_link("glossariy.html", "Ilova", "Atamalar lug‘ati", "O‘zbekcha–ruscha–inglizcha atamalar va qisqa ta’riflar.")}
</div></div></section>
<section id="model" class="section"><div class="container"><div class="section-head"><div class="eyebrow">O‘quv modeli</div><h2>Har bir mavzu bo‘yicha olti qadam</h2><p class="muted">Nazariya, interaktiv model, masala va laboratoriya tajribasi bitta o‘quv sikliga birlashtirilgan.</p></div><div class="grid grid-3">{st}</div></div></section>
<section id="mavzular" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Mavzular</div><h2>{NM} ta mavzu — {len(BOBLAR)} bob</h2><p class="muted">Har bir mavzu sahifasida “Tinglash” tugmasi bor: matn tabiiy o‘zbekcha ovozda o‘qiladi.</p></div>{mods}</div></section>
<section id="laboratoriya" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Laboratoriya ishlari</div><h2>{len(LABS)} ta laboratoriya ishi</h2><p class="muted">Har birida maqsad, asbob-jihozlar, bajarish tartibi, o‘lchash jadvali, xatolik hisobi, virtual laboratoriya va nazorat savollari.</p></div><div class="grid grid-3">{lab_cards}</div></div></section>
<section id="modellar" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Interaktiv modellar</div><h2>Virtual laboratoriyalar</h2><p class="muted">Har bir mavzuning interaktiv darsidagi simulyatsiya va VR laboratoriyalarga qo‘shimcha — Kolorado universitetining bepul PhET simulyatorlari.</p></div><div class="grid grid-3">{phet_cards}</div></div></section>
<section id="ai-lab" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Sun’iy intellekt</div><h2>Prompt generatori</h2><p class="muted">Mavzu va rolni tanlang — tekshiruv qoidalari kiritilgan tayyor prompt hosil bo‘ladi.</p></div><div class="grid grid-2"><div class="card"><label class="control">Mavzu<select id="p-topic">{''.join(f'<option>{strip_tags(m["title"])}</option>' for m in MAVZULAR)}</select></label><label class="control" style="margin-top:.8rem">Daraja<select id="p-level"><option>Boshlang‘ich</option><option selected>O‘rta</option><option>Ilg‘or</option></select></label><label class="control" style="margin-top:.8rem">Rol<select id="p-role"><option value="student">o‘quvchi</option><option value="teacher">o‘qituvchi</option></select></label><button class="primary" id="gen-prompt" style="margin-top:1rem" type="button">Prompt yaratish</button></div><div class="card"><div class="prompt-box"><button class="secondary copy" type="button" data-copy="p-out">Nusxalash</button><pre id="p-out">Prompt shu yerda ko‘rinadi…</pre></div></div></div></div></section>
<section id="muallif" class="section"><div class="container"><div class="card author-card" style="grid-template-columns:260px minmax(0,1fr)"><img class="author-photo" src="img/muallif.webp" alt="{AUTHOR} — muallif surati" width="293" height="219" loading="lazy" style="aspect-ratio:auto;object-fit:contain"><div class="author-info"><div class="eyebrow">Muallif</div><h2>{AUTHOR}</h2><p class="author-role">Fizika va astronomiya kafedrasi v.v.b. dotsenti, PhD</p><p class="muted">Qo‘qon davlat universiteti. «Umumiy fizika» interaktiv elektron darsligi muallifi.</p></div></div></div></section>
</main>""" + footer()
    write("index.html", html)


# ---------------- Darslik haqida ----------------
def annot_page():
    toc = [("ann", "Annotatsiya"), ("tuzilma", "Darslik tuzilishi"), ("mund", "Mundarija"), ("foyd", "Foydalanish tavsiyalari")]
    mund = ""
    for r, name, k, _, _ in BOBLAR:
        mund += f"<h3>{r}. {name}</h3>" + ul([f'<a href="mavzu{m["n"]}.html">§{m["n"]}. {m["title"]}</a>' for m in MAVZULAR if m["bob"] == k])
    mund += "<h3>Laboratoriya ishlari</h3>" + ul(['<a href="laboratoriya.html">Laboratoriya ishlariga kirish</a>'] + [f'<a href="mavzu{b["n"]}.html">§{b["n"]}. {b["title"]}</a>' for b in LABS])
    S = [sec("ann", 1, "Annotatsiya", f"<p>Elektron darslik umumta’lim maktablarining 10-sinf o‘quvchilari uchun mo‘ljallangan va fizika kursining {len(BOBLAR)} bobini — {", ".join(b[1].lower() for b in BOBLAR)} — {NM} ta mavzu va {len(LABS)} ta laboratoriya ishi asosida bayon etadi. {len(DARS)} ta mavzuda simulyatsiya, VR laboratoriya, 3D video, test va o‘yinlardan iborat to‘liq interaktiv dars bor. Mazmun O‘zbekiston umumiy o‘rta ta’lim fizika dasturi hamda xalqaro dasturlar (Cambridge International, IB Diploma Programme, NGSS) va PISA ilmiy savodxonlik mezonlariga muvofiqlashtirilgan.</p>"),
         sec("tuzilma", 2, "Darslik tuzilishi", "<p>Har bir mavzu sahifasi bir xil tuzilishga ega:</p>" + ul(["Maqsad va o‘lchanadigan natijalar («Men … bilaman / qila olaman»)", "Tayanch tushunchalar", "Nazariy qism (formulalar KaTeX bilan)", "Ishlangan misollar", "Interaktiv model va PhET virtual laboratoriyasi", "Fizika hayotda va texnikada (STEAM)", "Tipik xato tushunchalar", "Nazorat testi (o‘z-o‘zini tekshirish)", "Uch darajadagi savol va masalalar", "Manbalar va o‘qituvchi uchun dars rejasi"], True) + "<p>Laboratoriya ishi sahifasi: maqsad, jihozlar, nazariy asos, bajarish tartibi, o‘lchash jadvali, xatolik hisobi, virtual tajriba, nazorat savollari, xavfsizlik va hisobot.</p>"),
         sec("mund", 3, "Mundarija", mund),
         sec("foyd", 4, "Foydalanish tavsiyalari", ul(["<b>O‘quvchiga:</b> mavzuni tartib bilan o‘qing yoki tinglang; misolni yechimni ochmasdan avval o‘zingiz yeching; modelda bashorat qiling, keyin tekshiring; testni oxirida bajaring.", "<b>Tinglash:</b> sarlavha yonidagi “Tinglash” tugmasi matnni o‘zbekcha ovozda o‘qiydi.", "<b>Til:</b> yuqoridagi UZ / RU / EN tugmalari sahifani tarjima qiladi; kun/tun rejimi ko‘zni charchatmaydi."]))]
    html = (head("Darslik haqida", "Annotatsiya, darslik tuzilishi va mundarija") + header("annotatsiya.html") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("", "Darslik haqida")], "Kirish", "Annotatsiya va mundarija", "Darslikning maqsadi, tuzilishi va to‘liq mundarijasi.", [("c", f"{NM} mavzu"), ("", f"{len(LABS)} laboratoriya ishi")])
            + doc(toc, S, pager(None, ("mavzu1.html", "1-mavzu"))) + "</main>" + footer())
    write("annotatsiya.html", html)


# ---------------- Xalqaro standartlar ----------------
def standards_page():
    toc = [("boblar", "Boblar bo‘yicha muvofiqlik"), ("kompetensiya", "Kompetensiyalar"), ("mezonlar", "Dizayn mezonlari")]
    rows = [[f"{r}. {name}", BOB[k][2]["cam"], BOB[k][2]["ib"], BOB[k][2]["ngss"]] for r, name, k, _, _ in BOBLAR]
    S = [sec("boblar", 1, "Boblarning xalqaro dasturlarga muvofiqligi", "<p>Jadvalda har bir bob mazmuni xalqaro dasturlarning qaysi bo‘limlariga to‘g‘ri kelishi ko‘rsatilgan (bo‘lim raqamlari rasmiy dasturlardagi raqamlanish bo‘yicha).</p>"
                 + table(["Bob", "Cambridge AS &amp; A Level Physics (9702)", "IB DP Physics (2025-dan)", "NGSS (HS-PS)"], rows)
                 + ul([INTL["cambridge"], INTL["ib"], INTL["ngss"]])),
         sec("kompetensiya", 2, "Shakllantiriladigan kompetensiyalar (PISA ilmiy savodxonlik)", table(["Kompetensiya", "Darslikda amalga oshirilishi"], [
             ["Hodisalarni ilmiy tushuntirish", "Nazariya, ishlangan misollar, «Fizika hayotda» bo‘limi"],
             ["Ilmiy tadqiqotni loyihalash va baholash", "Laboratoriya ishlari: gipoteza, o‘lchash, xatolik, xulosa"],
             ["Ma’lumot va dalillarni ilmiy talqin qilish", "Grafiklar, o‘lchash jadvallari, interaktiv modellar bilan ishlash"]])),
         sec("mezonlar", 3, "Darslik dizayni mezonlari", table(["Mezon", "Darslikda amalga oshirilishi"], [
             ["Blum taksonomiyasi va konstruktiv moslashuv", "Natija → faoliyat → baholash bir-biriga mos; A/B/C darajadagi topshiriqlar"],
             ["Fizika ta’limi tadqiqotlari: faol o‘rganish", "«Bashorat qil → kuzat → tushuntir», tipik xato tushunchalar bilan ishlash"],
             ["SI birliklar tizimi (BIPM, 9-nashr)", "Barcha misollarda SI birliklari"],
             ["WCAG 2.2 AA (veb-qulaylik)", "Klaviatura bilan boshqarish, aria-yorliqlar, ovozli o‘qish, kun/tun rejimi"],
             ["UNESCO OER tavsiyasi (2019)", "Ro‘yxatdan o‘tishsiz ochiq kirish, manba kodi GitHub’da"]])
             + '<p class="muted" style="font-size:.85rem">Eslatma: jadvallar darslik dizayni qaysi mezonlarga yo‘naltirilganini ko‘rsatadi; rasmiy akkreditatsiya yoki sertifikatlashni anglatmaydi.</p>')]
    html = (head("Xalqaro standartlar", "Darslikning Cambridge, IB DP, NGSS va PISA mezonlariga muvofiqligi") + header("standartlar.html") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("", "Xalqaro standartlar")], "Muvofiqlik", "Xalqaro ta’lim talablariga muvofiqlik", "Har bir bobning xalqaro dasturlardagi mosligi va darslik dizayni mezonlari.", [("c", "Cambridge"), ("v", "IB DP"), ("a", "NGSS"), ("", "PISA")])
            + doc(toc, S) + "</main>" + footer())
    write("standartlar.html", html)


def teacher_page():
    toc = [("dars", "45 daqiqalik dars rejasi"), ("lab", "Laboratoriyani tashkil etish"), ("baholash", "Baholash"), ("tahrir", "Darslikni yangilash")]
    S = [sec("dars", 1, "45 daqiqalik dars rejasi shabloni", LESSON45),
         sec("lab", 2, "Laboratoriya ishlarini tashkil etish", ul(["2–3 o‘quvchidan iborat guruhlar; har bir guruh ishni o‘zi bajaradi va hisobotni himoya qiladi.", "Darsdan oldin o‘quvchilar ish sahifasidagi nazariya va virtual tajriba bilan tanishadi.", "Smartfon sensorlari (Phyphox) va videotahlil (Tracker) yetishmayotgan asboblarni to‘ldirishi mumkin."])),
         sec("baholash", 3, "Baholash bo‘yicha tavsiyalar", todo("Formativ (test, savol-javob) va summativ (bob yakunidagi nazorat, laboratoriya hisoboti) baholash rubrikalari.")),
         sec("tahrir", 4, "Darslikni yangilash", "<p>Sayt statik HTML/CSS/JS fayllaridan iborat va GitHub Pages’da ishlaydi. Mazmun <code>gen/mavzular.py</code> faylida saqlanadi; o‘zgartirgandan so‘ng <code>python gen/build.py .</code> buyrug‘i bilan sahifalar qayta yaratiladi.</p>")]
    html = (head("O‘qituvchi uchun", "Dars rejasi shabloni, laboratoriyani tashkil etish va baholash") + header("oqituvchi.html") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("", "O‘qituvchi uchun")], "Metodik qo‘llanma", "O‘qituvchi uchun qo‘llanma", "Dars rejasi, laboratoriya va baholash bo‘yicha tavsiyalar.", [])
            + doc(toc, S) + "</main>" + footer())
    write("oqituvchi.html", html)


GLOSS = [
    ("Tezlik", "Скорость", "Velocity", "Ko‘chishning shu ko‘chish sodir bo‘lgan vaqtga nisbati; vektor kattalik, birligi m/s.", 1),
    ("Tezlanish", "Ускорение", "Acceleration", "Tezlik o‘zgarishining shu o‘zgarish sodir bo‘lgan vaqtga nisbati; birligi m/s².", 3),
    ("Ko‘chish", "Перемещение", "Displacement", "Jismning boshlang‘ich vaziyatidan oxirgi vaziyatiga yo‘nalgan vektor.", 1),
    ("Kuch", "Сила", "Force", "Jismlarning o‘zaro ta’sir o‘lchovi; birligi nyuton (N).", 9),
    ("Massa", "Масса", "Mass", "Jismning inertlik va gravitatsion xossalari o‘lchovi; birligi kg.", 9),
    ("Impuls", "Импульс", "Momentum", "Massaning tezlikka ko‘paytmasi, \\(\\vec p=m\\vec v\\).", 16),
    ("Energiya", "Энергия", "Energy", "Jismning ish bajarish qobiliyatini tavsiflovchi kattalik; birligi joul (J).", 14),
    ("Quvvat", "Мощность", "Power", "Bajarilgan ishning vaqtga nisbati; birligi vatt (W).", 14),
    ("Kuch momenti", "Момент силы", "Torque", "Kuchning shu kuch yelkasiga ko‘paytmasi; birligi N·m.", 17),
    ("Bosim", "Давление", "Pressure", "Sirtga perpendikulyar ta’sir etuvchi kuchning yuzaga nisbati; birligi paskal (Pa).", 20),
    ("Ichki energiya", "Внутренняя энергия", "Internal energy", "Jism zarralarining kinetik va o‘zaro ta’sir potensial energiyalari yig‘indisi.", 27),
    ("Elektr zaryad", "Электрический заряд", "Electric charge", "Zarralarning elektromagnit ta’sirlashuvini tavsiflovchi kattalik; birligi kulon (C).", 30),
    ("Maydon kuchlanganligi", "Напряжённость поля", "Electric field strength", "Sinov zaryadiga ta’sir etuvchi kuchning shu zaryadga nisbati; birligi N/C (V/m).", 30),
    ("Elektr sig‘imi", "Электроёмкость", "Capacitance", "O‘tkazgich zaryadining uning potensialiga nisbati; birligi farad (F).", 34),
    ("Tok kuchi", "Сила тока", "Electric current", "O‘tkazgich ko‘ndalang kesimidan vaqt birligida o‘tgan zaryad; birligi amper (A).", 36),
    ("Qarshilik", "Сопротивление", "Resistance", "O‘tkazgichning elektr tokiga qarshilik ko‘rsatish xossasi; birligi om (Ω).", 35),
    ("Elektr yurituvchi kuch", "Электродвижущая сила", "Electromotive force", "Chet kuchlarning zaryadni ko‘chirishda bajargan ishining zaryadga nisbati; birligi volt (V).", 37),
]


def gloss_page():
    """Asosiy atamalar (uz–ru–en) va interaktiv darslar kutubxonasidagi lug‘atlar."""
    rows = "".join(f'<tr class="g-row"><td><b>{u}</b></td><td><span lang="ru">{r}</span></td><td><i lang="en">{e}</i></td><td>{d}</td><td><a href="mavzu{m}.html">§{m}</a></td></tr>' for u, r, e, d, m in sorted(GLOSS, key=lambda x: x[0].lower()))
    seen, extra = {g[0].lower() for g in GLOSS}, []
    for n in sorted(DARS):
        for _, title, items in DARS[n].get("LB") or []:
            if "lug" not in title.lower():
                continue
            for it in items:
                t, _, d = it.partition(" — ")
                if d and t.lower() not in seen:
                    seen.add(t.lower()); extra.append((t, d, n))
    rows += "".join(f'<tr class="g-row"><td><b>{t}</b></td><td></td><td></td><td>{d}</td><td><a href="mavzu{n}.html">§{n}</a></td></tr>' for t, d, n in sorted(extra, key=lambda x: x[0].lower()))
    total = len(GLOSS) + len(extra)
    body = f'<input class="search" type="text" placeholder="Atama qidirish (o‘zbekcha, ruscha yoki inglizcha)…" data-filter=".g-row" data-count="g-count" aria-label="Atama qidirish"><p class="muted" id="g-count">{total} ta natija</p><div class="tw"><table class="t"><thead><tr><th>Atama</th><th>Русский</th><th>English</th><th>Ta’rif</th><th>Mavzu</th></tr></thead><tbody>{rows}</tbody></table></div>'
    html = (head("Atamalar lug‘ati", "10-sinf fizika atamalari: o‘zbekcha–ruscha–inglizcha lug‘at") + header("glossariy.html") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("", "Lug‘at")], "Ilova", "Atamalar lug‘ati", "Asosiy atamalarning ruscha va inglizcha muqobili hamda har bir mavzuning qisqacha lug‘ati.", [("c", f"{total} atama")])
            + f'<div class="container" style="padding:2rem 0 3rem"><section class="doc-sec">{body}</section></div></main>' + footer())
    write("glossariy.html", html)


def notfound():
    hash_fix = '''<script>document.querySelectorAll('a[href^="#"]').forEach(function(a){a.href=location.href.split('#')[0]+a.getAttribute('href');});</script>'''
    html = head("Sahifa topilmadi", "404").replace('<meta charset="UTF-8">', '<meta charset="UTF-8"><base href="/10-Fizika/">', 1) + header() + '<main id="main">' + hero([("index.html", "Bosh sahifa")], "404", "Sahifa topilmadi", "So‘ralgan sahifa mavjud emas yoki ko‘chirilgan. Bosh sahifaga qayting.", []) + "</main>" + hash_fix + footer()
    write("404.html", html)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    assert [m["n"] for m in MAVZULAR] == list(range(1, NM + 1)), "mavzular 1..N tartibda bo‘lishi kerak"
    assert all(m["bob"] in BOB for m in MAVZULAR), "bob kaliti noto‘g‘ri"
    assert all(n in DARS or n in REJA for n in MAV), "har bir mavzuning mazmuni (darslar.json yoki reja.json) bo‘lishi kerak"
    assert all(REJA[n] in REJA_D for n in REJA) and all(os.path.exists(os.path.join(OUT, f"video/mavzu{n}.mp4")) for n in VIDEO)
    for M in MAVZULAR:
        mavzu_page(M)
    lab_intro_page(); index_page(); annot_page(); standards_page(); teacher_page(); gloss_page(); notfound()
    print("OK:", NM, "mavzu,", len(LABS), "laboratoriya ishi ->", os.path.abspath(OUT))
