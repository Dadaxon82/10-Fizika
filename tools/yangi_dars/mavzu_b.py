"""§50–§58 interaktiv darslari mazmuni (tools/yangi_dars/build.py uchun)."""
from mavzu_a import X, ul, f, plan, teach

T = {}

# ---------------------------------------------------------------- §50
T[50] = dict(
    t="Magnit maydon induksiyasi. Tokli o'tkazgichlarning magnit maydoni", em="🧲", icons=["🧲", "⚡", "🧭"],
    S=[
        ["Dars rejasi (45 daqiqa)", plan("Magnit maydon induksiyasi. Tokli o'tkazgichlarning magnit maydoni", X,
            "magnit maydon va uning kuch xarakteristikasi — magnit induksiya vektori bilan tanishish; magnit induksiya chiziqlari; to'g'ri tok, aylanma tok va solenoid maydonini hisoblash; parma (o'ng qo'l) qoidasini qo'llash.",
            "Ersted tajribasi: tokli sim ostidagi kompas strelkasi buriladi. «Tok va magnit qanday bog'langan?»",
            "magnit maydon, magnit induksiya B (Tesla), induksiya chiziqlari (uyurmali maydon), parma qoidasi, B = μ₀I/(2πr), halqa markazida B = μ₀I/(2R), solenoid B = μ₀nI, superpozitsiya.",
            "to'g'ri tok, B(r) grafigi, solenoid va halqa simulyatsiyalari.")],
        ["Magnit maydon", ul(
            "Harakatlanayotgan zaryadlar (tok) atrofida <b>magnit maydon</b> mavjud. U boshqa toklar va magnitlarga kuch bilan ta'sir qiladi.",
            "Ersted (1820): tokli o'tkazgich yonidagi magnit strelkasi buriladi. Amper: ikki tokli o'tkazgich o'zaro ta'sirlashadi.",
            "Doimiy magnitlarning maydoni ham atomlardagi elektronlarning «molekulyar toklari» bilan bog'liq (Amper gipotezasi).",
            "Magnit maydonni kichik magnit strelkasi yoki tokli ramka yordamida aniqlash mumkin.")],
        ["Magnit induksiya vektori", ul(
            "Maydonning kuch xarakteristikasi — <b>magnit induksiya</b> B. Uning moduli tokli ramkaga ta'sir qiluvchi maksimal aylantiruvchi momentning tok kuchi va yuzaga ko'paytmasiga nisbati:") + f("B = M<sub>max</sub> / (I·S)") + ul(
            "Birligi — <b>tesla</b> (T): 1 T = 1 N/(A·m).", "B yo'nalishi — erkin magnit strelkasining shimoliy (N) qutbi ko'rsatgan yo'nalish.",
            "Misollar: Yer maydoni ≈ 50 μT; doimiy magnit ≈ 0,1–1 T; MRT tomografi 1,5–3 T.")],
        ["Magnit induksiya chiziqlari", ul(
            "Har bir nuqtasida urinmasi B vektori bo'ylab yo'nalgan chiziqlar — <b>induksiya chiziqlari</b>.",
            "Ular doimo <b>yopiq</b> (boshlanishi va oxiri yo'q) — magnit maydon <b>uyurmali</b>. Tabiatda magnit zaryadlari (monopollar) topilmagan.",
            "Chiziqlar zich joyda maydon kuchli. Magnit tashqarisida chiziqlar N dan S ga yo'nalgan.",
            "Temir qipiqlari induksiya chiziqlarini ko'rinadigan qiladi.")],
        ["To'g'ri tokning maydoni", ul(
            "To'g'ri tok atrofidagi induksiya chiziqlari — o'tkazgichni o'rab olgan <b>konsentrik aylanalar</b>.",
            "<b>Parma qoidasi:</b> parmaning ilgarilanma harakati tok yo'nalishida bo'lsa, dastasining aylanishi B chiziqlari yo'nalishini ko'rsatadi. (O'ng qo'l: bosh barmoq — tok, bukilgan barmoqlar — B.)",
            "Induksiya moduli masofaga teskari proporsional:") + f("B = μ₀I/(2πr), μ₀ = 4π·10⁻⁷ T·m/A")],
        ["Aylanma tok va solenoid", ul(
            "Aylanma tok (halqa) markazidagi maydon:") + f("B = μ₀I/(2R)") + ul(
            "N o'ramli g'altak: B = μ₀NI/(2R).", "<b>Solenoid</b> — uzun silindrik g'altak. Ichida maydon bir jinsli:") + f("B = μ₀nI, n = N/l") + ul(
            "Solenoid tashqi maydoni polosali magnit maydoniga o'xshaydi: tok soat mili yo'nalishiga teskari ko'rinadigan uchi — N qutb.")],
        ["Superpozitsiya prinsipi", ul(
            "Bir nechta tok hosil qilgan maydonlar vektor ravishda qo'shiladi:") + f("B = B₁ + B₂ + … (vektor yig'indi)") + ul(
            "Masalan, Ersted tajribasida strelka Yer maydoni va tok maydoni yig'indisi bo'ylab joylashadi: tg α = B<sub>tok</sub>/B<sub>Yer</sub>.",
            "Qarama-qarshi yo'nalgan teng toklar o'rtasidagi nuqtada maydonlar qo'shiladi, bir yo'nalishdagi toklar o'rtasida — ayiriladi.")],
        ["Masala: magnit induksiya", ul(
            "<b>1.</b> 10 A tokli to'g'ri simdan 5 sm masofadagi B?", "B = 2·10⁻⁷·10/0,05 = 4·10⁻⁵ T = 40 μT — Yer maydoniga yaqin.",
            "<b>2.</b> Uzunligi 20 sm, 400 o'ramli solenoiddan 2 A tok o'tmoqda. B?", "n = 400/0,2 = 2000 m⁻¹; B = 4π·10⁻⁷·2000·2 ≈ 5·10⁻³ T = 5 mT.",
            "<b>3.</b> Radiusi 10 sm halqadan 5 A tok. Markazdagi B?", "B = 4π·10⁻⁷·5/(2·0,1) ≈ 3,1·10⁻⁵ T = 31 μT.")],
        ["Tabiatda va texnikada", ul(
            "🌍 Yer magnit maydoni bizni Quyosh shamolidan himoya qiladi; qutb shafag'i shu bilan bog'liq.", "🧭 Kompas — Yer maydonida yo'nalish topish.",
            "🏥 MRT tomografi — o'ta o'tkazuvchan solenoidning kuchli bir jinsli maydoni (1,5–3 T).", "🔔 Elektromagnit qo'ng'iroq, rele, magnitli kran.",
            "🐦 Qushlar va dengiz toshbaqalari Yer magnit maydoni bo'yicha mo'ljal oladi.")],
        ["Tarixiy ma'lumot", ul(
            "<b>Hans Kristian Ersted</b> (1820) — tokning magnit ta'sirini kashf etgan.", "<b>Andre-Mari Amper</b> (1820) — toklarning o'zaro ta'siri, molekulyar toklar gipotezasi.",
            "<b>Jan-Batist Bio va Feliks Savar</b> (1820), <b>Laplas</b> — tok elementining maydoni qonuni.", "<b>Nikola Tesla</b> sharafiga induksiya birligi «tesla» deb atalgan (1960).")],
        ["Asosiy formulalar", f("B = M<sub>max</sub>/(IS)", "B = μ₀I/(2πr)", "B = μ₀I/(2R)", "B = μ₀nI = μ₀NI/l", "μ₀ = 4π·10⁻⁷ T·m/A")],
        ["Nazorat savollari", ul(
            "1. Magnit maydon qanday manbalar tomonidan hosil qilinadi?", "2. Magnit induksiya qanday aniqlanadi? Birligi?", "3. Nega magnit induksiya chiziqlari yopiq?",
            "4. Parma qoidasini tushuntiring.", "5. To'g'ri tokdan masofa 2 marta ortsa, B qanday o'zgaradi?", "6. Solenoid ichidagi maydon nimalarga bog'liq?")],
        ["O'qituvchi uchun metodik tavsiyalar", teach(
            "tok manbai, to'g'ri sim, kompaslar, temir qipiqlari, karton, solenoid, magnit strelkalar, Xoll datchigi yoki smartfon magnitometri (phyphox).",
            "Ersted tajribasi; temir qipiqlari bilan to'g'ri tok va solenoid maydon spektrlari; smartfon magnitometri bilan B(r) ni o'lchash.",
            "elektr va magnit maydonlarni taqqoslash jadvali tuzdiring (manbai, chiziqlari, kuch xarakteristikasi).")],
    ],
    sims=[
        dict(n="To'g'ri tokning maydoni", k="simB", d="o'tkazgich kesimi: ⊙ — tok bizga qarab, ⊗ — bizdan. Induksiya chiziqlari konsentrik aylanalar. Tok yo'nalishini o'zgartiring — kompas strelkasi teskari buriladi.",
             p=[("I", "Tok kuchi I (A)", -10, 10, 1, 5), ("r", "Masofa r (sm)", 1, 10, 1, 5)]),
        dict(n="B(r) grafigi", k="grafik", d="to'g'ri tok maydonining masofaga bog'liqligi B = μ₀I/(2πr) — giperbola. Yashil chiziq — Yer maydoni (50 μT).",
             o='{x:["r, sm",0.5,20],y:["B, μT",0,200],L:[[(x,v)=>2e-7*v.I/(x/100)*1e6,"#0b78d1","B = μ₀I/(2πr)"],[(x,v)=>50,"#16a34a","Yer maydoni"]],m:v=>v.r,out:v=>"I = "+v.I+" A, r = "+v.r+" sm: B = "+f2(2e-7*v.I/(v.r/100)*1e6,1)+" μT. Masofa 2 marta ortsa, B 2 marta kamayadi."}',
             p=[("I", "Tok kuchi I (A)", 1, 50, 1, 20), ("r", "Masofa r (sm)", 1, 20, 1, 5)]),
        dict(n="Solenoid maydoni", k="solenoid", d="solenoid ichida maydon bir jinsli: B = μ₀nI, n = N/l. O'ramlar soni, uzunlik va tokni o'zgartiring.",
             p=[("I", "Tok kuchi I (A)", 0.5, 5, 0.5, 2), ("N", "O'ramlar soni N", 50, 1000, 50, 400), ("l", "Uzunlik l (sm)", 10, 50, 5, 20)]),
        dict(n="Aylanma tok (halqa)", k="solenoid", o='{halqa:1}', d="N o'ramli yassi g'altak markazidagi maydon B = μ₀NI/(2R). O'ng qo'l qoidasi bilan yo'nalishni aniqlang.",
             p=[("I", "Tok kuchi I (A)", 1, 10, 1, 5), ("N", "O'ramlar soni N", 1, 50, 1, 10), ("R", "Radius R (sm)", 2, 15, 1, 10)]),
    ],
    V=[
        ["Ersted tajribasi", "Tokli sim yonidagi magnit strelkasi buriladi. Tok yo'nalishi o'zgarsa, strelka teskari tomonga buriladi. Tok atrofida magnit maydon bor.", 0, {"I": [-10, 10]}],
        ["Induksiya chiziqlari", "To'g'ri tok atrofidagi induksiya chiziqlari o'tkazgichni o'rab olgan konsentrik aylanalar. Ular yopiq — magnit maydon uyurmali.", 0, {"r": [1, 10]}],
        ["B va masofa", "To'g'ri tokning maydoni masofaga teskari proporsional: B teng mu nol I bo'linib ikki pi r. Masofa ikki marta ortsa, maydon ikki marta susayadi.", 1, {"r": [1, 20]}],
        ["Solenoid", "Solenoid ichida maydon bir jinsli va kuchli: B teng mu nol n I. Tashqarida u polosali magnitga o'xshaydi.", 2, {"N": [100, 1000]}],
        ["Aylanma tok", "Halqa markazidagi maydon tok kuchiga to'g'ri, radiusga teskari proporsional. Yo'nalishni o'ng qo'l qoidasi bilan topamiz.", 3, {"I": [1, 10]}],
    ],
    vr=dict(t="To'g'ri tokning magnit maydoni", a="galtak", race="Magnit induksiya",
            d="Stolda tokli o'tkazgich va kompas (magnit strelkasi). Tok kuchi I va masofa r ni tanlang: B = μ₀I/(2πr). <b>Vazifa:</b> induksiyani 🎯 nishon qiymatiga keltiring — har bir urish +1 ⭐!",
            p=[("I", "⚡ Tok kuchi I", "A", 1, 10, 1, 5), ("r", "📏 Masofa r", "sm", 1, 10, 1, 5)],
            f="20*H/y", r=("B", "μT", 1), fs="B = μ₀I/(2πr)",
            note="🧭 strelka og'ishi — maydon kuchiga mos; 🌡 qizil ustun — B (μT). B = 2·10⁻⁷·I/r."),
    Q=[
        ["Magnit maydon manbai?", ["Harakatlanayotgan zaryadlar (tok)", "Tinch turgan zaryadlar", "Faqat Yer"], "Doimiy magnitlarda — molekulyar toklar."],
        ["Magnit induksiya birligi?", ["Tesla (T)", "Veber (Wb)", "Genri (H)"], "1 T = 1 N/(A·m)."],
        ["Magnit induksiya chiziqlari…", ["doim yopiq", "musbat zaryaddan boshlanadi", "to'g'ri chiziqli"], "Maydon uyurmali."],
        ["To'g'ri tok maydoni formulasi?", ["B = μ₀I/(2πr)", "B = μ₀nI", "B = μ₀I/(2R)"], "Masofaga teskari proporsional."],
        ["Masofa 3 marta ortsa, to'g'ri tok maydoni…", ["3 marta kamayadi", "9 marta kamayadi", "3 marta ortadi"], "B ∝ 1/r."],
        ["Solenoid ichidagi maydon?", ["B = μ₀nI", "B = μ₀I/(2πr)", "B = μ₀/(nI)"], "n = N/l."],
        ["Halqa markazidagi maydon?", ["B = μ₀I/(2R)", "B = μ₀IR", "B = μ₀I/(4πR²)"], "R — halqa radiusi."],
        ["To'g'ri tok maydoni yo'nalishi qaysi qoida bilan topiladi?", ["Parma (o'ng qo'l) qoidasi", "Chap qo'l qoidasi", "Lens qoidasi"], "Bosh barmoq — tok."],
        ["μ₀ = ?", ["4π·10⁻⁷ T·m/A", "8,85·10⁻¹² F/m", "9·10⁹ N·m²/C²"], "Magnit doimiysi."],
        ["Yer magnit maydoni taxminan…", ["50 μT", "5 T", "0,5 T"], "Kompasni buradi."],
        ["Tokning magnit ta'sirini kim kashf etgan?", ["Ersted", "Faradey", "Tesla"], "1820-yil."],
        ["Solenoidda o'ramlar soni 2 marta (l o'zgarmas) oshsa, B…", ["2 marta ortadi", "4 marta ortadi", "o'zgarmaydi"], "B ∝ n."],
        ["B yo'nalishi — bu…", ["Magnit strelkasining N qutbi ko'rsatgan yo'nalish", "Tok yo'nalishi", "Kuch yo'nalishi"], "Ta'rif bo'yicha."],
    ],
    g=dict(
        tf=[("Tinch turgan zaryad magnit maydon hosil qiladi.", 0), ("Induksiya chiziqlari yopiq.", 1), ("Solenoid ichida maydon bir jinsli.", 1),
            ("To'g'ri tokdan uzoqlashgan sari B ortadi.", 0), ("Magnit induksiya teslada o'lchanadi.", 1)],
        pairsH="Tok shaklini uning maydon formulasi bilan juftlang",
        pairs=[["To'g'ri tok", "B = μ₀I/(2πr)"], ["Halqa markazi", "B = μ₀I/(2R)"], ["Solenoid", "B = μ₀nI"], ["N o'ramli g'altak", "B = μ₀NI/(2R)"], ["Ramka momenti orqali", "B = M/(IS)"]],
        calc=[("I = 10 A, r = 0,1 m. B (μT) = ?", 20), ("To'g'ri tokdan r masofada B = 20 μT. Tok 3 marta oshirildi. B (μT) = ?", 60), ("B = 40 μT, r = 0,05 m. I (A) = ?", 10),
              ("M = 0,02 N·m, I = 2 A, S = 0,01 m². B (T) = ?", 1), ("N = 400, l = 0,2 m. n (m⁻¹) = ?", 2000)],
        ordH="Ersted tajribasi bosqichlarini tartiblang",
        ord=["Kompasni stolga qo'yib, strelka to'xtashini kutish", "Simni strelka ustidan shimol–janub bo'ylab tortish", "Zanjirni ulab, strelka burilishini kuzatish",
             "Tok yo'nalishini o'zgartirish", "Strelka teskari tomonga burilganini qayd etish"],
        memH="Olim va uning hissasini toping",
        mem=[["Ersted", "Tokning magnit ta'siri"], ["Amper", "Molekulyar toklar"], ["Bio–Savar", "Tok elementi maydoni"], ["Tesla", "Induksiya birligi nomi"], ["Gilbert", "Yer — ulkan magnit"]],
        words=[["TESLA", "Magnit induksiya birligi"], ["SOLENOID", "Uzun silindrik g'altak"], ["PARMA", "Yo'nalishni topish qoidasi asbobi"], ["KOMPAS", "Magnit strelkali asbob"], ["ERSTED", "1820-yil kashfiyoti muallifi"]],
        mil=[["B birligi:", ["Tesla", "Veber", "Genri"]], ["To'g'ri tok B:", ["μ₀I/(2πr)", "μ₀nI", "μ₀IR"]], ["Induksiya chiziqlari:", ["Yopiq", "Ochiq", "Nuqtali"]],
             ["Solenoid B:", ["μ₀nI", "μ₀I/(2R)", "μ₀/(nI)"]], ["Yo'nalish qoidasi:", ["Parma", "Chap qo'l", "Lens"]]],
    ),
    LB=dict(f=["B = M_max/(IS) — induksiya ta'rifi", "B = μ₀I/(2πr) — to'g'ri tok", "B = μ₀I/(2R) — halqa markazi", "B = μ₀nI — solenoid", "μ₀ = 4π·10⁻⁷ T·m/A"],
            u=["B — magnit induksiya, T", "I — tok kuchi, A", "r, R — masofa, radius, m", "n — o'ramlar zichligi, m⁻¹", "M — aylantiruvchi moment, N·m"],
            l=["Magnit maydon — harakatlanuvchi zaryadlar maydoni", "Magnit induksiya — maydonning kuch xarakteristikasi", "Induksiya chiziqlari — B ga urinma yopiq chiziqlar", "Uyurmali maydon — chiziqlari yopiq maydon", "Solenoid — uzun silindrik g'altak"],
            o=["Uilyam Gilbert (1600) — Yer magnit maydoni", "Hans Ersted (1820) — tokning magnit ta'siri", "Andre-Mari Amper (1820) — toklar o'zaro ta'siri", "Bio, Savar, Laplas (1820) — tok elementi maydoni"]),
)

# ---------------------------------------------------------------- §51
T[51] = dict(
    t="Magnit maydonning tokli o'tkazgichga ta'siri", em="🧲", icons=["🧲", "👈", "⚙️"],
    S=[
        ["Dars rejasi (45 daqiqa)", plan("Magnit maydonning tokli o'tkazgichga ta'siri", X,
            "Amper kuchini va uning formulasini o'rganish; chap qo'l qoidasi bilan kuch yo'nalishini aniqlash; magnit maydonning tokli ramkaga ta'siri va magnitoelektrik asboblar ishlash prinsipini tushuntirish.",
            "Taqa magnit orasidagi yengil alyuminiy sterjendan tok o'tkazilsa, u «sakrab» chiqadi. Nega?",
            "Amper kuchi F = IBL sin α, chap qo'l qoidasi, ramkaga ta'sir etuvchi moment M = NBIS sin α, ampermetr va voltmetr tuzilishi, karnay.",
            "Amper kuchi simulyatsiyasi, F(α) va F(I) grafiklari, magnitoelektrik asbob modeli.")],
        ["Amper kuchi", ul(
            "Magnit maydonda joylashgan tokli o'tkazgichga kuch ta'sir qiladi — <b>Amper kuchi</b>:") + f("F<sub>A</sub> = I·B·L·sin α") + ul(
            "α — tok yo'nalishi va B vektori orasidagi burchak.", "Tok B ga parallel bo'lsa (α = 0) — kuch nolga teng; perpendikulyar bo'lsa (α = 90°) — maksimal: F = IBL.",
            "Bu formuladan B ning ta'rifi ham kelib chiqadi: B = F<sub>max</sub>/(IL).")],
        ["Chap qo'l qoidasi", ul(
            "Chap qo'l kaftini shunday tutamizki, magnit induksiya chiziqlari kaftga kirsin, to'rt barmoq tok yo'nalishini ko'rsatsin — shunda 90° ga ochilgan bosh barmoq <b>Amper kuchi</b> yo'nalishini ko'rsatadi.",
            "Amper kuchi ham tokka, ham B ga perpendikulyar.", "Tok yoki maydon yo'nalishi o'zgarsa — kuch teskariga o'zgaradi; ikkalasi birdan o'zgarsa — kuch yo'nalishi saqlanadi.")],
        ["Magnit maydonda tokli ramka", ul(
            "Bir jinsli maydondagi tokli ramkaning qarama-qarshi tomonlariga teskari yo'nalgan Amper kuchlari ta'sir qiladi — ular <b>juft kuch</b> hosil qilib, ramkani aylantiradi.",
            "Aylantiruvchi moment:") + f("M = N·B·I·S·sin α") + ul(
            "α — ramka normali va B orasidagi burchak; S — ramka yuzi; N — o'ramlar soni.",
            "Ramka tekisligi B ga perpendikulyar bo'lganda (α = 0) moment nolga teng — muvozanat holati.")],
        ["Magnitoelektrik asboblar", ul(
            "Ampermetr, voltmetr, galvanometr: doimiy magnit qutblari orasida yengil ramka (g'altak) joylashgan, unga strelka mahkamlangan.",
            "Tok o'tganda Amper kuchlari momenti ramkani buradi, spiral prujina qarshilik qiladi. Muvozanatda burilish burchagi tokka proporsional: φ ~ I.",
            "Shuning uchun bunday asboblarning shkalasi tekis (bir xil bo'laklarga bo'lingan).",
            "Ramka tokini teskariga o'zgartirsa, strelka teskari og'adi — asbobda «+» va «−» qisqichlari bor.")],
        ["Amper kuchining qo'llanilishi", ul(
            "⚙️ Elektr dvigatellari — ramkaning aylanishi.", "🔊 Karnay (dinamik): tovush chastotali tok g'altakka ta'sir qilib, diffuzorni tebrantiradi.",
            "🚄 Relsli tezlatkich (railgun), elektromagnit nasoslar (suyuq metallarni haydash).", "📏 Magnitoelektrik o'lchov asboblari.",
            "🎧 Quloqchinlar, qattiq disk boshchasi aktuatori.")],
        ["Masala: Amper kuchi", ul(
            "<b>1.</b> B = 0,5 T maydonda uzunligi 20 sm, tok kuchi 4 A bo'lgan o'tkazgich B ga 30° burchak ostida. F = ?",
            "F = IBL sin α = 4·0,5·0,2·0,5 = 0,2 N.",
            "<b>2.</b> Massasi 10 g, uzunligi 10 sm gorizontal sterjen B = 0,2 T gorizontal maydonda «osilib» turishi uchun qanday tok kerak?",
            "IBL = mg ⇒ I = mg/(BL) = 0,01·9,8/(0,2·0,1) = 4,9 A.",
            "<b>3.</b> 100 o'ramli, yuzi 4 sm² ramka B = 0,1 T da 2 mA tokda: M<sub>max</sub> = NBIS = 100·0,1·0,002·4·10⁻⁴ = 8·10⁻⁶ N·m.")],
        ["Tarixiy ma'lumot", ul(
            "<b>Andre-Mari Amper</b> (1775–1836) — 1820-yilda tokli o'tkazgichlarning o'zaro ta'sirini va magnit maydonning tokka ta'sirini o'rgangan.",
            "<b>Maykl Faradey</b> (1821) — tokli simning magnit atrofida aylanishini ko'rsatgan («elektromagnit aylanish») — dvigatelning birinchi modeli.",
            "<b>Jak d'Arsonval</b> (1882) — ko'zg'usi va harakatlanuvchi g'altakli galvanometr.")],
        ["Asosiy formulalar", f("F = IBL·sin α", "B = F<sub>max</sub>/(IL)", "M = NBIS·sin α", "φ ~ I (magnitoelektrik asbob)")],
        ["Nazorat savollari", ul(
            "1. Amper kuchi qanday kattaliklarga bog'liq?", "2. Qaysi holatda Amper kuchi nolga teng?", "3. Chap qo'l qoidasini ta'riflang.",
            "4. Magnit maydonda tokli ramka nima uchun aylanadi?", "5. Magnitoelektrik asbob shkalasi nega tekis?", "6. Karnay qanday ishlaydi?")],
        ["Xulosa", ul("Magnit maydon tokli o'tkazgichga F = IBL sin α kuch bilan ta'sir qiladi.", "Kuch yo'nalishi — chap qo'l qoidasi.", "Ramkaga moment ta'sir qiladi — dvigatel va o'lchov asboblari asosi.")],
        ["O'qituvchi uchun metodik tavsiyalar", teach(
            "taqa magnit, yengil alyuminiy yoki mis sterjen, ikki rels (sim), tok manbai, reostat, ramka modeli, galvanometr, karnay.",
            "«qaltirovchi sterjen» tajribasi; galvanometrni ochib ichki tuzilishini ko'rsatish; karnayga batareya ulab diffuzor siljishini ko'rish.",
            "chap qo'l qoidasini barcha o'quvchi qo'li bilan mashq qilsin; F(α) grafikdan sin bog'lanishini tahlil qildiring.")],
    ],
    sims=[
        dict(n="Amper kuchi", k="amper", d="o'tkazgich taqa magnit qutblari orasida. Tok, induksiya, uzunlik va burchakni o'zgartiring — Amper kuchi F = IBL sin α va uning yo'nalishi (chap qo'l qoidasi).",
             p=[("I", "Tok kuchi I (A, ishorali)", -10, 10, 1, 4), ("B", "Induksiya B (T)", 0.1, 1, 0.1, 0.5), ("L", "Uzunlik L (sm)", 5, 30, 5, 20), ("a", "Burchak α (°)", 0, 90, 15, 90)]),
        dict(n="F(α) grafigi", k="grafik", d="Amper kuchining tok va maydon orasidagi burchakka bog'liqligi — sinusoida. α = 90° da kuch maksimal.",
             o='{x:["α, °",0,180],y:["F, N",0,3],L:[[(x,v)=>v.I*v.B*0.2*Math.sin(x*Math.PI/180),"#16a34a","F = IBL sin α"]],m:v=>v.a,out:v=>"α = "+v.a+"°: F = "+f2(v.I*v.B*.2*Math.sin(v.a*Math.PI/180),3)+" N (L = 0,2 m). α = 0° va 180° da kuch nol."}',
             p=[("I", "Tok kuchi I (A)", 1, 15, 1, 10), ("B", "Induksiya B (T)", 0.1, 1, 0.1, 0.5), ("a", "Burchak α (°)", 0, 180, 5, 60)]),
        dict(n="Magnitoelektrik asbob", k="motor", o='{asbob:1,mA:1,k:8e-6}', d="ampermetr modeli: magnit qutblari orasidagi ramkaga tok o'tganda moment ta'sir qiladi va strelka buriladi; prujina uni muvozanatlaydi. Burilish tokka proporsional.",
             p=[("I", "Tok kuchi I (mA)", -10, 10, 1, 4), ("B", "Induksiya B (T)", 0.1, 0.5, 0.1, 0.5), ("N", "O'ramlar soni N", 50, 200, 50, 200), ("S", "Ramka yuzi S (sm²)", 1, 5, 1, 5)]),
        dict(n="F(I) grafigi", k="grafik", d="o'zgarmas maydonda Amper kuchi tok kuchiga to'g'ri proporsional. Turli B lar uchun to'g'ri chiziqlar og'malari BL ga teng.",
             o='{x:["I, A",0,10],y:["F, N",0,2],L:[[(x,v)=>x*v.B*v.L/100,"#0b78d1","B tanlangan"],[(x,v)=>x*.1*v.L/100,"#9aa3ab","B = 0,1 T"]],m:v=>v.I,out:v=>"I = "+v.I+" A: F = IBL = "+f2(v.I*v.B*v.L/100,3)+" N."}',
             p=[("I", "Tok kuchi I (A)", 0, 10, 1, 5), ("B", "Induksiya B (T)", 0.1, 1, 0.1, 0.6), ("L", "Uzunlik L (sm)", 5, 30, 5, 20)]),
    ],
    V=[
        ["Sakrovchi sterjen", "Taqa magnit orasidagi sterjenga tok ulansa, u chetga suriladi: magnit maydon tokli o'tkazgichga kuch bilan ta'sir qiladi. Bu Amper kuchi.", 0, {"I": [1, 10]}],
        ["Chap qo'l qoidasi", "Induksiya chiziqlari kaftga kirsa, to'rt barmoq tok bo'ylab bo'lsa, bosh barmoq Amper kuchi yo'nalishini ko'rsatadi. Tok yo'nalishi o'zgarsa, kuch teskari bo'ladi.", 0, {"I": [8, -8]}],
        ["Burchakning roli", "Kuch F teng I B L sinus alfa. Tok maydonga parallel bo'lsa kuch nol, perpendikulyar bo'lsa maksimal.", 1, {"a": [0, 180]}],
        ["O'lchov asbobi", "Ampermetrda magnit qutblari orasida yengil ramka bor. Tok o'tganda ramka buriladi, prujina esa uni to'xtatadi. Burilish burchagi tokka proporsional.", 2, {"I": [-8, 8]}],
        ["Kuch va tok", "Amper kuchi tok kuchiga to'g'ri proporsional. Grafik — koordinata boshidan o'tuvchi to'g'ri chiziq.", 3, {"I": [0, 10]}],
    ],
    vr=dict(t="Amper kuchi", a="rels", race="Amper kuchi",
            d="Stolda ikki rels, ular ustida L = 20 sm uzunlikdagi mis sterjen; tepada va pastda magnitlar. Tok kuchi I va induksiya B ni tanlang: F = IBL. <b>Vazifa:</b> kuchni 🎯 nishon qiymatiga keltiring — har bir urish +1 ⭐!",
            p=[("I", "⚡ Tok kuchi I", "A", 1, 10, 1, 5), ("B", "🧲 Induksiya B", "T", 0.1, 1, 0.1, 0.5)],
            f="0.2*H*y", r=("F", "N", 2), fs="F = IBL",
            note="🟤 sterjen relslarda harakatlanadi — tez tebranish katta tokka mos; 🌡 qizil ustun — Amper kuchi F (N)."),
    Q=[
        ["Amper kuchi formulasi?", ["F = IBL sin α", "F = qvB sin α", "F = μ₀I/(2πr)"], "Tokli o'tkazgichga ta'sir."],
        ["Tok B ga parallel bo'lsa, Amper kuchi…", ["nolga teng", "maksimal", "IBL ga teng"], "sin 0 = 0."],
        ["Amper kuchi yo'nalishi qaysi qoida bilan aniqlanadi?", ["Chap qo'l qoidasi", "Parma qoidasi", "Lens qoidasi"], "Kaftga B kiradi, barmoqlar — tok."],
        ["I = 2 A, B = 0,5 T, L = 0,4 m, α = 90°. F = ?", ["0,4 N", "4 N", "0,1 N"], "2·0,5·0,4."],
        ["Tok va maydon yo'nalishlari birdan o'zgarsa, kuch…", ["yo'nalishini saqlaydi", "teskariga o'zgaradi", "nolga aylanadi"], "Ikki marta teskari — avvalgi yo'nalish."],
        ["Tokli ramkaga ta'sir etuvchi moment?", ["M = NBIS sin α", "M = NBI/S", "M = IBL"], "Juft kuch momenti."],
        ["Magnitoelektrik asbob shkalasi tekis, chunki…", ["burilish burchagi tokka proporsional", "magnit kuchsiz", "prujina yo'q"], "φ ~ I."],
        ["Karnay ishlashi nimaga asoslangan?", ["Magnit maydonning tokli g'altakka ta'siriga", "Elektrolizga", "Fotoeffektga"], "Amper kuchi diffuzorni tebratadi."],
        ["Amper kuchi tokka va B ga nisbatan…", ["ikkalasiga ham perpendikulyar", "tokka parallel", "B ga parallel"], "Vektor ko'paytma."],
        ["B ning ta'rifi Amper kuchi orqali?", ["B = F_max/(IL)", "B = FIL", "B = IL/F"], "1 T = 1 N/(A·m)."],
        ["Ramka tekisligi B ga perpendikulyar bo'lsa, moment…", ["nolga teng", "maksimal", "cheksiz"], "Muvozanat holati."],
        ["Elektr dvigatel qanday hodisaga asoslangan?", ["Magnit maydonning tokli ramkaga ta'siri", "Elektromagnit induksiya", "Elektroliz"], "Amper kuchlari momenti."],
    ],
    g=dict(
        tf=[("Amper kuchi tok kuchiga proporsional.", 1), ("Tok B bo'ylab yo'nalganda kuch maksimal.", 0), ("Amper kuchi yo'nalishi chap qo'l qoidasi bilan topiladi.", 1),
            ("Magnitoelektrik asbob o'zgaruvchan tokni bevosita o'lchaydi.", 0), ("Ramkaga juft kuch ta'sir qiladi.", 1)],
        pairsH="Qurilmani unda ishlaydigan Amper kuchi vazifasi bilan juftlang",
        pairs=[["Elektr dvigatel", "Ramkani aylantiradi"], ["Karnay", "Diffuzorni tebratadi"], ["Ampermetr", "Strelkani buradi"], ["Railgun", "Snaryadni tezlatadi"], ["MGD nasos", "Suyuq metallni haydaydi"]],
        calc=[("I = 5 A, B = 0,2 T, L = 0,5 m, α = 90°. F (N) = ?", 0.5), ("F = 1 N, I = 2 A, L = 0,5 m. B (T) = ?", 1), ("I = 4 A, B = 0,5 T, L = 1 m, α = 30°. F (N) = ?", 1),
              ("N = 100, B = 0,1 T, I = 1 A, S = 0,01 m². M (N·m) = ?", 0.1), ("m = 0,02 kg, B = 0,5 T, L = 0,2 m, g = 10. Muvozanat toki I (A) = ?", 2)],
        ordH="Chap qo'l qoidasini qo'llash tartibi",
        ord=["B chiziqlari yo'nalishini aniqlash", "Chap qo'l kaftini B chiziqlari kaftga kiradigan qilib tutish", "To'rt barmoqni tok yo'nalishida cho'zish",
             "Bosh barmoqni 90° ga ochish", "Bosh barmoq — Amper kuchi yo'nalishi"],
        memH="Kattalik va formulani toping",
        mem=[["Amper kuchi", "IBL sin α"], ["Ramka momenti", "NBIS sin α"], ["Induksiya ta'rifi", "F/(IL)"], ["Og'irlikni muvozanatlash", "IBL = mg"], ["Maksimal kuch", "α = 90°"]],
        words=[["AMPER", "Tokka ta'sir kuchi kim nomida"], ["RAMKA", "Maydonda aylanadigan tokli kontur"], ["KARNAY", "Tovush chiqaruvchi qurilma"], ["GALVANOMETR", "Kichik toklarni o'lchovchi asbob"], ["MOMENT", "Ramkani aylantiruvchi kattalik"]],
        mil=[["F_A = ?", ["IBL sin α", "qvB", "μ₀I/(2πr)"]], ["Yo'nalish qoidasi:", ["Chap qo'l", "Parma", "Lens"]], ["Kuch nol, agar:", ["I ∥ B", "I ⊥ B", "B katta"]],
             ["M = ?", ["NBIS sin α", "IBL", "NBI/S"]], ["Asbob shkalasi:", ["Tekis", "Logarifmik", "Kvadratik"]]],
    ),
    LB=dict(f=["F = IBL sin α — Amper kuchi", "B = F_max/(IL)", "M = NBIS sin α — ramka momenti", "IBL = mg — muvozanat sharti"],
            u=["F — kuch, N", "B — induksiya, T", "L — o'tkazgich uzunligi, m", "M — moment, N·m", "S — ramka yuzi, m²"],
            l=["Amper kuchi — maydonning tokka ta'sir kuchi", "Chap qo'l qoidasi — Amper kuchi yo'nalishi", "Juft kuch — teng, qarama-qarshi, parallel kuchlar", "Magnitoelektrik asbob — harakatlanuvchi g'altakli asbob"],
            o=["Andre-Mari Amper (1820) — tok va maydon o'zaro ta'siri", "Maykl Faradey (1821) — elektromagnit aylanish", "Jak d'Arsonval (1882) — galvanometr", "Ernst Verner fon Simens — dinamik karnay patenti (1877)"]),
)

# ---------------------------------------------------------------- §52
T[52] = dict(
    t="Tokli o'tkazgichlarning o'zaro ta'siri", em="🔌", icons=["🔌", "↔️", "📏"],
    S=[
        ["Dars rejasi (45 daqiqa)", plan("Tokli o'tkazgichlarning o'zaro ta'siri", X,
            "parallel tokli o'tkazgichlarning o'zaro ta'sir kuchini Amper kuchi va to'g'ri tok maydoni orqali keltirib chiqarish; tok yo'nalishlariga ko'ra tortishish va itarishishni tushuntirish; amper birligining ta'rifi bilan tanishish.",
            "Ikki yengil folga tasmadan bir tomonga tok o'tkazilsa — ular yopishadi, qarama-qarshi — itariladi.",
            "parallel toklarning o'zaro ta'siri, F/L = μ₀I₁I₂/(2πd), tortishish va itarishish, Nyutonning III qonuni, amperning ta'rifi (SI 2019).",
            "ikki sim simulyatsiyasi, F/L(d) va F(I²) grafiklari.")],
        ["Amper tajribasi", ul(
            "1820-yilda Amper ikki parallel o'tkazgich tajribasini o'tkazdi:",
            "Toklar <b>bir tomonga</b> oqsa — o'tkazgichlar <b>tortishadi</b>.", "Toklar <b>qarama-qarshi</b> oqsa — <b>itarishadi</b>.",
            "Bu elektr zaryadlarining ta'siriga «teskari»: bir xil zaryadlar itarishadi, bir xil yo'nalishdagi toklar esa tortishadi.",
            "O'tkazgichlar umuman neytral — ta'sir faqat magnit maydon orqali.")],
        ["Ta'sir kuchini hisoblash", ul(
            "Birinchi tok ikkinchi sim joylashgan joyda maydon hosil qiladi: B₁ = μ₀I₁/(2πd).", "Bu maydon ikkinchi simning L uzunlikdagi qismiga Amper kuchi bilan ta'sir qiladi: F = I₂B₁L.") + f("F = μ₀I₁I₂L/(2πd)", "F/L = μ₀I₁I₂/(2πd)") + ul(
            "Nyutonning III qonuniga ko'ra ikkinchi sim birinchisiga ham shunday kuch bilan ta'sir qiladi.")],
        ["Yo'nalishni aniqlash", ul(
            "1) Parma qoidasi bilan I₁ ning ikkinchi sim joyidagi B₁ yo'nalishini topamiz.", "2) Chap qo'l qoidasi bilan ikkinchi simga ta'sir etuvchi kuch yo'nalishini topamiz.",
            "Natija: bir yo'nalishdagi toklar — tortishish, qarama-qarshi — itarishish.",
            "Bitta o'tkazgichning parallel «tolalari» ham bir-biriga tortiladi — kuchli toklarda o'tkazgich siqiladi (pinch-effekt, plazmada).")],
        ["Amper birligi", ul(
            "Eski ta'rif (1948–2019): vakuumda 1 m masofada joylashgan ikki cheksiz uzun parallel o'tkazgichdan o'tib, har 1 m uzunlikka 2·10⁻⁷ N kuch bilan ta'sirlashuvchi o'zgarmas tok — <b>1 amper</b>.",
            "Shundan μ₀ = 4π·10⁻⁷ T·m/A aniq qiymatga ega edi.",
            "2019-yildan SI da amper elementar zaryadning aniq qiymati orqali ta'riflanadi: e = 1,602 176 634·10⁻¹⁹ C, 1 A = 1 C/s. Endi μ₀ tajribada o'lchanadi (≈ 4π·10⁻⁷).")],
        ["Texnikada hisobga olinishi", ul(
            "⚡ Qisqa tutashuvda toklar o'n minglab amperga yetadi — shinalar (yo'g'on o'tkazgichlar) orasidagi kuchlar ularni egib yuborishi mumkin; shinalar mustahkam izolyatorlarga mahkamlanadi.",
            "🔌 Ikki simli kabelda toklar qarama-qarshi — simlar itarishadi.", "🌀 G'altak o'ramlari bir yo'nalishdagi toklar — bir-biriga tortiladi (solenoid siqiladi).",
            "☀️ Plazmadagi pinch-effekt — termoyadro qurilmalarida plazmani siqish usuli.")],
        ["Masala: o'zaro ta'sir", ul(
            "<b>1.</b> Ikki parallel simdan 10 A va 20 A toklar bir tomonga o'tadi, orasi 5 sm. 1 m uzunlikka ta'sir kuchi?",
            "F/L = 2·10⁻⁷·10·20/0,05 = 8·10⁻⁴ N/m; tortishish.",
            "<b>2.</b> Qisqa tutashuvda shinalardan 20 kA tok qarama-qarshi o'tadi, orasi 10 sm. 1 m ga kuch?",
            "F/L = 2·10⁻⁷·(2·10⁴)²/0,1 = 800 N/m — juda katta!",
            "<b>3.</b> Masofa 2 marta oshsa, kuch? — 2 marta kamayadi; har ikki tok 2 marta oshsa — 4 marta ortadi.")],
        ["Tarixiy ma'lumot", ul(
            "<b>Andre-Mari Amper</b> — 1820-yil sentyabrida Ersted kashfiyotidan bir hafta o'tib parallel toklar o'zaro ta'sirini ko'rsatdi.",
            "Maksvell Amperni «elektrning Nyutoni» deb atagan.", "1881-yilda tok birligiga Amper nomi berilgan.",
            "2019-yil 20-maydan SI asosiy birliklari fundamental doimiylar orqali qayta ta'riflandi.")],
        ["Asosiy formulalar", f("B₁ = μ₀I₁/(2πd)", "F = I₂B₁L", "F/L = μ₀I₁I₂/(2πd)", "μ₀/(2π) = 2·10⁻⁷ T·m/A")],
        ["Nazorat savollari", ul(
            "1. Qanday holatda parallel toklar tortishadi, qanday holatda itarishadi?", "2. Ta'sir kuchi formulasini keltirib chiqaring.", "3. Kuch masofaga qanday bog'liq?",
            "4. Amperning eski ta'rifini ayting.", "5. Nega qisqa tutashuv shinalarni egishi mumkin?", "6. Solenoid o'ramlari bir-biriga qanday ta'sir qiladi?")],
        ["Xulosa", ul("Parallel toklar magnit maydon orqali ta'sirlashadi.", "Bir yo'nalishli toklar tortishadi, qarama-qarshilari itarishadi.", "F/L = μ₀I₁I₂/(2πd).")],
        ["O'qituvchi uchun metodik tavsiyalar", teach(
            "ikki yengil alyuminiy folga tasma, kuchli tok manbai (akkumulyator, qisqa muddat!), kalit, shtativ.",
            "folga tasmalar tortishishi va itarishishi; animatsiyada kuch vektorlarini ko'rsatish.",
            "elektr (Kulon) va magnit (Amper) ta'sirlarini taqqoslash jadvali; kuchli tok bilan tajribani qisqa muddat bajaring — xavfsizlik!")],
    ],
    sims=[
        dict(n="Ikki parallel tok", k="ikkisim", d="ikki parallel simdagi toklar va ular orasidagi masofani o'zgartiring. Toklar bir tomonga oqsa — tortishadi, qarama-qarshi — itarishadi. F/L = μ₀I₁I₂/(2πd).",
             p=[("I1", "I₁ (A, ishorali)", -20, 20, 1, 10), ("I2", "I₂ (A, ishorali)", -20, 20, 1, 10), ("d", "Masofa d (sm)", 1, 20, 1, 5)]),
        dict(n="F/L — masofa grafigi", k="grafik", d="o'zaro ta'sir kuchi masofaga teskari proporsional (giperbola).",
             o='{x:["d, sm",1,20],y:["F/L, mN/m",0,4],L:[[(x,v)=>2e-7*v.I*v.I/(x/100)*1e3,"#16a34a","F/L"]],m:v=>v.d,out:v=>"I₁ = I₂ = "+v.I+" A, d = "+v.d+" sm: F/L = "+f2(2e-7*v.I*v.I/(v.d/100)*1e3,3)+" mN/m."}',
             p=[("I", "I₁ = I₂ (A)", 5, 50, 5, 20), ("d", "Masofa d (sm)", 1, 20, 1, 5)]),
        dict(n="Qisqa tutashuvda shinalar", k="ikkisim", d="qarama-qarshi toklar o'tuvchi shinalar modeli. Toklarni oshiring va shinalarni yaqinlashtiring — itarishish kuchi qanday o'zgaradi? Haqiqiy qisqa tutashuvda toklar o'n minglab amperga yetadi.",
             p=[("I1", "I₁ (A)", 1, 20, 1, 15), ("I2", "I₂ (A, ishorali)", -20, -1, 1, -15), ("d", "Masofa d (sm)", 1, 10, 1, 3)]),
        dict(n="F — tok kvadrati", k="grafik", d="ikkala tok teng bo'lsa (I₁ = I₂ = I), kuch I² ga proporsional: tok 2 marta oshsa — kuch 4 marta.",
             o='{x:["I, A",0,50],y:["F/L, mN/m",0,6],L:[[(x,v)=>2e-7*x*x/(v.d/100)*1e3,"#e0a030","F/L ~ I²"]],m:v=>v.I,out:v=>"I = "+v.I+" A, d = "+v.d+" sm: F/L = "+f2(2e-7*v.I*v.I/(v.d/100)*1e3,3)+" mN/m."}',
             p=[("I", "Tok I (A)", 0, 50, 5, 25), ("d", "Masofa d (sm)", 1, 10, 1, 5)]),
    ],
    V=[
        ["Amper tajribasi", "Ikki parallel simdan bir tomonga tok o'tkazsak, ular bir-biriga tortiladi. Toklardan birining yo'nalishini o'zgartirsak, itarisha boshlaydi.", 0, {"I2": [10, -10]}],
        ["Kuch qayerdan?", "Birinchi tok ikkinchi sim joyida magnit maydon hosil qiladi. Bu maydon ikkinchi tokka Amper kuchi bilan ta'sir qiladi.", 0, {"d": [15, 3]}],
        ["Masofa", "Ta'sir kuchi masofaga teskari proporsional: simlar ikki marta yaqinlashsa, kuch ikki marta ortadi.", 1, {"d": [20, 1]}],
        ["Qisqa tutashuv", "Qisqa tutashuvda shinalardan ulkan tok o'tadi. Ular orasidagi itarishish kuchi metr uzunlikka yuzlab nyutonga yetishi mumkin.", 2, {"I1": [5, 20]}],
        ["Tok kvadrati", "Ikki tok teng bo'lsa, kuch tok kvadratiga proporsional. Tok ikki marta oshsa, kuch to'rt marta ortadi.", 3, {"I": [0, 50]}],
    ],
    vr=dict(t="Parallel toklarning o'zaro ta'siri", a="rels", race="Ta'sir kuchi",
            d="Stolda orasi d = 10 sm bo'lgan ikki parallel o'tkazgich (rels). Toklar I₁ va I₂ ni tanlang: F/L = μ₀I₁I₂/(2πd). <b>Vazifa:</b> kuchni 🎯 nishon qiymatiga keltiring — har bir urish +1 ⭐!",
            p=[("I₁", "⚡ Tok I₁", "A", 1, 10, 1, 5), ("I₂", "🔌 Tok I₂", "A", 1, 10, 1, 4)],
            f="2*H*y", r=("F/L", "μN/m", 0), fs="F/L = μ₀I₁I₂/(2πd)",
            note="🌡 qizil ustun — 1 m uzunlikka ta'sir kuchi (μN/m). F/L = 2·10⁻⁷·I₁I₂/0,1."),
    Q=[
        ["Bir tomonga oqayotgan parallel toklar…", ["tortishadi", "itarishadi", "ta'sirlashmaydi"], "Amper tajribasi."],
        ["Qarama-qarshi toklar…", ["itarishadi", "tortishadi", "aylanadi"], "Kuch yo'nalishi teskari."],
        ["F/L formulasi?", ["μ₀I₁I₂/(2πd)", "μ₀I₁I₂d/(2π)", "kq₁q₂/d²"], "Amper kuchi + to'g'ri tok maydoni."],
        ["Masofa 2 marta ortsa, kuch…", ["2 marta kamayadi", "4 marta kamayadi", "o'zgarmaydi"], "F ∝ 1/d."],
        ["Har ikki tok 3 marta ortsa, kuch…", ["9 marta ortadi", "3 marta ortadi", "6 marta ortadi"], "F ∝ I₁I₂."],
        ["Simlar o'zaro ta'siri qaysi maydon orqali?", ["Magnit", "Elektr", "Gravitatsion"], "Simlar neytral."],
        ["Amperning eski ta'rifida 1 m ga kuch?", ["2·10⁻⁷ N", "1 N", "9·10⁹ N"], "1 m masofada, 1 A tok."],
        ["2019-yildan amper nimaga asoslanadi?", ["Elementar zaryadning aniq qiymatiga", "Kumush voltametriga", "Platina etaloniga"], "e = 1,602 176 634·10⁻¹⁹ C."],
        ["I₁ = I₂ = 10 A, d = 0,1 m. F/L = ?", ["2·10⁻⁴ N/m", "2·10⁻³ N/m", "2·10⁻⁵ N/m"], "2·10⁻⁷·100/0,1."],
        ["Solenoid o'ramlari bir-biriga…", ["tortiladi", "itariladi", "ta'sir qilmaydi"], "Toklar bir yo'nalishda."],
        ["Ikkinchi sim birinchisiga qanday kuch bilan ta'sir qiladi?", ["Teng va qarama-qarshi", "Ikki marta katta", "Nol"], "Nyutonning III qonuni."],
        ["Pinch-effekt — bu…", ["Tokli plazmaning o'z maydonida siqilishi", "Simning qizishi", "Elektroliz"], "Parallel tok tolalari tortishadi."],
    ],
    g=dict(
        tf=[("Bir yo'nalishli toklar itarishadi.", 0), ("Kuch masofaga teskari proporsional.", 1), ("Simlar elektr zaryadi tufayli ta'sirlashadi.", 0),
            ("Ikkala sim bir-biriga teng kuch bilan ta'sir qiladi.", 1), ("Kuch toklar ko'paytmasiga proporsional.", 1)],
        pairsH="Holatni natija bilan juftlang",
        pairs=[["Toklar bir tomonga", "Tortishish"], ["Toklar qarama-qarshi", "Itarishish"], ["d ikki marta katta", "F ikki marta kichik"], ["I₁ va I₂ ikki marta katta", "F to'rt marta katta"], ["Bir sim toksiz", "Ta'sir yo'q"]],
        calc=[("I₁ = 5 A, I₂ = 10 A, d = 0,1 m. F/L (μN/m) = ?", 100), ("I₁ = I₂ = 1 A, d = 1 m. F/L (×10⁻⁷ N/m) = ?", 2), ("F/L = 4·10⁻⁴ N/m, I₁ = I₂, d = 0,05 m. I (A) = ?", 10),
              ("I₁ = 20 A, I₂ = 20 A, d = 0,2 m, L = 2 m. F (mN) = ?", 0.8), ("I₁ = 2 A, I₂ = 3 A, F/L = 6·10⁻⁶ N/m. d (m) = ?", 0.2)],
        ordH="Ta'sir yo'nalishini topish tartibi",
        ord=["Birinchi tok yo'nalishini belgilash", "Parma qoidasi bilan ikkinchi sim joyidagi B₁ ni topish", "Ikkinchi tok yo'nalishini belgilash",
             "Chap qo'l qoidasi bilan kuch yo'nalishini topish", "Tortishish yoki itarishish ekanini aniqlash"],
        memH="Atamani ma'nosi bilan toping",
        mem=[["Amper", "Tok birligi"], ["μ₀", "Magnit doimiysi"], ["Pinch-effekt", "Plazmaning siqilishi"], ["Shina", "Yo'g'on tok o'tkazgich"], ["d", "Simlar orasidagi masofa"]],
        words=[["AMPER", "Tok kuchi birligi"], ["TORTISHISH", "Bir yo'nalishli toklar ta'siri"], ["ITARISHISH", "Qarama-qarshi toklar ta'siri"], ["SHINA", "Taqsimlash qurilmasidagi yo'g'on o'tkazgich"], ["MAKSVELL", "Amperni elektrning Nyutoni degan olim"]],
        mil=[["Bir yo'nalishli toklar:", ["Tortishadi", "Itarishadi", "Ta'sirlashmaydi"]], ["F/L ∝", ["I₁I₂/d", "d/I₁I₂", "I₁I₂d"]], ["μ₀/(2π) =", ["2·10⁻⁷", "4·10⁻⁷", "9·10⁹"]],
             ["Ta'sir maydoni:", ["Magnit", "Elektr", "Gravitatsion"]], ["Amper ta'rifi (2019):", ["e orqali", "Kuch orqali", "Massa orqali"]]],
    ),
    LB=dict(f=["F/L = μ₀I₁I₂/(2πd)", "B₁ = μ₀I₁/(2πd)", "F = I₂B₁L", "1 A = 1 C/s"],
            u=["F/L — uzunlik birligiga kuch, N/m", "I₁, I₂ — toklar, A", "d — masofa, m", "μ₀ — magnit doimiysi, T·m/A (H/m)"],
            l=["Parallel toklar ta'siri — magnit o'zaro ta'sir", "Pinch-effekt — tokli plazma siqilishi", "Shina — yo'g'on to'g'ri o'tkazgich", "SI — xalqaro birliklar tizimi"],
            o=["Andre-Mari Amper (1820) — parallel toklar tajribasi", "Jeyms Klerk Maksvell — Amperni «elektrning Nyutoni» degan", "Xalqaro o'lchovlar byurosi (2019) — SI qayta ta'rifi"]),
)
