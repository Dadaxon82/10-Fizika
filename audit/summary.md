# Yakuniy audit: 10-sinf «Fizika» darsligi

Sana: 2027-01-02. Tarmoq: `10-Fizika-yagi`. Har bir sahifaning natijasi: [pages.csv](pages.csv), muammolar: [issues.md](issues.md), namuna: [pilot.md](pilot.md).

## 1. Xulosa

- 51 mavzuning 612 sahifasi (uch tilda) mavjud. Avtomatik sinovlarda 612 tasi PASS, 0 tasi FAIL, 0 tasi BLOCKED, 0 tasi NOT_RUN.
- 1.1-mavzudagi ovozli bayon namunasi qolgan 50 mavzuga uch tilda tatbiq etildi. 51 mavzuda jami 1 932 MP3, 8 664 bo‘lak, 23 soat.
- 111 ta kamchilik tuzatildi (19 tasi yuqori darajali). 4 tasi ochiq, hammasi past darajali.
- **Loyiha «to‘liq tayyor» deb hisoblanmaydi:** hech bir yozuvni odam tinglab tekshirmagan (NOT_RUN), iPhone, Safari, Firefox va haqiqiy telefonda sinov o‘tkazilmagan. Yuqoridagi PASS faqat avtomatik sinovlarni bildiradi.

## 2. Sahifalar (har bir katakda 51 mavzudan nechtasi PASS)

| Sahifa turi | O‘zbekcha | Ruscha | Inglizcha |
|---|---|---|---|
| Mavzu (bayon) | 51/51 | 51/51 | 51/51 |
| Mashq daftari | 51/51 | 51/51 | 51/51 |
| Masalalar | 51/51 | 51/51 | 51/51 |
| Laboratoriya | 51/51 | 51/51 | 51/51 |

Holat `FAIL → BLOCKED → NOT_RUN → PASS` ustuvorligida olingan. Odam tinglashi alohida ustunda, hamma sahifada NOT_RUN.

## 3. Umumiy sonlar

| Nima | Jami | Natija |
|---|---|---|
| Sahifalar | 612 | PASS 612, FAIL 0, BLOCKED 0, NOT_RUN 0 |
| Ko‘rinishlar (2 ekran × 2 rang) | 2 448 | PASS 2 448 |
| Ovoz fayllari | 2 249 | ochilib, dekodlandi 2 249, xato 0; 49,0 soat, 735 MB |
| Ovoz bo‘laklari (ishlatiladigan) | 29 103 | PASS 29 103; yana 1 925 eski bo‘lak o‘rniga yangisi o‘ynaydi (N/A) |
| Odam tinglagan yozuvlar | 0 | NOT_RUN |
| Mustaqil yechilgan savol va masalalar | 3 290 | kalitga mos 3 290, farq 0 |
| Laboratoriya o‘lchovlari (mustaqil hisob bilan) | 3 191 | mos 3 191, farq 0 |
| 3D sahna strelkalari (uzunligi mustaqil hisobga mutanosib) | 1 716 | mos 1 716, farq 0 |
| Laboratoriya sahifalari | 153 | PASS 153. Har birining maqsadi, parametrlari, birliklari, kutilgan bog‘lanishi va model shartlari: [labs.csv](labs.csv) |
| Singan mahalliy havola yoki fayl yo‘li | 38 517 ta tekshirildi: fayllar 30 430, sahifa ichidagi havolalar 5 760, CSS va JS dagi yo‘llar 2 327 | 0 |
| Tashqi havolalar | 219 | 200 javobini berdi 193, tasdiqlanmadi 26 (F10-146) |
| JavaScript / konsol xatolari | 12 803 ta sahifa ochilishida | 0 |
| Muvaffaqiyatsiz so‘rovlar | shu ochilishlarda | 0 |
| Media xatolari | shu ochilishlarda | 0 |

Og‘ish mezoni: sayt sonli javobda asosan 2 % farqni qabul qiladi (1 373 sondan 1 365 tasi), chunki shartdagi sonlar odatda 2–3 xonali, g = 9,8 N/kg kabi kattaliklar ham yaxlitlangan. Kalitning mustaqil yechimdan eng katta farqi 0,97 % (4.8, S07: hisob 0,693239, kalit 0,7), ya’ni yaxlitlash doirasida. Laboratoriya jadvallarida ruxsat har qatorda yozilgan ([physics.csv](physics.csv)).

## 4. Sinovlar

| Sinov | Qamrov | Natija | Xom natija (`natija.zip`) |
|---|---|---|---|
| Ko‘rinish: 2 ekran × 2 rang | 2 448 ko‘rinish, 834 859 matn kontrasti | PASS, 2 448/2 448 | `kor-f.jsonl` |
| Matn kontrasti, rang o‘tishli fonlar bilan | 1 248 ko‘rinish, 677 100 matn | PASS, 1 248/1 248 | `kontrast2-f.jsonl` |
| Matn kontrasti, tugmalar bosilgandan keyin (o‘zbekcha) | 408 ko‘rinish, 3 977 649 o‘lchov | PASS, 408/408 | `kontrast2-bos.jsonl` |
| Test varianti ustida sichqoncha turganda kontrast | 612 ko‘rinish, 3 372 variant | PASS, 612/612 | `hover-test-f.jsonl` |
| Tugma va boshqaruvlar | 612 sahifa, 34 938 amal | PASS, 612/612 | `bosh-f.jsonl` |
| Boshqa tilga o‘tish | 612 sahifa, 1 224 o‘tish | PASS, 1 224/1 224 | `tilotish-f.jsonl` |
| RU va EN sahifalarida boshqa til aralashmasi | 408 sahifa, 126 243 matn | PASS | `til-f.jsonl` |
| Mashq masalalari: to‘g‘ri, xato, bo‘sh, birliksiz javob, yangi variant | 153 sahifa, 918 masala, 33 960 yuborish | PASS, 918/918 | `masq-mashq-f.jsonl` |
| Masalalar: to‘g‘ri, xato, bo‘sh, birliksiz javob, yangi variant | 153 sahifa, 1 836 masala, 67 305 yuborish | PASS, 1 836/1 836 | `masq-masala-f.jsonl` |
| Bayondagi savol va testlar | 153 sahifa, 1 365 javob maydoni, 1 836 test savoli | PASS, 153/153 | `dars-mavzu-f-*.json` |
| Mashq daftaridagi qisqa testlar | 153 sahifa, 312 test savoli | PASS, 153/153 | `dars-mashq-f-*.json` |
| Bayondagi javob maydonida «4,2·10⁻³» ko‘rinishidagi daraja va uzun chiziqchali minus | 153 sahifa, 1 365 maydon, 6 807 yozish | PASS, 6 807/6 807 | `daraja-test.json` |
| Laboratoriya: ekran soni ↔ mustaqil formula, 8/8 tajriba | 153 sahifa, 1 401 holat, 3 573 ko‘rsatkich, 6 048 jadval katagi | PASS, 153/153 | `lab-f.jsonl` |
| Masala kartalarining 3D sahnasi | 2 754 sahna | PASS | `sahna-f-*.jsonl` |
| 3D sahna surgichga, matnga va kadrga mos (ikki ekranda) | 152 sahifa turi, 908 tekshiruv | PASS, 908/908 | `qayta2-f*, qatoroq-q*, blok-q*, karta11-f*` |
| 3D sahnadagi asbob sonlari ↔ mustaqil formula, yozuvlar sahifa tilida | 456 sahifa, 2 904 sahna, 23 232 son | PASS, 23 232/23 232 | `asbob-f.jsonl` |
| 3D sahnadagi chizg‘ich, grafik va strelka uzunligi | 450 sahifa, 2 850 sahna, 1 998 chizg‘ich, 41 316 grafik nuqtasi | PASS, 2 850/2 850 | `shkala-f.jsonl` |
| 3D sahnada harakat yo‘nalishi tezlik, tezlanish va kuch strelkasiga mos | 152 sahifa (o‘zbekcha), 968 sahna, 2 231 solishtirish | PASS, 968/968; 17 guruhda farqning fizik sababi bor | `yonalish-f.jsonl` |
| Kamera tugmalari va gap so‘ragan kadrlar (ikki ekranda) | 2 ekran × 456 sahifa, 66 444 kadr | PASS, 66 444/66 444 | `kamera-sub-f*.json` |
| Sahnadagi son shartdagidan farq qilsa, izoh bor | 2 754 karta (uch tilda), izohli 301 × 3 | PASS, 2 754/2 754 | `ekran-son-f.json` |
| Bayon pleyeri: ijro, pauza, davom, boshidan, bo‘lim tanlash | 306 sahifa × ekran, 5 049 tekshiruv | PASS, 5 049/5 049 | `pley-f.jsonl` |
| Bayon bo‘laklari navbati, matndagi belgi va ko‘rinishi | 306 sahifa × ekran, 17 328 bo‘lak | PASS, 17 328/17 328 | `segm-f.jsonl` |
| Mashq va masala ovozlari: har bir kalit o‘z bo‘lagini o‘ynaydi | 306 sahifa, 45 552 kalit | PASS, 45 552/45 552 | `qov-f.jsonl` |
| Bayon: pauza va davom ettirish har bir bo‘lakda, «Boshidan» har bir bo‘limda | 153 sahifa, 8 664 bo‘lak, 1 932 bo‘lim | PASS, 10 596/10 596 | `pauza-bayon-f.jsonl` |
| Laboratoriya namoyishi: pauza va davom ettirish har bir bo‘lakda, «Boshidan» har bir namoyishda | 153 sahifa, 966 bo‘lak | PASS, 1 119/1 119 | `pauza-lab-f.jsonl` |
| Mashq va masalada ovoz tugmalari: pauza har bir shart bo‘lagida, qayta boshlash har bir masalada | 306 sahifa, 8 262 bo‘lak, 2 754 masala | PASS, 306/306 | `qtugma-f.jsonl` |
| Laboratoriya namoyishi haqiqiy tezlikda | 58 sahifa | PASS, 58/58 | `demo1x-f.jsonl` |
| Dars ichidagi laboratoriya ovozi bayonni to‘xtatadi | 153 sahifa | PASS, 153/153 | `ichma-f.jsonl` |
| Teskari sinov: pauza yoki davom ettirish ataylab buzilsa, sinov buni ko‘rsatadi | 6 xil buzish | PASS, 6/6 | `pauza-teskari.json` |
| Mashq, masala va laboratoriya ovozi: sekin yuklanish, yo‘q fayl, uzilgan aloqa, tez bosish, klaviatura, sahifadan chiqish | 54 sahifa (6 mavzu, uch til), 630 vaziyat | PASS, 630/630 | `chekka-ovoz-f.jsonl` |
| 3D sahna sekin ochilayotganda: ikki marta bosish, boshqa masalaga o‘tish, yuklanmagan model, surgichni surish | 36 sahifa (6 mavzu, uch til), 288 vaziyat | PASS, 288/288 | `ikki-bosish-f.jsonl` |
| Tasodifiy tez bosishlar: bayon, mashq, masala, laboratoriya (fayl va 3D model tasodifiy kechikadi) | 96 sahifa (8 mavzu, uch til), 768 turkum, 9 546 bosish | PASS, 768/768 | `tasodif-f.jsonl` |
| Masala surgichlari: boshlang‘ich qiymat, yonidagi son va 3D sahna bir xil; gap so‘ragan kamera kartada bor | 306 sahifa, 1 593 surgich, 8 262 gap | PASS, 306/306 | `surgich-f.jsonl` |
| Laboratoriya: 3D sahna tayyor bo‘lguncha bosilgan «Namoyish» va «O‘zim bajaraman» | 153 sahifa (51 mavzu, uch til), 306 vaziyat | PASS, 306/306 | `erta-bosish-f.jsonl` |
| Bayon pleyeri: sekin yuklanish, yo‘q fayl, uzilgan aloqa, qayta urinish, sahifadan chiqish | 18 sahifa (6 mavzu, uch til), 144 vaziyat | PASS, 144/144 | `chekka-bayon-f.jsonl` |
| 3D ochilmaydigan qurilma (WebGL o‘chirilgan): xabar, ovoz, pauza, to‘xtatish | 459 sahifa | PASS, 459/459 | `webglsiz-f.jsonl` |
| 3D ochilmaydigan qurilmada laboratoriya sonlari 3D’li qurilmadagi bilan bir xil | 51 laboratoriya (o‘zbekcha), 199 surgich holati | PASS, 51/51 | `webglsiz-lab-f.jsonl` |
| Bosh sahifa, natijalarim, o‘qituvchi, darslik haqida | 64 tekshiruv | PASS, 64/64 | `umum-f.json` |
| Uch til sahifalarining tuzilmasi bir xil | 208 uchlik | PASS, 208/208 | `tuzilma.json` |
| JavaScript sintaksisi | 638 fayl, 780 ichki skript | PASS, 1 418/1 418 | `sintaksis-f.json` |

**Qaysi versiyada sinalgan.** Har bir sinov o‘zi tekshiradigan fayllarning yakuniy holatida o‘tkazilgan. Ovoz tugmalari va erta bosilgan tugma bo‘yicha oxirgi tuzatishlardan (F10-179–198) keyin to‘liq tekshiruv boshidan takrorlandi va undan oldingi yurish bilan qator-baqator solishtirildi: 34 ta natija fayli, 9 929 juft qator. 7 556 tasida hamma maydon aynan bir xil, qolganlarida faqat vaqt va tasodifiy variantga bog‘liq sonlar farq qiladi. Xatoli qatorlar: oldin 12, keyin 12 — hammasi ko‘rinish sinovining bitta eslatmasi: 1.1 laboratoriyasi sahifasining sarlavhasida mavzu raqami yozilmagan (tasdiqlangan namunada ham shunday) (`natija.zip`: solishtir.json).

Undan keyin 120 bayon, 3 ta o‘qituvchi va 3 ta «Darslik haqida» sahifasi o‘zgardi (F10-159, F10-166, F10-199–201). Shu sahifalarga tegishli hamma sinov qaytadan o‘tkazildi: ko‘rinish, tugmalar, til, javob maydonlari, pleyer, har bir ovoz bo‘lagi, pauza, sekin yuklanish va tasodifiy bosishlar. Pauza sinovi qayta yozilgan 118 bo‘limda qaytarildi, qolgan bo‘limlarning yozuvi, vaqtlari va pleyer kodi o‘zgarmagan (1 565 qator, xatoli 0; `natija.zip`: solishtir-amaliy.json). Bayon, mashq va masala sahifalari umumiy foydalanadigan `js/darslik7.js` da ikki joy o‘zgardi: savolning saqlash kaliti va javob maydonida son yozuvini o‘qish (F10-205). Shuning uchun 153 bayonning hammasida 1 365 javob maydoni va eski ✓ belgilari (498 savol), 153 mashq sahifasida qisqa testlar qaytadan tekshirildi. Mashq, masala va laboratoriya sahifalarida bunday maydon yo‘q: ularning javoblarini `js/masala.js` va `js/lab4.js` tekshiradi, bu fayllar o‘zgarmagan. Kontrast uchun (F10-202–204) beshta uslub faylida faqat ranglar va «Yordam» qutisining chap chekkasi o‘zgardi. Shundan keyin kontrast hamma sahifada qayta o‘lchandi, «Yordam» qutisi 306 sahifada telefon kengligida tekshirildi. O‘lchamlar o‘zgarmagani uchun 2 448 ko‘rinish sinovi takrorlanmadi. Qolgan sahifalarning fayli o‘zgarmagan, natijasi avvalgi yurishdan.

**Ovoz bilan matnni avtomatik solishtirish (odam tinglashi emas).** Mahalliy kichik nutqni tanish modeli (Whisper tiny) har bir bo‘lakni matnga aylantirdi, so‘ng u o‘z mavzusidagi matnlarning qaysi biriga eng yaqinligi topildi. Avvalgi yozuvlarning matnida formula, son va birliklar solishtirishdan oldin so‘z bilan yozildi (masalan, «m = 5 kg» — «em teng besh kilogramm»). Birinchi safar shubhali chiqqan bo‘laklar yakka-yakka qayta eshittirildi, o‘zbekchalari turk va ozarbayjon tili rejimida ham; 135 tasining tanilgan matni ko‘z bilan, 189 ta juda qisqa yozuv esa shu ovozning yangi o‘qishi bilan solishtirildi. Model o‘zbekchani so‘zma-so‘z yozolmaydi, shuning uchun o‘zbekchada faqat bo‘lak o‘z o‘rnida ekani tasdiqlandi, talaffuz emas. Usul bo‘lakning faqat birinchi 28,8 soniyasini oladi, shuning uchun bundan uzun 161 bayon bo‘lagi jim joylaridan bo‘linib, oxirigacha eshittirildi: oxirgi choragining matnga o‘xshashligi ruschada 0,72, inglizchada 0,80, o‘zbekchada 0,48. Eng past chiqqanlari ko‘z bilan solishtirildi, kesilgan jumla topilmadi.

| Yozuvlar | Til | Bo‘lak | O‘z matniga mos | Juda qisqa (12 harfgacha) | Aniqlanmadi | Topilgan so‘zlar ulushi |
|---|---|---|---|---|---|---|
| Yangi bayon | O‘zbekcha | 2 888 | 2 887 | 1 | 0 | — |
| Yangi bayon | Ruscha | 2 888 | 2 887 | 1 | 0 | 0,87 |
| Yangi bayon | Inglizcha | 2 888 | 2 887 | 1 | 0 | 0,93 |
| Qayta yozilgan mashq va laboratoriya gaplari | O‘zbekcha | 700 | 700 | 0 | 0 | — |
| Qayta yozilgan mashq va laboratoriya gaplari | Ruscha | 760 | 760 | 0 | 0 | 0,77 |
| Qayta yozilgan mashq va laboratoriya gaplari | Inglizcha | 603 | 603 | 0 | 0 | 0,92 |
| Avvalgi mashq va laboratoriya yozuvlari | O‘zbekcha | 5 560 | 5 560 | 0 | 0 | — |
| Avvalgi mashq va laboratoriya yozuvlari | Ruscha | 5 500 | 5 500 | 0 | 0 | 0,88 |
| Avvalgi mashq va laboratoriya yozuvlari | Inglizcha | 5 657 | 5 657 | 0 | 0 | 0,96 |

**Formulalar ma’nosi bilan o‘qilganini tekshirish.** Transkripsiya bitta harf yoki belgi tushib qolganini ko‘rsata olmaydi. Shuning uchun formulasi bor 3 746 eski yozuv o‘sha ovozning yangi o‘qishi bilan tovush spektri va davomiyligi bo‘yicha solishtirildi, farq qilganlarida esa yozuvda aslida nima aytilgani turli o‘qish variantlari bilan aniqlandi. 209 yozuvda belgi aytilmagan yoki harf noto‘g‘ri nomlangan ekan (F10-178), hammasi qayta yozildi: [dalil/formula_nutq.csv](dalil/formula_nutq.csv).

## 5. Eng muhim tuzatishlar

Hammasi takrorlash qadamlari bilan [issues.md](issues.md) da.

| ID | Oldin | Keyin |
|---|---|---|
| F10-100 | 50 mavzuning bayonida ovoz yo‘q edi, tugma ishlamasdi | Uch tilda ovozli bayon: ijro, pauza, davom ettirish, boshidan tinglash, bo‘lim tanlash |
| F10-101 | Rus va ingliz sahifalarida tekshiruv natijalari o‘zbekcha chiqardi | Sahifa tilida chiqadi |
| F10-102, 106, 116 | Ayrim to‘g‘ri javob, formula va o‘lchovlar rad etilardi | Qabul qilinadi |
| F10-120, 124 | Juda kichik sonlarda har qanday javob, laboratoriyada xato katak bilan ham «8 / 8» qabul qilinardi | Xato javob rad etiladi, ball to‘g‘ri hisoblanadi |
| F10-144, 145, 178 | Mashq va masala ovozida ayrim formula va birliklar chala yoki noto‘g‘ri o‘qilardi: «π» aytilmasdi, «2F» «ikki farad» deb o‘qilardi | 1 532 yozuv ma’nosi bo‘yicha qayta yozildi |
| F10-137 | Laboratoriya sahifasidan boshqa tilga o‘tib bo‘lmasdi | Har bir sahifadan qolgan ikki tilga o‘sha mavzu va sahifa turi ochiladi |
| F10-149 | Uzilgan sim haqidagi xavfsizlik matnida noto‘g‘ri telefon raqami bor edi | To‘g‘ri xizmatlar ko‘rsatilgan, matn va ovoz bir xil |
| F10-155 | Telefonda to‘liq ekranga yoyilgan 3D sahnani yopib bo‘lmasdi | Yopiladi |
| F10-167, 175 | Surgich o‘zgarsa ham 3D sahna o‘zgarmasdi, kamera so‘ralgan strelkani kesib qo‘yardi | Sahna, strelka va son birga o‘zgaradi, strelkalar kadrda turadi |
| F10-179–184 | Ovoz yoki 3D sahna hali yuklanayotganda bosilgan tugma yo‘qolardi, tez almashtirilganda boshqa masalaning ovozi eshitilardi | Har doim oxirgi bosilgan tugma bajariladi |
| F10-186, 191 | 3D sahnadagi sonlar shartdagidan farq qilardi va bu aytilmagan edi; 8 masalada sahnada boshqa modda yoki sayyora turardi | 301 kartaga «Sahnadagi sonlar namuna» izohi qo‘shildi, sahnadagi jism masalaga moslandi, sahna umumiy model ekani yozildi |
| F10-187–189 | Chizg‘ichlarda birlik yo‘q edi, rezonans grafigi yuk harakatiga mos emasdi, zaryadlangan shar sirtida asbob 0 ko‘rsatardi | Chizg‘ich, grafik va asbob mustaqil hisobga mos |
| F10-195, 196 | Bayondagi 11 ta 3D tasvir ostidagi yozuvga mos emasdi (masalan «Kalit ochiq: tok yo‘q» yozuvi ustida yopiq zanjir), ruscha va inglizcha sahifalarda o‘zbekcha belgili rasm turardi; 8 ta fotosuratning tavsifi rasmga mos emasdi | Hamma 3D tasvir hozirgi sahnadan uch tilda qayta olindi, suratlarning tavsifi to‘g‘rilandi |
| F10-197 | Elektr sahnalarida simlar noto‘g‘ri ulangan edi: o‘lchagich simi kondensator plastinalarini teshib o‘tgan, voltmetr batareya qutblariga ulanmagan | Har sahnadagi simlar sxema sifatida tekshirildi, xato yo‘q |
| F10-192–194 | Polispastda arqon uchi yukdan n marta ko‘p yurmasdi, o‘zgarmas kuchdagi zaryad yo‘l oxirida sekinlashardi, ochiq idishdagi suv 411 K gacha qizirdi | Harakat va harorat formulaga mos |
| F10-203 | Tungi rejimda mashq va masalalardagi «Yordam» matnini o‘qib bo‘lmasdi: och sariq fonda och kulrang yozuv | Matn to‘q jigarrang, kontrasti 13,6 |
| F10-204 | Kunduzgi rejimda sichqoncha ustiga kelgan test varianti ko‘rinmay qolardi | Fon och rangga o‘zgardi, kontrast 11,9 |
| F10-202 | Rang o‘tishli fondagi tugma va belgilarda matn xira edi (mashq oxiridagi tugma tungi rejimda 1,8, talab 4,5) | Hamma joyda kamida 5,2 |
| F10-201 | 1.5 bayonidagi taxmin savolining variantlari bitta belgigacha qirqilgan edi («6, 5, 7, 4») | Uch tilda 65°, 50°, 75°, 45° turibdi |
| F10-205 | Bayondagi javob maydoni darslikdagidek yozilgan «4,2·10⁻³» ni qabul qilmasdi | Mashq va masalalardagi kabi qabul qiladi |
| F10-159, 166 | 39 mavzuning amaliy topshirig‘i faqat o‘qituvchi sahifasida edi; «Darslik haqida» sahifasida ishlamaydigan buyruqlar turardi | Topshiriq 51 darsning hammasida bor: savol, javob maydoni, yechim va ovoz, uch tilda. Buyruqlar olib tashlandi yoki ishlaydiganiga almashtirildi |

Bir xil usulda o‘lchangan boshlang‘ich va yakuniy sonlar:

| O‘lchov | Boshida | Yakunda | ID |
|---|---|---|---|
| Ovozli bayoni ishlaydigan dars sahifasi | 0/153 | 153/153 | F10-001, F10-100 |
| Boshqa tilga havolasi bor laboratoriya sahifasi | 0/153 | 153/153 | F10-137 |
| Amaliy topshirig‘i bor dars sahifasi | 36/153 | 153/153 | F10-159 |
| Surgichga mos 3D sahna: laboratoriya va karta | 22/50, 304/499 | 50/50, 499/499 | F10-167 |
| So‘ralgan strelkasi chiqmagan masala bosqichi va namoyish bo‘lagi | 61, 3 | 0, 0 | F10-168 |
| Strelkasi yoki jismi kadrdan chiqqan bosqich va namoyish bo‘lagi | 241, 25 | 0, 0 | F10-175 |
| Ulanishida xato bor elektr sahnasi | 140/141 | 0/141 | F10-197 |

3D sahnalar oldin va keyin: [oldin](skrin/3d-oldin.jpg), [keyin](skrin/3d-keyin.jpg), [telefon ekranida](skrin/3d-telefon.jpg).

Har bir laboratoriyaning maqsadi, parametrlari, birliklari, kutilgan bog‘lanishi va model shartlari: [labs.csv](labs.csv). Tahrir qilingan matnlar ro‘yxati: [tahrir.csv](tahrir.csv). Qayta yozilgan ovozlarning matni: [dalil/yangi_nutq.csv](dalil/yangi_nutq.csv).

## 6. Ochiq muammolar

Hammasi past darajali: F10-105, F10-146, F10-151, F10-152. Izohi [issues.md](issues.md) ning C bo‘limida.

## 7. Bajarilmagan tekshiruvlar

| Nima | Holat | Sabab |
|---|---|---|
| Yozuvlarni odam tinglashi | NOT_RUN | Talaffuz va ohangni faqat odam baholay oladi |
| Haqiqiy telefon, iPhone, Safari, Firefox, Chrome | NOT_RUN | Hamma sinov Microsoft Edge’da yuritildi. 390 × 844 — mobil emulyatsiya |
| Bosma darslik bilan solishtirish | BLOCKED | Papkada darslik yo‘q. Mazmun mustaqil yechim va ochiq manbalar bilan tekshirildi |
| 26 ta tashqi havolani qo‘lda ochib ko‘rish | NOT_RUN | Avtomatik so‘rovda 20 tasi 404, 5 tasi 403 javobini berdi, bittasida sertifikat tekshirilmadi. 21 tasi Flickr surat sahifasi (surat manbasi). Ro‘yxat: [dalil/tashqi.json](dalil/tashqi.json) |

Ovoz sun’iy (Microsoft Edge matnni o‘qish xizmati, norasmiy `edge-tts` vositasi orqali). 1.1 mavzu 48 kbit/s, qolganlari 40 kbit/s: sayt hajmi GitHub Pages chegarasidan (1 GB) oshmasligi uchun.

## 8. README, .gitignore va ovoz.yml

| Fayl | Git tarixi | Qaror |
|---|---|---|
| `README.md` | `b229bcf` da o‘chirilgan. Eski matn boshqa tuzilmani (58 mavzu, `gen/`, `video/`) tasvirlaydi | Eski nusxa qaytarilmadi, chunki u hozirgi 51 mavzuli saytga mos emas. Ishga tushirish tartibi shu faylning 10-bo‘limida |
| `.gitignore` | Hech qachon bo‘lmagan | Shart emas: loyihada vaqtinchalik fayl yaratadigan yig‘ish bosqichi yo‘q |
| `.github/workflows/ovoz.yml` | `b229bcf` da o‘chirilgan | Qaytarilmadi. U `tools/` va `js/alifbo.js` ga tayanadi, ular hozirgi loyihada yo‘q. Ishga tushsa, xato berardi yoki tayyor ovozlar yoniga eski tuzilmadagi fayllarni qo‘shardi |

## 9. Git holati

- Ish boshida tarmoqning oxirgi commiti `e8efe69` edi. Unda avvalgi, 65 HTML sahifali sayt turibdi; 612 sahifali tuzilma papkada commit qilinmagan holda yotgan.
- Uni egasi 2026-12-29 da shu paytgacha qilingan tuzatishlar bilan birga `b229bcf` da saqlagan va `main` ga birlashtirgan (`e537ed2`).
- Shuning uchun tuzatishdan oldingi matnlar Git tarixida yo‘q. Ular arxivda: 1-bosqich [asl-fayllar.zip](asl-fayllar.zip) (11 fayl), 2-bosqich [asl-fayllar-2.zip](asl-fayllar-2.zip) (o‘zgargan 785 ta HTML, JS va CSS faylning hammasi, 1-bosqichniki ham ichida; almashgan 249 ta rasmning eski nusxasi Git tarixida, `b229bcf` da). Har bir faylning oldingi va hozirgi SHA-256 yig‘indisi: [fayllar.csv](fayllar.csv).
- Shundan keyingi ish `10-Fizika-yagi` tarmog‘ida, `b229bcf` ustida bajarildi. 2027-01-02 da egasining roziligi bilan PR orqali `main` ga birlashtirildi. Majburiy push qilinmagan, tarix qayta yozilmagan.
- Shu kuni, birlashtirishdan keyin egasining qarori bilan F10-159 va F10-166 tuzatildi, yo‘l-yo‘lakay topilgan F10-199 va F10-200 ham. 1.5 dagi F10-201 boshqa ish oynasida tuzatilgan, tekshirilib shu tarmoqqa kiritildi. Kontrastdagi F10-202 ni ham o‘sha oyna payqagan, shundan keyingi to‘liq o‘lchovda F10-203 va F10-204 topildi. F10-205 ni ham boshqa ish oynasi tuzatgan: o‘zgarish `7bf2979` commitiga izohsiz tushib qolgan, keyin aniqlanib, alohida sinaldi. Bu o‘zgarishlar `10-Fizika-yagi` tarmog‘ida. Hisobot saqlangan paytda ular `main` da va ochiq saytda yo‘q edi.
- Ochiq sayt (<https://dadaxon82.github.io/10-Fizika/>) `main` dan yig‘iladi. Shu birlashtirishgacha unda 2026-12-27 dagi oraliq holat turgan.
- 2027-01-01 23:22 da boshqa ish oynasi bosh sahifani yangilagan: `index.html`, `ru-index.html`, `en-index.html`, `css/bosh.css`, `js/bosh.js`, `js/bosh-malumot.js`. Bu 6 fayl shu audit commitlariga kirmagan, papkada commit qilinmagan holda turibdi. Mahalliy sinovlar yangi bosh sahifa bilan o‘tgan. Commit qilingan nusxa (avvalgi bosh sahifa bilan) alohida papkaga chiqarilib solishtirildi: sayt fayllarida shu 6 tasidan boshqa farq yo‘q. O‘sha nusxada havolalar, uch til tuzilmasi va umumiy sahifalar yana sinaldi, xato 0 (`natija.zip`: chiqarish.json, havola-commit.json, tuzilma-commit.json, umum-commit.json).
- Bu hisobot saqlangan commit: `git log -1 -- audit/summary.md`.

Uch xil tekshiruvni farqlang: yuqoridagi hamma sinov mahalliy serverda o‘tdi, tarmoqqa yuborish alohida, saytda e’lon qilish alohida.

## 10. Muhit va qayta ishga tushirish

Windows 11, Microsoft Edge 159.0.4402.78 (Playwright, ko‘rinmas rejim), Python 3.13. Kerakli kutubxonalar: `playwright`, `av`, `numpy`, `scipy`, `beautifulsoup4`, `lxml`, `pillow`, transkripsiya uchun `faster-whisper`.

Saytni ochish: loyiha papkasi turgan joyda

```powershell
python -m http.server 8010
```

so‘ng <http://localhost:8010/10-Fizika/index.html>. `index.html` ni ikki marta bosib ochish ham ishlaydi.

Sinovlar (`audit/vosita` papkasidan; `x` — natija faylining nomi, har gal yangi nom bering):

```powershell
$env:PYTHONUTF8 = "1"; $env:PAR = "4"
Expand-Archive manba.zip -DestinationPath . -Force
```

| Nima | Buyruq |
|---|---|
| 2 448 ko‘rinish | `python -m s2.korinish x` |
| Matn kontrasti | `python -m s2.kontrast2 x`; tugmalar bosilgandan keyin: oldiga `$env:BOS = "1"` |
| Tugma va boshqaruvlar | `python -m s2.boshqaruv x` |
| Mashq va masalalar | `python -m s2.masq mashq x`, `python -m s2.masq masala x` |
| Bayon savollari va testlari | `python -m s2.dars mavzu x-1`, `python -m s2.dars mashq x-1` |
| Javob maydonida «4,2·10⁻³» ko‘rinishidagi yozuv | `python -m s2.daraja_test` |
| Amaliy topshiriqlar matni va javobi; oldin yechilgan savollarning ✓ belgisi saqlanishi | `python -m s2.amaliy tek`, `ESKI=<eski nusxa papkasi> python -m s2.amaliy_saqlash` |
| Uch tildagi matnlarning qirqilmagani, test variantlari | `python -m s2.bir_harf`, `python -m s2.variantlar` |
| Laboratoriyalar | `python -m s2.lab x`, 1.1 uchun `python -m s2.lab11 x` |
| 3D sahna surgichga va kadrga mosligi | `python -m s2.qayta2 lab x`, `python -m s2.qatoroq x`, `python -m s2.blok x`, `python -m s2.kamera_sub x uz ru en` |
| 3D sahnadagi asbob soni, elektr ulanish, chizg‘ich, grafik, strelka va harakat yo‘nalishi | `python -m s2.asbob x uz ru en`, `python -m s2.ulanish x`, `python -m s2.shkala x uz ru en`, `python -m s2.tayanch x`, `python -m s2.yonalish x` |
| Bayon pleyeri va navbati | `python -m s2.pley x`, `python -m s2.segm x` |
| Mashq va masala ovozlari, shu jumladan pauza va qayta boshlash | `python -m s2.qsinov x`, `python -m s2.qtugma x` |
| Bayon va namoyishning har bir bo‘lagida pauza | `python -m s2.pauza bayon x`, `python -m s2.pauza lab x`; faqat qayta yozilgan bo‘limlar: oldiga `$env:BOLIM = "noaniqlik,kirish"` |
| 3D ochilmaydigan qurilma | `python -m s2.webglsiz x` |
| Sekin yuklanish, yo‘q fayl, uzilgan aloqa, tez bosish | `python -m s2.chekka_ovoz x`, `python -m s2.chekka_bayon x`, `python -m s2.ikki_bosish x`, `python -m s2.erta_bosish x`, `python -m s2.tasodif x uz ru en 1-1 2-3` |
| Masala surgichlari 3D sahnaga mos | `python -m s2.surgich x` |
| Ovoz fayllarini dekodlash, qayta yozilganlari sahifaga ulangani | `python -m s2.dekod x`, `python -m s2.q_ulangan x` |
| Mahalliy havolalar | `python -m s2.havola` |
| Commit qilingan nusxa papkadagi bilan bir xilligi | `python -m s2.chiqarish HEAD C:/vaqtincha` |
| JavaScript sintaksisi | `python -m s2.js_sintaksis x` |
| Shu hisobotlarni natijalardan qayta tuzish (saqlangan natijalardan: `natija.zip` dagi `natija` papkasini `s2` ichiga oching, `x` o‘rniga `f` yozing) | `python -m s2.hisobot x`, `python -m s2.hisobot_fiz x x x`, `python -m s2.hisobot_lab x`, `python -m s2.hisobot_ovoz x` |
| Nutqni tanish bilan solishtirish | `python -m s2.tinglov royxat`, `python -m s2.zich s2/tinglov-b.json uz 0/1 tb` (har til uchun), `python -m s2.tinglov tahlil tb`, `python -m s2.tinglov_hukm` |

Yakuniy tekshiruvdagi hamma sinovni o‘sha tartibda qaytarish uchun (Git Bash oynasida, natijalar `f` nomi bilan yoziladi):

```bash
bash s2/yakun.sh 2; bash s2/yakun.sh 1; bash s2/yakun.sh 1b; bash s2/yakun.sh 3d; bash s2/yakun.sh ovoz; bash s2/yakun.sh 11
```

Ovoz sinovlarini bittadan, kompyuter bo‘sh paytda ishga tushiring: band kompyuterda soxta xato chiqadi.

## 11. Avvalgi audit sonlari bilan solishtirish

Avvalgi sonlar topshiriqning 2-bo‘limidan olingan. Sonlarni moslash uchun fayl qo‘shilmagan va o‘chirilmagan.

| Avvalgi kuzatuv | Hozirgi o‘lchov | Farq sababi |
|---|---|---|
| 1 548 fayl, 333 MB: 624 HTML, 165 MP3, 375 WebP, 329 JS | `audit/` dan tashqari 4 341 fayl, 851 MB: 624 HTML, 2 249 MP3, 773 WebP, 638 JS | +2 084 MP3: bayon 57 + 1 875, qayta yozilgan mashq va laboratoriya ovozi 152. +398 WebP: 3D tasvirlarning ruscha va inglizcha nusxalari (F10-195). +309 JS: 305 ta ovoz manifesti, `js/bayon.js`, `js/til.js` va yangi bosh sahifaning 2 ta fayli. +2 CSS: bayon va yangi bosh sahifa |
| 612 asosiy sahifa | 612 sahifa va 12 ta umumiy sahifa (bosh sahifa, haqida, natijalarim, o‘qituvchi, uch tilda). Takroriy yoki hech qayerdan ochilmaydigan HTML yo‘q | Farq yo‘q |
| 23 719 mahalliy havola | 30 232 (commit qilinmagan yangi bosh sahifa bilan 30 430) | Usul boshqa: bu yerda skript, uslub va rasm manzillari ham sanalgan. Shu usulda boshlang‘ich nusxada 28 387 ta chiqadi. Qo‘shilgan 1 845 tasi: `ovoz/q/` manifestlari 611, bayon uslubi, pleyeri va manifesti 459, laboratoriya sahifalarining til havolalari 459, `js/til.js` 316 |
| 5 751 sahifa ichidagi havola | 5 751 (yangi bosh sahifa bilan 5 760) | Farq yo‘q |
| 329 JS faylida sintaksis xatosi yo‘q | 638 JS fayl (2 tasi yangi bosh sahifaniki) va HTML ichidagi 780 skript: 0 xato | Yangi manifest va pleyer fayllari qo‘shildi, ichki skriptlar ham tekshirildi |
| Edge’da 18 sahifa ochilgan, 12 ovoz tugmasi bosilgan | 612 sahifa, 2 448 ko‘rinish, hamma ovoz bo‘lagi | Tanlama o‘rniga to‘liq qamrov |
| 153 bayonda ovoz tugmasi va manifest yo‘q | 153 bayonda bor | F10-001, F10-100 |
| `ovoz/uz.js`, `ru.js`, `en.js` va `ovoz/t/x-*.js` vazifasi | Birinchisi 1.1 ning mashq, masala va laboratoriya ovozi. `x-*` boshqa 50 mavzuning umumiy xabarlari (to‘g‘ri, xato, bo‘sh javob). Ikkalasi ham ishlaydi va saqlangan; qayta yozilgan gaplar `ovoz/q/` da, ular birinchi yuklanadi | — |
