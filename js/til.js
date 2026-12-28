/* Fizika 10: ruscha va inglizcha sahifalarda skriptlar chiqaradigan yozuvlarni tarjima qiladi.
   Lug'at: js/til-ru.js yoki js/til-en.js (F10_TR: aniq — so'zma-so'z, naq — {0}, {1} o'rinli qoliplar). Boshqa skriptlardan oldin ulanadi.
   A() oddiy matnni ham, HTML bo'lagini ham oladi: teglar o'zgarmaydi, faqat ular orasidagi matn va aria-label, title, placeholder, alt tarjima qilinadi. */
(() => {
  'use strict';
  const T = window.F10_TR; if (!T || window.YAF_ALIF) return;
  const en = document.documentElement.lang.startsWith('en'), bor = Object.prototype.hasOwnProperty;
  const naq = T.naq.map(([n, t]) => {
    const o = [], q = n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/\\\{(\d)\\\}/g, (_, k) => { o.push(k); return '([^]*?)'; });
    return [new RegExp('^' + q + '$'), o, t];
  });
  const son = s => en ? s.replace(/(\d),(?=\d)/g, '$1.') : s;   // inglizchada o'nli belgi nuqta
  function lugat(s) {   // topilmasa null
    if (bor.call(T.aniq, s)) return T.aniq[s];
    for (const [q, o, t] of naq) { const m = q.exec(s); if (m) return t.replace(/\{(\d)\}/g, (_, k) => A(m[1 + o.indexOf(k)])).replace(/ \((.+) = \1\)/, ''); }   // «(5 км = 5 км)» kabi bir xil tenglik yozilmaydi
    return null;
  }
  const matn = s => s.replace(/^(\s*)([^]*?)(\s*)$/, (_, a, b, c) => a + (b && (lugat(b) ?? son(b))) + c);
  function A(x) {
    const s = String(x); if (s.includes('<br')) return s.split(/(<br[^>]*>)/).map((q, i) => i % 2 ? q : A(q)).join('');   // har qator alohida tarjima qilinadi
    const t = lugat(s); if (t !== null) return t;
    if (!s.includes('<')) return matn(s);
    return s.replace(/<[^>]*>|[^<]+/g, q => q[0] === '<' ? q.replace(/\s(aria-label|title|placeholder|alt)="([^"]*)"/g, (_, k, v) => ` ${k}="${matn(v)}"`) : matn(q));
  }
  window.YAF_ALIF = { A, toOld: s => s, toNew: s => s };
})();
