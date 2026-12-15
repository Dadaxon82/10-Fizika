"""10-sinf fizika: boblar va mavzular (darslik tuzilmasi).

§1–§45 — darslikdagi mavzular; har biri uchun `darslar/mavzuN.html` interaktiv dars ilovasi bor, sahifa mazmuni
(taqdimot, test, formulalar, lug‘at) `gen/data/darslar.json` dan olinadi (tools/darslar_data.js shu ilovalardan ajratadi).
§46–§58 — yillik tematik rejadagi qo‘shimcha mavzular (elektroliz, gazlarda tok, magnit maydon); mazmuni `gen/data/reja.json` da.
"""

# Boblar: (rim raqami, nomi, kalit, [xalqaro muvofiqlik: Cambridge 9702, IB DP Physics, NGSS HS-PS], PhET simulyatorlari)
BOBLAR = [
    ("I", "Kinematika", "kin", {"cam": "1, 2, 12.1", "ib": "A.1", "ngss": "HS-PS2-1"},
     [("Projectile Motion", "projectile-motion"), ("Vector Addition", "vector-addition")]),
    ("II", "Dinamika", "din", {"cam": "3.1–3.2, 4.1, 12.2, 13", "ib": "A.2, D.1", "ngss": "HS-PS2-1, HS-PS2-4"},
     [("Forces and Motion: Basics", "forces-and-motion-basics"), ("Gravity and Orbits", "gravity-and-orbits")]),
    ("III", "Saqlanish qonunlari", "saq", {"cam": "3.3, 5", "ib": "A.2, A.3", "ngss": "HS-PS2-2, HS-PS3-1, HS-PS3-2"},
     [("Collision Lab", "collision-lab"), ("Energy Skate Park: Basics", "energy-skate-park-basics")]),
    ("IV", "Statika va gidrodinamika", "stat", {"cam": "4.2–4.3", "ib": "A.2, A.4", "ngss": "HS-PS2-1"},
     [("Balancing Act", "balancing-act"), ("Under Pressure", "under-pressure")]),
    ("V", "Mexanik tebranishlar va to‘lqinlar", "teb", {"cam": "7, 8, 17", "ib": "C.1–C.4", "ngss": "HS-PS4-1"},
     [("Pendulum Lab", "pendulum-lab"), ("Masses and Springs", "masses-and-springs"), ("Wave on a String", "wave-on-a-string")]),
    ("VI", "Termodinamika asoslari", "term", {"cam": "14, 16", "ib": "B.1, B.4", "ngss": "HS-PS3-1, HS-PS3-4"},
     [("Gas Properties", "gas-properties"), ("Energy Forms and Changes", "energy-forms-and-changes")]),
    ("VII", "Elektrodinamika (elektrostatika)", "els", {"cam": "18, 19", "ib": "D.2, D.3", "ngss": "HS-PS2-4, HS-PS3-5"},
     [("Coulomb’s Law", "coulombs-law"), ("Charges and Fields", "charges-and-fields"), ("Capacitor Lab: Basics", "capacitor-lab-basics")]),
    ("VIII", "O‘zgarmas tok qonunlari", "tok", {"cam": "9, 10", "ib": "B.5", "ngss": "HS-PS3-3"},
     [("Ohm’s Law", "ohms-law"), ("Circuit Construction Kit: DC", "circuit-construction-kit-dc")]),
    ("IX", "Turli muhitlarda elektr toki", "muhit", {"cam": "9, 10", "ib": "B.5", "ngss": "HS-PS2-6"},
     [("Circuit Construction Kit: DC", "circuit-construction-kit-dc"), ("Conductivity", "conductivity")]),
    ("X", "Magnit maydon. Elektromagnit induksiya", "mag", {"cam": "20", "ib": "D.2, D.3, D.4", "ngss": "HS-PS2-5, HS-PS3-5"},
     [("Magnets and Electromagnets", "magnets-and-electromagnets"), ("Faraday’s Law", "faradays-law")]),
]

# (raqam, bob, nomi, laboratoriya ishimi)
_M = [
    (1, "kin", "Mexanik harakat", 0),
    (2, "kin", "Mexanik harakat turlari", 0),
    (3, "kin", "Vertikal harakat", 0),
    (4, "kin", "Notekis aylanma harakat", 0),
    (5, "kin", "Harakatni uzatish", 0),
    (6, "kin", "Gorizontal otilgan jism harakati", 0),
    (7, "kin", "Gorizontga qiya otilgan jism harakati", 0),
    (8, "kin", "Gorizontga qiya otilgan jism harakatini o‘rganish", 1),
    (9, "din", "Dinamika qonunlari", 0),
    (10, "din", "Galileyning nisbiylik prinsipi. Inersial va noinersial sanoq sistemalari", 0),
    (11, "din", "Gravitatsion maydonda harakat", 0),
    (12, "din", "Jism og‘irligi", 0),
    (13, "din", "Jismning bir necha kuch ta’siridagi harakati", 0),
    (14, "saq", "Energiya va ish. Energiyaning saqlanish qonuni", 0),
    (15, "saq", "Qiya tekislikda foydali ish koeffitsiyentini aniqlash", 1),
    (16, "saq", "Jismlarning absolyut elastik va noelastik to‘qnashishi", 0),
    (17, "stat", "Jismlarning muvozanatda bo‘lish shartlari", 0),
    (18, "stat", "Momentlar qoidasiga asoslanib ishlaydigan mexanizmlar", 0),
    (19, "stat", "Aylanma harakat dinamikasi", 0),
    (20, "stat", "Suyuqlik va gazlar harakati. Oqimning uzluksizlik teoremasi. Bernulli tenglamasi", 0),
    (21, "stat", "Harakatlanayotgan gaz va suyuqliklarda bosimning tezlikka bog‘liqligidan texnikada foydalanish", 0),
    (22, "teb", "Garmonik tebranishlar", 0),
    (23, "teb", "Prujinali va matematik mayatniklar", 0),
    (24, "teb", "Matematik mayatnik yordamida erkin tushish tezlanishini aniqlash", 1),
    (25, "teb", "Majburiy tebranishlar. Texnikada rezonans", 0),
    (26, "teb", "Mexanik to‘lqinlarning muhitlarda tarqalishi. Ultra va infratovushlardan foydalanish", 0),
    (27, "term", "Issiqlik jarayonlarining qaytmasligi. Termodinamika qonunlari", 0),
    (28, "term", "Adiabatik jarayon. Issiqlik mashinasining FIK. Karno sikli", 0),
    (29, "term", "Issiqlik dvigatellarining inson hayotidagi ahamiyati. Issiqlik dvigatellari va ekologiya", 0),
    (30, "els", "Zaryadning saqlanish qonuni. Nuqtaviy zaryad maydoni. Superpozitsiya prinsipi", 0),
    (31, "els", "Zaryadlangan sharning elektr maydoni. Dielektrik singdiruvchanlik", 0),
    (32, "els", "Nuqtaviy zaryad maydonining potensiali. Potensiallar farqi", 0),
    (33, "els", "Elektrostatik maydonda zaryadni ko‘chirishda bajarilgan ish", 0),
    (34, "els", "Elektr maydon energiyasi", 0),
    (35, "tok", "Elektr o‘tkazuvchanlik. Tok kuchining kuchlanishga bog‘liqligi", 0),
    (36, "tok", "Tok kuchi va tok zichligi. Elektr tokining ta’sirlari", 0),
    (37, "tok", "Butun zanjir uchun Om qonuni. Tok manbaining FIK", 0),
    (38, "tok", "Tok manbalarini ketma-ket va parallel ulash", 0),
    (39, "tok", "Ampermetr va voltmetrning o‘lchash chegarasini oshirish", 0),
    (40, "tok", "Tok manbaining EYuK va ichki qarshiligini aniqlash", 1),
    (41, "muhit", "Vakuumda elektr toki", 0),
    (42, "muhit", "Metall o‘tkazgichlar qarshiligining temperaturaga bog‘liqligi", 0),
    (43, "muhit", "Yarimo‘tkazgichlarda xususiy va aralashmali o‘tkazuvchanlik", 0),
    (44, "muhit", "Yarimo‘tkazgichli asboblar (diod, tranzistor)", 0),
    (45, "muhit", "Yarimo‘tkazgichli diodning volt-amper xarakteristikasini o‘rganish", 1),
    # Tematik rejadagi qo‘shimcha mavzular (interaktiv dars ilovasi hali yo‘q)
    (46, "muhit", "Suyuqliklarda elektr toki", 0),
    (47, "muhit", "Faradeyning birinchi va ikkinchi qonuni", 0),
    (48, "muhit", "Elektrolizdan turmushda va texnikada foydalanish", 0),
    (49, "muhit", "Gazlarda elektr toki", 0),
    (50, "mag", "Magnit maydon induksiyasi. Tokli o‘tkazgichlarning magnit maydoni", 0),
    (51, "mag", "Magnit maydonning tokli o‘tkazgichga ta’siri", 0),
    (52, "mag", "Tokli o‘tkazgichlarning o‘zaro ta’siri", 0),
    (53, "mag", "Tokli o‘tkazgichni magnit maydonda ko‘chirishda bajarilgan ish", 0),
    (54, "mag", "Magnit maydonda zaryadning harakati", 0),
    (55, "mag", "O‘zgarmas tok elektr dvigateli", 0),
    (56, "mag", "Elektromagnit induksiya", 0),
    (57, "mag", "O‘zinduksiya. Induktivlik", 0),
    (58, "mag", "Tokning magnit maydon energiyasi. Moddalarning magnit xossalari", 0),
]
# §46–§58 → reja.json dagi dars raqami (yillik tematik reja)
REJA = {46: 44, 47: 45, 48: 47, 49: 49, 50: 55, 51: 56, 52: 57, 53: 58, 54: 59, 55: 61, 56: 63, 57: 65, 58: 66}
VIDEO = {11, 13, 34, 36}  # video/mavzuN.mp4 mavjud

MAVZULAR = [{"n": n, "bob": b, "title": t, "lab": bool(l)} for n, b, t, l in _M]
