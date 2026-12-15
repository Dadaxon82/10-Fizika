"""§46–§51 interaktiv darslari mazmuni (tools/yangi_dars/build.py uchun)."""

IX = "IX bob. Turli muhitlarda elektr toki"
X = "X bob. Magnit maydon. Elektromagnit induksiya"


def ul(*a):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in a) + "</ul>"


def f(*a):
    return "".join(f'<div class="f">{x}</div>' for x in a)


def plan(t, bob, goal, hook, new, sim):
    return ul(f"<b>Mavzu:</b> «{t}» ({bob}).", f"<b>Maqsad:</b> {goal}", f"<b>1. Qiziqtirish (5 daq):</b> {hook}",
              f"<b>2. Yangi bilim (20 daq):</b> {new}", f"<b>3. Simulyatsiya va mustahkamlash (12 daq):</b> {sim}",
              "<b>4. Baholash (8 daq):</b> test, o'yinlar va uy vazifasi.")


def teach(tools, demo, tip):
    return ul(f"<b>Tayyorgarlik:</b> {tools}", f"<b>Namoyishlar:</b> {demo}", f"<b>Metodik maslahat:</b> {tip}",
              "<b>Differensial yondashuv:</b> kuchli o'quvchilarga simulyatsiyadagi sozlash o'yinlari va VR nishonlari, qiynalayotganlarga — formulalar jadvali va «Rost yoki yolg'on» o'yini.",
              "<b>Xalqaro standartlar:</b> Cambridge IGCSE/AS Physics va IB DP talablariga mos: kattaliklarni SI da yozish, grafik tahlil, tajriba xatoliklarini muhokama qilish.")


T = {}

# ---------------------------------------------------------------- §46
T[46] = dict(
    t="Suyuqliklarda elektr toki", em="🧪", icons=["🧪", "⚡", "💧"],
    S=[
        ["Dars rejasi (45 daqiqa)", plan("Suyuqliklarda elektr toki", IX,
            "elektrolitlarda erkin zaryad tashuvchilar qanday paydo bo'lishini (elektrolitik dissotsiatsiya) tushuntirish; elektrolitlar o'tkazuvchanligining haroratga bog'liqligini metallar bilan taqqoslash; elektroliz hodisasini tavsiflash.",
            "«Nega distillangan suv tokni deyarli o'tkazmaydi, osh tuzi eritmasi esa yaxshi o'tkazadi?» — ikki stakan va lampochka bilan namoyish.",
            "dissotsiatsiya, ionlar, elektrolit va noelektrolit, ionli o'tkazuvchanlik, elektroliz, elektrodlardagi jarayonlar.",
            "dissotsiatsiya va elektroliz simulyatsiyalari, R(t) grafigini metall bilan taqqoslash.")],
        ["Suyuqliklar: o'tkazgich va dielektrik", ul(
            "Toza (distillangan) suv, kerosin, spirt, shakar eritmasi — tokni deyarli o'tkazmaydi: ularda erkin zaryadlar juda kam.",
            "Tuzlar, kislotalar va ishqorlarning suvdagi eritmalari hamda suyuqlantirilgan tuzlar — tokni yaxshi o'tkazadi. Bunday moddalar <b>elektrolitlar</b> deyiladi.",
            "Suyuq metallar (simob, erigan metall) ham o'tkazadi, lekin ularda tokni elektronlar tashiydi — bu metall o'tkazuvchanlik.",
            "Elektrolitlarda zaryadni <b>ionlar</b> tashiydi: tok o'tishi modda ko'chishi bilan birga boradi.")],
        ["Elektrolitik dissotsiatsiya", ul(
            "Suv molekulasi qutbli (dipol): uning dielektrik singdiruvchanligi ε ≈ 81. Eritmada ionlar orasidagi Kulon tortishishi 81 marta susayadi.",
            "Shu sababli issiqlik harakati natijasida molekulalar ionlarga ajraladi: <b>elektrolitik dissotsiatsiya</b>.",
            "Misollar: NaCl → Na⁺ + Cl⁻; CuSO₄ → Cu²⁺ + SO₄²⁻; H₂SO₄ → 2H⁺ + SO₄²⁻.",
            "Teskari jarayon — qarama-qarshi ionlarning qayta birikishi — <b>rekombinatsiya</b>. Muvozanatda ajralgan molekulalar ulushi — dissotsiatsiya darajasi α.",
            "Harorat oshsa, α ortadi: erkin ionlar ko'payadi.")],
        ["Ionli o'tkazuvchanlik", ul(
            "Elektr maydonida musbat ionlar (<b>kationlar</b>) katodga (−), manfiy ionlar (<b>anionlar</b>) anodga (+) siljiydi.",
            "Tok kuchi ikkala tur ionlar oqimining yig'indisi:") + f("I = q₀·n·S·(v₊ + v₋)") + ul(
            "Ionlar elektronlardan minglab marta og'ir va eritmada «ishqalanish» katta — ularning tartibli tezligi juda kichik (~10⁻⁶–10⁻⁷ m/s).",
            "Elektrolit uchun Om qonuni bajariladi: I = U/R.")],
        ["Elektrolit qarshiligining haroratga bog'liqligi", ul(
            "Metallarda harorat oshsa, ionlar tebranishi kuchayib, qarshilik <b>ortadi</b>: R = R₀(1 + αΔt), α > 0.",
            "Elektrolitlarda harorat oshsa: (1) dissotsiatsiya kuchayadi — ionlar soni ortadi; (2) eritma qovushqoqligi kamayadi — ionlar tezroq harakatlanadi.",
            "Natijada elektrolit qarshiligi <b>kamayadi</b> (har 1 °C da taxminan 2 % ga): temperatura koeffitsienti manfiy.",
            "Buni simulyatsiyadagi R(t) grafigida metall bilan solishtiring.")],
        ["Elektroliz", ul(
            "Elektrolitdan tok o'tganda elektrodlarda moddalar ajralib chiqishi — <b>elektroliz</b>.",
            "Katodda kationlar elektron oladi (qaytariladi): Cu²⁺ + 2e⁻ → Cu.",
            "Anodda anionlar elektron beradi (oksidlanadi) yoki anod moddasi eriydi: Cu − 2e⁻ → Cu²⁺.",
            "Suvni elektroliz qilganda (oz kislota qo'shib) katodda vodorod, anodda kislorod ajraladi: hajmlar nisbati V(H₂) : V(O₂) = 2 : 1.",
            "Ajralgan modda massasi o'tgan zaryadga bog'liq — bu Faradey qonunlarida o'rganiladi.") + f("m = k·q = k·I·t")],
        ["Masala: ionlar tezligi va elektroliz", ul(
            "<b>1.</b> Mis kuporosi eritmasidan 2 A tok 10 minut o'tdi. Katodda qancha mis ajraladi? (k = 0,33 mg/C)",
            "q = It = 2·600 = 1200 C; m = kq = 0,33·1200 ≈ 396 mg ≈ 0,4 g.",
            "<b>2.</b> Suv elektrolizida 9650 C zaryad o'tdi. Qancha vodorod ajraladi?",
            "n(H₂) = q/(2F) = 9650/(2·96 485) = 0,05 mol; V = 0,05·22,4 = 1,12 l (n.sh.).",
            "<b>3.</b> 20 °C da eritma qarshiligi 10 Ω. 40 °C da taxminan qancha? (har gradusda −2 %)",
            "R ≈ 10·e^(−0,02·20) ≈ 6,7 Ω — qizdirilgan eritma tokni yaxshiroq o'tkazadi.")],
        ["Turmushda va texnikada", ul(
            "🔋 Akkumulyator va galvanik elementlar ichida elektrolit bor (sulfat kislota, ishqor, litiy tuzlari).",
            "🩺 Inson tanasi — elektrolit: shuning uchun nam qo'l bilan elektr asboblarga tegish xavfli; EKG va EEG ionli toklarni qayd etadi.",
            "🏭 Elektroliz bilan alyuminiy, natriy, toza mis, vodorod va xlor olinadi.",
            "🚿 Suv sifati o'lchagichlari (TDS-metr) eritmaning elektr o'tkazuvchanligini o'lchaydi.",
            "🌊 Dengiz suvi chuchuk suvdan ancha yaxshi o'tkazadi — undagi tuz ionlari ko'p.")],
        ["Tarixiy ma'lumot", ul(
            "<b>Hamfri Devi</b> (1807) — suyuqlantirilgan ishqorlarni elektroliz qilib, kaliy va natriyni birinchi bo'lib ajratib olgan.",
            "<b>Maykl Faradey</b> (1833–1834) — elektroliz qonunlarini kashf etgan; «elektrod», «anod», «katod», «ion», «elektrolit» atamalarini (V. Uyuell bilan) kiritgan.",
            "<b>Svante Arrenius</b> (1887) — elektrolitik dissotsiatsiya nazariyasi; 1903-yilda Nobel mukofoti.",
            "<b>Vilgelm Ostvald</b> — kuchsiz elektrolitlar uchun suyultirish qonuni.")],
        ["Asosiy formulalar", f("I = q₀·n·S·(v₊ + v₋)", "R ≈ R₂₀·e<sup>−0,02(t − 20)</sup> (elektrolit)", "R = R₀(1 + αΔt) (metall)", "m = k·I·t", "V(H₂) : V(O₂) = 2 : 1")],
        ["Nazorat savollari", ul(
            "1. Qanday suyuqliklar elektrolit deyiladi? Misollar keltiring.", "2. Elektrolitik dissotsiatsiya qanday sodir bo'ladi? Suvning roli nimada?",
            "3. Elektrolitlarda zaryadni kimlar tashiydi?", "4. Nega elektrolit qarshiligi qizdirilganda kamayadi?",
            "5. Elektroliz nima? Katod va anodda qanday jarayonlar boradi?", "6. Suv elektrolizida vodorod hajmi kisloroddan necha marta ko'p?")],
        ["Uyda bajariladigan tajriba", ul(
            "Ikki qalam grafiti (elektrod), 4,5 V batareya va osh tuzi eritmasi bilan suvni elektroliz qiling.",
            "Qaysi elektrodda pufakchalar ko'proq chiqishini kuzating va tushuntiring.",
            "Xavfsizlik: faqat batareya ishlating, tarmoq kuchlanishidan foydalanmang!")],
        ["O'qituvchi uchun metodik tavsiyalar", teach(
            "tok manbai, ampermetr, lampochka, distillangan suv, osh tuzi, mis kuporosi eritmasi, ko'mir va mis elektrodlar, qizdirgich, termometr.",
            "distillangan suv va tuz eritmasi o'tkazuvchanligini taqqoslash; mis kuporosi elektrolizi; eritmani qizdirib ampermetr ko'rsatishi ortishini ko'rsatish.",
            "metall va elektrolit o'tkazuvchanligini jadvalda taqqoslating (zaryad tashuvchi, modda ko'chishi, R(t) bog'lanishi).")],
    ],
    sims=[
        dict(n="Elektrolitik dissotsiatsiya", k="dissot", d="osh tuzi eritmasida suv molekulalari ta'sirida NaCl molekulalari Na⁺ va Cl⁻ ionlariga ajraladi. Harorat va konsentratsiyani o'zgartiring — ajralgan ionlar ulushi qanday o'zgaradi?",
             p=[("T", "Harorat t (°C)", 0, 100, 5, 20), ("c", "Konsentratsiya (nisbiy)", 1, 5, 1, 3)]),
        dict(n="Mis kuporosi elektrolizi", k="vanna", run=1, Tmax=60, o='{ion:"Cu²⁺",an:"SO₄²⁻",col:"#b87333",k:.329}',
             d="CuSO₄ eritmasida Cu²⁺ ionlari katodga borib, unga mis qatlami bo'lib o'tiradi. «Boshlash» ni bosing; vaqt tezlashtirilgan (1 s → 1 min).",
             p=[("I", "Tok kuchi I (A)", 0.5, 5, 0.5, 2)]),
        dict(n="Qarshilikning haroratga bog'liqligi", k="grafik", d="ko'k chiziq — elektrolit (NaCl eritmasi), qizil — mis sim. 20 °C dagi qarshiliklar bir xil. Harorat oshganda ular qarama-qarshi o'zgaradi.",
             o='{x:["t, °C",0,100],y:["R, Ω",0,30],L:[[(x,v)=>v.R*Math.exp(-.02*(x-20)),"#0b78d1","Elektrolit"],[(x,v)=>v.R*(1+.0043*(x-20)),"#d93c3c","Metall (mis)"]],m:v=>v.T,out:v=>"t = "+v.T+" °C: elektrolit R ≈ "+f2(v.R*Math.exp(-.02*(v.T-20)),1)+" Ω, mis R = "+f2(v.R*(1+.0043*(v.T-20)),1)+" Ω. Elektrolitda ionlar ko‘payadi va tezlashadi — qarshilik kamayadi."}',
             p=[("R", "R₂₀ (Ω)", 5, 15, 1, 10), ("T", "Harorat t (°C)", 0, 100, 5, 20)]),
        dict(n="Suvning elektrolizi", k="vanna", run=1, Tmax=60, o='{gaz:1,ion:"H⁺",an:"SO₄²⁻",col:"#e8f1ff"}',
             d="ozgina sulfat kislota qo'shilgan suv. Katodda vodorod, anodda kislorod pufakchalari ajraladi; hajmlar nisbati 2 : 1.",
             p=[("I", "Tok kuchi I (A)", 0.5, 5, 0.5, 2)]),
    ],
    V=[
        ["Suv va tuz eritmasi", "Distillangan suvga tushirilgan elektrodlar zanjirida lampa yonmaydi. Ozgina osh tuzi solsak, lampa yonadi: eritmada erkin ionlar paydo bo'ldi.", 0, {"c": [1, 5]}],
        ["Dissotsiatsiya", "Qutbli suv molekulalari ionlar orasidagi tortishishni sakson bir marta susaytiradi. Issiqlik harakati molekulalarni musbat va manfiy ionlarga ajratadi. Harorat oshsa, ionlar ko'payadi.", 0, {"T": [0, 100]}],
        ["Ionlar harakati", "Elektr maydonida kationlar katodga, anionlar anodga siljiydi. Tok o'tishi modda ko'chishi bilan birga boradi.", 1, {"I": [1, 4]}],
        ["Qarshilik va harorat", "Metall qizdirilsa qarshiligi ortadi, elektrolit qizdirilsa esa kamayadi: ionlar soni ham, ularning tezligi ham ortadi.", 2, {"T": [0, 100]}],
        ["Suvning elektrolizi", "Katodda vodorod, anodda kislorod ajraladi. Vodorod hajmi kislorod hajmidan ikki marta ko'p, chunki suv molekulasida ikki vodorod atomi bor.", 3, {"I": [1, 5]}],
    ],
    vr=dict(t="Suvning elektrolizi", a="vanna", gaz=1, race="Vodorod hajmi",
            d="Laboratoriya stolida kislota qo'shilgan suvli elektroliz vannasi. Tok kuchi I va vaqt t ni tanlang: katodda ajralgan vodorod hajmi V(H₂) = It·22,4 l/(2F). <b>Vazifa:</b> vodorod hajmini 🎯 nishon qiymatiga keltiring — har bir urish +1 ⭐!",
            p=[("I", "⚡ Tok kuchi I", "A", 1, 5, 1, 2), ("t", "⏱ Vaqt t", "min", 1, 10, 1, 5)],
            f="H*y*60/(2*96485)*22400", r=("V(H₂)", "ml", 1), fs="V(H₂) = It·22,4/(2F)",
            note="⚪ pufakchalar — ajralayotgan gazlar; 🌡 qizil ustun — vodorod hajmi. F = 96 485 C/mol."),
    Q=[
        ["Elektrolit — bu…", ["Eritmasi yoki suyuqlanmasi ionlar hisobiga tok o'tkazadigan modda", "Har qanday suyuqlik", "Faqat suyuq metall"], "Tuzlar, kislotalar, ishqorlar eritmalari."],
        ["Elektrolitlarda tokni kimlar tashiydi?", ["Musbat va manfiy ionlar", "Faqat elektronlar", "Faqat protonlar"], "Ionli o'tkazuvchanlik."],
        ["Elektrolitik dissotsiatsiya — bu…", ["Molekulalarning erituvchi ta'sirida ionlarga ajralishi", "Ionlarning qayta birikishi", "Elektrodlarda modda ajralishi"], "Masalan NaCl → Na⁺ + Cl⁻."],
        ["Suvning dielektrik singdiruvchanligi taxminan…", ["81", "1", "8"], "Shu sabab ionlar orasidagi tortishish 81 marta susayadi."],
        ["Kationlar qaysi elektrodga boradi?", ["Katodga (−)", "Anodga (+)", "Hech qaysiga"], "Musbat ionlar manfiy elektrodga tortiladi."],
        ["Harorat oshsa, elektrolit qarshiligi…", ["kamayadi", "ortadi", "o'zgarmaydi"], "Ionlar soni ortadi, qovushqoqlik kamayadi."],
        ["Harorat oshsa, metall qarshiligi…", ["ortadi", "kamayadi", "o'zgarmaydi"], "Panjara tebranishlari kuchayadi."],
        ["Distillangan suv tokni yomon o'tkazadi, chunki…", ["Unda erkin ionlar juda kam", "Unda elektronlar ko'p", "Suv metall emas"], "Tuz qo'shilsa ionlar paydo bo'ladi."],
        ["Elektrolitda tok o'tganda nima sodir bo'ladi?", ["Modda ko'chadi va elektrodlarda ajraladi", "Hech narsa o'zgarmaydi", "Faqat yorug'lik chiqadi"], "Elektroliz."],
        ["Suv elektrolizida V(H₂) : V(O₂) = ?", ["2 : 1", "1 : 2", "1 : 1"], "H₂O da ikkita vodorod atomi bor."],
        ["Katodda qanday jarayon boradi?", ["Qaytarilish (ion elektron oladi)", "Oksidlanish", "Dissotsiatsiya"], "Cu²⁺ + 2e⁻ → Cu."],
        ["Elektrolitik dissotsiatsiya nazariyasi muallifi?", ["Arrenius", "Om", "Amper"], "1887-yil, Nobel mukofoti 1903."],
        ["Faradey doimiysi F ≈ ?", ["96 485 C/mol", "1,6·10⁻¹⁹ C", "6·10²³ mol⁻¹"], "F = e·N_A."],
        ["Qaysi biri elektrolit emas?", ["Shakar eritmasi", "Osh tuzi eritmasi", "Sulfat kislota eritmasi"], "Shakar ionlarga ajralmaydi."],
    ],
    g=dict(
        tf=[("Distillangan suv yaxshi o'tkazgich.", 0), ("Elektrolitlarda tokni ionlar tashiydi.", 1), ("Elektrolit qizdirilsa, qarshiligi ortadi.", 0),
            ("Anionlar anodga boradi.", 1), ("Suv elektrolizida kislorod hajmi vodoroddan ko'p.", 0)],
        pairsH="Moddani uning eritmasidagi ionlar bilan juftlang",
        pairs=[["NaCl", "Na⁺ va Cl⁻"], ["CuSO₄", "Cu²⁺ va SO₄²⁻"], ["H₂SO₄", "H⁺ va SO₄²⁻"], ["KOH", "K⁺ va OH⁻"], ["AgNO₃", "Ag⁺ va NO₃⁻"]],
        calc=[("I = 2 A, t = 50 s. q (C) = ?", 100), ("k = 0,33 mg/C, q = 300 C. m (mg) = ?", 99), ("U = 12 V, R = 4 Ω (elektrolit). I (A) = ?", 3),
              ("V(H₂) = 10 ml. V(O₂) (ml) = ?", 5), ("q = 96 485 C, n = 2. Ajralgan modda miqdori (mol) = ?", 0.5)],
        ordH="Suv elektrolizi tajribasi bosqichlarini tartiblang",
        ord=["Idishga suv quyib, ozgina sulfat kislota qo'shish", "Elektrodlarni tushirib, ustiga gaz yig'uvchi probirkalarni to'ntarish", "Zanjirni tok manbaiga ulash",
             "Elektrodlarda pufakchalar ajralishini kuzatish", "Probirkalardagi gazlar hajmini taqqoslash (2 : 1)"],
        memH="Atama va uning ma'nosini toping",
        mem=[["Kation", "Musbat ion"], ["Anion", "Manfiy ion"], ["Katod", "Manfiy elektrod"], ["Anod", "Musbat elektrod"], ["Rekombinatsiya", "Ionlarning qayta birikishi"]],
        words=[["ION", "Zaryadlangan atom yoki molekula"], ["KATOD", "Kationlar boradigan elektrod"], ["ELEKTROLIT", "Ionli o'tkazgich modda"], ["ANOD", "Musbat elektrod"], ["ARRENIUS", "Dissotsiatsiya nazariyasi muallifi"]],
        mil=[["Elektrolitda tok tashuvchilar:", ["Ionlar", "Elektronlar", "Kovaklar"]], ["Kation boradi:", ["Katodga", "Anodga", "Hech qayerga"]],
             ["Qizdirilganda elektrolit R:", ["Kamayadi", "Ortadi", "O'zgarmaydi"]], ["V(H₂) : V(O₂) =", ["2 : 1", "1 : 2", "1 : 1"]], ["Suvning ε ≈", ["81", "1", "2"]]],
    ),
    LB=dict(f=["m = kIt — elektrolizda ajralgan massa", "I = q₀n S(v₊ + v₋) — elektrolitdagi tok", "R ≈ R₂₀e^(−0,02(t−20)) — elektrolit qarshiligi", "V(H₂) = It·22,4 l/(2F)", "F = eN_A ≈ 96 485 C/mol"],
            u=["I — tok kuchi, A", "q — zaryad, C", "m — massa, kg (mg)", "k — elektrokimyoviy ekvivalent, kg/C", "F — Faradey doimiysi, C/mol"],
            l=["Elektrolit — ionli o'tkazgich modda", "Dissotsiatsiya — molekulaning ionlarga ajralishi", "Rekombinatsiya — ionlarning qayta birikishi", "Kation / anion — musbat / manfiy ion", "Elektroliz — tok bilan moddalarni ajratish"],
            o=["Hamfri Devi (1807) — elektroliz bilan K va Na olgan", "Maykl Faradey (1833) — elektroliz qonunlari", "Svante Arrenius (1887) — dissotsiatsiya nazariyasi", "Vilgelm Ostvald — suyultirish qonuni"]),
)

# ---------------------------------------------------------------- §47
CU, AG, AL, NI, ZN = 0.329, 1.118, 0.0933, 0.304, 0.339
T[47] = dict(
    t="Faradeyning birinchi va ikkinchi qonuni", em="⚗️", icons=["⚗️", "⚡", "⚖️"],
    S=[
        ["Dars rejasi (45 daqiqa)", plan("Faradeyning birinchi va ikkinchi qonuni", IX,
            "elektrolizda ajralgan modda massasining o'tgan zaryadga bog'liqligini (I qonun) va elektrokimyoviy ekvivalentning kimyoviy ekvivalentga bog'liqligini (II qonun) o'rganish; birlashgan Faradey qonuni bilan masalalar yechish; elementar zaryadni elektrolizdan aniqlash.",
            "«Qancha vaqtda 1 g kumush qoplash mumkin?» — zargarlik buyumlari misolida.",
            "Faradeyning I qonuni m = kq, elektrokimyoviy ekvivalent, Faradeyning II qonuni k = M/(nF), Faradey doimiysi, birlashgan qonun.",
            "ketma-ket ulangan vannalar simulyatsiyasi, m(t) va m(q) grafiklari.")],
        ["Faradeyning I qonuni", ul(
            "Elektrolizda elektrodda ajralgan modda massasi elektrolitdan o'tgan zaryadga to'g'ri proporsional:") + f("m = k·q = k·I·t") + ul(
            "<b>k</b> — moddaning <b>elektrokimyoviy ekvivalenti</b>: 1 C zaryad o'tganda ajralgan massa. Birligi kg/C (amalda mg/C).",
            "Mis: k = 0,329 mg/C; kumush: 1,118 mg/C; alyuminiy: 0,093 mg/C; vodorod: 0,0104 mg/C.",
            "Agar tok o'zgaruvchan bo'lsa, q — I(t) grafigi ostidagi yuza.")],
        ["Qonunning molekulyar ma'nosi", ul(
            "Har bir ion zaryadi q₀ = n·e (n — ion valentligi). N ta ion katodga yetsa, q = N·n·e zaryad o'tadi.",
            "Ajralgan massa m = N·m₀ = N·M/N_A. Bularni birlashtirsak:") + f("m = (M / (n·e·N_A))·q") + ul(
            "Demak k = M/(n·e·N_A) — modda turiga (M, n) bog'liq, tok va vaqtga bog'liq emas.")],
        ["Faradeyning II qonuni", ul(
            "Moddaning elektrokimyoviy ekvivalenti uning kimyoviy ekvivalenti M/n ga proporsional:") + f("k = (1/F)·M/n", "F = e·N_A ≈ 96 485 C/mol") + ul(
            "<b>F</b> — Faradey doimiysi: istalgan moddaning 1 mol ekvivalentini ajratish uchun zarur zaryad.",
            "Ketma-ket ulangan vannalarda (bir xil q) ajralgan massalar kimyoviy ekvivalentlarga proporsional: m₁ : m₂ = (M₁/n₁) : (M₂/n₂).")],
        ["Birlashgan Faradey qonuni", f("m = (1/F)·(M/n)·I·t") + ul(
            "M — molyar massa (kg/mol), n — valentlik, I — tok kuchi, t — vaqt.",
            "Elektroliz yordamida elementar zaryadni aniqlash mumkin: e = F/N_A ≈ 1,6·10⁻¹⁹ C — bu zaryadning diskretligiga birinchi dalillardan biri.",
            "Elektrolizda tok kuchini aniq o'lchash mumkin edi: 1948-yilgacha amper kumush voltametri orqali aniqlangan (1 A tok 1 s da 1,118 mg kumush ajratadi).")],
        ["Masala: Faradey qonunlari", ul(
            "<b>1.</b> Kumush nitrat eritmasidan 0,5 A tok 1 soat o'tdi. Qancha kumush ajraladi?",
            "m = kIt = 1,118·0,5·3600 ≈ 2012 mg ≈ 2,0 g.",
            "<b>2.</b> Alyuminiy uchun k ni hisoblang (M = 0,027 kg/mol, n = 3).",
            "k = M/(nF) = 0,027/(3·96 485) ≈ 9,3·10⁻⁸ kg/C = 0,093 mg/C.",
            "<b>3.</b> Ketma-ket ulangan CuSO₄ va AgNO₃ vannalarida 6,4 g mis ajraldi. Kumush-chi?",
            "m(Ag)/m(Cu) = (108/1)/(64/2) = 3,375 ⇒ m(Ag) = 21,6 g.")],
        ["Laboratoriyada: elektrokimyoviy ekvivalentni aniqlash", ul(
            "Katodni tozalab, analitik tarozida tortamiz (m₁).", "Zanjirni ulab, tok kuchini reostat bilan o'zgarmas ushlab turamiz; vaqtni sekundomer bilan o'lchaymiz.",
            "Katodni quritib qayta tortamiz (m₂): m = m₂ − m₁.", "k = m/(It) ni hisoblab, jadvaldagi qiymat bilan taqqoslaymiz; nisbiy xatolikni topamiz.")],
        ["Tarixiy ma'lumot", ul(
            "<b>Maykl Faradey</b> (1791–1867) — 1833–1834-yillarda elektroliz qonunlarini tajribada kashf etgan; «elektroliz», «elektrod», «ion» atamalari uning asarlarida paydo bo'lgan.",
            "1874-yilda <b>J. Stoni</b> Faradey qonunlaridan «elektr atomi» — elementar zaryad qiymatini baholagan.",
            "1897-yilda <b>J. J. Tomson</b> elektronni kashf etdi; elektron zaryadini 1909-yilda <b>R. Milliken</b> aniq o'lchagan.")],
        ["Asosiy formulalar", f("m = k·I·t", "k = M/(n·F)", "F = e·N_A ≈ 96 485 C/mol", "m = M·I·t/(n·F)", "m₁ : m₂ = (M₁/n₁) : (M₂/n₂)")],
        ["Nazorat savollari", ul(
            "1. Faradeyning I qonunini ta'riflang.", "2. Elektrokimyoviy ekvivalent nima? Birligi?", "3. Faradeyning II qonuni nimani ifodalaydi?",
            "4. Faradey doimiysi qanday fizik ma'noga ega?", "5. Birlashgan Faradey qonunini yozing.", "6. Elektrolizdan elementar zaryadni qanday topish mumkin?")],
        ["Xulosa", ul("Ajralgan massa zaryadga proporsional (I qonun).", "Elektrokimyoviy ekvivalent kimyoviy ekvivalentga proporsional (II qonun).",
                     "Faradey qonunlari zaryadning diskret (e karrali) ekanligini ko'rsatadi.")],
        ["O'qituvchi uchun metodik tavsiyalar", teach(
            "mis kuporosi eritmasi, mis elektrodlar, ampermetr, reostat, sekundomer, elektron tarozi (0,01 g).",
            "katod massasini tajribadan oldin va keyin tortish; ikki vannani ketma-ket ulab, massalar nisbatini topish.",
            "simulyatsiyada vaqt tezlashtirilganini eslating; o'quvchilar m(t) grafikdan k ni og'ma (tangens) sifatida topsin.")],
    ],
    sims=[
        dict(n="Faradeyning I qonuni", k="vanna", run=1, Tmax=60, o='{ion:"Cu²⁺",an:"SO₄²⁻",col:"#b87333",k:.329}',
             d="CuSO₄ eritmasi elektrolizi. Tok kuchini tanlang va «Boshlash» ni bosing: ajralgan mis massasi m = kIt (vaqt: 1 s → 1 min).", p=[("I", "Tok kuchi I (A)", 0.5, 5, 0.5, 2)]),
        dict(n="Faradeyning II qonuni", k="seriya", o='{L:[["Ag",108,1,"#c0c6cc"],["Cu",63.5,2,"#b87333"],["Al",27,3,"#9aa3ab"]]}',
             d="uchta vanna ketma-ket ulangan — ulardan bir xil zaryad o'tadi. Ajralgan massalar kimyoviy ekvivalent M/n ga proporsional.",
             p=[("I", "Tok kuchi I (A)", 0.5, 5, 0.5, 1), ("t", "Vaqt t (min)", 5, 120, 5, 30)]),
        dict(n="m(t) grafigi", k="grafik", d="o'zgarmas tokda ajralgan massa vaqtga chiziqli bog'liq. Grafik og'masi kI ga teng.",
             o='{x:["t, min",0,60],y:["m, g",0,6],L:[[(x,v)=>.329e-3*v.I*x*60,"#b87333","Mis (k = 0,329 mg/C)"],[(x,v)=>1.118e-3*v.I*x*60,"#9aa3ab","Kumush (k = 1,118 mg/C)"]],m:v=>v.t,out:v=>"t = "+v.t+" min: m(Cu) = "+f2(.329e-3*v.I*v.t*60,2)+" g, m(Ag) = "+f2(1.118e-3*v.I*v.t*60,2)+" g. Grafik — to‘g‘ri chiziq: m ∝ t."}',
             p=[("I", "Tok kuchi I (A)", 0.5, 3, 0.5, 1.5), ("t", "Vaqt t (min)", 0, 60, 5, 30)]),
        dict(n="m(q): turli moddalar", k="grafik", d="bir xil zaryad o'tganda turli moddalardan qancha ajraladi? Og'malar — elektrokimyoviy ekvivalentlar.",
             o='{x:["q, kC",0,20],y:["m, g",0,25],L:[[(x,v)=>1.118*x,"#9aa3ab","Ag"],[(x,v)=>.339*x,"#16a34a","Zn"],[(x,v)=>.329*x,"#b87333","Cu"],[(x,v)=>.0933*x,"#0b78d1","Al"]],m:v=>v.q,out:v=>"q = "+v.q+" kC: Ag — "+f2(1.118*v.q,2)+" g, Zn — "+f2(.339*v.q,2)+" g, Cu — "+f2(.329*v.q,2)+" g, Al — "+f2(.0933*v.q,2)+" g. k = M/(nF)."}',
             p=[("q", "Zaryad q (kC)", 0, 20, 1, 10)]),
    ],
    V=[
        ["Massa va zaryad", "Mis kuporosi eritmasidan tok o'tganda katodda mis o'tiradi. Tok kuchi yoki vaqt ikki marta oshsa, ajralgan massa ham ikki marta ortadi: m teng k I t.", 0, {"I": [1, 4]}],
        ["Elektrokimyoviy ekvivalent", "k — bir kulon zaryad o'tganda ajralgan massa. U moddaning molyar massasi va valentligiga bog'liq, tok va vaqtga bog'liq emas.", 2, {"t": [0, 60]}],
        ["Ketma-ket vannalar", "Uch vanna ketma-ket ulansa, ulardan bir xil zaryad o'tadi. Kumush eng ko'p, alyuminiy eng kam ajraladi: massalar M bo'linib n ga proporsional.", 1, {"t": [5, 120]}],
        ["Turli moddalar", "Bir xil zaryadda turli moddalar massasi turlicha: grafik og'malari elektrokimyoviy ekvivalentlarni ko'rsatadi.", 3, {"q": [0, 20]}],
        ["Faradey doimiysi", "Istalgan moddaning bir mol ekvivalentini ajratish uchun to'qson olti ming to'rt yuz sakson besh kulon zaryad kerak. Bu Faradey doimiysi.", 1, {"I": [1, 5]}],
    ],
    vr=dict(t="Faradeyning I qonuni (mis qoplash)", a="vanna", race="Mis massasi",
            d="Stolda CuSO₄ eritmali elektroliz vannasi. Tok kuchi I va vaqt t ni tanlang: katodda ajralgan mis massasi m = kIt (k = 0,329 mg/C). <b>Vazifa:</b> mis massasini 🎯 nishon qiymatiga keltiring — har bir urish +1 ⭐!",
            p=[("I", "⚡ Tok kuchi I", "A", 1, 5, 1, 2), ("t", "⏱ Vaqt t", "min", 1, 10, 1, 5)],
            f="0.329*H*y*60", r=("m", "mg", 0), fs="m = kIt",
            note="🟤 katod qalinlashadi — mis o'tiradi; 🌡 qizil ustun — ajralgan massa. m = 0,329·I·60·t (mg)."),
    Q=[
        ["Faradeyning I qonuni?", ["m = kIt", "m = k/(It)", "m = kI/t"], "Massa zaryadga proporsional."],
        ["Elektrokimyoviy ekvivalent birligi?", ["kg/C", "C/kg", "kg·C"], "Amalda mg/C."],
        ["Faradeyning II qonuni?", ["k = M/(nF)", "k = nF/M", "k = MF/n"], "k kimyoviy ekvivalentga proporsional."],
        ["Faradey doimiysi?", ["F = eN_A ≈ 96 485 C/mol", "F = e/N_A", "F = 8,31 J/(mol·K)"], "1 mol ekvivalent uchun zaryad."],
        ["Tok 2 marta, vaqt 3 marta oshsa, massa…", ["6 marta ortadi", "5 marta ortadi", "1,5 marta ortadi"], "m ∝ It."],
        ["k(Cu) = 0,33 mg/C, q = 1000 C. m = ?", ["330 mg", "33 mg", "3,3 g"], "m = kq."],
        ["Ketma-ket ulangan vannalardan…", ["bir xil zaryad o'tadi", "bir xil massa ajraladi", "har xil tok o'tadi"], "Tarmoqsiz zanjir."],
        ["Kumush (M=108, n=1) va mis (M=64, n=2) uchun m(Ag)/m(Cu) = ?", ["3,375", "1,69", "0,3"], "(108/1)/(64/2)."],
        ["Ion valentligi oshsa (M o'zgarmas), k…", ["kamayadi", "ortadi", "o'zgarmaydi"], "k = M/(nF)."],
        ["Faradey qonunlari nimani tasdiqlaydi?", ["Zaryadning diskretligini", "Energiya saqlanishini", "Om qonunini"], "Har bir ion e karrali zaryad tashiydi."],
        ["m = M·I·t/(n·F) — bu…", ["birlashgan Faradey qonuni", "Om qonuni", "Joul–Lens qonuni"], "I va II qonunlar birlashmasi."],
        ["1 A tok 1 s da qancha kumush ajratadi?", ["1,118 mg", "0,329 mg", "96 485 mg"], "Kumushning k qiymati."],
        ["Elektroliz qonunlarini kim kashf etgan?", ["Faradey", "Arrenius", "Kulon"], "1833–1834-yillar."],
    ],
    g=dict(
        tf=[("Ajralgan massa tok kuchiga to'g'ri proporsional.", 1), ("Elektrokimyoviy ekvivalent tok kuchiga bog'liq.", 0), ("F = e·N_A.", 1),
            ("Ketma-ket ulangan vannalarda bir xil massa ajraladi.", 0), ("Valentlik katta bo'lsa, k kichik bo'ladi.", 1)],
        pairsH="Moddani uning elektrokimyoviy ekvivalenti bilan juftlang",
        pairs=[["Kumush (Ag⁺)", "1,118 mg/C"], ["Mis (Cu²⁺)", "0,329 mg/C"], ["Rux (Zn²⁺)", "0,339 mg/C"], ["Alyuminiy (Al³⁺)", "0,093 mg/C"], ["Vodorod (H⁺)", "0,0104 mg/C"]],
        calc=[("k = 0,33 mg/C, I = 2 A, t = 100 s. m (mg) = ?", 66), ("m = 110 mg, q = 100 C. k (mg/C) = ?", 1.1), ("I = 5 A, t = 1 min. q (C) = ?", 300),
              ("q = 2F. Ikki valentli modda necha mol ajraladi?", 1), ("k = 0,5 mg/C, m = 100 mg, I = 2 A. t (s) = ?", 100)],
        ordH="Elektrokimyoviy ekvivalentni aniqlash bosqichlarini tartiblang",
        ord=["Katodni tozalab, tarozida tortish (m₁)", "Zanjirni yig'ib, tok kuchini o'zgarmas ushlash", "Tok o'tish vaqtini sekundomer bilan o'lchash",
             "Katodni quritib qayta tortish (m₂)", "k = (m₂ − m₁)/(It) ni hisoblash"],
        memH="Kattalik va uning birligini toping",
        mem=[["Elektrokimyoviy ekvivalent", "kg/C"], ["Faradey doimiysi", "C/mol"], ["Molyar massa", "kg/mol"], ["Zaryad", "C"], ["Tok kuchi", "A"]],
        words=[["FARADEY", "Elektroliz qonunlari muallifi"], ["KATOD", "Modda ajraladigan manfiy elektrod"], ["VALENTLIK", "Ion zaryadi e ning necha karrasi"], ["KUMUSH", "Ag elementi"], ["EKVIVALENT", "M/n kattalik — kimyoviy …"]],
        mil=[["m = ?", ["kIt", "kI/t", "k/(It)"]], ["k = ?", ["M/(nF)", "nF/M", "MnF"]], ["F ≈ ?", ["96 485 C/mol", "1,6·10⁻¹⁹ C", "6·10²³"]],
             ["Ketma-ket vannalarda bir xil:", ["Zaryad", "Massa", "Kuchlanish"]], ["k(Ag) ≈", ["1,118 mg/C", "0,329 mg/C", "0,093 mg/C"]]],
    ),
    LB=dict(f=["m = kIt — Faradeyning I qonuni", "k = M/(nF) — Faradeyning II qonuni", "m = MIt/(nF) — birlashgan qonun", "F = eN_A ≈ 96 485 C/mol", "e = F/N_A ≈ 1,6·10⁻¹⁹ C"],
            u=["m — massa, kg", "k — elektrokimyoviy ekvivalent, kg/C", "M — molyar massa, kg/mol", "n — valentlik (birliksiz)", "F — Faradey doimiysi, C/mol"],
            l=["Elektrokimyoviy ekvivalent — 1 C zaryadda ajralgan massa", "Kimyoviy ekvivalent — M/n", "Faradey doimiysi — 1 mol ekvivalent uchun zaryad", "Voltametr (kulonometr) — zaryadni elektroliz bilan o'lchovchi asbob"],
            o=["Maykl Faradey (1833–1834) — elektroliz qonunlari", "Jorj Stoni (1874) — «elektron» atamasi, e ni baholagan", "Jozef Jon Tomson (1897) — elektron kashfiyoti", "Robert Milliken (1909) — e ni aniq o'lchagan"]),
)

# ---------------------------------------------------------------- §48
T[48] = dict(
    t="Elektrolizdan turmushda va texnikada foydalanish", em="🏭", icons=["🏭", "💍", "🔋"],
    S=[
        ["Dars rejasi (45 daqiqa)", plan("Elektrolizdan turmushda va texnikada foydalanish", IX,
            "elektrolizning texnikadagi asosiy qo'llanishlari — galvanostegiya, galvanoplastika, metallarni rafinatsiyalash, alyuminiy va vodorod olish, akkumulyatorlar bilan tanishish; qoplama qalinligi va energiya sarfini hisoblash.",
            "Xromlangan kran, zarhal uzuk, alyuminiy idish — «Ular qanday tayyorlangan?»",
            "galvanostegiya (nikellash, xromlash, oltin suvi berish), galvanoplastika, rafinatsiya, elektrometallurgiya, xlor-ishqor ishlab chiqarish, akkumulyator, korroziyadan himoya.",
            "nikellash va rafinatsiya simulyatsiyalari, energiya sarfi grafiklari.")],
        ["Galvanostegiya", ul(
            "<b>Galvanostegiya</b> — buyum sirtini elektroliz yordamida boshqa metallning yupqa qatlami bilan qoplash.",
            "Buyum katod qilib olinadi; anod — qoplanadigan metall; elektrolit — shu metall tuzining eritmasi.",
            "Nikellash, xromlash — korroziyadan himoya va chiroyli ko'rinish; ruxlash — temir tunuka; oltin va kumush suvi — zargarlik buyumlari.",
            "Qoplama qalinligi:") + f("d = m/(ρ·S) = k·I·t/(ρ·S)")],
        ["Galvanoplastika", ul(
            "<b>Galvanoplastika</b> — elektroliz yordamida buyumning aniq metall nusxasini olish (B. S. Yakobi, 1838).",
            "Buyumdan mum yoki gipsdan qolip olinadi, sirti grafit bilan o'tkazuvchan qilinadi va katod sifatida misli vannaga tushiriladi.",
            "Qolipda qalin mis qatlami o'sadi — u ajratib olinadi: medallar, haykalchalar, bosmaxona klishelari, audioplastinka matritsalari shu usulda tayyorlangan.")],
        ["Metallarni tozalash (rafinatsiya)", ul(
            "Xom (aralashmali) mis anod, toza mis yupqa plastinka katod qilib olinadi; elektrolit — CuSO₄ eritmasi.",
            "Anodda mis eriydi (Cu → Cu²⁺ + 2e⁻), katodda faqat toza mis o'tiradi; kumush, oltin kabi qimmatbaho aralashmalar «anod shlami» bo'lib cho'kadi.",
            "Shu usulda 99,95 % gacha toza mis olinadi — elektrotexnika uchun zarur, chunki aralashmalar qarshilikni oshiradi.")],
        ["Elektrometallurgiya", ul(
            "<b>Alyuminiy</b> — suyuqlantirilgan kriolit (Na₃AlF₆) dagi glinozem (Al₂O₃) elektrolizi bilan olinadi (Xoll–Eru usuli, 1886), harorat ~950 °C.",
            "1 t alyuminiy uchun ~13–15 MW·soat elektr energiyasi sarflanadi — shuning uchun zavodlar arzon energiya (GES) yonida quriladi.",
            "Natriy, kaliy, magniy, kalsiy ham suyuqlanmalar elektrolizida olinadi.",
            "Energiya sarfi:") + f("W = U·I·t = U·q = U·m/k")],
        ["Kimyo sanoati va energetika", ul(
            "Osh tuzi eritmasi elektrolizi: xlor, vodorod va o'yuvchi natriy (NaOH) olinadi.",
            "Suv elektrolizi — «yashil vodorod»: quyosh va shamol energiyasi vodorod ko'rinishida saqlanadi.",
            "<b>Akkumulyatorlar</b>: zaryadlashda elektroliz, razryadlashda — teskari kimyoviy reaksiya. Qo'rg'oshin-kislotali (avtomobil), litiy-ionli (telefon, elektromobil).",
            "Elektrokimyoviy himoya: quvurlar va kemalar korpusi tok manbaining manfiy qutbiga ulanadi — korroziya to'xtaydi.")],
        ["Masala: qoplama qalinligi", ul(
            "<b>Masala.</b> Yuzi 100 sm² buyum nikellanmoqda. Tok 2 A, vaqt 1 soat. Qoplama qalinligi? (k = 0,304 mg/C, ρ = 8,9 g/sm³)",
            "m = kIt = 0,304·2·3600 ≈ 2189 mg ≈ 2,19 g.",
            "d = m/(ρS) = 2,19/(8,9·100) ≈ 2,46·10⁻³ sm ≈ 25 μm.",
            "<b>Masala 2.</b> 1 kg alyuminiy olish uchun qancha energiya kerak? (U = 5 V, k = 0,093 mg/C)",
            "q = m/k = 1/(9,3·10⁻⁸) ≈ 1,08·10⁷ C; W = Uq ≈ 5,4·10⁷ J ≈ 15 kW·soat.")],
        ["Turmushda va texnikada", ul(
            "🚿 Xromlangan kran va velosiped qismlari — chiroyli va zanglamaydi.", "💍 Zargarlik buyumlariga oltin va rodiy suvi beriladi.",
            "🥫 Konserva bankalari qalaylangan, tom tunukasi ruxlangan.", "📱 Telefon akkumulyatorini zaryadlash — elektrokimyoviy jarayon.",
            "🔌 Elektr simlari uchun elektrolitik toza mis ishlatiladi.")],
        ["Tarixiy ma'lumot", ul(
            "<b>Boris Yakobi</b> (1838, Sankt-Peterburg) — galvanoplastikani ixtiro qilgan; Isaakiy sobori haykallari shu usulda tayyorlangan.",
            "<b>Charlz Xoll</b> (AQSh) va <b>Pol Eru</b> (Fransiya) — 1886-yilda bir-biridan mustaqil ravishda alyuminiyni elektroliz bilan arzon olish usulini topgan.",
            "XIX asr o'rtalarigacha alyuminiy oltindan qimmat bo'lgan.",
            "<b>Gaston Plante</b> (1859) — qo'rg'oshin-kislotali akkumulyator ixtirochisi.")],
        ["Asosiy formulalar", f("m = k·I·t", "d = k·I·t/(ρ·S)", "W = U·I·t = U·m/k", "k = M/(n·F)")],
        ["Nazorat savollari", ul(
            "1. Galvanostegiya va galvanoplastikaning farqi nimada?", "2. Misni rafinatsiyalashda anod va katod nimadan iborat?",
            "3. Nega alyuminiy zavodlari GES yaqinida quriladi?", "4. Qoplama qalinligi qanday hisoblanadi?",
            "5. Akkumulyator zaryadlanganda qanday jarayon boradi?", "6. Elektrokimyoviy himoya qanday ishlaydi?")],
        ["O'qituvchi uchun metodik tavsiyalar", teach(
            "mis kuporosi eritmasi, mis plastinka, temir mix yoki kalit (katod), tok manbai, ampermetr, mum qolip, grafit kukuni.",
            "kalitni mis bilan qoplash (5–10 daqiqa); kollektsiya: xromlangan, ruxlangan, qalaylangan buyumlar.",
            "o'quvchilar guruhlarda bitta texnologiya bo'yicha 1 daqiqalik taqdimot tayyorlasin (STEAM yondashuv).")],
    ],
    sims=[
        dict(n="Nikellash (galvanostegiya)", k="vanna", run=1, Tmax=60, o='{ion:"Ni²⁺",an:"SO₄²⁻",col:"#a8b5bd",k:.304,yuza:50,rho:8.9}',
             d="yuzi 50 sm² buyum (katod) nikel sulfat eritmasida nikellanmoqda. Ajralgan massa va qoplama qalinligi d = m/(ρS) ni kuzating (vaqt: 1 s → 1 min).", p=[("I", "Tok kuchi I (A)", 0.5, 5, 0.5, 1)]),
        dict(n="Misni rafinatsiyalash", k="vanna", run=1, Tmax=60, o='{ion:"Cu²⁺",an:"SO₄²⁻",col:"#d4793a",k:.329,raf:1}',
             d="xom mis anodda eriydi, toza mis katodda o'tiradi. Anod yupqalashib, katod qalinlashadi.", p=[("I", "Tok kuchi I (A)", 1, 5, 0.5, 3)]),
        dict(n="Qoplama qalinligi va vaqt", k="grafik", d="turli metallar bilan qoplash: qalinlik vaqtga chiziqli o'sadi. Tok zichligi j = I/S.",
             o='{x:["t, min",0,120],y:["d, μm",0,60],L:[[(x,v)=>.304e-3*v.j*x*60/8.9*1e4*1e-2,"#a8b5bd","Nikel"],[(x,v)=>.18e-3*v.j*x*60/7.2*1e4*1e-2,"#5b8db8","Xrom"],[(x,v)=>.329e-3*v.j*x*60/8.9*1e4*1e-2,"#b87333","Mis"]],m:v=>v.t,out:v=>"j = "+fm(v.j)+" A/dm², t = "+v.t+" min: nikel — "+f2(.304e-3*v.j*v.t*60/8.9*100,1)+" μm, xrom — "+f2(.18e-3*v.j*v.t*60/7.2*100,1)+" μm, mis — "+f2(.329e-3*v.j*v.t*60/8.9*100,1)+" μm."}',
             p=[("j", "Tok zichligi j (A/dm²)", 0.5, 5, 0.5, 2), ("t", "Vaqt t (min)", 0, 120, 10, 60)]),
        dict(n="Alyuminiy olishda energiya sarfi", k="grafik", d="elektroliz vannasidagi kuchlanish U ga qarab 1 t alyuminiy uchun energiya W = U·m/k. Haqiqiy vannada U ≈ 4–5 V.",
             o='{x:["m, t",0,10],y:["W, MW·soat",0,200],L:[[(x,v)=>v.U*x*1000/9.33e-8/3.6e9,"#0b78d1","W = Um/k"]],m:v=>v.m,out:v=>"U = "+fm(v.U)+" V, m = "+v.m+" t: W = "+f2(v.U*v.m*1000/9.33e-8/3.6e9,1)+" MW·soat. Bir oilaning yillik iste’moli ~2 MW·soat!"}',
             p=[("U", "Kuchlanish U (V)", 3, 7, 0.5, 4.5), ("m", "Alyuminiy massasi m (t)", 1, 10, 1, 1)]),
    ],
    V=[
        ["Nikellash", "Buyum katodga, nikel plastinka anodga ulanadi. Nikel ionlari buyum sirtiga o'tirib, yupqa yaltiroq qatlam hosil qiladi. Qalinlik d teng m bo'linib rho S.", 0, {"I": [1, 4]}],
        ["Rafinatsiya", "Xom mis anodda eriydi, katodda esa faqat toza mis o'tiradi. Qimmatbaho aralashmalar idish tubiga shlam bo'lib cho'kadi.", 1, {"I": [2, 5]}],
        ["Qoplama qalinligi", "Tok zichligi va vaqt oshgani sari qoplama qalinlashadi. Odatda bir necha o'n mikrometr yetarli.", 2, {"t": [0, 120]}],
        ["Alyuminiy", "Alyuminiy suyuqlantirilgan kriolitdagi glinozem elektrolizi bilan olinadi. Bir tonna metall uchun o'n besh megavatt soatga yaqin energiya kerak.", 3, {"m": [1, 10]}],
        ["Akkumulyator", "Akkumulyatorni zaryadlash — elektroliz, razryadlash — teskari reaksiya. Telefon va elektromobil batareyalari shu tamoyilda ishlaydi.", 0, {"I": [0.5, 3]}],
    ],
    vr=dict(t="Buyumni nikellash", a="vanna", race="Qoplama qalinligi",
            d="Yuzi S = 50 sm² buyum nikel sulfat vannasida katod. Tok kuchi I va vaqt t ni tanlang: qoplama qalinligi d = kIt/(ρS) (k = 0,304 mg/C, ρ = 8,9 g/sm³). <b>Vazifa:</b> qalinlikni 🎯 nishonga keltiring — har bir urish +1 ⭐!",
            p=[("I", "⚡ Tok kuchi I", "A", 1, 5, 1, 2), ("t", "⏱ Vaqt t", "min", 10, 60, 10, 30)],
            f="0.304*H*y*60/1000/(8.9*50)*10000", r=("d", "μm", 1), fs="d = kIt/(ρS)",
            note="⚪ katod qalinlashadi — nikel qatlami o'smoqda; 🌡 qizil ustun — qalinlik d (μm)."),
    Q=[
        ["Galvanostegiya — bu…", ["Buyumni elektroliz bilan metall qatlam bilan qoplash", "Metall nusxa olish", "Metallni eritish"], "Nikellash, xromlash, ruxlash."],
        ["Galvanoplastika — bu…", ["Elektroliz bilan buyumning metall nusxasini olish", "Buyumni bo'yash", "Metallni payvandlash"], "Yakobi, 1838."],
        ["Qoplanadigan buyum qaysi elektrod bo'ladi?", ["Katod", "Anod", "Ikkalasi ham"], "Metall ionlari katodga o'tiradi."],
        ["Misni rafinatsiyalashda xom mis…", ["anod bo'ladi", "katod bo'ladi", "elektrolitga tashlanadi"], "Anod eriydi, katodda toza mis."],
        ["Alyuminiy qanday olinadi?", ["Kriolitdagi glinozem suyuqlanmasi elektrolizi bilan", "Rudani ko'mir bilan qaytarib", "Dengiz suvidan bug'latib"], "Xoll–Eru usuli."],
        ["Alyuminiy zavodlari GES yonida quriladi, chunki…", ["Elektroliz juda ko'p energiya talab qiladi", "Suv sovutish uchun", "Transport arzon"], "~15 MW·soat/t."],
        ["Qoplama qalinligi formulasi?", ["d = kIt/(ρS)", "d = ρS/(kIt)", "d = kIρ/S"], "m = ρSd."],
        ["Akkumulyator zaryadlanganda…", ["elektroliz sodir bo'ladi", "tok hosil bo'ladi", "hech narsa bo'lmaydi"], "Elektr energiyasi kimyoviyga aylanadi."],
        ["Osh tuzi eritmasi elektrolizida olinmaydigan modda?", ["Alyuminiy", "Xlor", "Vodorod"], "Xlor, vodorod va NaOH olinadi."],
        ["Elektrokimyoviy himoyada quvur…", ["manba manfiy qutbiga ulanadi", "musbat qutbga ulanadi", "yerga ulanmaydi"], "Katod bo'lib, oksidlanmaydi."],
        ["Anod shlami nima?", ["Rafinatsiyada cho'kadigan qimmatbaho aralashmalar", "Katoddagi toza mis", "Elektrolit"], "Oltin, kumush va h.k."],
        ["W = Um/k formulasi nimani hisoblaydi?", ["Elektrolizga sarflangan energiyani", "Tok kuchini", "Qarshilikni"], "W = Uq, q = m/k."],
    ],
    g=dict(
        tf=[("Galvanostegiyada buyum anod bo'ladi.", 0), ("Rafinatsiyada katodda toza mis o'tiradi.", 1), ("Alyuminiy suv eritmasidan elektroliz bilan olinadi.", 0),
            ("Galvanoplastikani B. Yakobi ixtiro qilgan.", 1), ("Akkumulyatorni zaryadlash — elektroliz jarayoni.", 1)],
        pairsH="Texnologiyani uning mahsuloti bilan juftlang",
        pairs=[["Xromlash", "Yaltiroq kran"], ["Galvanoplastika", "Medal nusxasi"], ["Rafinatsiya", "Toza mis sim"], ["Xoll–Eru usuli", "Alyuminiy"], ["Suv elektrolizi", "Yashil vodorod"]],
        calc=[("k = 0,3 mg/C, I = 2 A, t = 1000 s. m (mg) = ?", 600), ("m = 8,9 g, ρ = 8,9 g/sm³, S = 100 sm². d (sm) = ?", 0.01), ("U = 5 V, q = 1000 C. W (J) = ?", 5000),
              ("m = 1 g, k = 0,5 mg/C. q (C) = ?", 2000), ("I = 4 A, S = 2 dm². j (A/dm²) = ?", 2)],
        ordH="Kalitni mis bilan qoplash bosqichlarini tartiblang",
        ord=["Kalitni yog'sizlantirib tozalash", "Kalitni katodga, mis plastinkani anodga ulash", "Ikkalasini CuSO₄ eritmasiga tushirish", "Tokni ulab, kerakli vaqt kutish", "Kalitni olib, yuvib quritish"],
        memH="Metall va uning qoplamadagi vazifasini toping",
        mem=[["Xrom", "Qattiq yaltiroq qatlam"], ["Rux", "Tunukani zangdan saqlash"], ["Qalay", "Konserva bankasi"], ["Oltin", "Zargarlik buyumi"], ["Nikel", "Korroziyaga chidamli qatlam"]],
        words=[["NIKELLASH", "Nikel bilan qoplash"], ["RAFINATSIYA", "Metallni elektroliz bilan tozalash"], ["ALYUMINIY", "Kriolitdan elektroliz bilan olinadigan metall"], ["YAKOBI", "Galvanoplastika ixtirochisi"], ["AKKUMULYATOR", "Qayta zaryadlanadigan tok manbai"]],
        mil=[["Qoplanadigan buyum:", ["Katod", "Anod", "Elektrolit"]], ["Rafinatsiyada xom mis:", ["Anod", "Katod", "Shlam"]], ["Al olish usuli:", ["Xoll–Eru", "Yakobi", "Plante"]],
             ["d = ?", ["kIt/(ρS)", "ρS/(kIt)", "kIt·ρS"]], ["Galvanoplastika:", ["Metall nusxa", "Bo'yash", "Payvand"]]],
    ),
    LB=dict(f=["m = kIt", "d = kIt/(ρS) — qoplama qalinligi", "W = UIt = Um/k — energiya sarfi", "j = I/S — tok zichligi"],
            u=["d — qalinlik, m (μm)", "ρ — zichlik, kg/m³ (g/sm³)", "S — yuza, m² (sm², dm²)", "W — energiya, J (kW·soat)", "j — tok zichligi, A/m² (A/dm²)"],
            l=["Galvanostegiya — elektrolitik qoplash", "Galvanoplastika — elektrolitik nusxa olish", "Rafinatsiya — metallni tozalash", "Anod shlami — cho'kkan qimmatbaho aralashmalar", "Elektrokimyoviy himoya — korroziyadan himoya"],
            o=["Boris Yakobi (1838) — galvanoplastika", "Charlz Xoll va Pol Eru (1886) — alyuminiy elektrolizi", "Gaston Plante (1859) — qo'rg'oshin akkumulyatori", "Jon Gudinaf (2019 Nobel) — litiy-ionli akkumulyator"]),
)

# ---------------------------------------------------------------- §49
T[49] = dict(
    t="Gazlarda elektr toki", em="⚡", icons=["⚡", "🌩", "💡"],
    S=[
        ["Dars rejasi (45 daqiqa)", plan("Gazlarda elektr toki", IX,
            "gazlarning ionlanishi va gaz razryadi turlarini (nomustaqil va mustaqil razryad) tushuntirish; gaz razryadining volt-amper xarakteristikasini tahlil qilish; tabiat va texnikadagi razryadlar (chaqmoq, toj, yoy, shu'lali) bilan tanishish.",
            "Elektroskopni zaryadlab, yoniga gugurt alangasini keltirish — u tez zaryadsizlanadi. Nega?",
            "ionlovchilar, ionlanish energiyasi, rekombinatsiya, nomustaqil va mustaqil razryad, zarbli ionlanish, VAX, razryad turlari, plazma.",
            "gaz razryadi naychasi, VAX grafigi, chaqmoq energiyasi simulyatsiyalari.")],
        ["Gazlar — dielektrik", ul(
            "Odatdagi sharoitda gazlar (havo) neytral atom va molekulalardan iborat — tokni deyarli o'tkazmaydi. Shuning uchun havo yaxshi izolyator: elektr uzatish liniyalari simlari havoda ochiq tortiladi.",
            "Gaz o'tkazgichga aylanishi uchun uni <b>ionlash</b> kerak: atomdan elektron urib chiqariladi — musbat ion va erkin elektron hosil bo'ladi.",
            "Ionlash energiyasi: vodorod — 13,6 eV, azot — 14,5 eV, neon — 21,6 eV.")],
        ["Ionlovchilar va rekombinatsiya", ul(
            "<b>Ionlovchilar:</b> yuqori harorat (alanga), ultrabinafsha, rentgen va radioaktiv nurlanish, kosmik nurlar, tez elektronlar zarbasi.",
            "Ionlovchi ta'sirida gazda elektronlar, musbat va manfiy ionlar paydo bo'ladi.",
            "Teskari jarayon — <b>rekombinatsiya</b>: elektron va ion qayta birikib, neytral atom hosil qiladi (yorug'lik chiqishi mumkin).",
            "Ionlovchi olinsa, rekombinatsiya tufayli gaz yana dielektrikka aylanadi.")],
        ["Nomustaqil razryad", ul(
            "Tashqi ionlovchi ta'sirida mavjud bo'ladigan tok — <b>nomustaqil razryad</b>. Ionlovchi olinsa, tok to'xtaydi.",
            "Kichik kuchlanishda tok U ga deyarli proporsional (Om qonuniga o'xshash).",
            "Kuchlanish oshirilsa, vaqt birligida hosil bo'lgan barcha ionlar elektrodlarga yetib boradi — tok <b>to'yinadi</b>: I<sub>to'y</sub> = e·N (N — 1 s da hosil bo'lgan ion juftlari).",
            "To'yinish tokini ionlovchi kuchi belgilaydi, kuchlanish emas.")],
        ["Mustaqil razryad va zarbli ionlanish", ul(
            "Kuchlanish yanada oshirilsa, elektronlar erkin yugurish yo'lida ionlash uchun yetarli energiya oladi: <b>zarbli ionlanish</b>.",
            "Har bir elektron yangi elektron urib chiqaradi — elektron ko'chkisi hosil bo'ladi; musbat ionlar katoddan ikkilamchi elektronlar uradi.",
            "Shundan so'ng razryad tashqi ionlovchisiz ham davom etadi — <b>mustaqil razryad</b>.",
            "Shart: ") + f("e·E·λ ≥ W<sub>ion</sub>") + ul("E — maydon kuchlanganligi, λ — erkin yugurish yo'li. Havo uchun teshilish maydoni ~3·10⁶ V/m.")],
        ["Mustaqil razryad turlari", ul(
            "⚡ <b>Uchqun razryadi</b> — katta kuchlanishda qisqa muddatli kanal: chaqmoq, uchqunli o't oldirish (sham).",
            "👑 <b>Toj razryadi</b> — uchli o'tkazgichlar va yuqori kuchlanish liniyalari atrofida kuchli notekis maydonda; «Avliyo Elm chiroqlari».",
            "🔥 <b>Yoy razryadi</b> — katta tok, past kuchlanish, termoelektron emissiya; elektr payvandlash, yoyli pechlar, projektorlar.",
            "💡 <b>Shu'lali (tlejuvchi) razryad</b> — past bosimda (bir necha mm sim. ust.); reklama naychalari, lyuminessent lampalar.")],
        ["Plazma", ul(
            "Kuchli ionlangan gaz — <b>plazma</b> — moddaning to'rtinchi holati. Unda musbat va manfiy zaryadlar soni deyarli teng (kvazineytrallik).",
            "Koinotdagi moddaning 99 % dan ortig'i plazma holatida: yulduzlar, Quyosh toji, ionosfera.",
            "Qutb shafag'i — Quyosh shamoli zarralari atmosfera atomlarini qo'zg'atishi natijasi.",
            "Boshqariladigan termoyadro sintezi (tokamak, ITER) — yuqori haroratli plazma.")],
        ["Masala: chaqmoq va ionlanish", ul(
            "<b>1.</b> Chaqmoqda q = 20 C zaryad U = 50 MV kuchlanishda o'tdi. Ajralgan energiya?",
            "W = qU = 20·5·10⁷ = 10⁹ J = 1 GJ ≈ 280 kW·soat.",
            "<b>2.</b> Elektron neon atomini ionlashi uchun qanday tezlik kerak? (W = 21,6 eV)",
            "v = √(2W/m) = √(2·21,6·1,6·10⁻¹⁹/9,1·10⁻³¹) ≈ 2,8·10⁶ m/s.",
            "<b>3.</b> Ionlovchi har sekundda 10¹⁰ ion jufti hosil qiladi. To'yinish toki?",
            "I = eN = 1,6·10⁻¹⁹·10¹⁰ = 1,6·10⁻⁹ A.")],
        ["Tabiatda va texnikada", ul(
            "🌩 Chaqmoq — ulkan uchqun razryadi; chaqmoq qaytargich (B. Franklin) binolarni himoya qiladi.",
            "💡 Neon reklamalari, lyuminessent va natriy lampalar — shu'lali razryad.", "🔥 Elektr payvandlash va plazma kesish — yoy razryadi.",
            "📺 Plazma panellar, gaz lazerlari, Geyger–Myuller hisoblagichi.", "🌌 Qutb shafag'i va ionosfera — tabiiy plazma.")],
        ["Tarixiy ma'lumot", ul(
            "<b>Vasiliy Petrov</b> (1802) — elektr yoyini birinchi bo'lib kuzatgan va tavsiflagan.",
            "<b>Bendjamin Franklin</b> (1752) — chaqmoqning elektr tabiatini isbotlagan, chaqmoq qaytargichni ixtiro qilgan.",
            "<b>Jon Taunsend</b> (1900-yillar) — zarbli ionlanish va elektron ko'chkisi nazariyasi.",
            "<b>Irving Lengmyur</b> (1928) — «plazma» atamasini kiritgan.")],
        ["Asosiy formulalar", f("I<sub>to'y</sub> = e·N", "e·E·λ ≥ W<sub>ion</sub>", "W = q·U", "mv²/2 ≥ W<sub>ion</sub>")],
        ["Nazorat savollari", ul(
            "1. Nega odatdagi sharoitda havo izolyator?", "2. Gazni qanday usullar bilan ionlash mumkin?", "3. Nomustaqil va mustaqil razryad farqi nimada?",
            "4. To'yinish toki nimaga bog'liq?", "5. Zarbli ionlanish qanday sodir bo'ladi?", "6. Mustaqil razryad turlarini sanang va misollar keltiring.")],
        ["O'qituvchi uchun metodik tavsiyalar", teach(
            "elektroskop, gugurt yoki spirt lampa, elektrofor mashinasi, neon lampa, gaz razryadi naychalari (bo'lsa).",
            "alanga ta'sirida elektroskop zaryadsizlanishi; elektrofor mashinasida uchqun; neon lampa ma'lum kuchlanishda yonishi.",
            "VAX grafigini bosqichlarga bo'lib (Om sohasi → to'yinish → mustaqil razryad) tahlil qildiring; xavfsizlik: yuqori kuchlanish!")],
    ],
    sims=[
        dict(n="Gaz razryadi naychasi", k="razryad", o='{Uth:5}', d="naycha ichidagi gaz tashqi ionlovchi bilan ionlanmoqda. Kuchlanishni oshiring: 5 kV dan keyin zarbli ionlanish boshlanib, razryad mustaqil bo'ladi va gaz shu'lalanadi.",
             p=[("U", "Kuchlanish U (kV)", 0, 10, 0.5, 2), ("N", "Ionlovchi kuchi (nisbiy)", 1, 10, 1, 4)]),
        dict(n="Gaz razryadining VAX", k="grafik", d="tok kuchining kuchlanishga bog'liqligi: Om sohasi, to'yinish va mustaqil razryad (keskin o'sish). Ionlovchi kuchini o'zgartiring — to'yinish toki o'zgaradi.",
             o='{x:["U, kV",0,10],y:["I (nisbiy)",0,20],L:[[(x,v)=>x<6?v.N*Math.tanh(x/1.2):v.N*Math.tanh(5)+Math.pow(x-6,2)*1.6,"#d93c3c","I(U)"]],m:v=>v.U,out:v=>"U = "+fm(v.U)+" kV: "+(v.U<2?"Om sohasi — I ≈ U ga proporsional":v.U<6?"to‘yinish — barcha ionlar elektrodlarga yetadi, I = eN":"mustaqil razryad — zarbli ionlanish, tok keskin ortadi")+"."}',
             p=[("U", "Kuchlanish U (kV)", 0, 10, 0.5, 3), ("N", "Ionlovchi kuchi N (nisbiy)", 2, 10, 1, 6)]),
        dict(n="Teshilish kuchlanishi va masofa", k="grafik", d="havoda uchqun chiqishi uchun elektrodlar orasidagi maydon ~3 MV/m bo'lishi kerak: U = E·d. Masofa ortsa, katta kuchlanish kerak.",
             o='{x:["d, sm",0,10],y:["U, kV",0,300],L:[[(x,v)=>v.E*x*10,"#0b78d1","U = Ed"]],m:v=>v.d,out:v=>"E = "+fm(v.E)+" MV/m, d = "+fm(v.d)+" sm: teshilish kuchlanishi U ≈ "+f2(v.E*v.d*10,0)+" kV."}',
             p=[("E", "Teshilish maydoni E (MV/m)", 1, 3, 0.5, 3), ("d", "Masofa d (sm)", 0.5, 10, 0.5, 2)]),
        dict(n="Chaqmoq", k="razryad", o='{chaqmoq:1}', d="bulut va Yer orasida uchqun razryadi. Chaqmoq energiyasi W = qU.",
             p=[("U", "Kuchlanish U (MV)", 10, 100, 10, 50), ("q", "Zaryad q (C)", 5, 30, 5, 20)]),
    ],
    V=[
        ["Havo — izolyator", "Odatdagi havoda erkin zaryadlar juda kam, u tokni o'tkazmaydi. Alanga yoki nurlanish gazni ionlaydi — gazda elektronlar va ionlar paydo bo'ladi.", 0, {"N": [1, 10]}],
        ["Nomustaqil razryad", "Ionlovchi ta'sirida kichik tok o'tadi. Kuchlanish oshganda tok to'yinadi: hosil bo'lgan barcha ionlar elektrodlarga yetib boradi.", 1, {"U": [0, 5]}],
        ["Zarbli ionlanish", "Kuchli maydonda elektron yangi atomlarni ionlaydi — elektron ko'chkisi boshlanadi. Razryad mustaqil bo'lib, gaz shu'lalanadi.", 0, {"U": [3, 9]}],
        ["Teshilish", "Havoda bir santimetr oraliqni teshish uchun o'ttiz kilovoltga yaqin kuchlanish kerak.", 2, {"d": [0.5, 10]}],
        ["Chaqmoq", "Chaqmoq — ulkan uchqun razryadi. Unda o'nlab kulon zaryad yuz million voltgacha kuchlanishda o'tadi va gigajoul energiya ajraladi.", 3, {"U": [10, 100]}],
    ],
    vr=dict(t="Gaz razryadi va chaqmoq energiyasi", a="trubka", race="Razryad energiyasi",
            d="Stolda gaz razryadi naychasi — chaqmoq modeli. Zaryad q va kuchlanish U ni tanlang: razryad energiyasi W = qU. <b>Vazifa:</b> energiyani 🎯 nishon qiymatiga keltiring — har bir urish +1 ⭐!",
            p=[("q", "⚡ Zaryad q", "C", 1, 10, 1, 4), ("U", "🔋 Kuchlanish U", "MV", 10, 100, 10, 50)],
            f="H*y", r=("W", "MJ", 0), fs="W = qU",
            note="💗 naycha shu'lasi — razryad energiyasiga mos; 🌡 qizil ustun — energiya W (MJ)."),
    Q=[
        ["Odatdagi sharoitda havo…", ["izolyator", "yaxshi o'tkazgich", "yarimo'tkazgich"], "Erkin zaryadlar juda kam."],
        ["Gazni ionlash — bu…", ["Atomdan elektron urib chiqarish", "Gazni siqish", "Gazni sovitish"], "Ion va erkin elektron hosil bo'ladi."],
        ["Gazlarda tokni kimlar tashiydi?", ["Elektronlar va ionlar", "Faqat ionlar", "Faqat protonlar"], "Elektron-ionli o'tkazuvchanlik."],
        ["Nomustaqil razryad…", ["tashqi ionlovchi bo'lgandagina mavjud", "ionlovchisiz davom etadi", "faqat vakuumda bo'ladi"], "Ionlovchi olinsa tok to'xtaydi."],
        ["To'yinish toki nimaga bog'liq?", ["Ionlovchi kuchiga", "Kuchlanishga", "Elektrod rangiga"], "I = eN."],
        ["Mustaqil razryadning asosiy sababi?", ["Zarbli ionlanish", "Rekombinatsiya", "Dissotsiatsiya"], "Elektron ko'chkisi."],
        ["Chaqmoq — qaysi razryad?", ["Uchqun", "Shu'lali", "Toj"], "Qisqa muddatli kuchli razryad."],
        ["Neon reklamalarida qaysi razryad?", ["Shu'lali (past bosimda)", "Yoy", "Uchqun"], "Past bosimli gaz shu'lalanadi."],
        ["Elektr payvandlashda qaysi razryad?", ["Yoy", "Toj", "Shu'lali"], "Katta tok, yuqori harorat."],
        ["Plazma — bu…", ["Kuchli ionlangan kvazineytral gaz", "Qattiq jism", "Elektrolit"], "Moddaning to'rtinchi holati."],
        ["Chaqmoq energiyasi formulasi?", ["W = qU", "W = q/U", "W = U/q"], "Zaryad × kuchlanish."],
        ["Elektr yoyini birinchi kuzatgan olim?", ["V. Petrov", "M. Faradey", "A. Volta"], "1802-yil."],
        ["Havoning teshilish maydoni taxminan…", ["3·10⁶ V/m", "3 V/m", "3·10¹² V/m"], "~30 kV/sm."],
    ],
    g=dict(
        tf=[("Ionlovchi olinsa, nomustaqil razryad to'xtaydi.", 1), ("To'yinish toki kuchlanishga proporsional.", 0), ("Chaqmoq — uchqun razryadi.", 1),
            ("Yoy razryadi katta kuchlanish va kichik tokda bo'ladi.", 0), ("Koinotdagi moddaning ko'p qismi plazma holatida.", 1)],
        pairsH="Razryad turini uning misoli bilan juftlang",
        pairs=[["Uchqun", "Chaqmoq"], ["Toj", "Avliyo Elm chiroqlari"], ["Yoy", "Elektr payvandlash"], ["Shu'lali", "Neon reklama"], ["Nomustaqil", "Alanga yonidagi elektroskop"]],
        calc=[("q = 10 C, U = 10⁸ V. W (GJ) = ?", 1), ("N = 10¹⁰ s⁻¹, e = 1,6·10⁻¹⁹ C. I (nA) = ?", 1.6), ("E = 3 MV/m, d = 0,01 m. U (kV) = ?", 30),
              ("W = 2 GJ, U = 100 MV. q (C) = ?", 20), ("U = 10 kV, d = 2 mm. E (MV/m) = ?", 5)],
        ordH="Mustaqil razryad paydo bo'lishi bosqichlarini tartiblang",
        ord=["Ionlovchi gazda bir nechta elektron hosil qiladi", "Maydon elektronlarni tezlatadi", "Elektron atomga urilib, uni ionlaydi", "Elektron ko'chkisi hosil bo'ladi", "Razryad ionlovchisiz davom etadi"],
        memH="Olim va kashfiyotni toping",
        mem=[["Petrov", "Elektr yoyi"], ["Franklin", "Chaqmoq qaytargich"], ["Taunsend", "Elektron ko'chkisi"], ["Lengmyur", "Plazma atamasi"], ["Geyger", "Zarralar hisoblagichi"]],
        words=[["PLAZMA", "Ionlangan gaz"], ["UCHQUN", "Chaqmoq qaysi razryad turi"], ["IONLOVCHI", "Gazni ionlaydigan omil"], ["YOY", "Payvandlashdagi razryad"], ["CHAQMOQ", "Tabiatdagi ulkan uchqun"]],
        mil=[["Gazdagi tok tashuvchilar:", ["Elektron va ionlar", "Faqat ionlar", "Kovaklar"]], ["Neon lampa:", ["Shu'lali razryad", "Yoy", "Uchqun"]],
             ["I to'y = ?", ["eN", "U/R", "qU"]], ["Mustaqil razryad sababi:", ["Zarbli ionlanish", "Rekombinatsiya", "Dissotsiatsiya"]], ["W = ?", ["qU", "q/U", "U/q"]]],
    ),
    LB=dict(f=["I_to'y = eN — to'yinish toki", "eEλ ≥ W_ion — zarbli ionlanish sharti", "W = qU — razryad energiyasi", "U = E·d — teshilish kuchlanishi"],
            u=["U — kuchlanish, V (kV, MV)", "E — maydon kuchlanganligi, V/m", "W_ion — ionlanish energiyasi, eV (1 eV = 1,6·10⁻¹⁹ J)", "λ — erkin yugurish yo'li, m"],
            l=["Ionlanish — atomdan elektron ajralishi", "Rekombinatsiya — ion va elektron qayta birikishi", "Nomustaqil razryad — ionlovchi ta'siridagi tok", "Mustaqil razryad — o'zini o'zi ta'minlovchi razryad", "Plazma — ionlangan kvazineytral gaz"],
            o=["Bendjamin Franklin (1752) — chaqmoq tabiati", "Vasiliy Petrov (1802) — elektr yoyi", "Jon Taunsend — elektron ko'chkisi", "Irving Lengmyur (1928) — plazma"]),
)
