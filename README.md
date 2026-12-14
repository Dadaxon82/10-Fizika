# Fizika 10 — interaktiv elektron darslik

Umumta’lim maktablarining 10-sinf o‘quvchilari uchun xalqaro talablar asosidagi fizika elektron darsligi.
Tuzilma, dizayn va sahifa generatori [«Umumiy fizika»](https://github.com/Dadaxon82/Umumiy-fizika) elektron darsligidan olingan.

Sayt (GitHub Pages yoqilgach): https://dadaxon82.github.io/10-Fizika/

## Tarkibi

| Bo‘lim | Fayllar |
|---|---|
| Bosh sahifa: boblar va mavzular, laboratoriya ishlari, PhET modellari, prompt generatori | `index.html` |
| 51 ta mavzu (8 bob): maqsad va natijalar, tayanch tushunchalar, nazariya, ishlangan misollar, interaktiv model, «Fizika hayotda», tipik xatolar, test, A/B/C darajadagi masalalar, manbalar, 45 daqiqalik dars rejasi | `mavzu1.html` … `mavzu51.html` |
| Laboratoriyaga kirish: xavfsizlik, o‘lchash xatoliklari, grafik, hisobot | `laboratoriya.html` |
| 20 ta laboratoriya ishi: maqsad, jihozlar, nazariy asos, tartib, jadval, xatolik hisobi, virtual tajriba, savollar, xavfsizlik | `lab1.html` … `lab20.html` |
| Annotatsiya va mundarija | `annotatsiya.html` |
| Xalqaro standartlar: Cambridge 9702, IB DP Physics, NGSS, PISA | `standartlar.html` |
| O‘qituvchi uchun qo‘llanma, atamalar lug‘ati | `oqituvchi.html`, `glossariy.html` |

Boblar: I. Kinematika · II. Dinamika · III. Saqlanish qonunlari · IV. Statika, gidro- va aerostatika · V. Molekulyar-kinetik nazariya · VI. Termodinamika va moddaning agregat holatlari · VII. Elektrostatika · VIII. O‘zgarmas elektr toki.

Hozircha mavzu va laboratoriya sahifalarida tuzilma tayyor; mazmuni yozilmagan bo‘limlarda «Tayyorlanmoqda» belgisi turadi.

## Mazmunni tahrirlash

Sahifalar `gen/` papkasidagi Python fayllaridan yaratiladi (HTML fayllarni qo‘lda tahrirlamang):

- `gen/mavzular.py` — boblar (xalqaro muvofiqlik, PhET), mavzular va laboratoriya ishlari ro‘yxati. Mavzuga `goal`, `outcomes`, `terms`, `theory`, `examples`, `life`, `mistakes`, `quiz`, `tasks` maydonlarini, laboratoriya ishiga `theory`, `steps`, `questions` maydonlarini qo‘shsangiz, «Tayyorlanmoqda» o‘rniga mazmun chiqadi;
- `gen/build.py` — sahifa shablonlari; `gen/common.py` — sarlavha, menyu, footer, xalqaro manbalar; `gen/alifbo.py` — yangi o‘zbek alifbosi.

```bash
python gen/build.py .            # barcha sahifalarni qayta yaratish
python tools/check_pages.py .    # ichki havolalar va #ankorlarni tekshirish
```

Ovoz: `main` ga yuklangach `.github/workflows/ovoz.yml` o‘zbekcha MP3 fayllarni (`audio/uz/`) yaratadi.

## Litsenziya

Darslik mazmuni — CC BY-NC-SA 4.0; dastur kodi — MIT (`LICENSE-CODE`). KaTeX — MIT, shriftlar — SIL OFL 1.1 (`vendor/`).
