"""§53–§58 interaktiv darslari mazmuni (tools/yangi_dars/build.py uchun)."""
from mavzu_a import X, ul, f, plan, teach

T = {}

# ---------------------------------------------------------------- §53
T[53] = dict(
    t="Tokli o'tkazgichni magnit maydonda ko'chirishda bajarilgan ish", em="🛤", icons=["🛤", "🧲", "⚙️"],
    S=[
        ["Dars rejasi (45 daqiqa)", plan("Tokli o'tkazgichni magnit maydonda ko'chirishda bajarilgan ish", X,
            "Amper kuchining ishini hisoblash; magnit oqimi tushunchasini kiritish; ishni magnit oqimi o'zgarishi orqali ifodalash (A = IΔΦ); energiya saqlanishi nuqtai nazaridan ishning manbaini tushuntirish.",
            "«Relsdagi sterjen o'z-o'zidan dumalaydi — bu energiya qayerdan?»",
            "Amper kuchining ishi A = IBLs, magnit oqimi Φ = BS cos α, veber, A = IΔΦ, ramkani burishdagi ish, energiya manbai.",
            "relslardagi sterjen, A(s), Φ(α) va A(B) grafiklari.")],
        ["Amper kuchining ishi", ul(
            "Bir jinsli maydonda relslar ustida turgan L uzunlikdagi sterjenga F = IBL kuch ta'sir qiladi (I ⊥ B).",
            "Sterjen kuch yo'nalishida s masofaga ko'chsa, Amper kuchi ish bajaradi:") + f("A = F·s = I·B·L·s") + ul(
            "L·s = ΔS — sterjen «chizgan» yuza (kontur yuzining o'zgarishi).")],
        ["Magnit oqimi", ul(
            "Yuzasi S bo'lgan tekis kontur orqali <b>magnit oqimi</b> (induksiya oqimi):") + f("Φ = B·S·cos α") + ul(
            "α — B va kontur normali orasidagi burchak.", "Birligi — <b>veber</b> (Wb): 1 Wb = 1 T·m².",
            "Φ kontur orqali o'tuvchi induksiya chiziqlari soniga proporsional. α = 90° da (chiziqlar konturga parallel) Φ = 0.")],
        ["Ish va magnit oqimi", ul(
            "Sterjen ko'chganda kontur orqali oqim ΔΦ = B·ΔS = BLs ga o'zgaradi. Demak:") + f("A = I·ΔΦ") + ul(
            "Tokli kontur maydonda harakatlanganda yoki deformatsiyalanganda Amper kuchlari ishi tok kuchi va oqim o'zgarishi ko'paytmasiga teng.",
            "Bu formula ixtiyoriy shakldagi kontur uchun ham o'rinli (I o'zgarmas bo'lsa).")],
        ["Ramkani burishda bajarilgan ish", ul(
            "Tokli ramka maydonda burilganda oqim Φ = BS cos α o'zgaradi. Ramka 90° dan 0° gacha burilsa: ΔΦ = BS.",
            "Bajarilgan ish:") + f("A = N·I·B·S·(cos α₂ − cos α₁)") + ul(
            "Ramka o'z-o'zidan shunday buriladiki, u orqali oqim ortadi (ramka maydoni tashqi maydon bilan bir yo'nalishga intiladi).")],
        ["Energiya qayerdan?", ul(
            "Amper kuchi bajargan ish tok manbaining energiyasi hisobidan bajariladi — magnit maydon faqat «vositachi».",
            "Sterjen harakatlanganda unda induksiya EYuK hosil bo'ladi va u manba EYuK iga qarshi yo'nalgan (Lens qoidasi) — manba qo'shimcha ish bajaradi.",
            "Shunday qilib, elektr energiya → mexanik energiya: elektr dvigatelining fizik asosi.")],
        ["Masala: Amper kuchi ishi", ul(
            "<b>1.</b> B = 0,4 T, L = 0,5 m, I = 10 A. Sterjen 20 sm siljidi. A = ?", "A = IBLs = 10·0,4·0,5·0,2 = 0,4 J.",
            "<b>2.</b> Yuzi 100 sm² ramka B = 0,2 T da. Normal B bilan 60° burchak hosil qiladi. Φ = ?", "Φ = BS cos 60° = 0,2·0,01·0,5 = 10⁻³ Wb = 1 mWb.",
            "<b>3.</b> 2 A tokli kontur orqali oqim 3 mWb dan 8 mWb gacha ortdi. A = ?", "A = IΔΦ = 2·5·10⁻³ = 10⁻² J = 10 mJ.")],
        ["Turmushda va texnikada", ul(
            "⚙️ Elektr dvigatellari — Amper kuchlari ishi mexanik ishga aylanadi.", "🚄 Elektromagnit tezlatkichlar (relsli to'p, aviatashuvchi katapultasi).",
            "🧲 Lineyka dvigatellar — magnit levitatsiyali poyezdlar (Maglev), avtomatik eshiklar.", "🔈 Karnay: g'altakni siljitishda Amper kuchi ishi tovush energiyasiga aylanadi.")],
        ["Tarixiy ma'lumot", ul(
            "<b>Maykl Faradey</b> — «kuch chiziqlari» va ular sonini (oqimni) fizik tasavvur sifatida kiritgan.",
            "<b>Vilgelm Veber</b> (1804–1891) — elektromagnit o'lchovlar tizimi; oqim birligi uning nomi bilan.",
            "<b>Moritz Yakobi</b> (1834) — birinchi amaliy elektr dvigateli; 1838-yilda u bilan qayiq Neva daryosida suzgan.")],
        ["Asosiy formulalar", f("A = I·B·L·s", "Φ = B·S·cos α", "A = I·ΔΦ", "1 Wb = 1 T·m²")],
        ["Nazorat savollari", ul(
            "1. Amper kuchining ishi qanday hisoblanadi?", "2. Magnit oqimi nima? Birligi?", "3. Qaysi holatda oqim nolga teng?",
            "4. A = IΔΦ formulasini keltirib chiqaring.", "5. Amper kuchi ishi qaysi energiya hisobidan bajariladi?", "6. Ramka maydonda qaysi holatga intiladi?")],
        ["O'qituvchi uchun metodik tavsiyalar", teach(
            "ikki rels, yengil silindr (alyuminiy trubka), taqa magnitlar, akkumulyator, kalit, chizg'ich.",
            "relsdagi silindr dumalashi; tok yo'nalishini o'zgartirib, harakat yo'nalishi o'zgarishini ko'rsatish.",
            "magnit oqimini «chiziqlar soni» orqali grafik tushuntiring; keyingi mavzu (elektromagnit induksiya) uchun asos ekanini ta'kidlang.")],
    ],
    sims=[
        dict(n="Relsdagi sterjen: Amper kuchi ishi", k="ish", d="bir jinsli maydondagi (⊗ — bizdan) relslar ustida tokli sterjen. Amper kuchi uni s masofaga siljitadi va A = IBLs ish bajaradi; kontur yuzi ortib, oqim ΔΦ = BLs ga o'zgaradi.",
             p=[("I", "Tok kuchi I (A)", 1, 20, 1, 10), ("B", "Induksiya B (T)", 0.1, 1, 0.1, 0.4), ("L", "Sterjen uzunligi L (sm)", 10, 50, 5, 50), ("s", "Siljish s (sm)", 5, 40, 5, 20)]),
        dict(n="A(s) grafigi", k="grafik", d="Amper kuchi o'zgarmas — ish ko'chishga to'g'ri proporsional.",
             o='{x:["s, sm",0,50],y:["A, J",0,5],L:[[(x,v)=>v.I*v.B*.5*x/100,"#16a34a","A = IBLs (L = 0,5 m)"]],m:v=>v.s,out:v=>"s = "+v.s+" sm: A = "+f2(v.I*v.B*.5*v.s/100,3)+" J, ΔΦ = "+f2(v.B*.5*v.s/100,3)+" Wb."}',
             p=[("I", "Tok kuchi I (A)", 1, 20, 1, 10), ("B", "Induksiya B (T)", 0.1, 1, 0.1, 0.5), ("s", "Siljish s (sm)", 0, 50, 5, 20)]),
        dict(n="Magnit oqimi Φ(α)", k="grafik", d="kontur orqali oqim Φ = BS cos α. Burchak 90° bo'lganda oqim nol, 0° da maksimal.",
             o='{x:["α, °",0,180],y:["Φ, mWb",-10,10],L:[[(x,v)=>v.B*v.S/1e4*Math.cos(x*Math.PI/180)*1e3,"#0b78d1","Φ = BS cos α"]],m:v=>v.a,out:v=>"α = "+v.a+"°: Φ = "+f2(v.B*v.S/1e4*Math.cos(v.a*Math.PI/180)*1e3,2)+" mWb."}',
             p=[("B", "Induksiya B (T)", 0.1, 1, 0.1, 0.5), ("S", "Yuza S (sm²)", 10, 100, 10, 100), ("a", "Burchak α (°)", 0, 180, 15, 60)]),
        dict(n="Ishning induksiyaga bog'liqligi", k="grafik", d="I = 5 A, L = 0,5 m, s = 0,2 m bo'lganda ish induksiyaga proporsional: A = IΔΦ.",
             o='{x:["B, T",0,1],y:["A, J",0,1],L:[[(x,v)=>v.I*x*.5*.2,"#e0a030","A(B)"]],m:v=>v.B,out:v=>"B = "+fm(v.B)+" T: ΔΦ = "+f2(v.B*.1,3)+" Wb, A = IΔΦ = "+f2(v.I*v.B*.1,3)+" J."}',
             p=[("I", "Tok kuchi I (A)", 1, 10, 1, 5), ("B", "Induksiya B (T)", 0, 1, 0.1, 0.6)]),
    ],
    V=[
        ["Dumalovchi sterjen", "Relslar ustidagi sterjenga tok ulansak, Amper kuchi uni siljitadi. Kuch ish bajaradi: A teng I B L s.", 0, {"s": [5, 40]}],
        ["Magnit oqimi", "Kontur orqali o'tuvchi induksiya chiziqlari miqdori — magnit oqimi. Fi teng B S kosinus alfa. Birligi — veber.", 2, {"a": [0, 180]}],
        ["Ish va oqim", "Sterjen siljiganda kontur yuzi ortadi va oqim o'zgaradi. Amper kuchining ishi tok kuchi bilan oqim o'zgarishining ko'paytmasiga teng.", 1, {"s": [0, 50]}],
        ["Induksiyaning roli", "Maydon kuchliroq bo'lsa, bir xil siljishda oqim ko'proq o'zgaradi va ko'proq ish bajariladi.", 3, {"B": [0, 1]}],
        ["Energiya manbai", "Ish tok manbai energiyasi hisobidan bajariladi. Magnit maydon faqat vositachi: elektr energiya mexanik energiyaga aylanadi.", 0, {"I": [2, 20]}],
    ],
    vr=dict(t="Amper kuchi ishi", a="rels", race="Amper kuchi ishi",
            d="Stolda B = 0,5 T maydondagi relslar va L = 20 sm sterjen. Tok kuchi I va siljish s ni tanlang: A = IBLs. <b>Vazifa:</b> ishni 🎯 nishon qiymatiga keltiring — har bir urish +1 ⭐!",
            p=[("I", "⚡ Tok kuchi I", "A", 1, 10, 1, 5), ("s", "📏 Siljish s", "sm", 10, 50, 10, 30)],
            f="H*0.5*0.2*y/100*1000", r=("A", "mJ", 0), fs="A = IBLs",
            note="🟤 sterjen relslarda siljiydi; 🌡 qizil ustun — bajarilgan ish A (mJ)."),
    Q=[
        ["Amper kuchining ishi?", ["A = IBLs", "A = IBL/s", "A = qU"], "F = IBL, A = Fs."],
        ["Magnit oqimi formulasi?", ["Φ = BS cos α", "Φ = B/S", "Φ = BIL"], "α — B va normal orasidagi burchak."],
        ["Magnit oqimi birligi?", ["Veber (Wb)", "Tesla (T)", "Genri (H)"], "1 Wb = 1 T·m²."],
        ["Kontur tekisligi B ga parallel bo'lsa, oqim…", ["nolga teng", "maksimal", "BS ga teng"], "α = 90°."],
        ["Ishni oqim orqali ifodalash?", ["A = IΔΦ", "A = Φ/I", "A = IΦ²"], "ΔΦ = BLs."],
        ["I = 2 A, ΔΦ = 0,5 Wb. A = ?", ["1 J", "4 J", "0,25 J"], "A = IΔΦ."],
        ["Amper kuchi ishi qaysi energiya hisobidan?", ["Tok manbai energiyasi", "Magnit maydon energiyasi", "Issiqlik"], "Maydon — vositachi."],
        ["B = 0,5 T, S = 0,02 m², α = 0. Φ = ?", ["0,01 Wb", "0,1 Wb", "0,025 Wb"], "0,5·0,02."],
        ["Ramka maydonda qanday buriladi?", ["U orqali oqim ortadigan tomonga", "Oqim kamayadigan tomonga", "Burilmaydi"], "Ish musbat."],
        ["Birinchi amaliy elektr dvigatelini kim yaratgan?", ["M. Yakobi", "V. Veber", "Ersted"], "1834-yil."],
        ["1 Wb = ?", ["1 T·m²", "1 T/m²", "1 A·m"], "Oqim = induksiya × yuza."],
        ["Sterjen siljishi 2 marta ortsa, ish…", ["2 marta ortadi", "4 marta ortadi", "o'zgarmaydi"], "A ∝ s."],
    ],
    g=dict(
        tf=[("Magnit oqimi veberda o'lchanadi.", 1), ("Kontur B ga perpendikulyar bo'lsa, oqim nol.", 0), ("A = IΔΦ.", 1),
            ("Amper kuchi ishi magnit maydon energiyasidan olinadi.", 0), ("Ish siljishga proporsional.", 1)],
        pairsH="Kattalikni uning formulasi bilan juftlang",
        pairs=[["Amper kuchi", "IBL"], ["Ish", "IBLs"], ["Magnit oqimi", "BS cos α"], ["Oqim o'zgarishi", "BLs"], ["Ish (oqim orqali)", "IΔΦ"]],
        calc=[("I = 5 A, B = 0,2 T, L = 0,5 m, s = 0,4 m. A (J) = ?", 0.2), ("B = 0,4 T, S = 0,05 m², α = 0. Φ (Wb) = ?", 0.02), ("I = 4 A, ΔΦ = 0,25 Wb. A (J) = ?", 1),
              ("A = 0,6 J, I = 3 A. ΔΦ (Wb) = ?", 0.2), ("B = 1 T, S = 0,1 m², α = 60°. Φ (Wb) = ?", 0.05)],
        ordH="Amper kuchi ishini o'lchash tajribasi tartibi",
        ord=["Relslar va magnitlarni o'rnatish", "Sterjenni relslarga qo'yish", "Tokni ulab, ampermetrda I ni o'lchash", "Sterjen siljishini chizg'ich bilan o'lchash", "A = IBLs ni hisoblash"],
        memH="Birlik va kattalikni toping",
        mem=[["Veber", "Magnit oqimi"], ["Tesla", "Magnit induksiya"], ["Joul", "Ish"], ["Amper", "Tok kuchi"], ["Nyuton", "Amper kuchi"]],
        words=[["VEBER", "Oqim birligi"], ["OQIM", "BS cos α kattalik"], ["RELS", "Sterjen siljiydigan yo'naltiruvchi"], ["DVIGATEL", "Elektr energiyani mexanikka aylantiruvchi"], ["YAKOBI", "Birinchi amaliy dvigatel muallifi"]],
        mil=[["A = ?", ["IBLs", "IBL/s", "qU"]], ["Φ = ?", ["BS cos α", "B/S", "BIL"]], ["Oqim birligi:", ["Veber", "Tesla", "Genri"]],
             ["A = IΔΦ da ΔΦ:", ["Oqim o'zgarishi", "Kuch", "Tok"]], ["Ish manbai:", ["Tok manbai", "Magnit", "Issiqlik"]]],
    ),
    LB=dict(f=["A = IBLs — Amper kuchi ishi", "Φ = BS cos α — magnit oqimi", "A = IΔΦ", "A = NIBS(cos α₂ − cos α₁) — ramka"],
            u=["A — ish, J", "Φ — magnit oqimi, Wb", "s — siljish, m", "S — yuza, m²"],
            l=["Magnit oqimi — konturdan o'tuvchi induksiya oqimi", "Veber — oqim birligi (T·m²)", "Kontur — yopiq o'tkazgich", "Lineyka dvigatel — to'g'ri chiziqli harakat dvigateli"],
            o=["Maykl Faradey — kuch chiziqlari tushunchasi", "Vilgelm Veber — elektromagnit birliklar", "Moritz Yakobi (1834) — amaliy elektr dvigatel"]),
)

# ---------------------------------------------------------------- §54
T[54] = dict(
    t="Magnit maydonda zaryadning harakati", em="🌀", icons=["🌀", "⚛️", "🌌"],
    S=[
        ["Dars rejasi (45 daqiqa)", plan("Magnit maydonda zaryadning harakati", X,
            "Lorens kuchini Amper kuchidan keltirib chiqarish; zaryadli zarraning bir jinsli magnit maydondagi aylanma va spiral harakatini tahlil qilish; mass-spektrometr, siklotron va qutb shafag'i bilan tanishish.",
            "Qutb shafag'i fotosuratlari: «Nega shafaq faqat qutblar yaqinida?»",
            "Lorens kuchi F = qvB sin α, chap qo'l qoidasi (musbat zaryad uchun), aylana radiusi r = mv/(qB), davr T = 2πm/(qB), spiral harakat, mass-spektrometr, siklotron.",
            "Lorens kuchi va aylanma harakat, spiral, mass-spektrometr simulyatsiyalari.")],
        ["Lorens kuchi", ul(
            "Amper kuchi — o'tkazgichdagi harakatlanayotgan zaryadlarga ta'sir etuvchi kuchlar yig'indisi. Bitta zaryadga ta'sir etuvchi kuch — <b>Lorens kuchi</b>:") + f("F<sub>L</sub> = |q|·v·B·sin α") + ul(
            "α — tezlik va B orasidagi burchak.", "Yo'nalishi: musbat zaryad uchun chap qo'l qoidasi (to'rt barmoq — v bo'ylab); manfiy zaryad uchun — teskari.",
            "Lorens kuchi tezlikka perpendikulyar — u <b>ish bajarmaydi</b>, zarra kinetik energiyasini o'zgartirmaydi, faqat yo'nalishini o'zgartiradi.")],
        ["Aylana bo'ylab harakat", ul(
            "Zarra B ga perpendikulyar (α = 90°) uchib kirsa, Lorens kuchi markazga intilma kuch vazifasini bajaradi: qvB = mv²/r.") + f("r = m·v/(|q|·B)", "T = 2π·m/(|q|·B)") + ul(
            "Aylanish davri tezlikka va radiusga <b>bog'liq emas</b> — siklotron ishlashi shunga asoslangan.",
            "Og'ir zarra katta radiusli, yengil zarra kichik radiusli aylana chizadi.")],
        ["Spiral bo'ylab harakat", ul(
            "Agar tezlik B ga α burchak ostida yo'nalgan bo'lsa, uni ikki tashkil etuvchiga ajratamiz: v⊥ = v sin α va v∥ = v cos α.",
            "v⊥ — aylanma harakat (r = mv sin α/(qB)), v∥ — maydon bo'ylab tekis harakat. Natija — <b>vint chizig'i (spiral)</b>.",
            "Spiral qadami:") + f("h = v∥·T = 2πm·v·cos α/(|q|B)") + ul("Zarralar maydon chiziqlari bo'ylab «o'raladi» — Yerning radiatsiya kamarlari va qutb shafag'i shundan.")],
        ["Mass-spektrometr", ul(
            "Ionlar bir xil tezlikda (tezlik selektori orqali) bir jinsli magnit maydonga kiradi va yarim aylana chizib, fotoplastinka yoki detektorga tushadi.",
            "Tushish nuqtasi: x = 2r = 2mv/(qB) — ion massasiga proporsional.", "Izotoplarni ajratish, moddalar tarkibini aniqlash, kriminalistika va tibbiyotda qo'llanadi.",
            "Tezlik selektori: elektr va magnit kuchlar teng bo'lganda (qE = qvB) faqat v = E/B tezlikdagi zarralar to'g'ri o'tadi.")],
        ["Siklotron va tezlatkichlar", ul(
            "<b>Siklotron</b> (E. Lourens, 1931): ikki yarim silindrsimon «duant» orasidagi tirqishda o'zgaruvchan elektr maydon zarrani har yarim aylanishda tezlatadi; magnit maydon uni aylana bo'ylab buradi.",
            "Generator chastotasi zarra aylanish chastotasiga teng: ν = qB/(2πm).", "Zamonaviy tezlatkichlar: Katta adron kollayderi (LHC, 27 km), tibbiyot siklotronlari (proton terapiya, izotoplar).")],
        ["Masala: Lorens kuchi", ul(
            "<b>1.</b> Proton 10⁶ m/s tezlikda B = 0,1 T maydonga perpendikulyar uchib kirdi. F, r, T = ?",
            "F = qvB = 1,6·10⁻¹⁹·10⁶·0,1 = 1,6·10⁻¹⁴ N.", "r = mv/(qB) = 1,67·10⁻²⁷·10⁶/(1,6·10⁻¹⁹·0,1) ≈ 0,104 m ≈ 10 sm.",
            "T = 2πm/(qB) ≈ 6,6·10⁻⁷ s.", "<b>2.</b> Elektron uchun (shu v va B da) r ≈ 5,7·10⁻⁵ m — 1840 marta kichik.")],
        ["Tabiatda va texnikada", ul(
            "🌌 Qutb shafag'i: Quyosh shamoli zarralari Yer magnit maydoni chiziqlari bo'ylab spiral harakatlanib, qutblar yaqinida atmosferaga kiradi.",
            "🛡 Van Allen radiatsiya kamarlari — Yer maydonida «qamalgan» zarralar.", "📺 Eski kineskop televizorlar va elektron mikroskoplarda nurni magnit bilan og'dirish.",
            "🏥 Proton terapiya va PET uchun izotoplar — siklotronlarda.", "☀️ Tokamak — plazmani magnit maydon bilan ushlab turish.")],
        ["Tarixiy ma'lumot", ul(
            "<b>Hendrik Lorens</b> (1853–1928) — elektron nazariyasi, 1895-yilda zaryadga ta'sir kuchi ifodasini bergan; 1902-yil Nobel mukofoti.",
            "<b>J. J. Tomson</b> (1897) — katod nurlarini elektr va magnit maydonda og'dirib, elektronning q/m nisbatini o'lchagan.",
            "<b>Ernest Lourens</b> (1931) — siklotron ixtirochisi, 1939-yil Nobel mukofoti.", "<b>Frensis Aston</b> (1919) — mass-spektrograf, izotoplar kashfiyoti.")],
        ["Asosiy formulalar", f("F<sub>L</sub> = |q|vB·sin α", "r = mv/(|q|B)", "T = 2πm/(|q|B)", "h = 2πmv·cos α/(|q|B)", "v = E/B (tezlik selektori)")],
        ["Nazorat savollari", ul(
            "1. Lorens kuchi nimaga bog'liq?", "2. Nega Lorens kuchi ish bajarmaydi?", "3. Zarra qanday holatda aylana, qanday holatda spiral chizadi?",
            "4. Aylanish davri tezlikka bog'liqmi?", "5. Mass-spektrometr qanday ishlaydi?", "6. Qutb shafag'i qanday hosil bo'ladi?")],
        ["O'qituvchi uchun metodik tavsiyalar", teach(
            "elektron-nurli trubka (ossillograf) yoki eski kineskop, kuchli doimiy magnit, Teltron trubkasi (bo'lsa).",
            "elektron nurini magnit bilan og'dirish; magnitni teskari qilib og'ish yo'nalishini o'zgartirish.",
            "Lorens kuchi va Amper kuchi bog'lanishini ko'rsating (F_A = N·F_L); simulyatsiyada elektron va proton radiuslarini taqqoslatib, massa rolini muhokama qiling.")],
    ],
    sims=[
        dict(n="Aylana bo'ylab harakat", k="lorens", d="zarra B ga perpendikulyar uchib kirgan (⊗ — maydon bizdan). Yashil — tezlik, qizil — Lorens kuchi (markazga yo'nalgan). Proton uchun B ni 50–500 mT oralig'ida oling.",
             p=[("v", "Tezlik v (10⁶ m/s)", 1, 10, 1, 2), ("B", "Induksiya B (mT)", 50, 500, 50, 200), ("z", "Zarra (0 — elektron, 1 — proton)", 0, 1, 1, 1)]),
        dict(n="Spiral harakat", k="lorens", o='{spiral:1}', d="tezlik B ga α burchak ostida — zarra vint chizig'i bo'ylab harakatlanadi. α = 90° da aylana, α → 0° da to'g'ri chiziqqa yaqin.",
             p=[("v", "Tezlik v (10⁶ m/s)", 1, 10, 1, 2), ("B", "Induksiya B (mT)", 50, 500, 50, 200), ("z", "—", 1, 1, 1, 1), ("a", "Burchak α (°)", 10, 90, 10, 60)]),
        dict(n="r(v) grafigi", k="grafik", d="aylana radiusi tezlikka to'g'ri, induksiyaga teskari proporsional (proton).",
             o='{x:["v, 10⁶ m/s",0,10],y:["r, sm",0,60],L:[[(x,v)=>1.0443e-8*x*1e6/(v.B*1e-3)*100,"#d93c3c","r = mv/(qB)"]],m:v=>v.v,out:v=>"Proton: v = "+v.v+"·10⁶ m/s, B = "+v.B+" mT → r = "+f2(1.0443e-8*v.v*1e6/(v.B*1e-3)*100,2)+" sm; T = "+f2(2*Math.PI*1.0443e-8/(v.B*1e-3),2)+" s."}',
             p=[("v", "Tezlik v (10⁶ m/s)", 0, 10, 1, 3), ("B", "Induksiya B (mT)", 200, 1000, 100, 500)]),
        dict(n="Mass-spektrometr", k="lorens", o='{spektr:1}', d="bir xil tezlikdagi vodorod va geliy izotoplari ionlari magnit maydonda turli radiusli yarim aylana chizadi: x = 2mv/(qB).",
             p=[("v", "Tezlik v (10⁶ m/s)", 0.5, 2, 0.5, 1), ("B", "Induksiya B (mT)", 100, 400, 50, 200)]),
    ],
    V=[
        ["Lorens kuchi", "Magnit maydonda harakatlanayotgan zaryadga Lorens kuchi ta'sir qiladi. U tezlikka perpendikulyar va zarrani aylana bo'ylab buradi.", 0, {"v": [1, 5]}],
        ["Radius va massa", "Aylana radiusi r teng m v bo'linib q B. Elektron protondan ming sakkiz yuz qirq marta yengil — uning aylanasi juda kichik.", 0, {"z": [1, 0]}],
        ["Spiral", "Zarra maydonga burchak ostida uchib kirsa, aylanma va ilgarilanma harakatlar qo'shilib, spiral hosil bo'ladi.", 1, {"a": [90, 20]}],
        ["Radius grafigi", "Tezlik oshsa radius ortadi, maydon kuchaysa kamayadi. Aylanish davri esa tezlikka bog'liq emas.", 2, {"v": [0, 10]}],
        ["Mass-spektrometr", "Bir xil tezlikdagi ionlar massasiga qarab turli nuqtalarga tushadi. Shu usulda izotoplar ajratiladi.", 3, {"B": [100, 400]}],
    ],
    vr=dict(t="Proton magnit maydonda", a="kamera", race="Aylana radiusi",
            d="Vakuum kamerasi magnit qutblari orasida. Proton tezligi v va induksiya B ni tanlang: aylana radiusi r = mv/(qB). <b>Vazifa:</b> radiusni 🎯 nishon qiymatiga keltiring — har bir urish +1 ⭐!",
            p=[("v", "🚀 Tezlik v", "10⁶ m/s", 1, 10, 1, 3), ("B", "🧲 Induksiya B", "mT", 100, 1000, 100, 500)],
            f="1044.3*H/y", r=("r", "sm", 1), fs="r = mv/(qB)",
            note="🔴 proton aylana bo'ylab harakatlanadi; 🟡 halqa — traektoriya; 🌡 qizil ustun — radius r (sm)."),
    Q=[
        ["Lorens kuchi formulasi?", ["F = |q|vB sin α", "F = IBL sin α", "F = qE"], "Bitta zaryadga ta'sir."],
        ["Lorens kuchi ish bajaradimi?", ["Yo'q, u tezlikka perpendikulyar", "Ha, doim", "Faqat elektron uchun"], "Kinetik energiya o'zgarmaydi."],
        ["Zarra B ga perpendikulyar uchib kirsa, traektoriya…", ["aylana", "parabola", "to'g'ri chiziq"], "Markazga intilma kuch."],
        ["Aylana radiusi?", ["r = mv/(|q|B)", "r = qB/(mv)", "r = mvB/q"], "qvB = mv²/r."],
        ["Aylanish davri tezlikka…", ["bog'liq emas", "to'g'ri proporsional", "teskari proporsional"], "T = 2πm/(qB)."],
        ["Tezlik B ga parallel bo'lsa…", ["zarra to'g'ri chiziq bo'ylab harakatlanadi", "aylana chizadi", "to'xtaydi"], "sin 0 = 0."],
        ["Burchak ostida uchib kirgan zarra traektoriyasi?", ["Spiral (vint chizig'i)", "Ellips", "Giperbola"], "Aylanma + ilgarilanma."],
        ["Bir xil v va B da elektron radiusi protonnikidan…", ["~1840 marta kichik", "~1840 marta katta", "teng"], "r ∝ m."],
        ["Mass-spektrometrda ionlar nimasi bo'yicha ajratiladi?", ["Massasi (m/q) bo'yicha", "Rangi bo'yicha", "Haroratiga ko'ra"], "x = 2mv/(qB)."],
        ["Siklotron ixtirochisi?", ["E. Lourens", "H. Lorens", "J. Tomson"], "1931-yil."],
        ["Qutb shafag'i sababi?", ["Quyosh shamoli zarralarining Yer maydonidagi harakati", "Oy nuri", "Bulutlar"], "Zarralar maydon chiziqlari bo'ylab qutbga boradi."],
        ["Tezlik selektorida o'tadigan zarralar tezligi?", ["v = E/B", "v = B/E", "v = EB"], "qE = qvB."],
        ["Manfiy zaryad uchun Lorens kuchi yo'nalishi…", ["chap qo'l qoidasidagiga teskari", "bir xil", "doim pastga"], "Ishora o'zgaradi."],
    ],
    g=dict(
        tf=[("Lorens kuchi zarra energiyasini oshiradi.", 0), ("Aylanish davri tezlikka bog'liq emas.", 1), ("Og'ir ion kattaroq radiusli aylana chizadi (bir xil v, q, B).", 1),
            ("Tezlik B ga parallel bo'lsa, kuch maksimal.", 0), ("Qutb shafag'i Lorens kuchi bilan bog'liq.", 1)],
        pairsH="Qurilma yoki hodisani Lorens kuchi roli bilan juftlang",
        pairs=[["Mass-spektrometr", "Ionlarni massa bo'yicha ajratadi"], ["Siklotron", "Zarrani aylana bo'ylab buradi"], ["Qutb shafag'i", "Zarralar qutbga yo'naladi"], ["Kineskop", "Elektron nurini og'diradi"], ["Tokamak", "Plazmani ushlab turadi"]],
        calc=[("q = 1,6·10⁻¹⁹ C, v = 10⁶ m/s, B = 0,5 T. F (×10⁻¹⁴ N) = ?", 8), ("m/q = 10⁻⁸ kg/C, v = 10⁶ m/s, B = 0,1 T. r (m) = ?", 0.1), ("E = 2000 V/m, B = 0,01 T. Selektor v (m/s) = ?", 200000),
              ("r = 0,2 m, B o'zgarmas, v ikki marta oshdi. Yangi r (m) = ?", 0.4), ("Tushish nuqtasi x = 0,3 m. r (m) = ?", 0.15)],
        ordH="Mass-spektrometrda ion yo'lini tartiblang",
        ord=["Ion manbaida atomlar ionlanadi", "Ionlar elektr maydonda tezlatiladi", "Tezlik selektori bir xil tezlikdagilarni o'tkazadi", "Magnit maydonda yarim aylana chiziladi", "Detektor tushish nuqtasini qayd etadi"],
        memH="Olim va uning ishini toping",
        mem=[["H. Lorens", "Zaryadga ta'sir kuchi"], ["E. Lourens", "Siklotron"], ["J. J. Tomson", "Elektron q/m"], ["F. Aston", "Mass-spektrograf"], ["Van Allen", "Radiatsiya kamarlari"]],
        words=[["LORENS", "Zaryadga ta'sir kuchi kimniki"], ["SIKLOTRON", "Aylanma tezlatkich"], ["SPIRAL", "Burchak ostidagi traektoriya"], ["PROTON", "Musbat zaryadli yadro zarrasi"], ["SHAFAQ", "Qutbdagi tabiiy yorug'lik"]],
        mil=[["F_L = ?", ["qvB sin α", "IBL", "qE"]], ["r = ?", ["mv/(qB)", "qB/(mv)", "mvB"]], ["Lorens kuchi ishi:", ["Nol", "Musbat", "Manfiy"]],
             ["T bog'liq emas:", ["Tezlikka", "Massaga", "Induksiyaga"]], ["Selektor: v =", ["E/B", "B/E", "EB"]]],
    ),
    LB=dict(f=["F_L = |q|vB sin α — Lorens kuchi", "r = mv/(|q|B)", "T = 2πm/(|q|B)", "h = 2πmv cos α/(|q|B) — spiral qadami", "v = E/B — tezlik selektori"],
            u=["q — zaryad, C", "v — tezlik, m/s", "m — massa, kg (proton 1,67·10⁻²⁷, elektron 9,1·10⁻³¹)", "r — radius, m", "T — davr, s"],
            l=["Lorens kuchi — maydonning zaryadga ta'siri", "Mass-spektrometr — ionlarni massa bo'yicha ajratuvchi asbob", "Siklotron — aylanma zarralar tezlatkichi", "Radiatsiya kamari — Yer maydonida ushlangan zarralar"],
            o=["Hendrik Lorens (1895) — Lorens kuchi", "J. J. Tomson (1897) — elektron", "Frensis Aston (1919) — mass-spektrograf", "Ernest Lourens (1931) — siklotron"]),
)

# ---------------------------------------------------------------- §55
T[55] = dict(
    t="O'zgarmas tok elektr dvigateli", em="⚙️", icons=["⚙️", "🔋", "🚗"],
    S=[
        ["Dars rejasi (45 daqiqa)", plan("O'zgarmas tok elektr dvigateli", X,
            "o'zgarmas tok elektr dvigatelining tuzilishi (stator, rotor-yakor, kollektor, cho'tkalar) va ishlash prinsipini tushuntirish; aylantiruvchi moment, quvvat va FIK ni hisoblash; dvigatellarning qo'llanilishini ko'rsatish.",
            "Elektr samokat, dron, o'yinchoq mashina — «Ularni nima aylantiradi?»",
            "tokli ramkaga moment, kollektorning vazifasi, dvigatel qismlari, aylanish chastotasi va teskari EYuK, mexanik quvvat P = Mω, FIK.",
            "dvigatel modeli, M(α) grafigi, quvvat va FIK, kollektorsiz ramka simulyatsiyalari.")],
        ["Ishlash prinsipi", ul(
            "Magnit maydondagi tokli ramkaga Amper kuchlari juft kuch hosil qiladi: M = NBIS sin α.",
            "Agar tok yo'nalishi o'zgarmasa, ramka muvozanat holatidan o'tgach moment teskariga o'zgaradi va ramka faqat tebranadi.",
            "Uzluksiz aylanish uchun har yarim aylanishda ramkadagi tok yo'nalishini o'zgartirish kerak — buni <b>kollektor</b> bajaradi.")],
        ["Kollektor va cho'tkalar", ul(
            "<b>Kollektor</b> — o'qqa mahkamlangan, bir-biridan izolyatsiyalangan mis yarim halqalar (plastinalar); ramka uchlari ularga ulangan.",
            "<b>Cho'tkalar</b> (grafit) — qo'zg'almas kontaktlar, ular orqali tok manbaidan keladi.",
            "Ramka muvozanat holatidan o'tayotganda cho'tkalar boshqa yarim halqaga o'tadi — ramkadagi tok yo'nalishi o'zgaradi, moment yo'nalishi saqlanadi.",
            "Ko'p o'ramli yakor va ko'p plastinali kollektor momentni tekis qiladi.")],
        ["Dvigatel tuzilishi", ul(
            "<b>Stator</b> (qo'zg'almas qism) — doimiy magnitlar yoki elektromagnitlar (qo'zg'atish chulg'ami) — magnit maydon hosil qiladi.",
            "<b>Rotor (yakor)</b> — po'lat o'zakdagi pazlarga joylashtirilgan chulg'amlar.", "<b>Kollektor</b> va <b>cho'tkalar</b> — tokni yakorga uzatadi va yo'nalishini almashtiradi.",
            "Po'lat o'zak maydonni kuchaytiradi (ferromagnetik — §58).")],
        ["Teskari EYuK va quvvat", ul(
            "Aylanayotgan yakor chulg'amlarida induksiya EYuK hosil bo'ladi va u manba kuchlanishiga qarshi yo'nalgan (Lens qoidasi): U = ε + IR.",
            "Ishga tushirishda (ω = 0) ε = 0 — tok juda katta (I = U/R); shuning uchun kuchli dvigatellar ishga tushirish reostati bilan ulanadi.",
            "Mexanik quvvat:") + f("P<sub>mex</sub> = ε·I = M·ω", "η = P<sub>mex</sub>/(U·I) = ε/U")],
        ["O'zgarmas tok dvigatelining afzalliklari", ul(
            "Aylanish tezligini keng oraliqda ravon boshqarish (kuchlanishni o'zgartirib).", "Ishga tushirishda katta moment — tramvay, trolleybus, metro, elektrovozlarda qo'llanadi.",
            "Akkumulyator bilan ishlaydi: avtomobil starteri, o'yinchoqlar, dronlar, elektr asboblar.", "Kamchiligi: cho'tka va kollektor yeyiladi, uchqun chiqadi — zamonaviy cho'tkasiz (BLDC) dvigatellarda elektron kommutatsiya.")],
        ["Masala: dvigatel", ul(
            "<b>1.</b> Ramka: N = 200, S = 40 sm², B = 0,5 T, I = 3 A. Maksimal moment?", "M = NBIS = 200·0,5·3·4·10⁻³ = 1,2 N·m.",
            "<b>2.</b> Dvigatel 220 V da 5 A tok oladi, yakor qarshiligi 4 Ω. Teskari EYuK, mexanik quvvat va FIK?",
            "ε = U − IR = 220 − 20 = 200 V; P = εI = 1000 W; η = 200/220 ≈ 91 %.",
            "<b>3.</b> Ishga tushirish toki (ω = 0): I = U/R = 220/4 = 55 A — nominaldan 11 marta katta!")],
        ["Texnikada", ul(
            "🚋 Tramvay, trolleybus, metro poyezdlari — o'zgarmas tok tortuv dvigatellari.", "🚗 Avtomobil starteri, oyna ko'targich, dvorniklar.",
            "🚁 Dronlar, elektr samokatlar — cho'tkasiz (BLDC) dvigatellar.", "🛠 Drel, shurupburagich, fen, mikser.", "🤖 Robotlar va 3D printerlarda servodvigatellar.")],
        ["Tarixiy ma'lumot", ul(
            "<b>Maykl Faradey</b> (1821) — elektromagnit aylanish (birinchi «dvigatel» modeli).", "<b>Moritz Yakobi</b> (1834) — kollektorli birinchi amaliy dvigatel; 1838-yilda elektr qayiq.",
            "<b>Zenob Gramm</b> (1873) — dinamo mashinaning dvigatel sifatida ishlashini ko'rsatgan.", "<b>Frank Sprag</b> (1880-yillar) — elektr tramvay va lift dvigatellari.")],
        ["Asosiy formulalar", f("M = NBIS·sin α", "U = ε + I·R", "P<sub>mex</sub> = ε·I = M·ω", "η = ε/U", "I<sub>ishga tush.</sub> = U/R")],
        ["Nazorat savollari", ul(
            "1. Dvigatel qanday fizik hodisaga asoslangan?", "2. Kollektor nima uchun kerak?", "3. Dvigatelning asosiy qismlarini sanang.",
            "4. Teskari EYuK qanday hosil bo'ladi?", "5. Nega ishga tushirish toki katta?", "6. Dvigatel aylanish yo'nalishini qanday o'zgartirish mumkin?")],
        ["O'qituvchi uchun metodik tavsiyalar", teach(
            "dvigatel modeli (maktab namoyish), o'yinchoq dvigatel, batareya, ampermetr, reostat; oddiy dvigatel yasash uchun: batareya, neodim magnit, mis sim.",
            "dvigatel qismlarini ajratib ko'rsatish; qutblarni almashtirib aylanish yo'nalishini o'zgartirish; dvigatelni to'xtatib (yuklama) tok ortishini ampermetrda ko'rsatish.",
            "o'quvchilar uyda «eng sodda dvigatel» yasasin (batareya + magnit + sim) — STEAM loyiha.")],
    ],
    sims=[
        dict(n="Kollektorli dvigatel", k="motor", d="magnit qutblari orasida tokli ramka. Kollektor har yarim aylanishda tok yo'nalishini almashtirib, uzluksiz aylanishni ta'minlaydi. Tok, induksiya va o'ramlar sonini oshiring — aylanish tezlashadi.",
             p=[("I", "Tok kuchi I (A)", 0.5, 5, 0.5, 2), ("B", "Induksiya B (T)", 0.1, 1, 0.1, 0.5), ("N", "O'ramlar soni N", 10, 200, 10, 100), ("S", "Ramka yuzi S (sm²)", 10, 100, 10, 40)]),
        dict(n="Moment va burchak", k="grafik", d="ko'k — kollektorsiz ramka momenti M = NBIS sin α (ishorasi almashadi), sariq — kollektorli (har doim bir tomonga).",
             o='{x:["α, °",0,360],y:["M, N·m",-2,2],L:[[(x,v)=>v.N*v.B*v.I*.004*Math.sin(x*Math.PI/180),"#0b78d1","Kollektorsiz"],[(x,v)=>v.N*v.B*v.I*.004*Math.abs(Math.sin(x*Math.PI/180)),"#e0a030","Kollektorli"]],m:v=>v.a,out:v=>"α = "+v.a+"°: M = "+f2(v.N*v.B*v.I*.004*Math.sin(v.a*Math.PI/180),3)+" N·m (S = 40 sm²). Kollektor manfiy yarim to‘lqinni «ag‘daradi»."}',
             p=[("I", "Tok kuchi I (A)", 1, 5, 0.5, 3), ("B", "Induksiya B (T)", 0.1, 1, 0.1, 0.5), ("N", "O'ramlar soni N", 50, 200, 50, 200), ("a", "Burchak α (°)", 0, 360, 15, 90)]),
        dict(n="Quvvat va FIK", k="grafik", d="dvigatel U = 24 V ga ulangan, yakor qarshiligi R. Yuklama oshsa tok ortadi, teskari EYuK ε = U − IR kamayadi. Mexanik quvvat P = εI (ko'k), FIK η = ε/U (yashil, %·0,5).",
             o='{x:["I, A",0,24/2],y:["P, W / η",0,150],L:[[(x,v)=>(24-x*v.R)*x,"#0b78d1","P_mex = (U − IR)I"],[(x,v)=>(24-x*v.R)/24*100*.5,"#16a34a","η (%) · 0,5"]],m:v=>v.I,out:v=>"I = "+fm(v.I)+" A: ε = "+f2(24-v.I*v.R,1)+" V, P = "+f2((24-v.I*v.R)*v.I,1)+" W, η = "+f2((24-v.I*v.R)/24*100,0)+" %. Maksimal quvvat I = U/(2R) da."}',
             p=[("R", "Yakor qarshiligi R (Ω)", 1, 4, 0.5, 2), ("I", "Tok kuchi I (A)", 0, 12, 0.5, 4)]),
        dict(n="Kollektorsiz ramka", k="motor", o='{nokol:1}', d="kollektor bo'lmasa, ramka muvozanat holati atrofida faqat tebranadi — moment yo'nalishi har yarim aylanishda almashadi.",
             p=[("I", "Tok kuchi I (A)", 0.5, 5, 0.5, 2), ("B", "Induksiya B (T)", 0.1, 1, 0.1, 0.5), ("N", "O'ramlar soni N", 10, 200, 10, 100), ("S", "Ramka yuzi S (sm²)", 10, 100, 10, 40)]),
    ],
    V=[
        ["Ramkaga moment", "Magnit maydondagi tokli ramkaning qarama-qarshi tomonlariga teskari kuchlar ta'sir qiladi va ramka aylanadi.", 0, {"I": [1, 4]}],
        ["Kollektorsiz", "Kollektor bo'lmasa, ramka muvozanat holatidan o'tgach moment teskariga o'zgaradi va u faqat tebranadi.", 3, {"I": [2, 4]}],
        ["Kollektor", "Kollektor har yarim aylanishda ramkadagi tok yo'nalishini almashtiradi. Moment doimo bir tomonga — aylanish uzluksiz.", 1, {"a": [0, 360]}],
        ["Quvvat", "Yuklama oshganda dvigatel sekinlashadi, tok ortadi. Mexanik quvvat ma'lum tokda maksimal bo'ladi.", 2, {"I": [0, 12]}],
        ["Qo'llanilishi", "Tramvay, metro, avtomobil starteri, dron va drel — barchasida tokli o'tkazgichlarga magnit maydon ta'siri ishlaydi.", 0, {"B": [0.2, 1]}],
    ],
    vr=dict(t="Elektr dvigatel momenti", a="galtak", race="Aylantiruvchi moment",
            d="Stolda N = 100 o'ramli, S = 50 sm² yakorli dvigatel modeli. Tok kuchi I va induksiya B ni tanlang: maksimal moment M = NBIS. <b>Vazifa:</b> momentni 🎯 nishon qiymatiga keltiring — har bir urish +1 ⭐!",
            p=[("I", "⚡ Tok kuchi I", "A", 1, 5, 1, 2), ("B", "🧲 Induksiya B", "T", 0.1, 1, 0.1, 0.5)],
            f="0.5*H*y", r=("M", "N·m", 2), fs="M = NBIS",
            note="🧲 magnit tebranishi tokka mos; 🌡 qizil ustun — moment M (N·m)."),
    Q=[
        ["Elektr dvigatel qanday hodisaga asoslangan?", ["Magnit maydonning tokli ramkaga ta'siri", "Elektromagnit induksiya", "Elektroliz"], "Amper kuchlari momenti."],
        ["Kollektor vazifasi?", ["Har yarim aylanishda ramkadagi tok yo'nalishini almashtirish", "Tokni kuchaytirish", "Magnit maydon hosil qilish"], "Uzluksiz aylanish uchun."],
        ["Dvigatelning qo'zg'almas qismi?", ["Stator", "Rotor", "Kollektor"], "Magnitlar joylashgan."],
        ["Maksimal moment?", ["M = NBIS", "M = NBI/S", "M = BIL"], "sin α = 1."],
        ["Cho'tkalar odatda nimadan yasaladi?", ["Grafitdan", "Shishadan", "Rezinadan"], "Yaxshi kontakt va kam ishqalanish."],
        ["Teskari EYuK manba kuchlanishiga…", ["qarshi yo'nalgan", "parallel qo'shiladi", "bog'liq emas"], "Lens qoidasi."],
        ["Ishga tushirishda tok katta, chunki…", ["Teskari EYuK hali nol", "Magnit kuchsiz", "Qarshilik katta"], "I = U/R."],
        ["U = 12 V, I = 2 A, R = 1 Ω. ε = ?", ["10 V", "14 V", "12 V"], "ε = U − IR."],
        ["Mexanik quvvat?", ["P = εI = Mω", "P = I²R", "P = U/I"], "Foydali quvvat."],
        ["Aylanish yo'nalishini o'zgartirish uchun…", ["tok yoki maydon yo'nalishini o'zgartirish kerak", "kuchlanishni oshirish kerak", "cho'tkalarni olib tashlash kerak"], "Chap qo'l qoidasi."],
        ["Kollektorsiz ramka…", ["faqat tebranadi", "tezroq aylanadi", "umuman qo'zg'almaydi"], "Moment ishorasi almashadi."],
        ["Birinchi amaliy elektr dvigatelini kim yaratgan?", ["M. Yakobi", "N. Tesla", "T. Edison"], "1834-yil."],
        ["Cho'tkasiz dvigatelda kommutatsiyani nima bajaradi?", ["Elektron sxema", "Grafit cho'tka", "Kollektor"], "BLDC."],
    ],
    g=dict(
        tf=[("Kollektor tok yo'nalishini almashtiradi.", 1), ("Stator — aylanuvchi qism.", 0), ("Yuklama oshsa dvigatel toki ortadi.", 1),
            ("Ishga tushirishda teskari EYuK maksimal.", 0), ("Dvigatel elektr energiyani mexanik energiyaga aylantiradi.", 1)],
        pairsH="Dvigatel qismini vazifasi bilan juftlang",
        pairs=[["Stator", "Magnit maydon hosil qiladi"], ["Yakor (rotor)", "Tokli chulg'am aylanadi"], ["Kollektor", "Tok yo'nalishini almashtiradi"], ["Cho'tkalar", "Tokni uzatadi"], ["Po'lat o'zak", "Maydonni kuchaytiradi"]],
        calc=[("N = 100, B = 0,5 T, I = 2 A, S = 0,01 m². M (N·m) = ?", 1), ("U = 220 V, I = 10 A, R = 2 Ω. ε (V) = ?", 200), ("ε = 200 V, I = 10 A. P (W) = ?", 2000),
              ("ε = 198 V, U = 220 V. η (%) = ?", 90), ("U = 24 V, R = 0,5 Ω. Ishga tushirish toki (A) = ?", 48)],
        ordH="Dvigatel ishlash ketma-ketligini tartiblang",
        ord=["Cho'tkalar orqali yakorga tok keladi", "Amper kuchlari ramkani aylantiradi", "Ramka muvozanat holatiga yaqinlashadi", "Kollektor tok yo'nalishini almashtiradi", "Moment saqlanib, aylanish davom etadi"],
        memH="Qurilma va dvigatel turini toping",
        mem=[["Tramvay", "Tortuv dvigateli"], ["Dron", "Cho'tkasiz dvigatel"], ["Avtomobil starteri", "Ketma-ket qo'zg'atishli"], ["3D printer", "Qadamli dvigatel"], ["O'yinchoq", "Doimiy magnitli"]],
        words=[["KOLLEKTOR", "Tok yo'nalishini almashtiruvchi qism"], ["STATOR", "Qo'zg'almas qism"], ["YAKOR", "Chulg'amli aylanuvchi qism"], ["CHOTKA", "Grafit kontakt (apostrofsiz)"], ["MOMENT", "Aylantiruvchi kattalik"]],
        mil=[["Kollektor vazifasi:", ["Tokni almashtirish", "Sovitish", "Moylash"]], ["M_max = ?", ["NBIS", "NBI/S", "BIL"]], ["U = ?", ["ε + IR", "ε − IR", "IR"]],
             ["Qo'zg'almas qism:", ["Stator", "Rotor", "Yakor"]], ["Ishga tushirish toki:", ["Katta", "Nol", "Kichik"]]],
    ),
    LB=dict(f=["M = NBIS sin α — aylantiruvchi moment", "U = ε + IR — dvigatel zanjiri", "P = εI = Mω — mexanik quvvat", "η = ε/U — FIK", "I₀ = U/R — ishga tushirish toki"],
            u=["M — moment, N·m", "ω — burchak tezlik, rad/s", "P — quvvat, W", "η — FIK, %", "ε — teskari EYuK, V"],
            l=["Stator — qo'zg'almas qism", "Rotor (yakor) — aylanuvchi qism", "Kollektor — tok almashtirgich", "Cho'tka — sirpanuvchi kontakt", "BLDC — cho'tkasiz o'zgarmas tok dvigateli"],
            o=["Maykl Faradey (1821) — elektromagnit aylanish", "Moritz Yakobi (1834) — amaliy dvigatel", "Zenob Gramm (1873) — dinamo-dvigatel", "Frank Sprag (1887) — elektr tramvay"]),
)

# ---------------------------------------------------------------- §56
T[56] = dict(
    t="Elektromagnit induksiya", em="🔁", icons=["🔁", "🧲", "💡"],
    S=[
        ["Dars rejasi (45 daqiqa)", plan("Elektromagnit induksiya", X,
            "elektromagnit induksiya hodisasini Faradey tajribalari asosida o'rganish; Faradey qonuni va Lens qoidasini qo'llash; harakatlanuvchi o'tkazgichdagi EYuK ni hisoblash; generatorning ishlash prinsipini tushuntirish.",
            "Magnitni g'altakka kiritib-chiqaramiz — galvanometr strelkasi og'adi, manba esa yo'q! «Tok qayerdan?»",
            "Faradey tajribalari, induksion tok, magnit oqimi o'zgarishi, Faradey qonuni ε = −NΔΦ/Δt, Lens qoidasi, ε = BLv, o'ng qo'l qoidasi, generator.",
            "magnit va g'altak, relsdagi sterjen EYuK, generator ε(t), Lens halqasi simulyatsiyalari.")],
        ["Faradey tajribalari (1831)", ul(
            "1) Magnit g'altakka kiritilganda yoki chiqarilganda galvanometr og'adi; magnit to'xtasa — tok yo'q.",
            "2) Ikkinchi g'altakdagi tok ulanganda yoki uzilganda birinchi g'altakda qisqa tok paydo bo'ladi.",
            "3) Tok kuchi o'zgartirilganda yoki g'altaklar bir-biriga nisbatan siljitilganda ham tok hosil bo'ladi.",
            "Xulosa: yopiq kontur orqali <b>magnit oqimi o'zgarganda</b> konturda tok — <b>induksion tok</b> paydo bo'ladi. Bu hodisa — <b>elektromagnit induksiya</b>.")],
        ["Faradey qonuni", ul(
            "Konturdagi induksiya EYuK magnit oqimining o'zgarish tezligiga teng:") + f("ε<sub>i</sub> = −ΔΦ/Δt", "ε<sub>i</sub> = −N·ΔΦ/Δt (N o'ramli g'altak)") + ul(
            "Oqimni uch usulda o'zgartirish mumkin: B ni (magnitni siljitib), S ni (konturni deformatsiyalab), α ni (konturni aylantirib).",
            "Induksion tok: I<sub>i</sub> = ε<sub>i</sub>/R.")],
        ["Lens qoidasi", ul(
            "Induksion tok shunday yo'nalganki, uning magnit maydoni o'zini hosil qilgan magnit oqimi o'zgarishiga <b>qarshilik qiladi</b> (Faradey qonunidagi «−» ishorasi).",
            "Magnit yaqinlashsa — g'altak unga bir xil qutb bilan qaraydi (itaradi); uzoqlashsa — qarama-qarshi qutb bilan (tortadi).",
            "Lens qoidasi energiyaning saqlanish qonuni natijasi: induksion tok olish uchun ish bajarish kerak.",
            "Tajriba: alyuminiy halqa magnitdan qochadi, kesik halqa esa qimirlamaydi.")],
        ["Harakatlanuvchi o'tkazgichdagi EYuK", ul(
            "Maydonda v tezlik bilan harakatlanuvchi sterjendagi erkin elektronlarga Lorens kuchi ta'sir qiladi — ular sterjen uchiga siljiydi: sterjen tok manbaiga aylanadi.") + f("ε<sub>i</sub> = B·L·v·sin α") + ul(
            "Yo'nalish — <b>o'ng qo'l qoidasi</b>: B chiziqlari kaftga kirsa, bosh barmoq v bo'ylab — to'rt barmoq induksion tok yo'nalishini ko'rsatadi.",
            "Bu formula Faradey qonunidan ham chiqadi: ΔΦ = BLvΔt.")],
        ["Generator", ul(
            "Magnit maydonda ω burchak tezlik bilan aylanayotgan ramkadan oqim Φ = BS cos ωt o'zgaradi:") + f("ε = N·B·S·ω·sin ωt, ε<sub>max</sub> = NBSω") + ul(
            "Bu — <b>o'zgaruvchan tok generatori</b>ning ishlash prinsipi. Elektr stansiyalarida turbinalar (suv, bug', shamol) generator rotorini aylantiradi.",
            "Mexanik energiya → elektr energiya (dvigatelga teskari jarayon).")],
        ["Masala: elektromagnit induksiya", ul(
            "<b>1.</b> 200 o'ramli g'altakdan oqim 0,1 s da 5 mWb dan 1 mWb gacha kamaydi. ε = ?", "ε = NΔΦ/Δt = 200·4·10⁻³/0,1 = 8 V.",
            "<b>2.</b> Samolyot qanotlari uzunligi 40 m, tezligi 250 m/s, Yer maydonining vertikal tashkil etuvchisi 50 μT. ε = ?", "ε = BLv = 5·10⁻⁵·40·250 = 0,5 V.",
            "<b>3.</b> Generator: N = 100, S = 0,02 m², B = 0,5 T, ν = 50 Hz. ε<sub>max</sub> = NBS·2πν ≈ 314 V.")],
        ["Turmushda va texnikada", ul(
            "⚡ Elektr stansiyalari generatorlari — dunyodagi deyarli barcha elektr energiya.", "🔌 Transformatorlar — kuchlanishni o'zgartirish.",
            "🍳 Induksion plitalar — idish tubida uyurmali toklar.", "📱 Simsiz zaryadlash, bank kartalari (NFC), metall detektorlar.",
            "🎸 Elektrogitara datchiklari, dinamik mikrofon, velosiped dinamosi.")],
        ["Tarixiy ma'lumot", ul(
            "<b>Maykl Faradey</b> — 1831-yil 29-avgustda elektromagnit induksiyani kashf etgan («magnetizmni elektrga aylantirish» vazifasini 10 yil izlagan).",
            "<b>Jozef Genri</b> (AQSh) — mustaqil ravishda induksiya va o'zinduksiyani kuzatgan.", "<b>Emiliy Lens</b> (1834) — induksion tok yo'nalishi qoidasi.",
            "<b>Jeyms Maksvell</b> (1860-yillar) — induksiyani elektromagnit maydon nazariyasiga kiritgan.")],
        ["Asosiy formulalar", f("ε<sub>i</sub> = −N·ΔΦ/Δt", "ε<sub>i</sub> = B·L·v·sin α", "I<sub>i</sub> = ε<sub>i</sub>/R", "ε = NBSω·sin ωt")],
        ["Nazorat savollari", ul(
            "1. Elektromagnit induksiya hodisasi nima?", "2. Faradey qonunini yozing.", "3. Lens qoidasini ta'riflang. Uning fizik ma'nosi nima?",
            "4. Harakatlanuvchi o'tkazgichda EYuK qanday hosil bo'ladi?", "5. Induksion tok yo'nalishi qanday aniqlanadi?", "6. Generator qanday ishlaydi?")],
        ["O'qituvchi uchun metodik tavsiyalar", teach(
            "g'altak, polosali magnit, galvanometr (nol o'rtada), ikkinchi g'altak, kalit, batareya, Lens halqalari (butun va kesik), generator modeli.",
            "Faradey tajribalari; Lens halqalari; magnit tez/sekin harakatida strelka og'ishini taqqoslash.",
            "oqimni uch usulda o'zgartirishni jadvalda umumlashtiring; «dvigatel ↔ generator» simmetriyasini ta'kidlang.")],
    ],
    sims=[
        dict(n="Magnit va g'altak", k="induksiya", d="magnit g'altakka kiritilib-chiqarilmoqda. Galvanometr (G) og'ishi oqim o'zgarish tezligiga mos. Tezlik va o'ramlar sonini o'zgartiring.",
             p=[("v", "Magnit tezligi (nisbiy)", 0.5, 4, 0.5, 2), ("N", "O'ramlar soni N", 50, 500, 50, 200)]),
        dict(n="Harakatlanuvchi sterjen", k="ish", o='{eyuk:1}', d="relslar ustida sterjen v tezlik bilan harakatlanmoqda (⊗ — B bizdan). Unda ε = BLv EYuK hosil bo'lib, lampa yonadi.",
             p=[("B", "Induksiya B (T)", 0.1, 1, 0.1, 0.5), ("L", "Sterjen uzunligi L (sm)", 10, 50, 5, 50), ("v", "Tezlik v (m/s)", 0.5, 5, 0.5, 2)]),
        dict(n="Generator: ε(t)", k="grafik", d="magnit maydonda aylanayotgan ramkadagi EYuK sinusoidal: ε = NBSω sin ωt. Aylanish chastotasini oshiring — amplituda va chastota ortadi.",
             o='{x:["t, ms",0,100],y:["ε, V",-400,400],L:[[(x,v)=>v.N*v.B*.02*2*Math.PI*v.f*Math.sin(2*Math.PI*v.f*x/1000),"#0b78d1","ε(t)"]],out:v=>"ν = "+v.f+" Hz: εmax = NBS·2πν = "+f2(v.N*v.B*.02*2*Math.PI*v.f,0)+" V (S = 0,02 m²); davr T = "+f2(1000/v.f,1)+" ms."}',
             p=[("N", "O'ramlar soni N", 20, 200, 20, 100), ("B", "Induksiya B (T)", 0.1, 1, 0.1, 0.5), ("f", "Chastota ν (Hz)", 10, 100, 10, 50)]),
        dict(n="Lens halqasi", k="induksiya", o='{halqa:1}', d="yengil alyuminiy halqaga magnit yaqinlashsa — halqa itariladi, uzoqlashsa — ortidan tortiladi. Induksion tok oqim o'zgarishiga qarshilik qiladi.",
             p=[("v", "Magnit tezligi (nisbiy)", 0.5, 4, 0.5, 1.5)]),
    ],
    V=[
        ["Faradey tajribasi", "Magnitni g'altakka kiritsak, galvanometr og'adi. Magnit to'xtasa, tok yo'qoladi. Tok faqat magnit oqimi o'zgarganda paydo bo'ladi.", 0, {"v": [0.5, 3]}],
        ["Faradey qonuni", "Induksiya EYuK oqimning o'zgarish tezligiga teng. Magnit tezroq harakatlansa yoki o'ramlar ko'p bo'lsa, EYuK katta.", 0, {"N": [50, 500]}],
        ["Harakatlanuvchi sterjen", "Maydonda harakatlanayotgan sterjen tok manbaiga aylanadi: epsilon teng B L v. Lampa yonadi.", 1, {"v": [0.5, 5]}],
        ["Lens qoidasi", "Induksion tok o'zini hosil qilgan o'zgarishga qarshilik qiladi: yaqinlashayotgan magnitni itaradi, uzoqlashayotganini tortadi.", 3, {"v": [1, 3]}],
        ["Generator", "Aylanayotgan ramkada sinusoidal EYuK hosil bo'ladi. Elektr stansiyalaridagi generatorlar shu tamoyilda ishlaydi.", 2, {"f": [10, 100]}],
    ],
    vr=dict(t="Harakatlanuvchi o'tkazgichdagi EYuK", a="rels", race="Induksiya EYuK",
            d="Stolda maydondagi relslar va L = 50 sm sterjen. Sterjen tezligi v va induksiya B ni tanlang: ε = BLv. <b>Vazifa:</b> EYuK ni 🎯 nishon qiymatiga keltiring — har bir urish +1 ⭐!",
            p=[("v", "🚀 Tezlik v", "m/s", 1, 10, 1, 4), ("B", "🧲 Induksiya B", "T", 0.1, 1, 0.1, 0.5)],
            f="0.5*H*y", r=("ε", "V", 2), fs="ε = BLv",
            note="🟤 sterjen relslarda harakatlanadi — tezligi v ga mos; 🌡 qizil ustun — EYuK ε (V)."),
    Q=[
        ["Elektromagnit induksiya — bu…", ["Magnit oqimi o'zgarganda konturda tok paydo bo'lishi", "Tok atrofida magnit maydon paydo bo'lishi", "Magnitning temirni tortishi"], "Faradey, 1831."],
        ["Faradey qonuni?", ["ε = −ΔΦ/Δt", "ε = ΦΔt", "ε = IR"], "Oqim o'zgarish tezligi."],
        ["Magnit g'altak ichida qo'zg'almasa…", ["induksion tok bo'lmaydi", "tok maksimal", "tok doimiy"], "ΔΦ = 0."],
        ["Lens qoidasi nimani ifodalaydi?", ["Induksion tok o'zini hosil qilgan o'zgarishga qarshilik qiladi", "Tok oqimni oshiradi", "Tok har doim soat mili bo'yicha"], "Energiya saqlanishi."],
        ["Harakatlanuvchi sterjendagi EYuK?", ["ε = BLv", "ε = BL/v", "ε = Bv/L"], "Lorens kuchi natijasi."],
        ["N = 100, ΔΦ = 0,02 Wb, Δt = 0,5 s. ε = ?", ["4 V", "1 V", "0,04 V"], "100·0,02/0,5."],
        ["Induksion tok yo'nalishi (sterjen uchun) qaysi qoida bilan?", ["O'ng qo'l qoidasi", "Chap qo'l qoidasi", "Parma qoidasi"], "Bosh barmoq — v."],
        ["Magnit yaqinlashganda alyuminiy halqa…", ["itariladi", "tortiladi", "qimirlamaydi"], "Lens qoidasi."],
        ["Kesik halqa magnitga…", ["reaksiya qilmaydi", "itariladi", "tortiladi"], "Yopiq kontur yo'q — tok yo'q."],
        ["Generator qaysi energiyani elektrga aylantiradi?", ["Mexanik", "Kimyoviy", "Yadro"], "Turbina aylantiradi."],
        ["Generator EYuK amplitudasi?", ["NBSω", "NBS/ω", "BSω/N"], "ε = NBSω sin ωt."],
        ["Elektromagnit induksiyani kim kashf etgan?", ["Faradey", "Ersted", "Amper"], "1831-yil."],
        ["Oqimni o'zgartirmaydigan holat?", ["Kontur bir jinsli maydonda o'z tekisligida siljiydi", "B o'zgaradi", "Kontur aylanadi"], "B, S, α o'zgarmaydi."],
    ],
    g=dict(
        tf=[("Induksion tok faqat oqim o'zgarganda paydo bo'ladi.", 1), ("Magnit tezroq harakatlansa, EYuK kamayadi.", 0), ("Lens qoidasi energiya saqlanishi bilan bog'liq.", 1),
            ("Generator elektr energiyani mexanikka aylantiradi.", 0), ("ε = BLv harakatlanuvchi o'tkazgich uchun.", 1)],
        pairsH="Qurilmani elektromagnit induksiya roli bilan juftlang",
        pairs=[["Generator", "Mexanik → elektr energiya"], ["Induksion plita", "Uyurmali toklar idishni isitadi"], ["Metall detektor", "Metalldagi toklarni sezadi"], ["Dinamik mikrofon", "Tovush → elektr signal"], ["Simsiz zaryadlash", "G'altaklar orasida energiya uzatish"]],
        calc=[("ΔΦ = 0,3 Wb, Δt = 0,1 s, N = 1. ε (V) = ?", 3), ("B = 0,2 T, L = 0,5 m, v = 10 m/s. ε (V) = ?", 1), ("ε = 6 V, R = 3 Ω. I (A) = ?", 2),
              ("N = 50, ΔΦ = 0,01 Wb, Δt = 0,25 s. ε (V) = ?", 2), ("ε = 2 V, B = 0,5 T, L = 0,4 m. v (m/s) = ?", 10)],
        ordH="Faradey tajribasini tartiblang",
        ord=["G'altakni galvanometrga ulash", "Magnitni g'altakka tez kiritish", "Strelka og'ishini qayd etish", "Magnitni to'xtatish — strelka nolga qaytadi", "Magnitni chiqarish — strelka teskari og'adi"],
        memH="Olim va kashfiyotni toping",
        mem=[["Faradey", "Elektromagnit induksiya"], ["Lens", "Induksion tok yo'nalishi"], ["Genri", "O'zinduksiya"], ["Maksvell", "Elektromagnit maydon nazariyasi"], ["Tesla", "O'zgaruvchan tok tizimi"]],
        words=[["INDUKSIYA", "Oqim o'zgarishida tok hosil bo'lishi"], ["GENERATOR", "Tok ishlab chiqaruvchi mashina"], ["LENS", "Yo'nalish qoidasi muallifi"], ["OQIM", "Φ kattalik"], ["GALVANOMETR", "Kichik tokni sezuvchi asbob"]],
        mil=[["ε = ?", ["−ΔΦ/Δt", "ΦΔt", "IR²"]], ["ε (sterjen) = ?", ["BLv", "BL/v", "Bv/L"]], ["Lens qoidasi asosi:", ["Energiya saqlanishi", "Zaryad saqlanishi", "Massa saqlanishi"]],
             ["Generator: εmax =", ["NBSω", "NBS/ω", "Bω"]], ["Kashfiyot yili:", ["1831", "1820", "1905"]]],
    ),
    LB=dict(f=["ε = −NΔΦ/Δt — Faradey qonuni", "ε = BLv sin α — harakatlanuvchi o'tkazgich", "I = ε/R — induksion tok", "ε = NBSω sin ωt — generator"],
            u=["ε — EYuK, V", "Φ — magnit oqimi, Wb", "Δt — vaqt oralig'i, s", "v — tezlik, m/s", "ω — burchak tezlik, rad/s"],
            l=["Elektromagnit induksiya — oqim o'zgarishida EYuK paydo bo'lishi", "Induksion tok — induksiya natijasidagi tok", "Lens qoidasi — induksion tok yo'nalishi", "Generator — mexanik energiyani elektrga aylantiruvchi mashina", "Uyurmali toklar (Fuko toklari) — yaxlit o'tkazgichdagi induksion toklar"],
            o=["Maykl Faradey (1831) — elektromagnit induksiya", "Jozef Genri (1832) — induksiya va o'zinduksiya", "Emiliy Lens (1834) — induksion tok yo'nalishi", "Leon Fuko (1855) — uyurmali toklar"]),
)

# ---------------------------------------------------------------- §57
T[57] = dict(
    t="O'zinduksiya. Induktivlik", em="🌀", icons=["🌀", "💡", "⏱"],
    S=[
        ["Dars rejasi (45 daqiqa)", plan("O'zinduksiya. Induktivlik", X,
            "o'zinduksiya hodisasini tajribalar asosida tushuntirish; induktivlik tushunchasini va uning birligini (genri) kiritish; o'zinduksiya EYuK ni hisoblash; RL zanjirda tokning o'sishi va kamayishini tahlil qilish.",
            "Ikkita bir xil lampa: biri g'altak, biri rezistor bilan ketma-ket. Kalit ulanganda g'altakli lampa kechikib yonadi. Nega?",
            "o'zinduksiya, induktivlik L = Φ/I, genri, ε = −LΔI/Δt, solenoid induktivligi L = μ₀N²S/l, ulash va uzishdagi o'tish jarayonlari, vaqt doimiysi τ = L/R.",
            "RL zanjirni ulash va uzish, L(N) va ε(ΔI/Δt) grafiklari.")],
        ["O'zinduksiya hodisasi", ul(
            "G'altakdan o'tayotgan tok o'zgarsa, uning o'z magnit oqimi ham o'zgaradi — g'altakning o'zida induksiya EYuK paydo bo'ladi. Bu — <b>o'zinduksiya</b>.",
            "Lens qoidasiga ko'ra o'zinduksiya EYuK tok o'zgarishiga qarshilik qiladi: tok ortayotganda uni sekinlashtiradi, kamayayotganda — ushlab turadi.",
            "Shu sababli induktiv zanjirda tok birdaniga o'zgara olmaydi — g'altak tok uchun «inersiya» vazifasini bajaradi.")],
        ["Induktivlik", ul(
            "G'altakning o'z magnit oqimi undagi tokka proporsional:") + f("Φ = L·I") + ul(
            "<b>L</b> — <b>induktivlik</b> (o'zinduksiya koeffitsienti): o'tkazgich shakli, o'lchami, o'ramlar soni va muhitga bog'liq.",
            "Birligi — <b>genri</b> (H): 1 H = 1 Wb/A — 1 A tokda 1 Wb oqim hosil qiluvchi g'altak induktivligi.",
            "Uzun solenoid induktivligi:") + f("L = μ·μ₀·N²·S/l")],
        ["O'zinduksiya EYuK", ul("Faradey qonunidan:") + f("ε<sub>s</sub> = −L·ΔI/Δt") + ul(
            "Tok 1 A/s tezlik bilan o'zgarganda 1 V EYuK hosil qiluvchi g'altak induktivligi — 1 H.",
            "Tok tez o'zgarganda (masalan, uzishda) ε<sub>s</sub> juda katta bo'lishi mumkin — kalitda uchqun chiqadi.")],
        ["Zanjirni ulash", ul(
            "Manba (ε) ga R va L ketma-ket ulansa, tok noldan asta-sekin barqaror qiymatga o'sadi:") + f("I(t) = (ε/R)·(1 − e<sup>−t/τ</sup>), τ = L/R") + ul(
            "<b>τ</b> — vaqt doimiysi: shu vaqtda tok barqaror qiymatning ~63 % iga yetadi; ~5τ dan keyin jarayon deyarli tugaydi.",
            "Shuning uchun g'altakli tarmoqdagi lampa kechikib yonadi.")],
        ["Zanjirni uzish", ul(
            "Zanjir uzilganda tok tez kamayadi, o'zinduksiya EYuK uni ushlab turishga intiladi:") + f("I(t) = I₀·e<sup>−t/τ</sup>") + ul(
            "Agar g'altakka parallel lampa ulangan bo'lsa, uzish paytida u bir lahza yorqin chaqnaydi.",
            "Katta induktivlikli zanjirlarni (dvigatel, elektromagnit) uzishda xavfli yuqori kuchlanish paydo bo'ladi — himoya diodlari ishlatiladi.")],
        ["Masala: o'zinduksiya", ul(
            "<b>1.</b> L = 0,2 H g'altakda tok 0,05 s da 6 A dan 2 A gacha kamaydi. ε<sub>s</sub> = ?", "ε = LΔI/Δt = 0,2·4/0,05 = 16 V.",
            "<b>2.</b> Solenoid: N = 500, S = 10 sm², l = 25 sm (havo). L = ?", "L = μ₀N²S/l = 4π·10⁻⁷·250000·10⁻³/0,25 ≈ 1,26·10⁻³ H = 1,26 mH.",
            "<b>3.</b> L = 2 H, R = 10 Ω. τ = ?", "τ = L/R = 0,2 s; tok ~1 s da barqarorlashadi.")],
        ["Texnikada", ul(
            "🚗 Avtomobil o't oldirish g'altagi: uzishda o'zinduksiya bilan ~20–30 kV hosil bo'ladi — shamda uchqun.", "💡 Lyuminessent lampa drosseli — yoqishda yuqori kuchlanish impulsi.",
            "📻 Tebranish konturlari (LC), filtrlar, radio va kompyuter ta'minot bloklari.", "⚡ Drossellar — tok to'lqinlanishini tekislaydi.", "🛡 Rele va dvigatellarni uzishda himoya diodlari.")],
        ["Tarixiy ma'lumot", ul(
            "<b>Jozef Genri</b> (1797–1878) — 1832-yilda o'zinduksiyani kashf etgan; induktivlik birligi uning nomida.",
            "<b>Maykl Faradey</b> ham 1834-yilda «ekstratoklar»ni (uzishdagi o'zinduksiya toki) tavsiflagan.",
            "<b>Oliver Xevisayd</b> — «induktivlik» atamasini kiritgan (1886).")],
        ["Asosiy formulalar", f("Φ = L·I", "ε<sub>s</sub> = −L·ΔI/Δt", "L = μμ₀N²S/l", "τ = L/R", "I = (ε/R)(1 − e<sup>−t/τ</sup>)")],
        ["Nazorat savollari", ul(
            "1. O'zinduksiya hodisasi nima?", "2. Induktivlik nimaga bog'liq? Birligi?", "3. O'zinduksiya EYuK formulasini yozing.",
            "4. Nega g'altakli tarmoqdagi lampa kechikib yonadi?", "5. Uzishda kalitda nega uchqun chiqadi?", "6. Vaqt doimiysi τ nimani bildiradi?")],
        ["O'qituvchi uchun metodik tavsiyalar", teach(
            "temir o'zakli katta g'altak (~1000 o'ram), ikki bir xil lampa (3,5 V), reostat, kalit, neon lampa, 4,5 V batareya.",
            "ulashda lampalar yonishidagi kechikish; uzishda g'altakka parallel neon lampa chaqnashi (4,5 V dan ~80 V!).",
            "o'zinduksiyani mexanik inersiya bilan taqqoslang: L — «massa», I — «tezlik», LI²/2 — «kinetik energiya» (keyingi mavzu).")],
    ],
    sims=[
        dict(n="Zanjirni ulash (RL)", k="ozind", run=1, Tmax=20, d="«Boshlash» ni bosing: g'altakli tarmoqdagi lampa (chapda) rezistorli lampadan kechikib yonadi. Grafik — tokning o'sishi I(t), vaqt doimiysi τ = L/R.",
             p=[("L", "Induktivlik L (H)", 0.5, 5, 0.5, 2), ("R", "Qarshilik R (Ω)", 1, 10, 1, 4), ("E", "EYuK ε (V)", 2, 12, 1, 6)]),
        dict(n="Zanjirni uzish", k="ozind", o='{off:1}', run=1, Tmax=20, d="«Boshlash» — kalit uzildi. O'zinduksiya EYuK tokni birdaniga yo'qolishiga yo'l qo'ymaydi: I = I₀e^(−t/τ).",
             p=[("L", "Induktivlik L (H)", 0.5, 5, 0.5, 2), ("R", "Qarshilik R (Ω)", 1, 10, 1, 4), ("E", "EYuK ε (V)", 2, 12, 1, 6)]),
        dict(n="Solenoid induktivligi L(N)", k="grafik", d="havo o'zakli solenoid induktivligi o'ramlar soni kvadratiga proporsional: L = μ₀N²S/l (S = 10 sm², l = 25 sm). Temir o'zak L ni μ marta oshiradi.",
             o='{x:["N",0,1000],y:["L, mH",0,6],L:[[(x,v)=>4e-7*Math.PI*x*x*1e-3/.25*1e3*v.mu,"#0b78d1","L = μμ₀N²S/l"]],m:v=>v.N,out:v=>"N = "+v.N+", μ = "+v.mu+": L = "+f2(4e-7*Math.PI*v.N*v.N*1e-3/.25*1e3*v.mu,3)+" mH. N ikki marta ortsa, L 4 marta ortadi."}',
             p=[("N", "O'ramlar soni N", 100, 1000, 100, 500), ("mu", "O'zak μ (nisbiy)", 1, 5, 1, 1)]),
        dict(n="ε_s va tok o'zgarish tezligi", k="grafik", d="o'zinduksiya EYuK tok o'zgarish tezligiga proporsional: ε = LΔI/Δt. Og'ma — induktivlik.",
             o='{x:["ΔI/Δt, A/s",0,100],y:["ε, V",0,50],L:[[(x,v)=>v.L*x,"#d93c3c","ε = L·ΔI/Δt"]],m:v=>v.r,out:v=>"L = "+fm(v.L)+" H, ΔI/Δt = "+v.r+" A/s: ε = "+f2(v.L*v.r,2)+" V."}',
             p=[("L", "Induktivlik L (H)", 0.1, 1, 0.1, 0.3), ("r", "ΔI/Δt (A/s)", 0, 100, 5, 50)]),
    ],
    V=[
        ["Kechikuvchi lampa", "Kalit ulanganda rezistorli lampa darhol yonadi, g'altakli lampa esa kechikib yonadi. G'altakdagi o'zinduksiya EYuK tok o'sishiga qarshilik qiladi.", 0, {"L": [0.5, 5]}],
        ["Vaqt doimiysi", "Tok tau teng L bo'linib R vaqt ichida barqaror qiymatning oltmish uch foiziga yetadi. Induktivlik katta bo'lsa, jarayon sekinroq.", 0, {"R": [10, 1]}],
        ["Uzish", "Zanjir uzilganda o'zinduksiya EYuK tokni ushlab turishga intiladi. Tok asta-sekin kamayadi, kalitda uchqun chiqishi mumkin.", 1, {"L": [5, 0.5]}],
        ["Induktivlik", "Solenoid induktivligi o'ramlar soni kvadratiga proporsional. Temir o'zak uni yuzlab marta oshiradi.", 2, {"N": [100, 1000]}],
        ["EYuK va tok tezligi", "O'zinduksiya EYuK tok o'zgarish tezligiga proporsional. Tok tez uzilsa, EYuK juda katta bo'ladi — o't oldirish g'altagi shunga asoslangan.", 3, {"r": [0, 100]}],
    ],
    vr=dict(t="O'zinduksiya EYuK", a="galtak", race="O'zinduksiya EYuK",
            d="Stolda induktivligi L bo'lgan g'altak va galvanometr. Induktivlik L va tok o'zgarish tezligi ΔI/Δt ni tanlang: ε = L·ΔI/Δt. <b>Vazifa:</b> EYuK ni 🎯 nishon qiymatiga keltiring — har bir urish +1 ⭐!",
            p=[("L", "🌀 Induktivlik L", "mH", 10, 100, 10, 50), ("ΔI/Δt", "⏱ Tok o'zgarish tezligi", "A/s", 10, 100, 10, 40)],
            f="H*y/1000", r=("ε", "V", 1), fs="ε = L·ΔI/Δt",
            note="🧭 galvanometr strelkasi — EYuK ga mos; 🌡 qizil ustun — ε (V)."),
    Q=[
        ["O'zinduksiya — bu…", ["O'tkazgichdagi tok o'zgarganda uning o'zida EYuK paydo bo'lishi", "Magnitning g'altakka kiritilishi", "Tokning issiqlik ta'siri"], "Xususiy oqim o'zgaradi."],
        ["Induktivlik birligi?", ["Genri (H)", "Veber (Wb)", "Farad (F)"], "1 H = 1 Wb/A."],
        ["O'zinduksiya EYuK?", ["ε = −LΔI/Δt", "ε = LI", "ε = ΔI/(LΔt)"], "Tok o'zgarish tezligiga proporsional."],
        ["Φ va I bog'lanishi?", ["Φ = LI", "Φ = I/L", "Φ = L/I"], "Ta'rif."],
        ["Solenoid induktivligi o'ramlar soniga…", ["kvadratik bog'liq", "chiziqli bog'liq", "bog'liq emas"], "L ∝ N²."],
        ["G'altakli lampa kechikib yonadi, chunki…", ["o'zinduksiya tok o'sishiga qarshilik qiladi", "lampa nosoz", "qarshilik katta"], "Lens qoidasi."],
        ["Vaqt doimiysi τ = ?", ["L/R", "R/L", "LR"], "Tok 63 % ga yetish vaqti."],
        ["L = 0,5 H, ΔI/Δt = 20 A/s. ε = ?", ["10 V", "40 V", "0,025 V"], "0,5·20."],
        ["Uzishda kalitda uchqun chiqishi sababi?", ["Katta o'zinduksiya EYuK", "Kontakt ifloslanishi", "Statik zaryad"], "ΔI/Δt juda katta."],
        ["Temir o'zak induktivlikni…", ["μ marta oshiradi", "kamaytiradi", "o'zgartirmaydi"], "L = μμ₀N²S/l."],
        ["O'zinduksiyani kim kashf etgan?", ["J. Genri", "G. Om", "Sh. Kulon"], "1832-yil."],
        ["O't oldirish g'altagi qaysi hodisaga asoslangan?", ["O'zinduksiya", "Elektroliz", "Fotoeffekt"], "Uzishda yuqori kuchlanish."],
    ],
    g=dict(
        tf=[("O'zinduksiya EYuK tok o'zgarishiga qarshilik qiladi.", 1), ("Induktivlik birligi — veber.", 0), ("L ∝ N².", 1),
            ("Induktiv zanjirda tok birdan o'rnatiladi.", 0), ("τ = L/R.", 1)],
        pairsH="Kattalikni formulasi bilan juftlang",
        pairs=[["Xususiy oqim", "Φ = LI"], ["O'zinduksiya EYuK", "ε = LΔI/Δt"], ["Solenoid L", "μ₀N²S/l"], ["Vaqt doimiysi", "τ = L/R"], ["Barqaror tok", "I = ε/R"]],
        calc=[("L = 0,2 H, ΔI = 3 A, Δt = 0,1 s. ε (V) = ?", 6), ("Φ = 0,6 Wb, I = 3 A. L (H) = ?", 0.2), ("L = 4 H, R = 8 Ω. τ (s) = ?", 0.5),
              ("ε = 12 V, R = 4 Ω. Barqaror tok (A) = ?", 3), ("L = 2 mH, ΔI/Δt = 500 A/s. ε (V) = ?", 1)],
        ordH="O'zinduksiya tajribasini tartiblang (ulash)",
        ord=["Ikki bir xil lampani tanlash", "Biriga g'altak, ikkinchisiga rezistor ketma-ket ulash", "Rezistorni lampalar yorqinligi teng bo'ladigan qilib sozlash", "Kalitni ulash", "G'altakli lampa kechikib yonishini kuzatish"],
        memH="Atama va ma'nosini toping",
        mem=[["Induktivlik", "Φ/I nisbati"], ["Genri", "Induktivlik birligi"], ["Drossel", "Tok to'lqinini tekislovchi g'altak"], ["Ekstratok", "Uzishdagi o'zinduksiya toki"], ["τ", "Vaqt doimiysi"]],
        words=[["GENRI", "Induktivlik birligi"], ["INDUKTIVLIK", "L kattalik"], ["DROSSEL", "Induktiv g'altak"], ["UCHQUN", "Uzishda kalitda chiqadigan"], ["SOLENOID", "Uzun g'altak"]],
        mil=[["L birligi:", ["Genri", "Veber", "Tesla"]], ["ε_s = ?", ["−LΔI/Δt", "LI", "L/I"]], ["τ = ?", ["L/R", "R/L", "LR"]],
             ["L ∝", ["N²", "N", "1/N"]], ["O'zinduksiya kashfiyotchisi:", ["Genri", "Ersted", "Volta"]]],
    ),
    LB=dict(f=["Φ = LI — xususiy oqim", "ε = −LΔI/Δt — o'zinduksiya EYuK", "L = μμ₀N²S/l — solenoid", "τ = L/R; I = (ε/R)(1 − e^(−t/τ))"],
            u=["L — induktivlik, H (1 H = 1 Wb/A = 1 V·s/A)", "ΔI/Δt — tok o'zgarish tezligi, A/s", "τ — vaqt doimiysi, s", "μ — muhitning magnit singdiruvchanligi"],
            l=["O'zinduksiya — tok o'zgarishida o'z EYuK paydo bo'lishi", "Induktivlik — g'altakning «elektr inersiyasi»", "Drossel — katta induktivlikli g'altak", "Ekstratok — ulash/uzishdagi qo'shimcha tok"],
            o=["Jozef Genri (1832) — o'zinduksiya", "Maykl Faradey (1834) — ekstratoklar", "Oliver Xevisayd (1886) — «induktivlik» atamasi"]),
)

# ---------------------------------------------------------------- §58
T[58] = dict(
    t="Tokning magnit maydon energiyasi. Moddalarning magnit xossalari", em="🧲", icons=["🧲", "⚡", "🔩"],
    S=[
        ["Dars rejasi (45 daqiqa)", plan("Tokning magnit maydon energiyasi. Moddalarning magnit xossalari", X,
            "tokli g'altak magnit maydoni energiyasini hisoblash (W = LI²/2) va energiya zichligi bilan tanishish; moddalarni magnit xossalariga ko'ra (dia-, para-, ferromagnetiklar) tasniflash; magnit singdiruvchanlik, gisterezis va Kyuri haroratini tushuntirish.",
            "G'altakka parallel ulangan lampa zanjir uzilganda chaqnaydi — «Energiya qayerda saqlangan edi?» Mix magnitga tortiladi, mis tanga — yo'q. Nega?",
            "magnit maydon energiyasi W = LI²/2, energiya zichligi w = B²/(2μμ₀), magnit singdiruvchanlik μ, diamagnetik, paramagnetik, ferromagnetik, domenlar, gisterezis, Kyuri nuqtasi.",
            "W(I) grafigi, moddalar maydonda, energiya zichligi, gisterezis halqasi simulyatsiyalari.")],
        ["Magnit maydon energiyasi", ul(
            "Zanjir uzilganda g'altakdagi tok yana bir oz vaqt oqadi va ish bajaradi (lampa chaqnaydi). Bu energiya g'altakning <b>magnit maydonida</b> saqlangan edi.",
            "Tokni 0 dan I gacha oshirishda manba o'zinduksiya EYuK ga qarshi ish bajaradi; u maydon energiyasiga aylanadi:") + f("W = L·I²/2") + ul(
            "Mexanik o'xshashlik: kinetik energiya mv²/2 ↔ LI²/2 (L — «massa», I — «tezlik»).")],
        ["Energiya zichligi", ul(
            "Solenoid uchun L = μμ₀N²S/l va B = μμ₀NI/l ni qo'yib, W = B²·(S·l)/(2μμ₀) olamiz. V = S·l — maydon hajmi. Demak birlik hajmdagi energiya:") + f("w = B²/(2μμ₀)") + ul(
            "Bu formula har qanday magnit maydon uchun o'rinli: energiya maydonning o'zida joylashgan.",
            "Masalan B = 1 T da havoda w ≈ 4·10⁵ J/m³.")],
        ["Moddalar magnit maydonda", ul(
            "Moddaga kiritilgan maydon o'zgaradi: B = μ·B₀. <b>μ</b> — moddaning <b>magnit singdiruvchanligi</b>.",
            "Sababi — atomlardagi elektronlarning orbital va spin harakati («molekulyar toklar», Amper gipotezasi): ular tashqi maydonda tartiblanadi.",
            "μ qiymatiga ko'ra moddalar uch guruhga bo'linadi.")],
        ["Dia- va paramagnetiklar", ul(
            "<b>Diamagnetiklar</b> (μ < 1, biroz): mis, kumush, oltin, suv, vismut, grafit. Tashqi maydonga qarshi magnitlanadi, magnitdan sust itariladi. Kuchli maydonda qurbaqa ham «levitatsiya» qiladi!",
            "<b>Paramagnetiklar</b> (μ > 1, biroz): alyuminiy, platina, kislorod, havo. Atomlarning magnit momentlari maydon bo'ylab qisman tartiblanadi; magnitga sust tortiladi.",
            "Ikkala holatda ham μ ≈ 1 (farq 10⁻⁶–10⁻⁴ tartibida) — amalda maydon deyarli o'zgarmaydi.")],
        ["Ferromagnetiklar", ul(
            "<b>Ferromagnetiklar</b> (μ ≫ 1, yuzlab–yuz minglab): temir, nikel, kobalt, gadoliniy va ularning qotishmalari, ferritlar.",
            "Ularda <b>domenlar</b> — o'z-o'zidan to'yingan magnitlanish sohalari (~10⁻⁶–10⁻⁴ m) mavjud. Tashqi maydonda domenlar maydon bo'ylab o'sadi va buriladi.",
            "μ o'zgarmas emas — maydonga bog'liq; to'yinishga erishiladi.",
            "<b>Kyuri harorati</b>dan yuqorida ferromagnetik paramagnetikka aylanadi: temir — 770 °C, nikel — 358 °C.")],
        ["Gisterezis", ul(
            "Ferromagnetikni magnitlab, so'ngra tashqi maydonni olib tashlasak, u to'liq magnitsizlanmaydi — <b>qoldiq magnitlanish</b> qoladi.",
            "Magnitsizlantirish uchun teskari maydon (koertsitiv kuch) kerak. B(H) bog'lanish yopiq egri — <b>gisterezis halqasi</b>.",
            "<b>Yumshoq</b> magnit materiallar (yumshoq temir, permalloy) — tor halqa: transformator, elektromagnit o'zaklari.",
            "<b>Qattiq</b> magnit materiallar (po'lat, NdFeB) — keng halqa: doimiy magnitlar.")],
        ["Masala: energiya va magnit xossalar", ul(
            "<b>1.</b> L = 0,5 H g'altakdan 4 A tok o'tmoqda. W = ?", "W = LI²/2 = 0,5·16/2 = 4 J.",
            "<b>2.</b> MRT solenoidida B = 1,5 T, hajmi 2 m³ (havo). Energiya?", "W = B²V/(2μ₀) = 2,25·2/(2·1,26·10⁻⁶) ≈ 1,8·10⁶ J = 1,8 MJ.",
            "<b>3.</b> Temir o'zak (μ = 500) solenoidga kiritildi. B qanday o'zgaradi? — 500 marta ortadi (to'yinishgacha).")],
        ["Texnikada", ul(
            "🔌 Transformator va dvigatel o'zaklari — elektrotexnik po'lat (yumshoq ferromagnetik).", "🧲 Doimiy magnitlar (NdFeB) — karnay, quloqchin, elektromobil dvigatellari, shamol generatorlari.",
            "💾 Magnit yozuv: qattiq disklar, bank kartalari magnit tasmasi.", "🏥 MRT — o'ta o'tkazuvchan solenoid maydonida megajoul energiya saqlanadi.",
            "🚄 Maglev poyezdlari, magnit separatorlar (rudani boyitish).")],
        ["Tarixiy ma'lumot", ul(
            "<b>Pyer Kyuri</b> (1895) — ferromagnetizm yo'qoladigan haroratni aniqlagan.", "<b>Per Veys</b> (1907) — magnit domenlar gipotezasi.",
            "<b>Maykl Faradey</b> (1845) — diamagnetizmni kashf etgan.", "<b>Jeyms Yuing</b> (1881) — «gisterezis» atamasi.", "<b>Masato Sagava</b> (1982) — NdFeB magnitlar.")],
        ["Asosiy formulalar", f("W = LI²/2", "w = B²/(2μμ₀)", "B = μ·B₀", "L = μμ₀N²S/l")],
        ["Nazorat savollari", ul(
            "1. G'altak magnit maydoni energiyasi formulasini yozing.", "2. Energiya zichligi nimaga bog'liq?", "3. Magnit singdiruvchanlik nimani ko'rsatadi?",
            "4. Dia-, para- va ferromagnetiklarga misollar keltiring.", "5. Domen nima? Kyuri harorati-chi?", "6. Gisterezis nima? Yumshoq va qattiq magnit materiallar farqi?")],
        ["O'qituvchi uchun metodik tavsiyalar", teach(
            "katta g'altak va neon lampa, kuchli neodim magnit, mis va alyuminiy namunalar, temir mix, spirt lampa, temir qipiqlari.",
            "uzishda lampa chaqnashi; temir mixni qizdirib Kyuri nuqtasidan o'tganda magnitdan tushishi (ehtiyot bo'ling!); neodim magnitning mis trubada sekin tushishi (uyurmali toklar).",
            "moddalarni μ bo'yicha jadval tuzdiring; gisterezis halqasidan qoldiq magnitlanish va koertsitiv kuchni o'qishni mashq qildiring.")],
    ],
    sims=[
        dict(n="Magnit maydon energiyasi W(I)", k="grafik", d="g'altak magnit maydonidagi energiya tok kvadratiga proporsional: W = LI²/2.",
             o='{x:["I, A",0,10],y:["W, J",0,50],L:[[(x,v)=>v.L*x*x/2,"#0b78d1","W = LI²/2"]],m:v=>v.I,out:v=>"L = "+fm(v.L)+" H, I = "+v.I+" A: W = "+f2(v.L*v.I*v.I/2,2)+" J. Tok 2 marta oshsa, energiya 4 marta ortadi."}',
             p=[("L", "Induktivlik L (H)", 0.1, 1, 0.1, 0.5), ("I", "Tok kuchi I (A)", 0, 10, 1, 4)]),
        dict(n="Moddalar magnit maydonda", k="ferro", d="bir jinsli maydonga namuna kiritildi. Diamagnetik maydon chiziqlarini biroz «itaradi», paramagnetik — biroz «tortadi», ferromagnetik — maydonni yuzlab marta kuchaytiradi.",
             p=[("m", "Modda (0 — dia, 1 — para, 2 — ferro)", 0, 2, 1, 2), ("B0", "Tashqi maydon B₀ (mT)", 1, 10, 1, 2)]),
        dict(n="Energiya zichligi w(B)", k="grafik", d="magnit maydon energiyasi zichligi w = B²/(2μμ₀). Havoda B = 1 T da w ≈ 0,4 MJ/m³.",
             o='{x:["B, T",0,2],y:["w, MJ/m³",0,2],L:[[(x,v)=>x*x/(2*4e-7*Math.PI)/1e6,"#d93c3c","w = B²/(2μ₀)"]],m:v=>v.B,out:v=>"B = "+fm(v.B)+" T: w = "+f2(v.B*v.B/(2*4e-7*Math.PI)/1e6,3)+" MJ/m³; V = "+v.V+" m³ da W = "+f2(v.B*v.B/(2*4e-7*Math.PI)*v.V/1e6,2)+" MJ."}',
             p=[("B", "Induksiya B (T)", 0, 2, 0.1, 1.5), ("V", "Hajm V (m³)", 1, 5, 1, 2)]),
        dict(n="Gisterezis halqasi", k="ferro", o='{hist:1}', d="ferromagnetikni navbatma-navbat ikki yo'nalishda magnitlash. Maydon amplitudasini oshiring — halqa kengayadi va to'yinadi.",
             p=[("H", "Maydon amplitudasi H (nisbiy)", 1, 10, 1, 6)]),
    ],
    V=[
        ["Energiya qayerda?", "G'altakli zanjir uzilganda lampa chaqnaydi. Energiya g'altakning magnit maydonida saqlangan edi: W teng L I kvadrat bo'linib ikki.", 0, {"I": [0, 10]}],
        ["Energiya zichligi", "Magnit maydon energiyasi maydonning o'zida joylashgan. Uning zichligi induksiya kvadratiga proporsional.", 2, {"B": [0, 2]}],
        ["Dia va para", "Diamagnetiklar magnitdan sust itariladi, paramagnetiklar sust tortiladi. Ularda maydon deyarli o'zgarmaydi.", 1, {"m": [0, 1]}],
        ["Ferromagnetik", "Temir maydonni yuzlab marta kuchaytiradi: unda domenlar tashqi maydon bo'ylab tartiblanadi.", 1, {"m": [2, 2], "B0": [1, 10]}],
        ["Gisterezis", "Ferromagnetik magnitsizlanganda qoldiq magnitlanish saqlanadi. Keng halqali po'latdan doimiy magnitlar, tor halqali yumshoq temirdan transformator o'zaklari yasaladi.", 3, {"H": [1, 10]}],
    ],
    vr=dict(t="G'altak magnit maydoni energiyasi", a="galtak", race="Maydon energiyasi",
            d="Stolda induktivligi L bo'lgan temir o'zakli g'altak. Induktivlik L va tok kuchi I ni tanlang: maydon energiyasi W = LI²/2. <b>Vazifa:</b> energiyani 🎯 nishon qiymatiga keltiring — har bir urish +1 ⭐!",
            p=[("L", "🌀 Induktivlik L", "H", 0.1, 1, 0.1, 0.5), ("I", "⚡ Tok kuchi I", "A", 1, 10, 1, 4)],
            f="H*y*y/2", r=("W", "J", 2), fs="W = LI²/2",
            note="🧲 magnit tebranishi — tokka mos; 🌡 qizil ustun — energiya W (J)."),
    Q=[
        ["G'altak magnit maydoni energiyasi?", ["W = LI²/2", "W = LI", "W = L²I/2"], "Kinetik energiyaga o'xshash."],
        ["Tok 3 marta oshsa, energiya…", ["9 marta ortadi", "3 marta ortadi", "6 marta ortadi"], "W ∝ I²."],
        ["Energiya zichligi?", ["w = B²/(2μμ₀)", "w = B/(2μ₀)", "w = 2μ₀B²"], "Birlik hajmdagi energiya."],
        ["Magnit singdiruvchanlik μ ko'rsatadi…", ["moddada maydon necha marta o'zgarishini", "moddaning zichligini", "elektr o'tkazuvchanlikni"], "B = μB₀."],
        ["Diamagnetikka misol?", ["Mis", "Temir", "Alyuminiy"], "μ < 1."],
        ["Paramagnetikka misol?", ["Alyuminiy", "Kumush", "Nikel"], "μ biroz > 1."],
        ["Ferromagnetikka misol?", ["Temir", "Mis", "Suv"], "μ ≫ 1."],
        ["Domen — bu…", ["O'z-o'zidan magnitlangan soha", "Atom yadrosi", "Kristall nuqsoni"], "Veys gipotezasi."],
        ["Kyuri haroratidan yuqorida ferromagnetik…", ["paramagnetikka aylanadi", "diamagnetikka aylanadi", "o'ta o'tkazgichga aylanadi"], "Temir uchun 770 °C."],
        ["Doimiy magnitlar qanday materialdan?", ["Keng gisterezis halqali (qattiq)", "Tor halqali (yumshoq)", "Diamagnetik"], "Katta qoldiq magnitlanish."],
        ["Transformator o'zagi uchun…", ["yumshoq magnit material", "qattiq magnit material", "diamagnetik"], "Kam gisterezis isrofi."],
        ["L = 2 H, I = 3 A. W = ?", ["9 J", "6 J", "18 J"], "2·9/2."],
        ["Diamagnetizmni kim kashf etgan?", ["Faradey", "Kyuri", "Veys"], "1845-yil."],
    ],
    g=dict(
        tf=[("W = LI²/2.", 1), ("Mis magnitga kuchli tortiladi.", 0), ("Ferromagnetikda μ ≫ 1.", 1),
            ("Kyuri haroratidan yuqorida temir ferromagnetik bo'lib qoladi.", 0), ("Gisterezis tufayli qoldiq magnitlanish qoladi.", 1)],
        pairsH="Moddani uning magnit guruhi bilan juftlang",
        pairs=[["Vismut", "Diamagnetik"], ["Platina", "Paramagnetik"], ["Kobalt", "Ferromagnetik"], ["Suv", "Diamagnetik (kuchsiz)"], ["Ferrit", "Ferrimagnetik (o'zak uchun)"]],
        calc=[("L = 0,4 H, I = 5 A. W (J) = ?", 5), ("W = 8 J, I = 4 A. L (H) = ?", 1), ("B₀ = 2 mT, μ = 400. B (mT) = ?", 800),
              ("W = 2 J, L = 1 H. I (A) = ?", 2), ("L = 0,1 H, I = 10 A. W (J) = ?", 5)],
        ordH="Temirning magnitlanish jarayonini tartiblang",
        ord=["Domenlar tartibsiz — umumiy magnitlanish nol", "Tashqi maydon qo'yiladi", "Maydon bo'ylab yo'nalgan domenlar o'sadi", "Domenlar maydon bo'ylab buriladi", "To'yinish — barcha domenlar tartiblangan"],
        memH="Olim va kashfiyotni toping",
        mem=[["Kyuri", "Ferromagnetizm harorat chegarasi"], ["Veys", "Domenlar"], ["Faradey", "Diamagnetizm"], ["Yuing", "Gisterezis atamasi"], ["Amper", "Molekulyar toklar"]],
        words=[["DOMEN", "O'z-o'zidan magnitlangan soha"], ["GISTEREZIS", "Magnitlanishning «kechikishi»"], ["FERROMAGNETIK", "Temir guruhi moddasi"], ["KYURI", "Harorat nuqtasi nomi"], ["ENERGIYA", "LI²/2 kattalik"]],
        mil=[["W = ?", ["LI²/2", "LI", "L/I"]], ["Diamagnetik:", ["Mis", "Temir", "Nikel"]], ["μ ≫ 1:", ["Ferromagnetik", "Paramagnetik", "Diamagnetik"]],
             ["Temir Kyuri nuqtasi:", ["770 °C", "100 °C", "1538 °C"]], ["Doimiy magnit:", ["Qattiq magnit material", "Yumshoq temir", "Mis"]]],
    ),
    LB=dict(f=["W = LI²/2 — magnit maydon energiyasi", "w = B²/(2μμ₀) — energiya zichligi", "B = μB₀ — moddadagi maydon", "L = μμ₀N²S/l"],
            u=["W — energiya, J", "w — energiya zichligi, J/m³", "μ — magnit singdiruvchanlik (birliksiz)", "μ₀ = 4π·10⁻⁷ H/m"],
            l=["Diamagnetik — μ < 1, maydondan itariladi", "Paramagnetik — μ > 1 (biroz), sust tortiladi", "Ferromagnetik — μ ≫ 1, domenli modda", "Domen — o'z-o'zidan magnitlangan soha", "Gisterezis — magnitlanishning tashqi maydondan orqada qolishi", "Kyuri nuqtasi — ferromagnetizm yo'qoladigan harorat"],
            o=["Maykl Faradey (1845) — diamagnetizm", "Pyer Kyuri (1895) — Kyuri qonuni va nuqtasi", "Per Veys (1907) — domenlar", "Masato Sagava (1982) — NdFeB magnitlar"]),
)
