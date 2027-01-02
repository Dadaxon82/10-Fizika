# Muammolar ro‘yxati

Yangilangan: 2027-01-02. Boshlang‘ich versiya: `e8efe69` va uning ustidagi commit qilinmagan nusxa (2026-12-29 da egasi uni oraliq holatda `b229bcf` bilan saqlagan).
**yuqori** — o‘quvchi noto‘g‘ri ma’lumot oladi yoki funksiya ishlamaydi; **o‘rta** — ishlaydi, lekin mazmun, til yoki belgi xato; **past** — ko‘rinish yoki qulaylik.

Tuzatilgan: 111 ta. Ochiq: 4 ta (hammasi past darajali). Bundan tashqari, cheklovlar bo‘limiga qarang.

## A. 1.1-mavzu (1-bosqich): tuzatildi va qayta sinaldi

### F10-001 · yuqori · Mavzu bayonida ovoz yo‘q edi
- **Manzil:** `mavzu-1-1.html`, `ru-mavzu-1-1.html`, `en-mavzu-1-1.html`
- **Takrorlash:** sahifani oching, ovoz tugmasini qidiring.
- **Sabab:** bayon sahifalariga ovoz manifesti ham, pleyer ham ulanmagan.
- **Tuzatish:** 57 ta yozuv (`ovoz/b/1-1/`), 3 ta manifest (`ovoz/b/1-1-*.js`), pleyer (`js/bayon.js`, `css/bayon.css`).
- **Oldin → keyin:** 12 ko‘rinishda ovoz tugmasi 0 ta → 12/12 holat PASS, 351/351 bo‘lak PASS.

### F10-002 · yuqori · Rus va ingliz sahifalarida skript chiqaradigan yozuvlar o‘zbekcha
- **Manzil:** 1.1 ning RU va EN bayoni, mashq daftari, laboratoriyasi.
- **Takrorlash:** `ru-mashq-1-1.html` da testni belgilamasdan «Проверить»ni bosing → «Javob berilgan: 0/4. To‘g‘ri: 0 ta.»
- **Sabab:** tarjima lug‘ati (`js/til-ru.js`, `js/til-en.js`) yuklanadi, lekin undan foydalanadigan `YAF_ALIF` obyekti birorta faylda yaratilmagan.
- **Tuzatish:** `js/til.js` (lug‘atni ishga tushiradi), shu 6 sahifaga ulandi; `js/til-ru.js` ga bitta birlik (km) qo‘shildi.
- **Oldin → keyin:** laboratoriyada o‘zbekcha yozuv RU 44, EN 43 ta → 0; bayon va mashq daftarida ham 0. Boshqa mavzular: F10-101.

### F10-003 · yuqori · O‘zbekcha test 10-savolining sharti fizik jihatdan xato
- **Manzil:** `mavzu-1-1.html`, nazorat testi, 10-savol.
- **Sabab:** «simlar orasidagi osilish burchagi» deyilgan. Kalit (taranglik 2,9 marta ortdi) esa faqat simning **gorizont bilan** burchagi uchun to‘g‘ri.
- **Asos:** shu sahifadagi T = mg/(2 sin α) formulasi va RU, EN matni («Угол тросов с горизонтом», “angle … to the horizontal”). Hisob: sin 30°/sin 10° = 2,88. Simlar orasidagi burchak 30° dan 10° ga kamaysa, taranglik 0,97 marta bo‘ladi, ya’ni kamayadi.
- **Tuzatish:** «Chiroq osilgan simlarning gorizont bilan burchagi 30° dan 10° ga kamaydi.»

### F10-004 · o‘rta · 2D chizma va «faraz» yozuvi tarjimaga uzatilmagan
- **Manzil:** `js/vektor2d.js` (slayder qiymati), `js/f10.js` («hali yozilmagan»).
- **Tuzatish:** har faylda bittadan ifoda. `til.js` ulanmagan sahifada natija o‘zgarmaydi: 36 nazorat sahifasida tasdiqlandi.

### F10-005 · o‘rta · RU va EN bayonida o‘zbekcha qoldiqlar
- **Manzil:** sahifa tepasidagi bob nomi («TEKISLIKDAGI HARAKAT»), PISA yechimidagi bitta gap.
- **Oldin → keyin:** 2 tadan → 0. Boshqa mavzular: F10-103.

### F10-006 · o‘rta · Birlik va o‘nli belgi tilga mos emas
- **Manzil:** `ru-mavzu-1-1.html` (nyuton lotincha «N»), `en-mavzu-1-1.html` (o‘nli vergul, «tg»).
- **Oldin → keyin:** RU 51 ta «N» → «Н»; EN 31 ta o‘nli vergul → nuqta, «tg» → «tan». «69,120» minglik ajratgich bo‘lgani uchun qoldirildi.

### F10-007 · o‘rta · RU va EN mashq daftarida o‘zbekcha ibora
- **Manzil:** `ru-mashq-1-1.html`, `en-mashq-1-1.html`, 3-bo‘lim.
- **Oldin → keyin:** «To‘g‘ri javob:» 4 tadan → «Правильный ответ:» / “Correct answer:”; rasmdagi «0,5 N» → «0,5 Н» / “0.5 N”.

### F10-008 · past · Laboratoriya jadvalidagi maydon nomlari tarjimasiz
- **Manzil:** `js/lab.js` (faqat 1.1 ning 3 laboratoriyasida ishlatiladi), ekran o‘quvchi dastur o‘qiydigan nomlar.
- **Oldin → keyin:** 12 tadan → 0.

### F10-009 · past · Yangi pleyerni sinashda topilgan kamchiliklar
| Kuzatildi | Tuzatildi |
|---|---|
| Yorug‘ rejimda asosiy tugma belgisi oq fonda ko‘rinmasdi | Ko‘k fon, oq belgi |
| 390 px kenglikda «Oldingi bo‘lim» tugmasi yuqori qatorga chiqib ketardi | Ikki barqaror qator |
| Uzoq bo‘limga o‘tganda faol matn ekranga kech kelardi (EN, 390 px, bir marta) | Uzoq masofaga darhol o‘tadi |
| Xato xabari chiqqanda panel butun ekranga cho‘zilardi | Kengligi 762 px dan oshmaydi |
| Ruschada to‘g‘ri javobdan keyin «(73,32 км = 73,32 км)» chiqardi | Bir xil tenglik yozilmaydi |

## B. Barcha mavzular (2-bosqich): tuzatildi va qayta sinaldi

### F10-100 · yuqori · 50 mavzuning 150 ta bayonida ovoz yo‘q edi
- **Manzil:** `mavzu-N-N`, `ru-mavzu-N-N`, `en-mavzu-N-N` (1.2–8.4).
- **Takrorlash:** sahifani oching, ovoz tugmasini qidiring.
- **Sabab:** bayon sahifalariga yozuv ham, pleyer ham ulanmagan.
- **Tuzatish:** tasdiqlangan 1.1 namunasi tatbiq etildi: 1 875 MP3, 150 manifest, 8 313 bo‘lak (117 tasi F10-159 da qo‘shilgan).
- **Oldin → keyin:** ovozli bayon 1/51 → 51/51 (har tilda).
- **Dalil:** `audio.csv`, `natija/pley-f.jsonl`, `natija/segm-*.jsonl`.

### F10-101 · yuqori · RU va EN sahifalarida skript yozuvlari o‘zbekcha
- **Manzil:** RU va EN bayon, mashq, masala, laboratoriya (1.2–8.4).
- **Takrorlash:** `ru-mashq-1-2.html` da testni belgilamasdan «Проверить»ni bosing → «Javob berilgan: 0/2…».
- **Sabab:** tarjima lug‘ati bor, uni ishga tushiradigan obyekt yo‘q edi (F10-002 bilan bir xil sabab).
- **Tuzatish:** `js/til.js` 310 ta RU va EN sahifaga ulandi.
- **Oldin → keyin:** brauzerda ko‘ringan matnlar skaneri: 408 sahifa, 126 243 matn → o‘zbekcha qoldiq 0.
- **Dalil:** `natija/til-t1.jsonl`, yakuniy: `natija/til-f.jsonl`.

### F10-102 · yuqori · To‘g‘ri javob birligi bilan yozilsa, qabul qilinmasdi
- **Manzil:** 4.4 (MHz), 7.1 (aC), 7.2 (fN), 7.3 (kC), 7.4 (nJ), 7.5 (GeV, ns) bayonlari, uch tilda.
- **Takrorlash:** 7.1 dagi masalaga to‘g‘ri son va «aC» yozib, «Tekshirish»ni bosing.
- **Sabab:** `js/darslik7.js` birliklar jadvalida bu birliklar yo‘q; JS xatosi chiqardi.
- **Tuzatish:** jadvalga birliklar va ularning ruscha yozuvi qo‘shildi.
- **Oldin → keyin:** 21 ta to‘g‘ri javob rad etilgan → 1 248/1 248 javob maydoni to‘g‘ri baholaydi.
- **Dalil:** `dalil/dars-mavzu-oldin.json`, `natija/dars-mavzu-f-*.json`.

### F10-103 · o‘rta · Bob nomi tarjima qilinmagan
- **Manzil:** RU 50, EN 50 ta bayon.
- **Takrorlash:** `ru-mavzu-1-2.html` sarlavhasi ustida: «ГЛАВА 1 · TEKISLIKDAGI HARAKAT».
- **Sabab:** tarjimada bob nomi qoldirilgan.
- **Tuzatish:** bob nomlari tarjima qilindi.
- **Oldin → keyin:** 100 → 0.
- **Dalil:** `dalil/tuz1.json`.

### F10-104 · o‘rta · Birlik va o‘nli belgi sahifa tiliga mos emas
- **Manzil:** RU sahifalarda lotincha birlik, EN sahifalarda o‘nli vergul.
- **Takrorlash:** `ru-mavzu-*` da «N», «m/s» yozuvlarini qidiring.
- **Sabab:** tarjimada birliklar almashtirilmagan.
- **Tuzatish:** aniq almashtirishlar ro‘yxati bilan tuzatildi; formula ichidagi belgilar saqlandi.
- **Oldin → keyin:** 831 joy → 0.
- **Dalil:** `dalil/tuz1.json`, `dalil/ru_si.json`.

### F10-106 · yuqori · Ichki xizmat yozuvi ko‘ringan va to‘g‘ri formula rad etilgan
- **Manzil:** 918 topshiriqning 331 tasi, uch tilda; masalan 7.3 M01.
- **Takrorlash:** formulaga `E=ke*q/R^2` yozing → «Formulada tanilmagan belgi bor».
- **Sabab:** izlanayotgan belgi nomida ichki yozuv qolgan: `E@maydon`.
- **Tuzatish:** 284 faylda yozuv olib tashlandi.
- **Oldin → keyin:** tabiiy yozilgan formula: 18 sinovdan 0 tasi qabul → 18/18 qabul.
- **Dalil:** `dalil/at-oldin.json`, `dalil/at-keyin.json`.

### F10-107 · o‘rta · Elektr maydon kuchlanganligi «mexanik kuchlanish» deb atalgan
- **Manzil:** `js/l-7-2.js`, `js/l-7-3.js`, laboratoriya asbobi nomi.
- **Takrorlash:** 7.2 laboratoriyasida E asbobining nomini o‘qing.
- **Sabab:** atama noto‘g‘ri tanlangan.
- **Tuzatish:** «maydon kuchlanganligi / напряжённость поля / field strength».
- **Oldin → keyin:** 2 laboratoriya × 3 til → to‘g‘ri nom.
- **Dalil:** `tahrir.csv`.

### F10-108 · o‘rta · Harorat birligi `°Кл` (kulon) deb yozilgan
- **Manzil:** RU sahifalar, 5- va 6-boblar.
- **Takrorlash:** matnda `°Кл` ni qidiring.
- **Sabab:** avtomatik almashtirishda «C» kulonga aylangan.
- **Tuzatish:** `°C`.
- **Oldin → keyin:** 123 joy → 0.
- **Dalil:** `dalil/tuz1.json`.

### F10-109 · past · «g = g = 9,8» takrori
- **Manzil:** 1.4 va 1.5 masalalari, uch tilda.
- **Takrorlash:** shartni o‘qing.
- **Sabab:** shablon xatosi.
- **Tuzatish:** «g = 9,8».
- **Oldin → keyin:** 180 joy → 0.
- **Dalil:** `dalil/tuz1.json`.

### F10-110 · past · RU va EN formulalarida o‘zbekcha indeks
- **Manzil:** 14 joy.
- **Takrorlash:** formulalarni solishtiring.
- **Sabab:** indekslar tarjima qilinmagan.
- **Tuzatish:** indekslar sahifa tilida.
- **Oldin → keyin:** 14 → 0.
- **Dalil:** `dalil/tuz1.json`.

### F10-111 · o‘rta · Xom `$…$` formula
- **Manzil:** 5.7 va 5.8 bayonlari, uch tilda.
- **Takrorlash:** sahifada `$r = …$` matnini qidiring.
- **Sabab:** sayt faqat `$$…$$` va `\(…\)` ni chizadi.
- **Tuzatish:** to‘g‘ri ajratgich qo‘yildi.
- **Oldin → keyin:** 6 → 0.
- **Dalil:** `dalil/indeks.json`.

### F10-112 · o‘rta · Indeks pastki chiziqcha bilan ko‘ringan: `k_e`, `N_A`, `ν_0`
- **Manzil:** 120 fayl.
- **Takrorlash:** masala shartida `k_e` ni qidiring.
- **Sabab:** matndagi indeks chizilmagan.
- **Tuzatish:** indeks qatorga tushirildi.
- **Oldin → keyin:** 465 ga yaqin joy → 0.
- **Dalil:** `dalil/indeks.json`.

### F10-113 · yuqori · Uchinchi yordam bosilganda JS xatosi, yechimda formula o‘rnida umumiy gap
- **Manzil:** 900 masalaning 345 tasi.
- **Takrorlash:** ovozni yoqing, «Yordam»ni uch marta bosing.
- **Sabab:** dastur har masalada 3 ta maslahat bor deb hisoblagan, 345 tasida 2 ta.
- **Tuzatish:** `js/masala.js`, `js/lab4.js`: maslahatlar soni masaladan olinadi.
- **Oldin → keyin:** 345 masalada xato → 0; yechimda formula ko‘rinadi.
- **Dalil:** `natija/masq-*-tola.jsonl`.

### F10-114 · o‘rta · Xato javobga chalg‘ituvchi izoh chiqqan
- **Manzil:** 165 izoh.
- **Takrorlash:** 1.5 P05 da kvadrat ildizsiz `2*g*H/sin(α)` yozilsa, «kvadratini topdingiz» deyilgan, bu esa noto‘g‘ri tashxis.
- **Sabab:** umumiy izohlar bir nechta xatoga bir xil biriktirilgan.
- **Tuzatish:** har xatoga mos izoh, uch tilda.
- **Oldin → keyin:** 165 → 0.
- **Dalil:** `dalil/xato.json`.

### F10-115 · o‘rta · Kattalik nomi noto‘g‘ri
- **Manzil:** 65 nom; masalan 4.5 da amplituda A «ish» deb atalgan.
- **Takrorlash:** berilganlar ro‘yxatini o‘qing.
- **Sabab:** nom belgi bo‘yicha avtomatik qo‘yilgan.
- **Tuzatish:** nomlar masala ma’nosiga moslandi.
- **Oldin → keyin:** 65 → 0.
- **Dalil:** `dalil/nom.json`.

### F10-116 · yuqori · 5.8 laboratoriyasida to‘g‘ri o‘lchov rad etilgan
- **Manzil:** `lab-5-8`, uch tilda.
- **Takrorlash:** 50 tomchi tajribasini bajaring.
- **Sabab:** tarozi 15 tomchida to‘xtardi: 0,56 g ko‘rsatgan, kerakli 1,87 g.
- **Tuzatish:** 50 tomchi tajriba davomida sanaladi.
- **Oldin → keyin:** 0,56 g → 1,87 g; o‘quvchi hisobi ruxsat ichida.
- **Dalil:** `dalil/sahna2.json`, `natija/lab-f.jsonl`.

### F10-117 · o‘rta · 3D sahna yozuvlari o‘zbekcha yoki lotincha birlikda
- **Manzil:** RU va EN masala sahnalari.
- **Takrorlash:** `ru-masala-1-2.html` da sahnani oching.
- **Sabab:** sahna yozuvlari tarjimaga uzatilmagan.
- **Tuzatish:** yozuvlar va birliklar sahifa tilida.
- **Oldin → keyin:** RU va EN da 0 qoldiq.
- **Dalil:** `dalil/sahna2.json`, `natija/sahna-f-ru.jsonl`, `natija/sahna-f-en.jsonl`.

### F10-118 · o‘rta · Mashq testlarining javobi har doim «C, B»
- **Manzil:** 50 mavzuning mashq testi.
- **Takrorlash:** bir necha mavzuning kalitini solishtiring.
- **Sabab:** variantlar tartibi bir xil shablon.
- **Tuzatish:** variantlar tartibi mavzular bo‘yicha aralashtirildi, izohlar mos ko‘chirildi.
- **Oldin → keyin:** kalit bilan 104/104 mos.
- **Dalil:** `dalil/variant.json`.

### F10-119 · o‘rta · Laboratoriya xulosasida to‘g‘ri javob doim birinchi
- **Manzil:** 50 laboratoriyaning 46 tasi.
- **Takrorlash:** xulosa savolini oching.
- **Sabab:** xuddi shu.
- **Tuzatish:** variantlar aralashtirildi.
- **Oldin → keyin:** 46 → tasodifiy tartib.
- **Dalil:** `dalil/variant.json`.

### F10-120 · yuqori · Juda kichik sonlarda har qanday javob to‘g‘ri deb olingan
- **Manzil:** 5.1 M02, P01; 5.3 M01, P01; 7.3 P08; 7.5 M03, M05, P03, P04, P05, P10.
- **Takrorlash:** javobga noto‘g‘ri kichik son yozing.
- **Sabab:** taqqoslashda 10⁻¹² dan kichik son nolga tenglashtirilgan.
- **Tuzatish:** nisbiy og‘ish har qanday kattalikda hisoblanadi.
- **Oldin → keyin:** noto‘g‘ri qiymat qabul qilingan → rad etiladi (9 252 + 23 526 yuborish, og‘ish 0).
- **Dalil:** `dalil/kichik_son.json`, `natija/masq-*-k2.jsonl`.

### F10-121 · past · eV dan joulga to‘g‘ri o‘tkazilgan son rad etilgan
- **Manzil:** 7.5 P11.
- **Takrorlash:** 3,204·10⁻¹⁰ J ni kiriting.
- **Sabab:** yaxlitlash uchun ruxsat juda tor.
- **Tuzatish:** eV birliklari uchun 0,2 %.
- **Oldin → keyin:** rad → qabul.
- **Dalil:** `dalil/kichik_son.json`.

### F10-122 · o‘rta · Ko‘rsatilgan formula saytning o‘z tekshiruvidan o‘tmagan
- **Manzil:** 42 fayl; masalan `F/mg` (kerak: `F/(mg)`).
- **Takrorlash:** maslahatdagi formulani maydonga yozing.
- **Sabab:** maxrajda qavs yo‘q.
- **Tuzatish:** qavslar qo‘yildi, izohlar aniqlashtirildi.
- **Oldin → keyin:** 136 tuzatish; qayta sinovda og‘ish 0.
- **Dalil:** `dalil/qavs.json`.

### F10-123 · o‘rta · Laboratoriya asbobi ∞ ko‘rsatgan
- **Manzil:** 2.1 (radius), 4.4 va 4.8 (chastota).
- **Takrorlash:** surgichni eng kichik qiymatga qo‘ying.
- **Sabab:** qiymat modeldan emas, teskari hisobdan olingan.
- **Tuzatish:** qiymat bevosita uzatiladi.
- **Oldin → keyin:** ∞ → surgich qiymati.
- **Dalil:** `dalil/lab_korsatkich.json`.

### F10-124 · yuqori · Bitta katak xato bo‘lsa ham «8 / 8» ball
- **Manzil:** `lab-8-3`, `lab-8-4`.
- **Takrorlash:** 12 katakdan bittasini noto‘g‘ri to‘ldiring.
- **Sabab:** ball yaxlitlangan.
- **Tuzatish:** to‘liq ball faqat hamma katak to‘g‘ri bo‘lsa.
- **Oldin → keyin:** 8/8 → 7/8.
- **Dalil:** `dalil/lab_korsatkich.json`.

### F10-125 · o‘rta · Kalorimetr muvozanat haroratiga yetmagan
- **Manzil:** `lab-6-4` va 6.4 sahnalari.
- **Takrorlash:** tajribani oxirigacha kuting.
- **Sabab:** eksponenta oxirida normallashtirilmagan.
- **Tuzatish:** oxirgi qiymat muvozanatga teng.
- **Oldin → keyin:** solishtirma issiqlik sig‘imi 376 → 380 J/(kg·K).
- **Dalil:** `dalil/lab_korsatkich.json`.

### F10-126 · past · 1.6 laboratoriyasida tezlanish moduli manfiy
- **Manzil:** `lab-1-6`.
- **Takrorlash:** tormozlanish holatini tanlang.
- **Sabab:** modul o‘rniga proyeksiya.
- **Tuzatish:** modul ko‘rsatiladi.
- **Oldin → keyin:** manfiy → musbat.
- **Dalil:** `dalil/lab_korsatkich.json`.

### F10-127 · o‘rta · 1.1 da uch masalaga boshqa mavzuning sahnasi ochilgan
- **Manzil:** 1.1 M03, P05, P12, uch tilda.
- **Takrorlash:** masala rasmini bosib, 3D sahnani oching.
- **Sabab:** sahna nomlari to‘qnashgan.
- **Tuzatish:** nomlar ajratildi.
- **Oldin → keyin:** 3 masala × 3 til → to‘g‘ri sahna.
- **Dalil:** `dalil/sahna_nomi.json`, `dalil/sahna-oldin/`.

### F10-128 · past · Surgich chekkasida «NaN μN»
- **Manzil:** 7.1 P08.
- **Takrorlash:** radius surgichini eng kichikka suring.
- **Sabab:** ikki zaryad bitta nuqtaga tushadi.
- **Tuzatish:** eng kichik qiymat 5 → 7 sm.
- **Oldin → keyin:** NaN → 0.
- **Dalil:** `natija/sahna-f-*.jsonl`.

### F10-129 · past · Sahna soati manfiy vaqt ko‘rsatgan
- **Manzil:** `js/masala.js`, `js/lab4.js`.
- **Takrorlash:** sekin kompyuterda tajribani boshlang: «−0,01 s».
- **Sabab:** birinchi kadr vaqti manfiy chiqishi mumkin.
- **Tuzatish:** kadr vaqti noldan kichik bo‘lmaydi.
- **Oldin → keyin:** −1,44 s gacha → 0.
- **Dalil:** `dalil/soat_nan.json`.

### F10-130 · o‘rta · Oxirgi maslahatning ovozi yo‘q
- **Manzil:** 555 masala × 3 til; 4.6 namoyishidagi bitta gap.
- **Takrorlash:** ovoz yoqilganda oxirgi yordamni bosing.
- **Sabab:** yozuv yaratilmagan.
- **Tuzatish:** yozuvlar `ovoz/q/` ga qo‘shildi.
- **Oldin → keyin:** jim → ovozli.
- **Dalil:** `natija/qov-f.jsonl`.

### F10-131 · o‘rta · Sahnadagi asbob so‘ralgan javobni boshidanoq ko‘rsatgan
- **Manzil:** 45 ga yaqin masala; masalan 5.4 M01 «150 kPa».
- **Takrorlash:** sahnani oching, asbobni o‘qing.
- **Sabab:** so‘ralgan kattalik yashirilmagan.
- **Tuzatish:** «? kPa» ko‘rinishi; tajriba o‘tkazilganda qiymat chiqadi.
- **Oldin → keyin:** 119 tuzatish; 9 masalada tasodifiy tenglik ataylab qoldirildi (T5_6M01, T7_3M06, T7_6M04, T7_6M05, T7_6P08, T5_5P02, T6_2P05, T6_2P10, T6_4M03).
- **Dalil:** `dalil/yopiq.json`.

### F10-132 · yuqori · 3D sahnani muqova rasmi to‘sib turgan
- **Manzil:** 1.2–8.4 ning 300 ta mashq va masala sahifasi.
- **Takrorlash:** sahnani oching va sichqoncha bilan aylantiring.
- **Sabab:** `css/masala.css` da rasm kanvas ustida qolgan.
- **Tuzatish:** rasm kanvas ostiga tushirildi.
- **Oldin → keyin:** sahnaning tekshirilgan nuqtalaridan kanvas ustida turgani: 0/15 → 9/9, har tilda 918/918 sahna; aylantirish 102/102 sahifa.
- **Dalil:** `natija/sahna-f-*.jsonl`.

### F10-133 · o‘rta · Laboratoriyalarda modelning farazlari yozilmagan
- **Manzil:** 153 laboratoriya.
- **Takrorlash:** laboratoriya matnini o‘qing.
- **Sabab:** matnda yo‘q.
- **Tuzatish:** har laboratoriyaga «Model shartlari» qatori, uch tilda.
- **Oldin → keyin:** 0/153 → 153/153.
- **Dalil:** `dalil/model_shartlari.json`.

### F10-134 · o‘rta · Surgichlarning ekran o‘quvchi uchun nomi yo‘q
- **Manzil:** 264 sahifa, 1 593 surgich.
- **Takrorlash:** ekran o‘quvchi dastur bilan o‘ting.
- **Sabab:** `label` surgichga bog‘lanmagan.
- **Tuzatish:** `for` qo‘shildi.
- **Oldin → keyin:** 1 593 → 0.
- **Dalil:** `dalil/qulaylik.json`.

### F10-135 · o‘rta · 3D sahnada klaviatura fokusi ko‘rinmagan
- **Manzil:** mashq, masala, laboratoriya.
- **Takrorlash:** Tab bilan sahnaga o‘ting.
- **Sabab:** fokus chizig‘i kanvas ostida qolgan.
- **Tuzatish:** 3 px ko‘rinadigan chiziq.
- **Oldin → keyin:** ko‘rinmas → ko‘rinadi.
- **Dalil:** `dalil/qulaylik.json`, `skrin/fokus-1.jpg`.

### F10-136 · past · Kontrast yetarli emas
- **Manzil:** faol bosqich raqami, masala raqami, test belgisi.
- **Takrorlash:** qorong‘i rejimda oching.
- **Sabab:** rang tanlovi.
- **Tuzatish:** ranglar to‘qlashtirildi.
- **Oldin → keyin:** 3,68 → 5,17 va 5,36 (talab 4,5).
- **Dalil:** `dalil/qulaylik.json`.

### F10-137 · yuqori · Laboratoriya sahifasidan boshqa tilga o‘tib bo‘lmasdi
- **Manzil:** 153 laboratoriya.
- **Takrorlash:** til tugmasini qidiring.
- **Sabab:** havola yo‘q.
- **Tuzatish:** har laboratoriyaga til havolalari.
- **Oldin → keyin:** 306 yo‘q havola → 0.
- **Dalil:** `natija/tilotish-f.jsonl`.

### F10-138 · o‘rta · «Mavzuga» havolasi darsni o‘zining ichida qayta ochgan
- **Manzil:** bayon ichidagi laboratoriya (1.2–8.4).
- **Takrorlash:** bayondagi laboratoriyada «Mavzuga»ni bosing.
- **Sabab:** havola ichki oynada ochilgan.
- **Tuzatish:** havola asosiy oynada; bayon ichida yashiriladi.
- **Oldin → keyin:** darslik ichida darslik → yo‘q.
- **Dalil:** `natija/ichma-f.jsonl`.

### F10-139 · o‘rta · Berilgan kattalik «= ?» deb, so‘ralgani belgisiz ko‘rsatilgan
- **Manzil:** 145 berilgan, 204 so‘ralgan kattalik.
- **Takrorlash:** sahnadagi yozuvni shart bilan solishtiring.
- **Sabab:** belgi sahna turidan olingan, masaladan emas.
- **Tuzatish:** «= ?» faqat so‘ralgan kattalikda.
- **Oldin → keyin:** 145 va 204 → 0 va 1; bittasi 1.1 P10 da: «α = 15°» surgichdagi burchak, so‘ralgan eng kichik burchak emas.
- **Dalil:** `dalil/yorliq.json`, `natija/sahna-f-*.jsonl`.

### F10-140 · past · Berilgan 400 N va 420 N tarozida «?» bo‘lgan
- **Manzil:** 1.2 P06, 1.3 P07.
- **Takrorlash:** sahnani oching.
- **Sabab:** ortiqcha yashirish belgisi.
- **Tuzatish:** tarozi berilgan qiymatni ko‘rsatadi.
- **Oldin → keyin:** «?» → 400 N, 420 N.
- **Dalil:** `natija/sahna-f-*.jsonl`.

### F10-141 · o‘rta · Ikki rasm o‘rni almashib qolgan
- **Manzil:** 1.3 bayoni, 3- va 4-bo‘limlar, uch tilda.
- **Takrorlash:** rasmni ostidagi yozuv bilan solishtiring.
- **Sabab:** rasmlar almashgan.
- **Tuzatish:** rasmlar o‘z joyiga qo‘yildi, ovozi v2 qilib qayta yozildi.
- **Oldin → keyin:** 2 rasm × 3 til → mos.
- **Dalil:** `skrin/rasm-1-3.jpg`.

### F10-142 · past · UZ va RU sahifalarda surgich o‘nli nuqta bilan
- **Manzil:** 1 593 surgich.
- **Takrorlash:** surgichni suring: «0.25».
- **Sabab:** son tilga qarab yozilmagan.
- **Tuzatish:** o‘nli vergul.
- **Oldin → keyin:** 306 sahifa, 1 593 surgich → 0 xato.
- **Dalil:** `natija/til-t1.jsonl`, `natija/til-f.jsonl`.

### F10-143 · o‘rta · Eski yozuvda to‘rt bo‘lak tovush ustidan kesilgan
- **Manzil:** 1.5 P12, o‘zbekcha: shartning ikki gapi, bir maslahat va bir xato izohi.
- **Takrorlash:** bo‘laklarni ijro eting yoki tovush darajasini o‘lchang: xato izohidan faqat «…bo‘lganda to‘g‘ri» qismi eshitiladi.
- **Sabab:** bo‘lak chegarasi nutq ustiga tushgan: birinchi 20 ms dayoq −16…−31 dB, ikki bo‘lak tugashidan 50 ms oldin ham −17…−18 dB; xato izohining boshidan taxminan 1,9 s yo‘q.
- **Tuzatish:** to‘rt bo‘lak qayta yozildi (`ovoz/q/`), eski fayl saqlandi.
- **Oldin → keyin:** bo‘lak boshidagi tovush: −16…−31 dB → −80 dB dan past.
- **Dalil:** `dalil/kesik.json`.

### F10-144 · o‘rta · Eski yozuvlarda formula belgilari o‘qilmagan
- **Manzil:** mashq va masala ovozlari, uch tilda.
- **Takrorlash:** 2.1 P07 ning «2πR₁ν₁ = 2πR₂ν₂» maslahatini tinglang: 1,3 s, to‘liq o‘qilsa 3,4 s bo‘lishi kerak.
- **Sabab:** formula belgilari matnga aylantirilmasdan o‘qitilgan.
- **Tuzatish:** formulalar ma’nosi bilan yozilib, qayta o‘qitildi.
- **Oldin → keyin:** 1146 matn → to‘liq o‘qiladi.
- **Dalil:** `dalil/yangi_nutq.csv`.

### F10-145 · o‘rta · Birlik harflab o‘qilgan
- **Manzil:** mashq va masala ovozlari, ko‘proq ruscha.
- **Takrorlash:** ruscha 2.3 M01 shartidagi «Н·м²/кг²» ni tinglang.
- **Sabab:** birlik so‘z bilan yozilmagan.
- **Tuzatish:** birliklar so‘z bilan qayta yozildi.
- **Oldin → keyin:** 173 matn → to‘liq o‘qiladi.
- **Dalil:** `dalil/yangi_nutq.csv`.

### F10-178 · o‘rta · Eski yozuvlarda formula harfi noto‘g‘ri aytilgan yoki belgisi tushib qolgan
- **Manzil:** mashq va masala maslahatlari, xato izohlari va ikki shart: 209 yozuv (o‘zbekcha 103, ruscha 73, inglizcha 33).
- **Takrorlash:** 4.2 M02 dagi «T = 2π√(l/g)» maslahatini tinglang: «π» aytilmaydi; 3.2 M02 dagi «2F = mg» o‘zbekchada «ikki farad», inglizchada «two farads» deb o‘qiladi.
- **Sabab:** ovozdan oldingi matn almashtirishi raqamga tutashgan harfni tanimagan: yunon harfi, daraja, shtrix yoki indeks tashlab ketilgan, lotin harfi esa birlik deb yoki o‘z nomisiz o‘qilgan.
- **Tuzatish:** 209 yozuv ma’nosi bo‘yicha qayta yozildi (`ovoz/q/`), eski fayllar saqlandi. Yakuniy qayta sinov yangi yozuvlarning 8 tasi 6 sahifaga (`mashq-4-6`, `ru-mashq-4-6`, `mashq-5-3`, `lab-8-2` uch tilda) ulanmay qolganini ko‘rsatdi, ular ham ulandi.
- **Oldin → keyin:** belgi aytilmagan 82, harf birlik deb o‘qilgan 45, harf o‘z nomisiz aytilgan 81, indeks qo‘shib o‘qilgan 6 (ba’zi yozuvda ikki xili bor) → hammasi to‘liq o‘qiladi.
- **Dalil:** `dalil/formula_nutq.csv`, `natija/q-ulangan-oldin.json`, `natija/q-ulangan-f.json`.

### F10-147 · past · Ikki joyda alifbo xatosi
- **Manzil:** `js/p-4-7-masala.js` («m в км»), `js/p-5-5-mashq.js` («Celsiy»).
- **Takrorlash:** matnni o‘qing.
- **Sabab:** aralash alifbo.
- **Tuzatish:** «м в км», «Selsiy».
- **Oldin → keyin:** 2 → 0.
- **Dalil:** eski nusxalar: `asl-fayllar-2.zip`.

### F10-148 · o‘rta · Fizika, atama va uslub xatolari matnda
- **Manzil:** 51 mavzuning uch tildagi matni, savol, izoh va maslahatlari.
- **Takrorlash:** `tahrir.csv` dagi har qatorda eski va yangi matn bor.
- **Sabab:** uch til bir-biriga va hisobga solishtirilmagan.
- **Tuzatish:** 999 ta tuzatish, har biri sababi bilan.
- **Oldin → keyin:** 999 joy → tuzatildi.
- **Dalil:** `tahrir.csv`.

### F10-149 · yuqori · Xavfsizlik matnida noto‘g‘ri telefon raqami
- **Manzil:** 7.2 va 7.4, uch tilda (matn va ovoz).
- **Takrorlash:** uzilgan sim haqidagi qoidani o‘qing: «104».
- **Sabab:** 104 — gaz avariya xizmati.
- **Tuzatish:** elektr tarmoqlari aloqa markazi 1154, qutqaruv xizmati 1050.
- **Oldin → keyin:** 104 → 1154 va 1050.
- **Dalil:** manbalar: [104 va 1050](https://oldmy.gov.uz/oz/life-situations/14), [1154](https://het.uz/).

### F10-150 · o‘rta · 2.2 M02 xulosasida to‘g‘ri variant yo‘q edi
- **Manzil:** `mashq-2-2`, uch tilda.
- **Takrorlash:** xulosa savolini mustaqil yeching.
- **Sabab:** variantlar masala soniga mos emas.
- **Tuzatish:** to‘g‘ri variant kiritildi.
- **Oldin → keyin:** 0 ta to‘g‘ri variant → 1 ta.
- **Dalil:** `tahrir.csv`.

### F10-153 · yuqori · 1.1 laboratoriyasida m₃ katagi bo‘sh yoki son bo‘lmasa, tekshirish tugmasi javobsiz qolgan
- **Manzil:** `lab-1-1`, uch tilda.
- **Takrorlash:** jadvalda m₃ ni bo‘sh qoldirib yoki «abc» yozib, «Jadvalni tekshirish»ni bosing.
- **Sabab:** `js/lab.js` F₃ ni tekshirishda bo‘sh qiymatdan kuch hisoblab, xato bilan to‘xtagan.
- **Tuzatish:** avval m₃ manfiy bo‘lmagan son ekani tekshiriladi.
- **Oldin → keyin:** konsolda xato, xabar yo‘q → katak qizil bo‘ladi va maslahat chiqadi (bo‘sh, harf va manfiy son).
- **Dalil:** `dalil/lab11.json`.

### F10-154 · past · 1.1 laboratoriyasi maslahatlarida «Строка / Row» so‘zi ortiqcha takrorlangan
- **Manzil:** `ru-lab-1-1`, `en-lab-1-1`.
- **Takrorlash:** jadvalni noto‘g‘ri to‘ldirib, «Проверить таблицу»ni bosing: «Строка 1. Строка Пересчитайте…».
- **Sabab:** tarjimon bir necha qatorni bitta matn deb o‘qigan.
- **Tuzatish:** `js/til.js` har qatorni alohida tarjima qiladi.
- **Oldin → keyin:** «Строка 1. Строка Пересчитайте» → «Строка 1. Пересчитайте»; 12 ta maslahat qatori × 3 til mos.
- **Dalil:** `dalil/lab11.json`.

### F10-155 · yuqori · Telefonda to‘liq ekranga yoyilgan 3D sahna yopilmasdi
- **Manzil:** `mashq-N-N`, `masala-N-N`, uch tilda (306 sahifa); to‘liq ekran interfeysi yo‘q brauzerda, masalan iPhone Safari.
- **Takrorlash:** sahna ostidagi «⛶» tugmasini bosing, so‘ng yopishga urinib ko‘ring.
- **Sabab:** bunday brauzer uchun yozilgan zaxira usul sahnani butun oynaga yoyadi va yopadigan tugmaning ustini ham qoplaydi.
- **Tuzatish:** `css/masala.css`: yoyilgan holatda «⛶» o‘ng yuqori burchakda, sahna ustida turadi.
- **Oldin → keyin:** ikkinchi bosish 3 s kutilganda ham tugmaga yetmadi → sahna yopiladi (telefon va kompyuter o‘lchamida).
- **Dalil:** `dalil/keng.json`, [rasm](skrin/keng.jpg); iPhone Safari bu interfeysni qo‘llamaydi: [MDN moslik ma’lumoti](https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/Element.json).

### F10-156 · o‘rta · 1.2–8.4 laboratoriyalarida «To‘liq ekran» tugmasi iPhone’da ishlamasdi
- **Manzil:** `lab-N-N` va u joylangan `mavzu-N-N` (1.2–8.4), uch tilda.
- **Takrorlash:** to‘liq ekran interfeysi yo‘q brauzerda tugmani bosing.
- **Sabab:** `js/lab4.js` da 1.1 dagi (`js/lab.js`) zaxira usul yo‘q edi.
- **Tuzatish:** zaxira usul qo‘shildi: bayon ichida laboratoriya oynaga yoyiladi va «✕» bilan yopiladi. Alohida ochilgan laboratoriya sahifasida bunday brauzerda tugma ko‘rsatilmaydi, chunki sahna allaqachon butun oynada.
- **Oldin → keyin:** bosilganda hech narsa bo‘lmagan → ochiladi va yopiladi.
- **Dalil:** `dalil/keng.json`.

### F10-157 · past · Birliksiz kattalikda grafik o‘qi nomidan keyin ortiqcha vergul
- **Manzil:** `lab-3-1` (tg α₀), `lab-4-6` («son»), uch tilda.
- **Takrorlash:** laboratoriyada «O‘zim bajaraman» rejimini oching, grafikka qarang: «tg α₀,».
- **Sabab:** `js/lab4.js` birlik bo‘sh bo‘lsa ham vergul qo‘ygan.
- **Tuzatish:** vergul faqat birlik bor joyda yoziladi.
- **Oldin → keyin:** «tg α₀, » → «tg α₀».
- **Dalil:** `natija/lab-f.jsonl`.

### F10-158 · o‘rta · O‘qituvchi sahifasidagi javoblar kaliti dars bilan mos emas
- **Manzil:** `oqituvchi`, `ru-oqituvchi`, `en-oqituvchi`: 2.1, 2.5, 3.3, 6.2, 7.1.
- **Takrorlash:** 2.5 bo‘limini oching: Saturn savoliga «26,2 km/s», darsda va dasturda esa 25 km/s.
- **Sabab:** kalit alohida yozilgan, darsdagi oxirgi qiymatlar bilan solishtirilmagan.
- **Tuzatish:** besh joy darsga moslandi: Saturn tezligi, 2.1 T07 davri, 7.1 M06 nomi, 6.2 savoli, 3.3 topshirig‘ining o‘zbekcha gapi.
- **Oldin → keyin:** 26,2 → 25 km/s; 8,89 → 8,88 s. Qayta solishtirish: 1 365 sonli savol, 2 754 mashq va masala, 1 050 yozma topshiriq, og‘ish 0.
- **Dalil:** `natija/oqituvchi.json`, `dalil/umumiy_farq.json`.

### F10-160 · past · 1.1 laboratoriyasida 3D sahna klaviatura bilan burilmagan
- **Manzil:** `lab-1-1`, uch tilda.
- **Takrorlash:** Tab bilan sahnaga o‘tishga urinib ko‘ring.
- **Sabab:** boshqa 50 laboratoriyada bor boshqaruv `js/lab.js` da yo‘q edi.
- **Tuzatish:** sahna Tab bilan tanlanadi, strelkalar buradi, + va − yaqinlashtiradi (50 laboratoriyadagi bilan bir xil).
- **Oldin → keyin:** tanlanmaydi → buriladi va yaqinlashadi, uch tilda.
- **Dalil:** `natija/bosh-f.jsonl`.

### F10-161 · past · Ikki laboratoriyada bosilganda hech narsa qilmaydigan tugma
- **Manzil:** `lab-2-3`, `lab-3-3` (va shu mavzular bayoni ichida), uch tilda.
- **Takrorlash:** «Avval kuzataman» rejimida «Tajribani boshlash»ni bosing.
- **Sabab:** bu modellarda jarayon vaqtga bog‘liq emas, tugma esa hamma laboratoriyada bir xil chiqqan.
- **Tuzatish:** kuzatish rejimida tugma ko‘rsatilmaydi. Mustaqil tajribada u qoladi, chunki o‘lchovni oladi.
- **Oldin → keyin:** bosilsa ham o‘zgarish yo‘q → keraksiz tugma yo‘q, o‘lchov tugmasi ishlaydi.
- **Dalil:** `natija/bosh-f.jsonl`.

### F10-162 · o‘rta · 3D sahnaning ekran o‘quvchi uchun nomi yo‘q
- **Manzil:** 153 laboratoriya.
- **Takrorlash:** ekran o‘quvchi dastur bilan sahnaga o‘ting: «rasm», nomi aytilmaydi.
- **Sabab:** kanvasga nom berilmagan (mashq va masalalarda bor edi).
- **Tuzatish:** nom sifatida laboratoriya sarlavhasi berildi, sahifa tilida.
- **Oldin → keyin:** nomsiz → 153/153 nomli.
- **Dalil:** `natija/lab-f.jsonl`.

### F10-163 · past · «Natijalarim» sahifasida ikki masala ko‘nikmalar jadvaliga kirmagan, ikki nom eskirgan
- **Manzil:** `natijalarim`, `ru-natijalarim`, `en-natijalarim`.
- **Takrorlash:** 1.2 P01 va P02 ni yeching, so‘ng ko‘nikmalar jadvalini oching.
- **Sabab:** ro‘yxat alohida saqlanadi.
- **Tuzatish:** P01 va P02 mos ko‘nikmaga qo‘shildi, 7.1 M06 (uch til) va 5.9 P06 (ruscha) nomlari yangilandi.
- **Oldin → keyin:** 2 700 nom va 597 ko‘nikma qatori darslik bilan solishtirildi: og‘ish 7 → 0.
- **Dalil:** `natija/natijalarim.json`, `natija/umum-f.json`.

### F10-164 · o‘rta · Bosh sahifada tungi rejimda mavzu tugmasining matni xira
- **Manzil:** `index`, `ru-index`, `en-index`: 51 mavzuning birinchi tugmasi.
- **Takrorlash:** tungi rejimni yoqing va mavzu tugmasini o‘qing.
- **Sabab:** oq matn och ko‘k fonda.
- **Tuzatish:** tungi rejimda fon to‘qlashtirildi (`css/f10.css`).
- **Oldin → keyin:** kontrast 3,68 → 5,17 (talab 4,5).
- **Dalil:** `natija/umum-f.json`.

### F10-165 · past · «Darslik haqida» sahifasida mayda nomuvofiqliklar
- **Manzil:** `haqida`, `ru-haqida`, `en-haqida`.
- **Takrorlash:** manbalar jadvalini bayon bilan solishtiring.
- **Sabab:** jadval alohida yozilgan.
- **Tuzatish:** ruscha 3.5 da aralash alifboli «НASA» tuzatildi, 5.2 nomi bayondagidek yozildi, ovozli bayon haqida ikki gap qo‘shildi.
- **Oldin → keyin:** 50 manba × 3 til: og‘ish 2 → 0.
- **Dalil:** `natija/haqida.json`.

### F10-167 · yuqori · Surgich o‘zgarsa ham 3D sahnaning shakli va strelkalari o‘zgarmagan
- **Manzil:** 28 laboratoriya (1.3–1.5, 2.1–2.4, 2.6, 3.1, 3.2, 3.4–3.6, 4.1–4.3, 4.5, 4.6, 5.2, 5.4–5.9, 6.1, 6.2, 6.4) va surgichli 499 kartaning 195 tasi, uch tilda.
- **Takrorlash:** 4.3 laboratoriyasida ip uzunligini 0,4 m ga qo‘ying: son o‘zgaradi, sahnadagi ip 1 m ligicha qoladi.
- **Sabab:** sahna bir marta, boshlang‘ich qiymatlar bilan qurilgan; strelkalar esa har safar bir xil uzunlikka keltirilgan.
- **Tuzatish:** `js/lab4.js`, `js/masala.js`: o‘lcham surgich bilan qayta quriladi, strelka masshtabi tajriba davomida o‘zgarmaydi, kattalik nol bo‘lsa, strelka chizilmaydi; narvon sirpansa, ishqalanish kuchi μN dan oshmaydi.
- **Oldin → keyin:** surgichga mos sahna: laboratoriya 22/50 → 50/50, karta 304/499 → 499/499; strelka uzunliklari mustaqil hisob bilan solishtirildi.
- **Dalil:** `dalil/parametr.json`, `natija/qayta-g.jsonl`, `natija/qaytak-f-*.jsonl`, `natija/qayta2-*.jsonl`, `natija/mutanosib-*.json`, `skrin/3d-*.jpg`.

### F10-168 · o‘rta · Masala bosqichi yoki namoyish bo‘lagidagi strelkalar umuman chiqmagan
- **Manzil:** 5.7, 5.8, 6.2, 6.3, 7.1–7.5 mashq va masalalari: 54 kartada 61 bosqich; `lab-5-5` namoyishining ikki, `lab-4-8` namoyishining bitta bo‘lagi.
- **Takrorlash:** 7.1 P01 da kuchlar bosqichiga o‘ting: matn F₁ va F₂ haqida, sahnada strelka yo‘q.
- **Sabab:** bitta bosqichda ikki strelka vergul bilan bitta nomga qo‘shib yozilgan.
- **Tuzatish:** `js/masala.js` nomlarni ajratib o‘qiydi; `js/l-5-5.js` da hajm strelkasining nomi to‘g‘rilandi, `js/l-4-8.js` da sahnada yo‘q kuch strelkasi o‘rniga amplituda strelkasi so‘raladi.
- **Oldin → keyin:** strelkasi chiqmagan masala bosqichi 61 → 0 (191 so‘rov), namoyish bo‘lagi 3 → 0 (300 bo‘lak).
- **Dalil:** `dalil/parametr.json`, `natija/qatoroq-eski.jsonl`, `natija/qatoroq-q-*.jsonl`, `natija/blok-eski.jsonl`, `natija/blok-q.jsonl`.

### F10-169 · o‘rta · Tajriba boshlanmasdan panel va sahna ikki xil holatni ko‘rsatgan
- **Manzil:** `lab-3-1`, `lab-5-1`, `lab-5-7`, `lab-5-9`, `lab-7-1`…`lab-7-4`, `lab-7-6`, `lab-7-7`, `lab-8-2`…`lab-8-4` va shu modelli kartalar.
- **Takrorlash:** 8.2 ni oching: panelda 1,000 A, sahnadagi ampermetrda 0 A.
- **Sabab:** panel natijani, sahna esa jarayon boshini chizgan.
- **Tuzatish:** tinch holatda sahna ham natija holatini chizadi; «Tajribani boshlash» bosilsa, jarayon boshidan ko‘rsatiladi.
- **Oldin → keyin:** 13 laboratoriyada farq → 0.
- **Dalil:** `natija/qayta2-*.jsonl`, `skrin/3d-*.jpg`.

### F10-170 · o‘rta · Mustaqil tajribada noma’lum modda noto‘g‘ri nom bilan ochib qo‘yilgan
- **Manzil:** `lab-5-2`, uch tilda.
- **Takrorlash:** «Endi o‘zim» rejimiga o‘ting: «H₂O, M = 18 g/mol» yozilgan, to‘g‘ri javob esa boshqa modda.
- **Sabab:** yozuv boshlang‘ich moddadan qolgan.
- **Tuzatish:** `js/l-5-2.js`: noma’lum modda «?» va «M = ? g/mol» deb yoziladi.
- **Oldin → keyin:** noto‘g‘ri nom → «?».
- **Dalil:** `skrin/3d-*.jpg`.

### F10-171 · past · 3D sahnaning masshtabi va sekinlashtirilgani aytilmagan
- **Manzil:** 153 laboratoriya, 150 mashq va 150 masala sahifasi (1.2–8.4).
- **Takrorlash:** laboratoriyada «Model shartlari»ni, masala sahifasida karta ustidagi izohni o‘qing.
- **Sabab:** laboratoriyada faqat fizik farazlar yozilgan, masala sahifalarida izoh bo‘lmagan.
- **Tuzatish:** har laboratoriyaga «Sahna masshtabi» jumlasi qo‘shildi: nima haqiqiy nisbatda, nima kattalashtirilgan yoki sekinlashtirilgan, strelka uzunligi nimani bildiradi; mashq va masala sahifalariga strelka masshtabi va «= ?» belgisi haqida izoh yozildi.
- **Oldin → keyin:** 0 → 153 laboratoriya va 300 mashq-masala sahifasi; sonlar sahnadan o‘lchangan masshtab bilan solishtirildi.
- **Dalil:** `natija/mutanosib-f.json`, `natija/mutanosib-karta-f.json`.

### F10-172 · o‘rta · Chekka qiymatda jism yoki strelka kadrdan chiqib ketgan
- **Manzil:** `lab-1-5` (v = 5 m/s), `lab-2-6` (v₁ = 0,8 m/s), `lab-4-5` (λ = 3 m), `lab-4-7`, `lab-5-5`, `lab-6-1` (porshen 12 l da to‘xtagan) va bir qator kartalar.
- **Takrorlash:** 2.6 da v₁ ni 0,8 m/s ga qo‘yib, tajribani boshlang: aravacha kadrdan chiqib ketadi.
- **Sabab:** kamera va o‘lchamlar faqat boshlang‘ich qiymatga moslangan.
- **Tuzatish:** kamera va masshtab surgichning chekka qiymatlarini ham qamraydi.
- **Oldin → keyin:** birinchi tuzatishdan keyin kadrdan chiqqan: 1 laboratoriya va 33 karta; yakunda 1366×768 da 0 va 0, 390×844 da 0 va 0.
- **Dalil:** `dalil/parametr.json`.

### F10-173 · o‘rta · Simob sathi idish tubidan pastda chizilgan
- **Manzil:** 5.7 P04, uch tilda.
- **Takrorlash:** kartani oching: naychalarda simob ko‘rinmaydi, h strelkasi idishdan pastga chiqqan.
- **Sabab:** sahna faqat suvning ko‘tarilishi uchun mo‘ljallangan.
- **Tuzatish:** simob uchun idish va naychalar chuqurlashtirildi, simob yarim shaffof, chizg‘ich pastga qaratildi.
- **Oldin → keyin:** sath ko‘rinmagan → uch naychadagi pasayish ko‘rinadi, tor naychada ko‘proq.
- **Dalil:** `skrin/3d-*.jpg`.

### F10-174 · o‘rta · 1.1 masalalari sahnasida strelkalar masshtabi har xil, katta burchakda chiroq kadrdan chiqqan
- **Manzil:** 1.1 M03, M04, P01, P06, P07, P08, P10, P12, uch tilda.
- **Takrorlash:** P01 da burchakni 60° ga qo‘ying: osma chiroq yo‘l sathidan pastga tushadi; P06 da N strelkasi Fₓ va F_y dan 1,6 marta kichik masshtabda.
- **Sabab:** kuchlar alohida-alohida qisqartirilgan, kamera faqat boshlang‘ich holatga moslangan; P12 surgichi 12°–75°, matnda esa 10°–80°.
- **Tuzatish:** `js/masala.js`: bitta sahnadagi kuchlar bitta masshtabda, ip va chiroq kadr ichida qoladi; `masala-1-1.html` (uch til): P12 surgichi 10°–80°.
- **Oldin → keyin:** kadrdan chiqqan yoki masshtabi har xil 8 karta → 0; surgichning besh holatida mustaqil hisob bilan solishtirildi.
- **Dalil:** `natija/karta11-a.json` (oldin), `natija/karta11-f.json`, `natija/karta11-f390.json`.

### F10-175 · o‘rta · Bosqich kamerasi so‘ralgan strelkani yoki jismning o‘zini kesib qo‘ygan
- **Manzil:** 241 bosqich, 231 karta (1.1–8.4), uch tilda.
- **Takrorlash:** 2.2 M05 ni oching va «Masalani tinglash»ni bosing: yaqin kadrda avtomobil umuman ko‘rinmaydi, belgilar chetga yopishib qoladi.
- **Sabab:** yaqin kamera qo‘zg‘almas, jism esa harakatlanadi; kadr strelkalarga moslanmagan.
- **Tuzatish:** `js/masala.js`, `js/lab4.js`: kamera so‘ralgan strelka va burchak harakatning butun davrida kadrda qoladigan eng kichik masofaga suriladi; hammasi sig‘sa, kamera o‘zgarmaydi. Tuzatishning birinchi ko‘rinishi shkala va grafikka yaqinlashtiradigan tugmalar kadrini ham surib yuborgan (masalan, 1.1 M02 da dinamometr shkalasi ko‘rinmay qolgan); bu chop etilmasdan topildi va tuzatildi: endi bu tugmalar muallif belgilagan kadrni aynan ko‘rsatadi, bosqich kamerasi esa shu kadrni kesmaydi.
- **Oldin → keyin:** 241 → 0 bosqich (918 karta, 1 428 strelkali bosqich, ikki ekran o‘lchami); laboratoriya namoyishi: 25 → 0 blok; uch tilda 66 444 kamera holati tekshirildi, kesilgan kadr 0.
- **Dalil:** `dalil/kadr_oldin.json`, `natija/qatoroq-q*.jsonl`, `natija/blok-*.jsonl`, `natija/kamera-sub-*.json`, `skrin/3d-*.jpg`.

### F10-176 · o‘rta · Sahna masala matniga zid
- **Manzil:** 1.2 P11, 1.3 P04, 1.3 P12, 8.4 P01, 1.1 P10, uch tilda.
- **Takrorlash:** 1.3 P04: matnda «yashik sirpanib to‘xtadi», sahnada esa yashik qimirlamaydi va F_ishq chiqmaydi; 8.4 P01: matnda ampermetr strelkasi 14-bo‘linmada, sahnada kalit ochiq va 0,000 A.
- **Sabab:** sahna ma’lumotida boshlang‘ich tezlik yo‘q, zanjir ochiq qo‘yilgan, 1.2 P11 da «massasi noma’lum» yashikka «20 kg» yozilgan, 1.1 P10 mavjud bo‘lmagan strelkani so‘ragan.
- **Tuzatish:** `js/p-1-2-masala.js`, `js/p-1-3-masala.js`, `js/p-8-4-masala.js`, `js/masala.js`: yashik 3 m/s (P12 da 2,5 m/s) tezlikda boshlab, ishqalanish bilan to‘xtaydi; zanjir yopiq (I = 1,4 A), ampermetrda «? A»; 1.1 P10 da T va α ko‘rsatiladi.
- **Oldin → keyin:** 5 karta → 0; to‘xtash yo‘li 1,5 m, 1,5 m va 0,78 m — masala javobiga mos.
- **Dalil:** `skrin/3d-*.jpg`; oldingi holat: `git show b229bcf:js/p-1-3-masala.js`.

### F10-177 · past · Sayyora radiusi strelkasi sayyora chetidan oshib ketgan
- **Manzil:** 2-bobdagi orbita sahnalari, uch tilda.
- **Takrorlash:** 2.3 M03 ni oching: R strelkasi markazdan boshlanib, sayyora chetidan taxminan 30 % uzun ko‘rinadi.
- **Sabab:** strelka sayyora oldidagi tekislikda chizilgan, perspektiva uni kattalashtirgan.
- **Tuzatish:** strelka markaz tekisligiga ko‘chirildi.
- **Oldin → keyin:** uchi sayyora chetiga to‘g‘ri keladi.
- **Dalil:** `skrin/3d-*.jpg`.

### F10-179 · o‘rta · 3D sahna ochilmagan qurilmada masala shartini pauza qilib bo‘lmasdi
- **Manzil:** mashq daftari va masalalar, uch tilda (306 sahifa).
- **Takrorlash:** 3D (WebGL) o‘chirilgan brauzerda 2.3 mashqlarini oching, «Shartni tinglash»ni, so‘ng «Pauza»ni bosing: ovoz to‘xtamaydi, shart boshidan qayta o‘qiladi.
- **Sabab:** tugma pauzani faqat 3D sahnasi ochilgan kartada bajargan; sahna ochilmasa, bosishni yangi tinglash deb olgan.
- **Tuzatish:** `js/masala.js`: pauza endi shart o‘qilayotganiga qarab ishlaydi, 3D sahnaga bog‘liq emas.
- **Oldin → keyin:** 3D’siz brauzerda pauzasi ishlamagan sahifa: 306/306 → 0/306.
- **Dalil:** `natija.zip`: webglsiz-oldin.jsonl, webglsiz-f.jsonl.

### F10-180 · o‘rta · Ovoz hali yuklanayotganda bosilgan «Pauza» bajarilmasdi
- **Manzil:** mashq daftari, masalalar va laboratoriya namoyishi, uch tilda (459 sahifa).
- **Takrorlash:** sekin tarmoqda «Shartni tinglash» yoki «Ovozli namoyishni boshlash»ni, ovoz eshitilmasdan «Pauza»ni bosing: bir necha soniyadan keyin ovoz o‘zi boshlanadi.
- **Sabab:** pauza faqat yurayotgan ovozni to‘xtatgan, yuklash tugagach pauza holati tekshirilmagan. Laboratoriya namoyishining ikki bosqichi orasidagi 0,35 soniyada bosilgan pauza ham shu tarzda yo‘qolgan.
- **Tuzatish:** `js/masala.js`, `js/lab4.js`, `js/lab.js`: yuklash tugaganda ovoz pauzada qoladi va faqat «Davom etish» bosilganda yuradi. Tez-tez bosilganda konsolga chiqadigan `play() interrupted` xabari ham yo‘qoldi.
- **Oldin → keyin:** ovoz 1,2 soniya kechikib kelgan sinovda pauzasi yo‘qolgan sahifa: 18/18 → 0/54; bosqichlar orasidagi pauzasi yo‘qolgan laboratoriya: 2/6 → 0/18.
- **Dalil:** `natija.zip`: chekka-ovoz-oldin.jsonl, chekka-ovoz-f.jsonl.

### F10-181 · o‘rta · 3D sahna ochilayotganda qayta bosilgan tugma ovozni chalkashtirardi
- **Manzil:** mashq daftari va masalalar, uch tilda (306 sahifa).
- **Takrorlash:** 3D sahna sekin ochiladigan qurilmada «Shartni tinglash»ni ikki marta, ovoz boshlangach «Pauza»ni bosing: shart o‘zi boshidan boshlanib ketadi. Yoki birinchi masaladan keyin darhol ikkinchisining tugmasini bosing: avval birinchi masala ovozi eshitiladi.
- **Sabab:** sahna ochilishini kutgan har bir bosish keyin o‘z ovozini boshlagan, orada boshqa tugma bosilgani tekshirilmagan.
- **Tuzatish:** `js/masala.js`: sahna ochilgach, shu masala allaqachon o‘qilayotgan yoki boshqa masala tanlangan bo‘lsa, eski bosish bekor qilinadi.
- **Oldin → keyin:** sahna 1,8 soniya kechiktirilgan sinov: 13/24 → 0/72 vaziyat xato.
- **Dalil:** `natija.zip`: ikki-bosish-oldin.jsonl, ikki-bosish-f.jsonl.

### F10-182 · o‘rta · 3D sahna tayyor bo‘lguncha bosilgan tugma laboratoriyada yo‘qolardi
- **Manzil:** laboratoriya, uch tilda: 3D modeli alohida yuklanadigan 39 mavzu (117 sahifa).
- **Takrorlash:** laboratoriyani oching va 3D sahna chiqmasdan (odatda 1–2 soniya, sekin tarmoqda ko‘proq) «Ovozli namoyishni boshlash» yoki «O‘zim bajaraman»ni bosing: sahna chiqqanda namoyish to‘xtaydi yoki rejim orqaga qaytadi. 1.1 da namoyish davom etadi, lekin belgi birinchi gapga qaytib qoladi.
- **Sabab:** sahna yuklangach, panel har doim boshlang‘ich holatga qaytarilgan, foydalanuvchi tugma bosgani tekshirilmagan.
- **Tuzatish:** `js/lab4.js`, `js/lab.js`: tugma bosilgan bo‘lsa, panel holati saqlanadi, sahna esa shu holatga keltiriladi. Tugma bosilmagan odatdagi ochilish o‘zgarmagan.
- **Oldin → keyin:** sahna yuklanmasdan bosilgan tugma, 3D model 2,5 soniya kechiktirilgan sinov: 11/12 vaziyatda xato (eski versiya, 6 mavzu) → 0/234 (yangi versiya, hamma mavzu).
- **Dalil:** `natija.zip`: erta-bosish-oldin.jsonl, erta-bosish-f.jsonl.

### F10-183 · o‘rta · Masalalar tez almashtirilganda 3D oyna bo‘sh qolardi yoki oldingi masala ovozi eshitilardi
- **Manzil:** mashq daftari va masalalar, uch tilda (306 sahifa).
- **Takrorlash:** birinchi masalaning 3D sahnasi ochiq turganda ikkinchi va uchinchi masalaning «3D sahnani ochish» tugmasini ketma-ket bosing: birinchi masalada bo‘sh 3D oyna qoladi, uni qayta ochadigan tugma esa chiqmaydi. Birinchi masalaning 3D modeli yuklanmay qolsa va shu orada ikkinchi masala bosilsa, taxminan 2 soniya birinchisining ovozi eshitiladi.
- **Sabab:** kechikib yoki xato bilan tugagan ochilish o‘zidan keyin boshqa masala tanlanganini to‘liq tekshirmagan.
- **Tuzatish:** `js/masala.js`: faqat oxirgi tanlangan masala sahnasi ochiladi, eskirgan ochilish bekor bo‘ladi va uning tugmasi tiklanadi.
- **Oldin → keyin:** ketma-ket uch sahna va yuklanmagan model: 24/24 → 0/72 vaziyat xato; tasodifiy tez bosishlar (3D model 0–1,6 soniya kechikadi, 8 foizi yuklanmaydi): 71/128 → 0/384 turkumda xato. Qo‘shimcha 640 turkumda (bir qismida modellarning 35 foizi yuklanmaydi): 0 xato.
- **Dalil:** `natija.zip`: ikki-bosish-oldin183.jsonl, ikki-bosish-f.jsonl, tasodif-oldin.jsonl, tasodif-f.jsonl, tasodif-k1.jsonl, tasodif-k2.jsonl.

### F10-184 · past · Surgichdagi son va 3D sahnadagi qiymat har xil bo‘lib qolishi mumkin edi
- **Manzil:** 8.1 P03 va 8.4 P01, uch tilda; sahna ochilayotganda surilgan surgich — mashq daftari va masalalar.
- **Takrorlash:** 8.4 P01 ni oching: surgichda 10 Ω, sahnada 4 Ω; 8.1 P03 da sahna 0,1 V dan, surgich esa 0,2 V dan boshlanadi. Boshqa masalada 3D sahna ochilayotganda surgichni ikki marta suring: surgich boshlang‘ich joyiga qaytadi, sahna esa surilgan qiymatda qoladi. Shunga o‘xshash holat boshqa masalaning modeli yuklanmay qolganda «Shartdagi holatga qaytarish» bosilsa ham bo‘lgan.
- **Sabab:** 8.4 P01 da F10-176 tuzatilganda sahna qiymati o‘zgargan, sahifadagi surgichning boshlang‘ich qiymati esa eskicha qolgan; 8.1 P03 da surgich oralig‘i sahna qiymatini qamrab olmagan; ochilish vaqtidagi surishda faqat birinchi qiymat eslab qolingan, qaytarish tugmasi esa sahna qaysi masalaniki ekanini emas, oxirgi bosilgan masalani tekshirgan.
- **Tuzatish:** `masala-8-4.html`, `ru-masala-8-4.html`, `en-masala-8-4.html`: 10 → 4; `masala-8-1.html`, `ru-masala-8-1.html`, `en-masala-8-1.html`: eng kichik qiymat 0,2 → 0,1; `js/masala.js`: sahna ochilganda surgichning oxirgi qiymati olinadi. Shartdagi son surgichning ikki qadami orasiga tushadigan 90 joyda ekran o‘quvchi dastur uchun ham aniq son yozildi.
- **Oldin → keyin:** boshlang‘ich qiymati sahnaga mos kelmagan surgich: 6 → 0 (1 593 surgich tekshirildi); yuklanish paytida surish va qaytarish: 22/22 → 0/66 vaziyat xato.
- **Dalil:** `natija.zip`: surgich-f.jsonl, ikki-bosish-oldin183.jsonl, ikki-bosish-f.jsonl.

### F10-185 · past · 1.1 P04 da «grafikdan o‘qing» gapida kamera yopiq dinamometrga yaqinlashgan
- **Manzil:** 1.1 P04, uch tilda.
- **Takrorlash:** 1.1 masalalarida P04 ning «Shartni tinglash»ini bosing: ikkinchi gapda 3D sahna shkalasi yopilgan dinamometrni yaqindan ko‘rsatadi, u yerda o‘qiladigan son yo‘q.
- **Sabab:** masala ma’lumotida bu kartada tugmasi yo‘q kamera nomi yozilgan.
- **Tuzatish:** `js/masala.js`: kamera umumiy ko‘rinishda qoladi.
- **Oldin → keyin:** kartada yo‘q kamerani so‘ragan gap: 3 → 0 (8 262 gap tekshirildi).
- **Dalil:** `natija.zip`: surgich-f.jsonl.

### F10-186 · o‘rta · 3D sahnadagi sonlar masala shartidagidan farq qiladi, sahifa esa buni aytmagan
- **Manzil:** mashq daftari va masalalardagi 918 kartaning 301 tasi (asosan 4–8-boblar), uch tilda, 198 sahifa.
- **Takrorlash:** 8.1 P03 ni oching: shartda I = 14 A, sahnadagi ampermetrda 5,952 A, surgich ostidagi tugma esa «Shartdagi holatga qaytarish» deb atalgan. O‘quvchi asbobdagi sonni shartda berilgan son deb olishi mumkin.
- **Sabab:** sahnalar o‘z namuna sonlari bilan ishlaydi: ko‘p masalada shartdagi kattalik modelga sig‘maydi (5.4 P07 da hajm 2500 m³) yoki asbob javobni ochib qo‘yardi; sahifada bu haqda yozuv bo‘lmagan.
- **Tuzatish:** sahna ma’lumotlari o‘zgartirilmadi; shu kartalarga «Sahnadagi sonlar namuna, hisob uchun sonlarni shartdan oling» izohi qo‘shildi, ularning 263 tasidagi tugma «Boshlang‘ich holatga qaytarish» deb nomlandi (uch tilda).
- **Oldin → keyin:** izohsiz yoki tugma yozuvi mos bo‘lmagan karta: 301 → 0 har tilda (ekranda ko‘ringan sonlar brauzerda o‘qilib, shart bilan solishtirildi).
- **Dalil:** `natija.zip`: ekran-son-f.jsonl, ekran-son-f.json.

### F10-187 · o‘rta · 3D sahnadagi chizg‘ichda birlik yozilmagan, bo‘linmalari notekis raqamlangan
- **Manzil:** 150 sahifa (uch tilda), 19 mavzu: 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 2.2, 2.3, 2.5, 2.6, 3.2, 4.1, 4.2, 4.4, 4.8, 5.1, 5.7, 5.8, 7.1.
- **Takrorlash:** 1.5 laboratoriyasini oching: uzoqlik chizg‘ichida sonlar bor, birligi yo‘q, oralig‘i esa 1, 2 yoki 5 ga karrali emas; 7.1 da chizg‘ichning bir qismida har bo‘linma, boshqa qismida har beshinchisi raqamlangan.
- **Sabab:** chizg‘ich yasaydigan yordamchi birlikni yozmagan, bo‘linma qadamini uzunlikni o‘nga bo‘lib topgan.
- **Tuzatish:** `js/lab4.js`, `js/masala.js`: chizg‘ichda birlik sahifa tilida yoziladi, bo‘linma 1, 2 yoki 5 ga karrali, raqamlar bir xil oraliqda; prujina chizg‘ichi santimetrda.
- **Oldin → keyin:** xato topilgan sahna (bitta tilda): 228 → 0; yakunda 1 998 chizg‘ich o‘qildi, 1 599 tasida strelka uzunligi paneldagi son bilan mos.
- **Dalil:** `natija/shkala-oldin.json`, `natija/shkala-f.json`, `skrin/shkala-*.jpg`.

### F10-188 · o‘rta · Rezonans grafigi yukning harakatiga mos kelmagan
- **Manzil:** `lab-4-4`, 4.4 va 4.8 mavzulardagi rezonans sahnalari, uch tilda.
- **Takrorlash:** 4.4 laboratoriyasida chastotani 1,6 Hz ga qo‘yib, tajribani boshlang: yuk pastga tushayotganda grafikdagi nuqta boshqa fazada yuradi; chastota o‘zgarsa ham grafikdagi to‘lqinlar soni bir xil qoladi.
- **Sabab:** grafik har doim uchta to‘liq davrni chizgan, faza siljishi hisobga olinmagan.
- **Tuzatish:** `js/lab4.js`, `js/masala.js`: nuqta yukning siljishini ko‘rsatadi, grafikning vaqt oralig‘i o‘zgarmaydi, shuning uchun chastota oshsa, to‘lqinlar zichlashadi; `lab-4-4` izohiga shu haqda gap qo‘shildi, `lab-4-2` va `lab-7-3` izohlarida ham grafik o‘qi tushuntirildi.
- **Oldin → keyin:** fazasi yoki vaqt masshtabi xato sahna: 18 → 0; 2 484 nuqta yukning siljishi bilan solishtirildi.
- **Dalil:** `natija/shkala-oldin.json`, `natija/shkala-f.json`.

### F10-189 · o‘rta · Zaryadlangan shar sirtida asbob «0,00 kV/m» ko‘rsatgan
- **Manzil:** 7.3 P01, uch tilda.
- **Takrorlash:** 7.3 P01 ning 3D sahnasini oching: o‘lchagich shar sirtida turibdi, ekranda esa 0,00 kV/m. Sirtda maydon eng kuchli bo‘ladi.
- **Sabab:** masofa sahnadagi o‘rindan qayta hisoblangan, yaxlitlash xatosi uni radiusdan ozgina kichik qilib qo‘ygan, dastur esa shar ichi deb olgan.
- **Tuzatish:** `js/masala.js`, `js/lab4.js`: masofa berilgan qiymatning o‘zidan olinadi.
- **Oldin → keyin:** 0,00 → 20,7 kV/m (kq/R², q = 45 nC, R = 14 sm); barcha sahnalarda 23 232 ekran soni mustaqil hisob bilan solishtirildi, mos kelmagani 0.
- **Dalil:** `natija/asbob-oldin.json`, `natija/asbob-f.json`.

### F10-190 · o‘rta · Ruscha masalalarda 3D ekran birliklari yana lotincha, inglizchada chizg‘ich sonlari vergulli bo‘lib qolgan
- **Manzil:** mashq daftari va masalalar: ruscha 79 sahifa (618 karta), inglizcha 19 sahifa (95 karta).
- **Takrorlash:** 2026-12-29 dagi oraliq versiyada `ru-mashq-7-3.html` sahnasini oching: «24,7 kV/m», laboratoriyada esa «24,7 кВ/м».
- **Sabab:** bu auditning o‘z xatosi: F10-142 tuzatilganda surgich soni uchun qo‘shilgan funksiyaga F10-117 dagi funksiya nomi berilgan, keyingisi avvalgisini bekor qilgan. Tillar sinovi matnni tekshirgan, 3D ekran ichidagi yozuvni esa tekshirmagan.
- **Tuzatish:** `js/masala.js`: funksiyaga alohida nom berildi; endi har sahnadagi yozuvlar tili ham sinovda tekshiriladi.
- **Oldin → keyin:** boshqa til belgisi bor karta: ruscha 618 → 0, inglizcha 95 → 0.
- **Dalil:** `natija/sahna-til-oldin-*.json`, `natija/sahna-til-f-*.json`, `natija/asbob-f.json`.

### F10-191 · o‘rta · Sahnadagi modda yoki sayyora masaladagidan boshqa
- **Manzil:** 5.1 P06; 5.2 P09, P11, P12; 6.4 M03, P09; 2.4 M06; 2.5 M02, uch tilda.
- **Takrorlash:** 5.1 P06 ni oching: masala kislorod haqida, yorliqda «H₂O, M = 32 g/mol»; 5.2 P12 da noma’lum metall o‘rnida javobning o‘zi yozilgan (M = 56 g/mol); 6.4 M03 da issiq suv o‘rniga metall silindr tushadi; Yupiter Marsdagidek qizil, toshli.
- **Sabab:** sahna tayyor moddalar ro‘yxatidan eng yaqinini olgan, yorliq masala bilan solishtirilmagan.
- **Tuzatish:** `js/masala.js`, `js/p-5-2-masala.js`: kislorod balloni va O₂, kumush (Ag), glyukoza (C₆H₁₂O₆) yozildi, noma’lum metallda «?»; suv qo‘shiladigan ikki masalada suv ulushi tushadi; Yupiter yo‘l-yo‘l gaz sayyora ko‘rinishida. 1.1 dan boshqa 300 ta mashq va masala sahifasiga «3D sahna hodisaning umumiy modelini ko‘rsatadi, shuning uchun undagi jism yoki modda shartdagidan boshqacha ko‘rinishi mumkin» gapi qo‘shildi (masalan, 6.4 da tava va g‘isht masalalarida ham stakandagi suv isitiladi).
- **Oldin → keyin:** 8 karta → 0; 17 ta «modda» sahnasining yorlig‘i masala matni bilan bittalab solishtirildi.
- **Dalil:** `skrin/modda.jpg`.

### F10-192 · o‘rta · Polispast sahnasida arqon uchi yukdan n marta ko‘p yurmagan
- **Manzil:** 3.2 P05, P09, P10, M02, M04, uch tilda.
- **Takrorlash:** 3.2 P05 ning 3D sahnasini oching: yukni 4 ta arqon ko‘taradi, yuk 0,8 m ko‘tarilsa, arqon 3,2 m tortilishi kerak. Sahnada esa arqonning tortiladigan uchi yukdan atigi 1,15 marta ko‘p siljigan.
- **Sabab:** arqon uchi sahnadan chiqib ketmasligi uchun uning siljishi 1,15 marta bilan cheklab qo‘yilgan.
- **Tuzatish:** `js/masala.js`, `js/lab4.js`: arqon uchi yukdan aniq n marta ko‘p siljiydi; yo‘l uzun bo‘lsa, butun sahna kichraytirilgan masshtabda chiziladi va chizg‘ichdagi santimetrlar shunga mos yoziladi.
- **Oldin → keyin:** arqon va yuk yo‘llari nisbati n ga teng bo‘lmagan holat: 8/9 → 0/9.
- **Dalil:** `natija/yonalish-oldin.json`, `natija/yonalish-f.json`, `skrin/polispast.jpg`.

### F10-193 · o‘rta · O‘zgarmas kuch ta’siridagi zaryad yo‘l oxirida sekinlashgan
- **Manzil:** 7.4 P01, P02, P05, P06, P10, P11, M01, M02, M04; 7.5 P01, P02, P04, P06, P08, P09, M01, M02, M06, uch tilda.
- **Takrorlash:** 7.4 P01 ning 3D sahnasini oching: F strelkasi o‘zgarmaydi, zaryad esa yo‘lning ikkinchi yarmida sekinlashib to‘xtaydi.
- **Sabab:** harakatga silliq boshlanib, silliq to‘xtaydigan umumiy animatsiya qo‘yilgan.
- **Tuzatish:** `js/masala.js`, `js/lab4.js`: zaryad tinch holatdan tekis tezlanuvchan harakat qiladi, yo‘l vaqt kvadratiga mutanosib.
- **Oldin → keyin:** tezlanishi kuchga qarama-qarshi bo‘lib qoladigan sahna: 18/18 → 0/18; yakunda barcha mavzulardagi 968 sahna tekshirildi, 1 270 tezlik va 961 tezlanish yoki kuch strelkasi harakat bilan solishtirildi, izohsiz farq 0.
- **Dalil:** `natija/yonalish-oldin.json`, `natija/yonalish-f.json`.

### F10-194 · o‘rta · Ochiq idishdagi suv sahnada 100 °C dan ortiq qizigan
- **Manzil:** 6.4 P03, P04, P12, uch tilda.
- **Takrorlash:** 6.4 P03 ning 3D sahnasini oching va vaqt surgichini 400 s ga suring: ekranda 411,4 K, ya’ni 138 °C. P04 da massa 0,6 kg bo‘lganda 378,7 K, P12 da 400 s da 388,2 K.
- **Sabab:** harorat faqat Q = cmΔT bo‘yicha hisoblangan, qaynash chegarasi hisobga olinmagan.
- **Tuzatish:** P03 (suv qaynab ketadigan masala) da harorat 373 K da to‘xtaydi: `js/masala.js`, `js/lab4.js`, `js/p-6-4-masala.js`. P04 da massa surgichi 0,55 kg, P12 da vaqt surgichi 320 s bilan cheklandi, bu oraliqda suv qaynamaydi.
- **Oldin → keyin:** 373 K dan yuqori ko‘rsatkich: 12 → 0 (uch tilda).
- **Dalil:** `natija/asbob-oldin194.json`, `natija/asbob-f.json`.

### F10-195 · o‘rta · Bayon va kartalardagi 3D tasvirlar eski sahnadan olingan: yozuvga, tilga yoki hozirgi sahnaga mos emas
- **Manzil:** 50 ta mavzudagi 81 ta bayon tasviri, 918 ta mashq va masala kartasining muqovasi, 50 ta laboratoriyaning 3D ochilmaganda chiqadigan rasmi, uch tilda.
- **Takrorlash:** 7.1 mavzuni oching: «kuchlar teng va qarama-qarshi» yozuvi ustidagi rasmda kuch strelkalari yo‘q. 8.4 da «Kalit ochiq: tok yo‘q» yozuvi ustida yopiq zanjir, 0,500 A va 2,80 V. `ru-mavzu-2-1.html` da soat «2,36 s», `en-mavzu-2-1.html` da ham o‘nlik vergul.
- **Sabab:** rasmlar sahna tuzatilishidan oldin va faqat o‘zbekcha yozuv bilan olingan, uch tilda bitta fayl ishlatilgan. Strelkalar yozuvga qarab emas, masalaning oxirgi qadamidan olingan.
- **Tuzatish:** hamma tasvir yakuniy sahnadan qayta olindi, o‘lchami o‘sha 960×600. Bayon tasvirlarida strelka, kamera va payt yozuvga moslandi, «= ?» belgisi olib tashlandi. RU va EN sahifalarga alohida fayl (`-ru`, `-en`) qo‘yildi, `js/lab4.js` zaxira rasmni sahifa tilida so‘raydi. Rasm ostidagi yozuvlar o‘zgarmadi, chunki ular ovozda o‘qiladi.
- **Oldin → keyin:** yozuviga mos kelmagan bayon tasviri: 11 → 0 (81 tadan); RU va EN sahifalarda o‘zbekcha belgi, birlik yoki verguli bor tasvir: 1 701 ta joyda → 0; uch tildagi 243 ta bayon tasviri yozuvida aytilgan 94 belgidan 0 tasi rasmda topilmadi.
- **Dalil:** `dalil/rasm_oldin.json`, `natija/rasm-tek.json`, `natija/rasm-ula.json`, `skrin/rasm-oldin.jpg`, `skrin/rasm-keyin.jpg`.

### F10-196 · o‘rta · Fotosurat ostidagi yozuv va muqobil matn rasmga mos emas
- **Manzil:** 1.4, 2.4, 3.5, 5.4, 5.6, 6.1, 8.4 mavzularining 57 sahifasi, uch tilda.
- **Takrorlash:** 2.4 mavzuni oching: muzey zalida turgan kosmik kema surati ostida «Start» deb yozilgan, ekran o‘quvchisiga «Kosmik kema raketa tashuvchi bilan startda» deyilgan, ovozli bayon ham startni aytadi. 3.5 da aeroportda turgan samolyot qanoti «Uchayotgan samolyot qanoti» deb atalgan.
- **Sabab:** yozuvlar surat mazmuniga emas, mavzuga qarab yozilgan.
- **Tuzatish:** 8 ta suratning muqobil matni (63 joy) va 2 ta surat ostidagi yozuv (15 joy) rasmda ko‘ringan narsaga moslandi. Yozuvi o‘zgargan 2 ta bo‘lim (2.4 kirish, 6.1 ning 3-bandi) uch tilda qayta o‘qitildi, fayllari `-v2` bilan tugaydi. Suratlarning o‘zi o‘zgarmadi.
- **Oldin → keyin:** 125 ta fotosuratning hammasi (282 joy) yozuvi bilan solishtirildi: muqobil matni mos kelmagan surat 8 → 0, yozuvi mos kelmagani 2 → 0.
- **Dalil:** `dalil/surat.json`.

### F10-197 · o‘rta · 3D elektr sahnalarida simlar noto‘g‘ri yoki oxirigacha ulanmagan
- **Manzil:** 7.4–8.4 mavzularidagi 134 ta mashq va masala kartasi, 7.5–8.4 laboratoriyalari, uch tilda.
- **Takrorlash:** 7.6 laboratoriyasini oching: o‘lchagich simi kondensator plastinalarini teshib o‘tgan. 7.6 P09 da qo‘shimcha sim ketma-ket ulangan kondensatorlarni qisqa tutashtirgan. 8.1 da asboblarga bittadan sim kelgan. 8.3 da voltmetr reostatga ulangan, lekin kalit ochiqda EYuK ni ko‘rsatgan.
- **Sabab:** simlar ko‘rinish uchun chizilgan, sxema sifatida tekshirilmagan.
- **Tuzatish:** `js/masala.js`, `js/lab4.js`: besh turdagi sahnada simlar qayta yotqizildi. Voltmetr batareya qutblariga, C va U asboblari ikkala plastinaga ulandi, ketma-ket zanjir kondensatorlar orqali o‘tadi, 8.1 da A va V bitta korpusda. Shartida voltmetr rezistorga ulangan 8.4 P05 da u reostatda qoldi va kalit ochiqda 0 ni ko‘rsatadi (`js/p-8-4-masala.js`). 8.2 namoyishining birinchi gapi yangi ulanishga moslab uch tilda qayta o‘qitildi (`js/l-8-2.js`).
- **Oldin → keyin:** har sahnadagi simlardan sxema tuzib tekshirildi, ulanishida xato bor sahna: 140/141 → 0/141.
- **Dalil:** `natija/ulanish-oldin.json`, `natija/ulanish-f.json`, `skrin/ulanish-oldin.jpg`, `skrin/ulanish-keyin.jpg`.

### F10-198 · past · Ayrim strelkalar juda kalta yoki qaysi nuqtaga tegishli ekani aytilmagan
- **Manzil:** 2.2 P01, P02, P03, P08, P11, P12, M04; 2.5 P04, P06, M03, M06; 2.6 P04, P10, uch tilda.
- **Takrorlash:** 2.6 P10 ning 3D sahnasini oching: zarbadan keyingi u strelkasi ekranda 1,5 piksel, yo‘nalishi ko‘rinmaydi. 2.2 M04 da mashina ko‘prik bo‘ylab yuradi, N va mg strelkalari esa eng yuqori nuqtada turadi, bu haqda yozilmagan.
- **Sabab:** strelka uzunligi kattalikka mutanosib, shuning uchun o‘nlab marta kichik kattalik ko‘rinmay qolgan. Strelkalar bitta nuqta uchun hisoblangani kartada aytilmagan.
- **Tuzatish:** 4 ta kartada kalta strelka 4 yoki 10 marta uzaytirildi (`js/masala.js`, `js/p-2-2-masala.js`, `js/p-2-6-masala.js`) va yonida boshqa strelka bo‘lsa, bu kartada yozildi. 9 ta kartaga strelkalar qaysi nuqta uchun chizilgani yozildi.
- **Oldin → keyin:** 968 sahnadagi 2 273 strelka o‘lchandi. Yo‘nalishi ko‘rinmaydigan kalta strelka: 4 → 0; nuqtasi aytilmagan karta: 9 → 0.
- **Dalil:** `natija/tayanch-oldin.json`, `natija/tayanch-f.json`, `natija/strelka-izoh.json`.

### F10-159 · past · 39 mavzuning «Amaliy topshiriq» savoli faqat o‘qituvchi sahifasida edi
- **Manzil:** 2.5 va 3.1–8.4 mavzularining 117 bayoni, uch tilda.
- **Takrorlash:** `mavzu-3-1.html` ning 5-bo‘limini oching: amaliy topshiriq yo‘q, `oqituvchi.html` da esa uning savoli va javobi bor.
- **Sabab:** boshlang‘ich nusxada topshiriq faqat 12 mavzuning darsiga (1.1–2.4, 2.6) qo‘yilgan.
- **Tuzatish:** egasining qarori bilan har bir darsning «O‘lchash noaniqligi» bo‘limiga savol, javob maydoni va yechim qo‘shildi, ko‘rinishi avvalgi 12 darsdagidek. Savol ovozda ham o‘qiladi: shu bo‘limlar qayta yozildi (117 fayl, nomi `-v2` bilan tugaydi), eski yozuvlari olib tashlandi. Yangi savolning belgisi o‘z kaliti bilan saqlanadi (`js/darslik7.js`), shuning uchun oldin yechilgan savollarning ✓ belgisi siljimaydi.
- **Oldin → keyin:** amaliy topshirig‘i bor dars: 12/51 → 51/51 (har tilda). 39 javobning hammasi mustaqil hisobga mos. Eski nusxada yechilgan 498 savolning ✓ belgisi yangi nusxada o‘z joyida qoldi.
- **Dalil:** `dalil/amaliy.json`, `natija/amaliy-saqlash.json`, `natija/dars-mavzu-f-1.json`, `skrin/amaliy-oldin.jpg`, `skrin/amaliy-keyin.jpg`.

### F10-166 · past · «Darslik haqida» sahifasidagi buyruqlar ishlamasdi
- **Manzil:** `haqida.html`, `ru-haqida.html`, `en-haqida.html`, 8-bo‘lim.
- **Takrorlash:** loyiha papkasida `npm install` buyrug‘ini bering: `package.json` topilmaydi. Windows’da `python3 -m http.server 8010` ham «Python was not found» javobini beradi.
- **Sabab:** sahifalarning manba kodlari va yig‘ish sozlamasi papkada yo‘q; Windows’da Python odatda `python` nomi bilan o‘rnatiladi, `python3` buyrug‘i bo‘lmaydi.
- **Tuzatish:** egasining qarori bilan qayta yig‘ish qatori (`npm install`, `npm run build`, `npm test`) uch tildan olib tashlandi. Server buyrug‘i `python -m http.server 8010` ga almashtirildi, macOS va Linux uchun `python3` qavsda yozildi. 10-bo‘limdagi jadvalda dalil sifatida yozilgan `tests/…` fayllarining nomi muallifning 1.1 bo‘yicha oldingi hisobotidan qolgan, ular buyruq emas, shuning uchun tegilmadi.
- **Oldin → keyin:** ishlamaydigan buyruqli qator: har sahifada 2 → 0. Yangi buyruq Windows’da sinaldi: sahifa va MP3 ochildi.
- **Dalil:** `dalil/amaliy.json`, `skrin/amaliy-oldin.jpg`, `skrin/amaliy-keyin.jpg`.

### F10-199 · past · 5.8 ning ruscha bayonida ovoz sahifadagi bitta so‘zni aytmasdi
- **Manzil:** `ru-mavzu-5-8.html`, kirish bo‘limi.
- **Takrorlash:** kirish bo‘limini tinglang: sahifada «…и… капля отрывается» yozilgan, ovozda «капля» so‘zi yo‘q.
- **Sabab:** sahifadagi gap tahrirlangan, ovoz esa avvalgi matndan yozilgan.
- **Tuzatish:** bo‘lim sahifadagi matn bilan qayta yozildi (`ovoz/b/5-8/ru-kirish-v2.mp3`).
- **Oldin → keyin:** matni sahifadagidan farq qiladigan bo‘lak: 1 → 0 (8 196 bo‘lak solishtirildi).
- **Dalil:** `dalil/amaliy.json`, `audio.csv`.

### F10-200 · past · O‘qituvchi sahifasidagi 8 ta amaliy savol to‘liq yoki aniq yozilmagan
- **Manzil:** 3.3, 3.5, 4.4, 4.6, 5.5, 5.8, 7.3, 7.6 mavzularining 16 ta yozuvi, uch tilda.
- **Takrorlash:** `oqituvchi.html` da 3.3 ning amaliy topshirig‘ini o‘qing: tayoqning og‘irligi haqida gap yo‘q, javobda esa u hisobga olinmagan. 5.5 da C nima ekani aytilmagan.
- **Sabab:** savollar juda qisqa yozilgan.
- **Tuzatish:** 3.3 da tayoq yengil, 5.5 da C — aylana uzunligi, 5.8 da tomchi suvniki ekani aytildi. 4.6 ning o‘zbekchasida butilka o‘rniga tubi yopiq naycha yozildi (rus va ingliz matnidagidek). 4.4 ruschada birlik rus harflariga o‘tdi. 7.6 ga kondensator oyoqlariga tegmaslik haqida ogohlantirish qo‘shildi. 3.5 inglizcha va 7.3 o‘zbekcha gaplar ravonlashtirildi. Javoblar o‘zgarmadi.
- **Oldin → keyin:** aniqlashtirilgan yozuv: 16. Darsdagi va o‘qituvchi sahifasidagi 117 savol matni bir xil.
- **Dalil:** `dalil/amaliy.json`, `tahrir.csv`.

### F10-201 · yuqori · 1.5 bayonidagi taxmin savolining variantlari bitta belgigacha qirqilgan
- **Manzil:** `mavzu-1-5.html`, `ru-mavzu-1-5.html`, `en-mavzu-1-5.html`, «7 qadam» rejasining 2-qadami.
- **Takrorlash:** «Shar 25° da 6 m ga tushdi. Xuddi shu tezlikda yana qaysi burchakda 6 m ga tushadi?» savolini oching: variantlar o‘zbekcha «6, 5, 7, 4», ruscha «5, 0, 5, 5», inglizcha «°, °, °, °».
- **Sabab:** harflardan ko‘rinishicha, variant matni uch tilli ro‘yxat o‘rniga bitta satr bo‘lgan, sahifa yig‘ilganda undan til raqamiga mos bitta harf olingan.
- **Tuzatish:** uch tilda 65°, 50°, 75°, 45° yozildi. Tuzatish loyiha papkasiga boshqa ish oynasidan kelgan, bu yerda tekshirilib, commitga kiritildi. Avvalgi sinovlar variantning o‘qilishini emas, to‘g‘ri deb belgilanganini tekshirgani uchun buni ko‘rsatmagan.
- **Oldin → keyin:** to‘g‘ri javob 65° (ikki burchak yig‘indisi 90°) uch tilda o‘qiladi. Uch til sahifalari matnma-matn solishtirildi: 624 sahifa, 139 482 matn, shunday qirqilgan joy boshqa yo‘q. Hamma savolning 29 052 varianti orasida bo‘sh yoki takrorlangani ham yo‘q.
- **Dalil:** `dalil/qirqilgan.json`, `natija/variantlar.json`, `skrin/1-5-variantlar.jpg`.

### F10-202 · o‘rta · Rang o‘tishli (gradient) fondagi tugma va belgilarda matn kontrasti past
- **Manzil:** 153 mashq sahifasidagi «Masalalar daftariga o‘tish →»; hamma sahifadagi bo‘lim raqami, «7 qadam»ning faol bosqichi, «Tekshirish», «Bajardim, tekshir», «Keyingi qadam» tugmalari va bayonning ijro paytidagi tugmasi.
- **Takrorlash:** tungi rejimda `mashq-2-5.html` ning oxiridagi tugmani o‘qing.
- **Sabab:** gradientning och uchi (#06b6d4, #0891b2) oq matnga yetarli to‘q emas; mashq tugmasida oq rangni `css/f10.css` dagi umumiy qoida bekor qilgan. Avvalgi sinov faqat tekis fonni o‘lchagan, mashq tugmasini boshqa ish oynasi topgan.
- **Tuzatish:** besh qoidada gradientning och uchi #0e7490 qilindi, tugma matni oq bo‘lib qoldi (`css/styles.css`, `darslik.css`, `v3.css`, `f10.css`). Joylashuv o‘zgarmagan.
- **Oldin → keyin:** mashq tugmasi: tungi 1,8, kunduzgi 3,2 → 5,2; faol bosqich 3,0, bo‘lim raqami 3,1, asosiy tugmalar 4,0 → 5,2 (talab 4,5). 624 sahifa ikki rejimda, 677 100 matn: yetarsizi 0.
- **Dalil:** `dalil/kontrast.json`, `natija/kontrast2-f.jsonl`, `skrin/kontrast-tungi.jpg`.

### F10-203 · yuqori · Tungi rejimda «Yordam» matnini o‘qib bo‘lmaydi
- **Manzil:** `mashq-N-N`, `masala-N-N`, uch tilda: 306 sahifa.
- **Takrorlash:** tungi rejimda `masala-2-5.html` ni oching, «Yordam»ni bosing: och sariq fonda och kulrang yozuv.
- **Sabab:** `.yor` qutisining o‘z rangi bor, lekin ro‘yxat bandlariga bayonning umumiy rangi (`.doc-sec li`) tushgan.
- **Tuzatish:** bandlar qutining o‘z rangini oladi, raqamlar chetga yopishmaydi (`css/masala.css`).
- **Oldin → keyin:** kontrast 1,4 → 13,6 (talab 4,5). 51 mavzuning to‘rt turdagi sahifasida tugmalar bosilgandan keyingi matnlar o‘zbekcha sahifalarda ikki rejimda o‘lchandi (408 ko‘rinish, 3 977 649 o‘lchov): yetarsizi 0.
- **Dalil:** `dalil/kontrast.json`, `natija/kontrast2-bos.jsonl`, `natija/yordam-f.json`, `skrin/kontrast-tungi.jpg`.

### F10-204 · o‘rta · Kunduzgi rejimda sichqoncha ustiga kelganda test varianti ko‘rinmay qoladi
- **Manzil:** bayon va mashqlardagi testlar, uch tilda: 306 sahifa.
- **Takrorlash:** kunduzgi rejimda `mavzu-2-5.html` dagi test varianti ustiga sichqonchani olib boring: to‘q matn to‘q ko‘k fonda qoladi.
- **Sabab:** `.quiz label:hover` faqat tungi rejim uchun yozilgan.
- **Tuzatish:** kunduzgi rejim uchun och fon qo‘shildi (`css/darslik.css`).
- **Oldin → keyin:** kontrast 1,1 → 11,9 (talab 4,5). 306 sahifadagi har bir testning birinchi savolida hamma variant ikki rejimda tekshirildi (3 372 ta): yetarsizi 0.
- **Dalil:** `dalil/kontrast.json`, `natija/hover-test-f.jsonl`, `natija/kontrast-hover-f.json`.

### F10-205 · o‘rta · Bayondagi javob maydoni «4,2·10⁻³» ko‘rinishida yozilgan to‘g‘ri javobni qabul qilmaydi
- **Manzil:** `mavzu-N-N` dagi javob maydonlari, uch tilda: 153 sahifa.
- **Takrorlash:** javobni darslikdagidek yozing: «4,2·10⁻³ J» yoki minusni uzun chiziqcha bilan «–5 m» → «birligini tanimadim» yoki «Sonni tanib bo‘lmadi» xabari chiqadi. Mashq, masala va laboratoriya maydonlari bu yozuvlarni qabul qilardi.
- **Sabab:** `js/darslik7.js` dagi sonni o‘qish kodi faqat `10^-3` ni va qisqa chiziqchani bilgan.
- **Tuzatish:** yuqori indeksli daraja va uzun chiziqcha ham o‘qiladi. Tuzatish loyiha papkasiga boshqa ish oynasidan kelgan va `7bf2979` commitiga izohsiz tushgan edi, tekshiruv undan keyin o‘tkazildi.
- **Oldin → keyin:** 1 365 maydonga 6 807 marta yozib ko‘rildi: to‘g‘risi qabul qilindi, ataylab buzilgani (boshqa daraja, teskari ishora) rad etildi, xato 0. Kodning eski va yangi holati 32 840 ta yozuvda solishtirildi: farq faqat shu ikki belgi bor joyda.
- **Dalil:** `natija/daraja-test.json`.

## C. Ochiq

| ID | Daraja | Muammo | Izoh |
|---|---|---|---|
| F10-105 | past | 3D laboratoriya birinchi ochilganda sahifa 1–2 s band bo‘ladi | Asl nusxada ham bor (0,2–2,6 s), yangi nusxada 0,4–1,1 s. Ovoz va matndagi belgi to‘g‘ri ishlaydi, tugma holati kechikishi mumkin. Haqiqiy telefonda NOT_RUN |
| F10-146 | past | 26 ta tashqi havola avtomatik tekshiruvda tasdiqlanmadi | 404 — 20 ta (19 tasi Flickr surat sahifasi, bittasi ltu.se yangiligi), 403 — 5 ta (sayt avtomatik so‘rovni rad etadi), sertifikat xatosi — 1 ta (med.stanford.edu). Ro‘yxat: `dalil/tashqi.json`. Rasmlarning o‘zi saytda bor, faqat manba havolasi. Ularni brauzerda qo‘lda ochib ko‘rish kerak |
| F10-151 | past | Bayon testlarida javoblar ketma-ketligi 5 xil | 51 mavzuda atigi 5 xil kalit tartibi bor (A 174, B 130, C 132, D 176). Fizik xato emas; o‘zgartirilmadi, chunki talabda yo‘q |
| F10-152 | past | Formula maydoni oraliq belgili yoki ikki tenglikli yozuvni qabul qilmaydi | Masalan maslahatda `F = mg = 98 N` ko‘rinishi bor, maydonga esa bitta ifoda yoziladi. 371 formuladan 238 tasi oraliq belgili, 105 tasi ikki tenglikli. Dastur bu haqda xabar beradi. Javob, birlik va hisob bosqichlari ishlaydi |

## D. Cheklovlar

Quyidagilar nuqson emas, lekin xulosa chiqarishda hisobga olinishi kerak.

| Nima | Holat | Izoh |
|---|---|---|
| Odam tinglashi | NOT_RUN | Hech bir yozuvni odam boshidan oxirigacha tinglamagan. Fayllar ochilishi, davomiyligi, ijrosi, navbati va matnga mosligi dastur bilan tekshirilgan. Talaffuz va ohangni o‘qituvchi tinglab ko‘rishi kerak |
| O‘zbekcha avtomatik transkripsiya | qisman | Ishlatilgan kichik nutqni tanish modeli o‘zbekchani so‘zma-so‘z yozolmaydi. Tanilgan matn tovush o‘xshashligi bo‘yicha solishtirildi: bu bo‘lak o‘z o‘rnida ekanini ko‘rsatadi, lekin bitta so‘z noto‘g‘ri o‘qilganini payqamasligi mumkin |
| Boshqa brauzerlar | NOT_RUN | Hamma sinov Microsoft Edge’da (oynasiz rejimda) o‘tdi. Chrome, Firefox va Safari alohida sinalmadi |
| Haqiqiy telefon | NOT_RUN | 390×844 — Edge’dagi mobil emulyatsiya. iPhone’da to‘liq ekran rejimi yo‘qligi shu funksiyani o‘chirib taqlid qilindi |
| Maslahat va xabarlarni pauza qilish | — | Masala sharti, bayon va laboratoriya namoyishida pauza bor va har bir bo‘lagida sinaldi. Maslahat va javob izohi bitta qisqa gap (o‘rtacha 3–4 s, eng uzuni 14 s), ularda pauza tugmasi yo‘q. «Ovozli yordam» o‘chirilsa, darhol to‘xtaydi (306 sahifada sinaldi) |
| Ovoz sifati | — | 1.1 yozuvlari 48 kbit/s, qolgan 50 mavzu 40 kbit/s (mono, 24 kHz). Siqish taxminan 10 kHz dan yuqori tovushlarni olib tashlaydi, nutq tushunarliligiga ta’siri odam tinglashi bilan tekshirilmagan. Sabab: sayt hajmi GitHub Pages chegarasidan (1 GB) oshmasligi kerak, hozir taxminan 0,85 GB, hisobotlar papkasi bilan 0,91 GB |
| Ovoz yaratish vositasi | — | edge-tts norasmiy vosita. Microsoft xizmatni o‘zgartirsa, yangi yozuv yaratish to‘xtashi mumkin, tayyor MP3 fayllarga ta’siri yo‘q |
| 3D kamera masofasi | — | Surgich surilgandan keyingi sahna shu qiymat bilan yangidan ochilgan sahnaga solishtirilganda 499 kartaning 25 tasida (telefon ekranida 24 tasida) kamera 0,6 sahna birligigacha yaqinroq yoki uzoqroq turadi. Jismlar, strelkalar va burchaklar bir xil, hammasi kadr ichida |
| 3D tezligi | NOT_RUN | Sinovlar videokartali kompyuterda o‘tdi: o‘lchangan laboratoriyada bir kadr 2 ms dan kam vaqtda chizildi. Kuchsiz telefondagi tezlik o‘lchanmagan |
| Sinov kompyuterining yuklanishi | takrorlanmadi | Bo‘sh xotira 1–2 GB, protsessor 90 % band bo‘lganda bir necha sahifada sinov uzilib qoldi: uch marta sahifa yopildi, olti marta fayl yuklanmadi (`ERR_NO_BUFFER_SPACE`), uch marta bosish 8 soniyada, ikki marta aylantirish 5 soniyada ulgurmadi, ikki laboratoriya namoyishida (4.4 o‘zbekcha, 8.1 inglizcha) tezlashtirilgan ovoz 6 soniya to‘xtab qoldi. Bayon pleyeri sinovida 8–14 sahifa bir vaqtda ochilganda 11 marta kutish vaqti tugadi yoki o‘lchov 1–2 soniya kechikdi (F10-105). Boshqa dastur videokarta xotirasini to‘ldirganda besh sahifada masala ovozi pauzadan keyin 4 soniya ichida yurmadi. 2027-01-02 02:25–02:45 da videokarta xotirasi yana to‘ldi (7,7/8,2 GB): brauzer 72 ta ko‘rinishda 3D ni vaqtincha to‘xtatdi, ikki sahifada sahna chizilmadi. Yana to‘rt o‘lchovda (bayonda uchta «Boshidan», namoyishda bitta bo‘lak) sahifa 0,5–1 soniya band bo‘lib, ovozning boshi kech ko‘rindi. Shu kuni 09:15–10:15 da boshqa ish oynalarining sinovlari protsessorni 100 % band qilganda bayon pleyeri va pauza sinovining 8 qatorida sahifa 2–6 soniya javob bermay qoldi; ovoz shu paytda ham to‘g‘ri yurgan. Har biri qaytarildi va toza o‘tdi; oxirgi yurishdagilar `resurs-xatolari.jsonl` da yozilgan |
| Bosma darslik | BLOCKED | Papkada darslikning o‘zi yo‘q, shuning uchun sahifa raqami bilan solishtirilmadi. Fizik mazmun mustaqil yechim va ochiq ilmiy manbalar bilan tekshirildi |
| Tashqi havolalar | qisman | 219 manzildan 193 tasi 200 javobini berdi, 26 tasi tasdiqlanmadi (F10-146) |
