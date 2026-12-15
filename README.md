# Fizika 10 — interaktiv elektron darslik

Umumta’lim maktablarining 10-sinf o‘quvchilari uchun xalqaro talablar asosidagi fizika elektron darsligi.
Tuzilma, dizayn va sahifa generatori [«Umumiy fizika»](https://github.com/Dadaxon82/Umumiy-fizika) elektron darsligidan olingan.

Sayt (GitHub Pages yoqilgach): https://dadaxon82.github.io/10-Fizika/

## Tarkibi

| Bo‘lim | Fayllar |
|---|---|
| Bosh sahifa: 10 bob bo‘yicha 58 mavzu, laboratoriya ishlari, PhET modellari, prompt generatori | `index.html` |
| 58 ta mavzu sahifasi: dars rejasi va maqsad, nazariya, ishlangan masalalar, interaktiv dars, video, fizika hayotda, tarixiy ma’lumot, formulalar va lug‘at, test, xulosa va savollar, o‘qituvchi uchun tavsiyalar | `mavzu1.html` … `mavzu58.html` |
| 58 ta interaktiv dars ilovasi: taqdimot, 4 ta simulyatsiya, VR laboratoriya, video dars, test, 10 ta o‘yin, kutubxona, reyting, sertifikat (§1–§45 — muallif ilovalari, §46–§58 — shu uslubda yaratilgan) | `darslar/mavzu1.html` … `darslar/mavzu58.html` |
| Video darslar (§11, §13, §34, §36) | `video/` |
| Laboratoriyaga kirish; laboratoriya ishlari — §8, §15, §24, §40, §45 | `laboratoriya.html` |
| Annotatsiya va mundarija, xalqaro standartlar (Cambridge 9702, IB DP, NGSS, PISA), o‘qituvchi qo‘llanmasi, lug‘at | `annotatsiya.html`, `standartlar.html`, `oqituvchi.html`, `glossariy.html` |

Boblar: I. Kinematika · II. Dinamika · III. Saqlanish qonunlari · IV. Statika va gidrodinamika · V. Mexanik tebranishlar va to‘lqinlar · VI. Termodinamika asoslari · VII. Elektrodinamika · VIII. O‘zgarmas tok qonunlari · IX. Turli muhitlarda elektr toki · X. Magnit maydon. Elektromagnit induksiya.

§46–§58 yillik tematik rejadan olingan (elektroliz, gazlarda tok, magnit maydon); ularning interaktiv darslari `tools/yangi_dars/` generatori bilan §36 ilovasi uslubida yaratilgan.

## Mazmunni tahrirlash

Sahifalar `gen/` papkasidagi Python fayllaridan yaratiladi (HTML fayllarni qo‘lda tahrirlamang):

- `gen/mavzular.py` — boblar (xalqaro muvofiqlik, PhET) va mavzular ro‘yxati;
- `gen/data/darslar.json` — §1–§58 mazmuni (taqdimot, test, formulalar, lug‘at). Dars ilovasini (`darslar/mavzuN.html`) o‘zgartirgach qayta ajrating: `node tools/darslar_data.js gen/data/darslar.json darslar/*.html`;
- `gen/data/reja.json` — §46–§58 tematik reja ma’lumotlari (zaxira);
- `tools/yangi_dars/` — §46–§58 interaktiv darslari: mazmun `mavzu_a.py`, `mavzu_b.py`, `mavzu_c.py`, simulyatsiyalar `sim.js`. O‘zgartirgach: `python tools/yangi_dars/build.py .`, so‘ng yuqoridagi ajratish buyrug‘i va `gen/build.py`;
- `gen/build.py` — sahifa shablonlari; `gen/common.py` — sarlavha, menyu, footer, xalqaro manbalar; `gen/alifbo.py` — yangi o‘zbek alifbosi.

```bash
python gen/build.py .            # barcha sahifalarni qayta yaratish
python tools/check_pages.py .    # ichki havolalar va #ankorlarni tekshirish
```

Ovoz: `main` ga yuklangach `.github/workflows/ovoz.yml` o‘zbekcha MP3 fayllarni (`audio/uz/`) yaratadi.

## Litsenziya

Darslik mazmuni — CC BY-NC-SA 4.0; dastur kodi — MIT (`LICENSE-CODE`). KaTeX va Three.js — MIT, shriftlar — SIL OFL 1.1 (`vendor/`).
