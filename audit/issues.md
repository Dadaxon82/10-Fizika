# Muammolar ro‘yxati

1-bosqich, 1.1-mavzu. Sana: 2026-12-26. Boshlang‘ich versiya: `e8efe69` va uning ustidagi commit qilinmagan yangi nusxa.
Ta’sir darajasi: **yuqori** — o‘quvchi noto‘g‘ri ma’lumot oladi yoki funksiya ishlamaydi; **o‘rta** — ishlaydi, lekin til yoki belgi xato; **past** — ko‘rinish yoki qulaylik.

## A. 1.1-mavzuda tuzatildi va qayta sinaldi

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

## B. Ochiq: 2-bosqichda, tasdiqdan keyin

| ID | Daraja | Muammo | Dalil |
|---|---|---|---|
| F10-100 | yuqori | Qolgan 50 mavzuning 150 ta bayonida ovoz yo‘q | Ovozli manifest faqat 1.1 da |
| F10-101 | yuqori | Qolgan mavzularning RU va EN sahifalarida skript yozuvlari o‘zbekcha (F10-002 sababi) | `ru-mashq-1-2`, `en-mashq-1-2`, `ru-mashq-5-1`, `en-mashq-5-1`: «Javob berilgan: 0/2…» |
| F10-102 | yuqori | 7 ta javobning birligi tekshiruvchi jadvalda yo‘q: MHz (4.4), aC (7.1), fN (7.2), kC (7.3), nJ (7.4), GeV va ns (7.5). Birlik yozilsa, JS xatosi chiqadi va javob tekshirilmaydi | 7.1 uch tilda brauzerda tasdiqlandi: `darslik7.js:96`, `Cannot read properties of null (reading 'd')`. Qolgan 6 tasi kod bo‘yicha topildi, brauzerda NOT_RUN |
| F10-103 | o‘rta | Bob nomi o‘zbekcha: RU 50, EN 50 ta bayon | `ru-mavzu-1-2.html`: «ГЛАВА 1 · TEKISLIKDAGI HARAKAT» |
| F10-104 | o‘rta | RU da lotincha birliklar, EN da o‘nli vergul bo‘lishi mumkin | Faqat 1.1 tekshirildi, qolganlari NOT_RUN |
| F10-105 | past | 3D laboratoriya birinchi marta ochilganda sahifa qisqa vaqt band bo‘ladi. Shu payt bo‘lim boshlansa, ovoz va matndagi belgi to‘g‘ri ishlaydi, lekin tugma holati kechikishi mumkin: sahifa yolg‘iz ochilganda 10 o‘lchovdan bittasida 1,05 s, 9 sahifa birga ochilganda 1,6 s gacha | Asl nusxada ham bor: 0,2–2,6 s, yangi nusxada 0,4–1,1 s (dasturiy chizish, videokartasiz). Haqiqiy telefonda NOT_RUN |

## C. Cheklovlar

- **Tinglash: NOT_RUN.** Talaffuz, urg‘u va ohangni inson tinglab baholashi kerak. Ayniqsa formula o‘qilgan bo‘lim: «Kuchning proyeksiyasi».
- **O‘zbekcha avtomatik transkripsiya so‘zma-so‘z dalil bo‘la olmaydi:** kompyuterdagi kichik model o‘zbekchani tanimaydi. U faqat «qaysi vaqtda qaysi matn o‘qilyapti» savoliga javob berdi.
- **Brauzer:** faqat Microsoft Edge 159. Safari, Firefox va haqiqiy telefon — NOT_RUN. 390 × 844 mobil emulyatsiyada sinaldi.
- **Bir martalik uzilish:** 2026-12-26, 21:31 da ruscha sahifa ochilayotganda sinov brauzerining oynasi qulab tushdi («Page crashed»). Shu daqiqada kompyuterda boshqa og‘ir dasturlar ishga tushgan, keyin bo‘sh xotira 0 GB gacha kamaygan. Shundan keyin bayon sahifalari 200 martadan ortiq ochildi: qulash takrorlanmadi, sahifaning JS xotirasi 18–21 MB. Sababi aniq isbotlanmagan.
- **Hajm:** shu sifatda 51 mavzu uchun taxminan 400 MB ovoz kerak. Sayt 333 MB dan 730 MB atrofiga yetadi; GitHub Pages chegarasi 1 GB. 32 kbit/s da taxminan 270 MB, lekin yuqori tovushlar (8 kHz dan) kesiladi.
