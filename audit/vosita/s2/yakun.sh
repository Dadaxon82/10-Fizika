#!/bin/bash
# Yakuniy versiyadagi to'liq sinov (nom: f). Har bir vosita tugagan sahifalarni tashlab ketadi, shuning uchun qayta ishga tushirish xavfsiz.
#   bash s2/yakun.sh 1|1b|2|3d|ovoz|11        natija: s2/natija/*, jurnal: s2/natija/yakun-<qator>.log
cd "$(dirname "$0")/.."; export PYTHONUTF8=1 CHEGARA=14400; J=s2/natija/yakun-$1.log
q(){ local t=$(date +%s); echo "[$(date +%H:%M:%S)] boshlandi: $*" >> $J; "$@" > s2/natija/yakun-oxirgi-$L.txt 2>&1; local r=$?; echo "[$(date +%H:%M:%S)] tugadi ($(( $(date +%s)-t )) s, kod $r): $* | $(tail -n 2 s2/natija/yakun-oxirgi-$L.txt | tr '\n' ' ' | cut -c1-420)" >> $J; }
L=$1
case $1 in
1) export PAR=${P1:-3}
   for o in 1366x768:f 390x844:f390; do for w in lab mashq masala; do OLCHAM=${o%%:*} q python -m s2.qayta2 $w ${o##*:}; done; done
   q python -m s2.harakat f; q python -m s2.mutanosib f; q python -m s2.mutanosib_karta f
   for l in uz ru en; do q python -m s2.sahna f-$l $l; q python -m s2.sahna_tahlil f-$l; done
   q python -m s2.lab f; q python -m s2.lab11 f; q python -m s2.lab tahlil f ;;
2) export PAR=${P2:-3}
   q python -m s2.js_sintaksis f; q python -m s2.q_ulangan f; q python -m s2.havola; q python -m s2.tuzilma
   q python -m s2.korinish f; q python -m s2.korinish tahlil f
   for m in mashq masala; do q python -m s2.masq $m f; q python -m s2.masq tahlil $m f; done
   q python -m s2.boshqaruv f; q python -m s2.boshqaruv tahlil f
   q python -m s2.tilskan f; q python -m s2.tilskan tahlil f; q python -m s2.tilotish f
   q python -m s2.dars mavzu f-1; q python -m s2.dars mashq f-1
   q python -m s2.umumiy_sahifa f; q python -m s2.natijalarim; q python -m s2.haqida_sinov; q python -m s2.oqituvchi; q python -m s2.fayl_usuli ;;
1b) export PAR=${P1:-3}   # qayta2 ning tuzatilgan usuli (ikkala holatda bir xil strelkalar) bilan to'liq qayta yurish
   for o in 1366x768:f 390x844:f390; do for w in lab mashq masala; do OLCHAM=${o%%:*} q python -m s2.qayta2 $w ${o##*:}; done; done
   for n in f f390; do for w in lab karta; do q python -m s2.qayta2 kor $w $n; done; done ;;
3d) export PAR=${P1:-4}   # asboblardagi son, elektr sxemalar, chizg'ich va grafik, harakat yo'nalishi, strelka uzunligi, kamera kadrlari, sahnadagi son va masala sharti
   q python -m s2.asbob f uz ru en; q python -m s2.ulanish f; q python -m s2.tayanch f; q python -m s2.shkala f uz ru en; q python -m s2.shkala tahlil f; q python -m s2.yonalish f
   for o in 1366x768:f 390x844:f390; do OLCHAM=${o%%:*} q python -m s2.kamera_sub ${o##*:} uz ru en; done
   for o in 1366x768:q 390x844:q390; do OLCHAM=${o%%:*} q python -m s2.qatoroq ${o##*:}-1; OLCHAM=${o%%:*} q python -m s2.blok ${o##*:}; done
   q python -m s2.ekran_son f; q python -m s2.ekran_son tekshir f ;;
ovoz) export PAR=${P3:-4}
   q python -m s2.ichma2 f
   HAMMA=1 PAR=${PQ:-$PAR} q python -m s2.qsinov f; q python -m s2.qsinov tahlil f
   q python -m s2.pley f; q python -m s2.pley tahlil f
   q python -m s2.segm f; q python -m s2.segm tahlil f
   q python -m s2.qtugma f
   PAR=3 q python -m s2.demo1x f
   PAR=3 q python -m s2.pley f 1-1; PAR=3 q python -m s2.segm f 1-1          # 1.1 ham yakuniy versiyada
   q python -m s2.pauza bayon f; PAR=3 q python -m s2.pauza lab f            # pauza va davom ettirish har bir bo'lakda
   PAR=3 q python -m s2.chekka_ovoz f; PAR=3 q python -m s2.chekka_bayon f; PAR=3 q python -m s2.ikki_bosish f; PAR=3 q python -m s2.erta_bosish f   # sekin yuklanish, yo'q fayl, uzilgan aloqa, tez bosish
   PAR=3 q python -m s2.surgich f; TUR=8 PAR=3 q python -m s2.tasodif f uz ru en 1-1 2-3 3-4 4-6 5-7 6-2 7-2 8-4      # surgich = son = sahna; tasodifiy tez bosishlar
   q python -m s2.webglsiz f; PAR=2 q python -m s2.webglsiz_lab f; q python -m s2.pauza_teskari ;;
11) q python sinov12.py; q python chekka.py; q python qoshni9.py natija/qoshni9.json
   q python -m s2.karta11 f; OLCHAM=390x844 q python -m s2.karta11 f390 ;;
esac
echo "[$(date +%H:%M:%S)] QATOR TUGADI: $1" >> $J
