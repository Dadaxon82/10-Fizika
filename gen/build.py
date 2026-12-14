"""Fizika 10 elektron darsligi sahifalarini generatsiya qilish:  python gen/build.py .
Dizayn va tuzilma: «Umumiy fizika» interaktiv elektron darsligi (github.com/Dadaxon82/Umumiy-fizika) asosida."""
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from common import *
from mavzular import BOBLAR, MAVZULAR, LABS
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


def todo(what):
    """Hali yozilmagan bo‘lim uchun belgi: mazmun gen/mavzular.py ga qo‘shilgach avtomatik almashadi."""
    return f'<div class="callout info"><b>Tayyorlanmoqda</b>{what}</div>'


def intl_line(bob):
    i = BOB[bob][2]
    return f'Cambridge International AS &amp; A Level Physics (9702): {i["cam"]} · IB DP Physics: {i["ib"]} · NGSS: {i["ngss"]}'


def phet_list(bob):
    return ul([f'<a href="https://phet.colorado.edu/en/simulations/{slug}" target="_blank" rel="noopener"><span lang="en">{name}</span></a>' for name, slug in BOB[bob][3]])


SAFETY = {
    "mex": ["Yuk va sharchalarni ehtiyotkorlik bilan ishlating; tebranayotgan yoki uchayotgan jism yo‘nalishida turmang.", "Shisha idishlar bilan ehtiyot bo‘ling; singan shishani qo‘l bilan yig‘mang.", "Asboblarni ish tugagach dastlabki holatiga qaytaring."],
    "issiq": ["Issiq suv va qizdirilgan jismlarni faqat qisqich bilan ushlang.", "Elektr isitgichni suvsiz yoqmang; shnur va vilkaning butunligini tekshiring.", "Termometr singanda darhol o‘qituvchiga xabar bering."],
    "elektr": ["Zanjirni faqat manba o‘chirilgan holda yig‘ing; o‘qituvchi tekshirmaguncha tokni ulamang.", "Ampermetrni ketma-ket, voltmetrni parallel ulang.", "Izolyatsiyasi shikastlangan simlardan foydalanmang; ish tugagach manbani o‘chiring."],
}
AREA_OF = {"kin": "mex", "din": "mex", "saq": "mex", "stat": "mex", "mkn": "issiq", "term": "issiq", "els": "elektr", "tok": "elektr"}


# ---------------- Mavzu sahifalari ----------------
def mavzu_page(M):
    n, bob = M["n"], M["bob"]
    r, bname = BOB[bob][:2]
    labs = [b for b in LABS if b["mav"] == n]
    toc = [("maqsad", "Maqsad va natijalar"), ("tushuncha", "Tayanch tushunchalar"), ("nazariya", "Nazariy qism"), ("misol", "Ishlangan misollar"),
           ("model", "Interaktiv model"), ("hayot", "Fizika hayotda"), ("xatolar", "Tipik xato tushunchalar"), ("test", "Nazorat testi"),
           ("savollar", "Savol va masalalar"), ("adabiyot", "Manbalar")]
    S = []
    S.append(sec("maqsad", 1, "Maqsad va kutilayotgan natijalar",
                 (f'<p>{M["goal"]}</p>' + ul(M["outcomes"]) if M.get("goal") else todo("Dars maqsadi va «Men … bilaman / qila olaman» ko‘rinishidagi o‘lchanadigan natijalar."))
                 + f'<p class="muted" style="font-size:.85rem">Xalqaro muvofiqlik: {intl_line(bob)}.</p>'))
    S.append(sec("tushuncha", 2, "Tayanch tushunchalar", f'<div class="chips">{"".join(f"<span class=\"chip c\">{t}</span>" for t in M["terms"])}</div>' if M.get("terms") else todo("Mavzuning asosiy atamalari (o‘zbekcha–ruscha–inglizcha lug‘atga bog‘langan).")))
    S.append(sec("nazariya", 3, "Nazariy qism", "".join(f"<h3>{n}.{k+1}. {h}</h3>{b}" for k, (h, b) in enumerate(M["theory"])) if M.get("theory") else todo("Nazariya: qonun va formulalar (KaTeX), chizmalar, birliklar va qo‘llanish chegaralari.")))
    S.append(sec("misol", 4, "Ishlangan misollar", "".join(f'<div class="example"><div class="ex-h">{k+1}-misol. {t}</div><div class="ex-b"><p><b>Shart.</b> {g}</p><details><summary>Yechimni ko‘rsatish</summary><p>{s}</p></details></div></div>' for k, (t, g, s) in enumerate(M["examples"])) if M.get("examples") else todo("2–3 ta bosqichma-bosqich yechilgan masala («Berilgan → Formula → Yechish → Javob»).")))
    S.append(sec("model", 5, "Interaktiv model", todo("Mavzu bo‘yicha brauzerda ishlaydigan model va «Bashorat qil → kuzat → tushuntir» topshiriqlari.") + f"<h3>Virtual laboratoriya (PhET, Kolorado universiteti)</h3>{phet_list(bob)}"))
    S.append(sec("hayot", 6, "Fizika hayotda va texnikada (STEAM)", M.get("life") or todo("Mavzuning kundalik hayot, texnika va kasblardagi qo‘llanilishi; kichik loyiha g‘oyasi.")))
    S.append(sec("xatolar", 7, "Tipik xato tushunchalar", table(["Noto‘g‘ri tasavvur", "To‘g‘ri tushuncha"], M["mistakes"]) if M.get("mistakes") else todo("O‘quvchilar ko‘p yo‘l qo‘yadigan xato tasavvurlar va ularning to‘g‘ri izohi.")))
    S.append(sec("test", 8, "Nazorat testi (o‘z-o‘zini tekshirish)", quiz(M["quiz"], f"m{n}") if M.get("quiz") else todo("10 savolli test: javob brauzerning o‘zida tekshiriladi, izoh bilan.")))
    rel = ("<h3>Bog‘liq laboratoriya ishlari</h3>" + ul([f'<a href="lab{b["n"]}.html">{b["n"]}-laboratoriya ishi. {b["title"]}</a>' for b in labs])) if labs else ""
    S.append(sec("savollar", 9, "Savol va masalalar", (ul(M["tasks"], True) if M.get("tasks") else todo("Uch darajadagi topshiriqlar: A — bilish, B — qo‘llash, C — tahlil va ijodiy masala.")) + rel))
    S.append(sec("adabiyot", 10, "Manbalar", ul([INTL["openstax_hs"], INTL["openstax"], INTL["hewitt"], INTL["giancoli"]]) + '<p class="muted" style="font-size:.85rem">Xalqaro darsliklar (ingliz tilida) mavzuni chuqurlashtirish uchun tavsiya etiladi; OpenStax darsliklari internetda bepul.</p>'))
    S.append(f'<section class="doc-sec teacher-note" id="oqituvchi"><h2>O‘qituvchi uchun: 45 daqiqalik dars rejasi</h2>{LESSON45}<p class="muted">Batafsil: <a href="oqituvchi.html">o‘qituvchi qo‘llanmasi</a>.</p></section>')
    prev = (f"mavzu{n-1}.html", f"{n-1}-mavzu") if n > 1 else ("annotatsiya.html", "Darslik haqida")
    nxt = (f"mavzu{n+1}.html", f"{n+1}-mavzu") if n < NM else ("laboratoriya.html", "Laboratoriya ishlariga kirish")
    chips = [("c", f"§{n}"), ("v", f"{r}. {bname}"), ("", "45 daqiqa")]
    body = (head(f"{n}-mavzu: {strip_tags(M['title'])}", f"10-sinf fizika: {strip_tags(M['title'])}") + header("index.html#mavzular") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("index.html#mavzular", "Mavzular"), ("", f"{n}-mavzu")], f"{r} bob · {n}-mavzu", M["title"], "", chips, read="maqsad,nazariya,misol")
            + doc(toc, S, pager(prev, nxt)) + "</main>" + footer())
    write(f"mavzu{n}.html", body)


LESSON45 = table(["Vaqt", "Bosqich", "Faoliyat"], [
    ["0–5", "Motivatsiya", "Muammoli savol yoki qisqa tajriba; oldingi mavzu bilan bog‘lash"],
    ["5–20", "Yangi bilim", "Nazariya: asosiy qonun va formulalar, birliklar"],
    ["20–30", "Model / tajriba", "O‘quvchilar avval natijani bashorat qiladi, so‘ng modelda tekshiradi"],
    ["30–40", "Mustahkamlash", "Ishlangan misol, juftlikda masala yechish"],
    ["40–45", "Refleksiya", "Testdan 3–4 savol, uyga vazifa (A/B/C darajalar)"]])


# ---------------- Laboratoriya sahifalari ----------------
def lab_page(b):
    n, mav = b["n"], b["mav"]
    toc = [("maqsad", "Ishning maqsadi"), ("jihoz", "Asbob va jihozlar"), ("nazariy", "Nazariy asos"), ("tartib", "Bajarish tartibi"), ("jadval", "O‘lchash jadvali"),
           ("hisob", "Hisoblash va xatolik"), ("model", "Virtual tajriba"), ("savollar", "Nazorat savollari"), ("xavfsizlik", "Xavfsizlik"), ("hisobot", "Hisobot")]
    S = [sec("maqsad", 1, "Ishning maqsadi", f'<p>{b["goal"]}</p><p class="muted">Nazariy asos: <a href="mavzu{mav}.html">{mav}-mavzu. {MAV[mav]["title"]}</a>.</p><div class="callout info"><b>Tayyorgarlik</b>Darsdan oldin nazariy asos va bajarish tartibini o‘qing, o‘lchash jadvalini daftarga chizib keling. Xatoliklarni hisoblash qoidalari: <a href="laboratoriya.html#xatolik">laboratoriya ishlariga kirish</a>.</div>'),
         sec("jihoz", 2, "Asbob va jihozlar", ul(b["equip"])),
         sec("nazariy", 3, "Nazariy asos", b.get("theory") or todo("Ishda tekshiriladigan qonun, hisoblash formulasi va qurilma chizmasi.")),
         sec("tartib", 4, "Ishni bajarish tartibi", ul(b["steps"], True) if b.get("steps") else todo("Bosqichma-bosqich bajarish tartibi.")),
         sec("jadval", 5, "O‘lchash natijalari jadvali", todo("Namunaviy o‘lchash jadvali (birliklari bilan).")),
         sec("hisob", 6, "Natijalarni hisoblash va xatolikni baholash", todo("Hisoblash namunasi, absolyut va nisbiy xatolik; natija \\(x=\\bar x\\pm\\Delta x\\) ko‘rinishida.")),
         sec("model", 7, "Virtual tajriba", todo("Ish qurilmasining interaktiv modeli: tajribaga tayyorlanish va natijani tekshirish uchun.") + f"<h3>PhET simulyatorlari</h3>{phet_list(b['bob'])}"),
         sec("savollar", 8, "Nazorat savollari", ul(b["questions"], True) if b.get("questions") else todo("5–6 ta nazorat savoli.")),
         sec("xavfsizlik", 9, "Xavfsizlik texnikasi", ul(SAFETY[AREA_OF[b["bob"]]] + ["Laboratoriyada ovqatlanish va ruxsatsiz asbobni yoqish taqiqlanadi."])),
         sec("hisobot", 10, "Hisobot tarkibi", ul(["Ish nomi, maqsadi, asbob va jihozlar", "Qurilma sxemasi va hisoblash formulasi", "O‘lchash natijalari jadvali (birliklari bilan)", "Hisoblash va xatolik; natija \\(x=\\bar x\\pm\\Delta x\\) ko‘rinishida", "Grafik (zarur bo‘lsa) va xulosa"], True))]
    prev = (f"lab{n-1}.html", f"{n-1}-laboratoriya") if n > 1 else ("laboratoriya.html", "Laboratoriyaga kirish")
    nxt = (f"lab{n+1}.html", f"{n+1}-laboratoriya") if n < len(LABS) else ("standartlar.html", "Xalqaro standartlar")
    chips = [("c", f"L{n}"), ("v", f"{BOB[b['bob']][0]}. {BOB[b['bob']][1]}"), ("a", f"Mavzu: §{mav}")]
    body = (head(f"{n}-laboratoriya ishi: {strip_tags(b['title'])}", strip_tags(b["goal"])[:160]) + header("index.html#laboratoriya") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("index.html#laboratoriya", "Laboratoriya"), ("", f"L{n}")], f"{n}-laboratoriya ishi", b["title"], "", chips, read="maqsad,nazariy,tartib")
            + doc(toc, S, pager(prev, nxt)) + "</main>" + footer())
    write(f"lab{n}.html", body)


def lab_intro_page():
    toc = [("xavfsizlik", "Xavfsizlik qoidalari"), ("olchash", "O‘lchash va asboblar"), ("xatolik", "O‘lchash xatoliklari"), ("grafik", "Grafik qurish"), ("hisobot", "Hisobot talablari")]
    S = [sec("xavfsizlik", 1, "Laboratoriyada xavfsizlik qoidalari", ul(SAFETY["mex"][:1] + SAFETY["issiq"][:1] + SAFETY["elektr"][:2])),
         sec("olchash", 2, "Fizik kattaliklarni o‘lchash va o‘lchov asboblari", todo("Asbobning o‘lchash chegarasi va bo‘linma qiymati; to‘g‘ri va bilvosita o‘lchash; smartfon sensorlari (Phyphox).")),
         sec("xatolik", 3, "O‘lchash xatoliklari", todo("Absolyut va nisbiy xatolik, o‘rtacha qiymat, asbob xatoligi; natijani yozish qoidalari (maktab darajasida, GUM tavsiyalari asosida).")),
         sec("grafik", 4, "Grafik qurish va natijani tahlil qilish", todo("O‘qlarni tanlash, nuqtalarni qo‘yish, eng yaxshi to‘g‘ri chiziq va qiyalikni aniqlash; Excel/GeoGebra bilan ishlash.")),
         sec("hisobot", 5, "Hisobot talablari", ul(["Ish nomi va maqsadi", "Asbob va jihozlar", "Sxema va formulalar", "O‘lchash jadvali", "Hisoblash va xatolik", "Xulosa"], True))]
    body = (head("Laboratoriya ishlariga kirish", "Xavfsizlik, o‘lchash xatoliklari, grafik va hisobot talablari") + header("index.html#laboratoriya") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("index.html#laboratoriya", "Laboratoriya"), ("", "Kirish")], f"Laboratoriya praktikumi · {len(LABS)} ta ish", "Laboratoriya ishlariga kirish", "Xavfsizlik qoidalari, o‘lchash va xatoliklar, grafik qurish va hisobot talablari.", [("c", f"{len(LABS)} ta ish")], read="xavfsizlik")
            + doc(toc, S, pager((f"mavzu{NM}.html", f"{NM}-mavzu"), ("lab1.html", "1-laboratoriya ishi"))) + "</main>" + footer())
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
        cards = "".join(card_link(f"mavzu{m['n']}.html", f"§{m['n']}", m["title"], "") for m in ms)
        mods += f'<h3 class="mod-h" style="margin:1.6rem 0 .8rem">{r}. {name} <span class="muted" style="font-weight:500;font-size:.9rem">· §{ms[0]["n"]}–§{ms[-1]["n"]}</span></h3><div class="grid grid-3">{cards}</div>'
    lab_cards = card_link("laboratoriya.html", "Kirish", "Xavfsizlik, o‘lchash va xatoliklar", "Laboratoriya ishlaridan oldin o‘qiladi: xatoliklar, grafik, hisobot.")
    lab_cards += "".join(card_link(f"lab{b['n']}.html", f"L{b['n']}", b["title"], f"{BOB[b['bob']][1]} · §{b['mav']}") for b in LABS)
    steps = [("1", "Motivatsiya", "Muammoli savol yoki qisqa tajriba bilan mavzuga qiziqish uyg‘otish."),
             ("2", "Nazariya", "Asosiy qonunlar, formulalar va SI birliklari; qo‘llanish chegaralari."),
             ("3", "Interaktiv model", "Bashorat qil → kuzat → tushuntir: parametrni o‘zgartirib, qonunni sinab ko‘rish."),
             ("4", "Masala", "Ishlangan misollar, tipik xatolar tahlili va A/B/C darajadagi topshiriqlar."),
             ("5", "Laboratoriya", "O‘lchash, xatolikni baholash, grafik qurish va xulosa chiqarish."),
             ("6", "STEAM va loyiha", "Fizikaning hayot va texnikadagi qo‘llanilishi; kichik tadqiqot loyihalari.")]
    st = "".join(f'<article class="card"><span class="badge">QADAM {a}</span><h3>{b}</h3><p class="muted">{c}</p></article>' for a, b, c in steps)
    feats = [("lec", "#mavzular", "01", f"{NM} ta mavzu", f"{len(BOBLAR)} bob: nazariya, ishlangan misollar, ovozli o‘qish va test."),
             ("lab", "#laboratoriya", "02", f"{len(LABS)} ta laboratoriya ishi", "Tartib, o‘lchash jadvali, xatolik hisobi va nazorat savollari."),
             ("mt", "standartlar.html", "03", "Xalqaro standartlar", "Cambridge, IB DP, NGSS va PISA ilmiy savodxonlik mezonlariga muvofiqlik."),
             ("sim", "#modellar", "04", "Interaktiv modellar", "PhET virtual laboratoriyalari va darslikning o‘z modellari.")]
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
<section id="laboratoriya" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Laboratoriya ishlari</div><h2>{len(LABS)} ta laboratoriya ishi</h2><p class="muted">Har birida maqsad, asbob-jihozlar, bajarish tartibi, o‘lchash jadvali, xatolik hisobi va nazorat savollari.</p></div><div class="grid grid-3">{lab_cards}</div></div></section>
<section id="modellar" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Interaktiv modellar</div><h2>Virtual laboratoriyalar</h2><p class="muted">Kolorado universitetining bepul PhET simulyatorlari; darslikning o‘z 3D modellari bosqichma-bosqich qo‘shiladi.</p></div><div class="grid grid-3">{phet_cards}</div></div></section>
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
    mund += "<h3>Laboratoriya ishlari</h3>" + ul(['<a href="laboratoriya.html">Laboratoriya ishlariga kirish</a>'] + [f'<a href="lab{b["n"]}.html">{b["n"]}. {b["title"]}</a>' for b in LABS])
    S = [sec("ann", 1, "Annotatsiya", f"<p>Elektron darslik umumta’lim maktablarining 10-sinf o‘quvchilari uchun mo‘ljallangan va fizika kursining {len(BOBLAR)} bobini — kinematika, dinamika, saqlanish qonunlari, statika va gidrostatika, molekulyar-kinetik nazariya, termodinamika, elektrostatika va o‘zgarmas elektr tokini — {NM} ta mavzu va {len(LABS)} ta laboratoriya ishi asosida bayon etadi. Mazmun O‘zbekiston umumiy o‘rta ta’lim fizika dasturi hamda xalqaro dasturlar (Cambridge International, IB Diploma Programme, NGSS) va PISA ilmiy savodxonlik mezonlariga muvofiqlashtirilgan.</p>"),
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
    ("Tezlik", "Скорость", "Velocity", "Ko‘chishning shu ko‘chish sodir bo‘lgan vaqtga nisbati; vektor kattalik, birligi m/s.", 3),
    ("Tezlanish", "Ускорение", "Acceleration", "Tezlik o‘zgarishining shu o‘zgarish sodir bo‘lgan vaqtga nisbati; birligi m/s².", 4),
    ("Ko‘chish", "Перемещение", "Displacement", "Jismning boshlang‘ich vaziyatidan oxirgi vaziyatiga yo‘nalgan vektor.", 2),
    ("Kuch", "Сила", "Force", "Jismlarning o‘zaro ta’sir o‘lchovi; birligi nyuton (N).", 10),
    ("Massa", "Масса", "Mass", "Jismning inertlik va gravitatsion xossalari o‘lchovi; birligi kg.", 10),
    ("Impuls", "Импульс", "Momentum", "Massaning tezlikka ko‘paytmasi, \\(\\vec p=m\\vec v\\).", 16),
    ("Energiya", "Энергия", "Energy", "Jismning ish bajarish qobiliyatini tavsiflovchi kattalik; birligi joul (J).", 19),
    ("Quvvat", "Мощность", "Power", "Bajarilgan ishning vaqtga nisbati; birligi vatt (W).", 18),
    ("Kuch momenti", "Момент силы", "Torque", "Kuchning shu kuch yelkasiga ko‘paytmasi; birligi N·m.", 21),
    ("Bosim", "Давление", "Pressure", "Sirtga perpendikulyar ta’sir etuvchi kuchning yuzaga nisbati; birligi paskal (Pa).", 23),
    ("Modda miqdori", "Количество вещества", "Amount of substance", "Moddadagi zarralar sonining Avogadro soniga nisbati; birligi mol.", 26),
    ("Temperatura", "Температура", "Temperature", "Jismning issiqlik holatini tavsiflovchi kattalik; SI birligi kelvin (K).", 29),
    ("Ichki energiya", "Внутренняя энергия", "Internal energy", "Jism zarralarining kinetik va o‘zaro ta’sir potensial energiyalari yig‘indisi.", 32),
    ("Elektr zaryad", "Электрический заряд", "Electric charge", "Zarralarning elektromagnit ta’sirlashuvini tavsiflovchi kattalik; birligi kulon (C).", 39),
    ("Maydon kuchlanganligi", "Напряжённость поля", "Electric field strength", "Sinov zaryadiga ta’sir etuvchi kuchning shu zaryadga nisbati; birligi N/C (V/m).", 41),
    ("Elektr sig‘imi", "Электроёмкость", "Capacitance", "O‘tkazgich zaryadining uning potensialiga nisbati; birligi farad (F).", 44),
    ("Tok kuchi", "Сила тока", "Electric current", "O‘tkazgich ko‘ndalang kesimidan vaqt birligida o‘tgan zaryad; birligi amper (A).", 45),
    ("Qarshilik", "Сопротивление", "Resistance", "O‘tkazgichning elektr tokiga qarshilik ko‘rsatish xossasi; birligi om (Ω).", 46),
    ("Elektr yurituvchi kuch", "Электродвижущая сила", "Electromotive force", "Chet kuchlarning zaryadni ko‘chirishda bajargan ishining zaryadga nisbati; birligi volt (V).", 49),
]


def gloss_page():
    rows = "".join(f'<tr class="g-row"><td><b>{u}</b></td><td><span lang="ru">{r}</span></td><td><i lang="en">{e}</i></td><td>{d}</td><td><a href="mavzu{m}.html">§{m}</a></td></tr>' for u, r, e, d, m in sorted(GLOSS, key=lambda x: x[0].lower()))
    body = f'<input class="search" type="text" placeholder="Atama qidirish (o‘zbekcha, ruscha yoki inglizcha)…" data-filter=".g-row" data-count="g-count" aria-label="Atama qidirish"><p class="muted" id="g-count">{len(GLOSS)} ta natija</p><div class="tw"><table class="t"><thead><tr><th>Atama</th><th>Русский</th><th>English</th><th>Ta’rif</th><th>Mavzu</th></tr></thead><tbody>{rows}</tbody></table></div>'
    html = (head("Atamalar lug‘ati", "10-sinf fizika atamalari: o‘zbekcha–ruscha–inglizcha lug‘at") + header("glossariy.html") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("", "Lug‘at")], "Ilova", "Atamalar lug‘ati", "O‘zbekcha atama, ruscha va inglizcha muqobili, qisqa ta’rif va u o‘rganiladigan mavzu.", [("c", f"{len(GLOSS)} atama")])
            + f'<div class="container" style="padding:2rem 0 3rem"><section class="doc-sec">{body}</section></div></main>' + footer())
    write("glossariy.html", html)


def notfound():
    hash_fix = '''<script>document.querySelectorAll('a[href^="#"]').forEach(function(a){a.href=location.href.split('#')[0]+a.getAttribute('href');});</script>'''
    html = head("Sahifa topilmadi", "404").replace('<meta charset="UTF-8">', '<meta charset="UTF-8"><base href="/10-Fizika/">', 1) + header() + '<main id="main">' + hero([("index.html", "Bosh sahifa")], "404", "Sahifa topilmadi", "So‘ralgan sahifa mavjud emas yoki ko‘chirilgan. Bosh sahifaga qayting.", []) + "</main>" + hash_fix + footer()
    write("404.html", html)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    assert [m["n"] for m in MAVZULAR] == list(range(1, NM + 1)), "mavzular 1..N tartibda bo‘lishi kerak"
    assert [b["n"] for b in LABS] == list(range(1, len(LABS) + 1)), "laboratoriya ishlari 1..N tartibda bo‘lishi kerak"
    assert all(m["bob"] in BOB for m in MAVZULAR) and all(b["mav"] in MAV and b["bob"] == MAV[b["mav"]]["bob"] for b in LABS), "bob/mavzu havolasi noto‘g‘ri"
    for M in MAVZULAR:
        mavzu_page(M)
    for b in LABS:
        lab_page(b)
    lab_intro_page(); index_page(); annot_page(); standards_page(); teacher_page(); gloss_page(); notfound()
    print("OK:", NM, "mavzu,", len(LABS), "laboratoriya ishi ->", os.path.abspath(OUT))
