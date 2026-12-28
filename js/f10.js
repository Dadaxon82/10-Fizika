/* Fizika 10: farazni eslab qolish, laboratoriya oynasi, natijalar jadvali */
(() => {
  'use strict';
  const d = document, $$ = (s, r = d) => [...r.querySelectorAll(s)], LS = { g(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }, s(k, v) { try { localStorage.setItem(k, v); } catch (e) { } } };
  $$('[data-eslab]').forEach(t => { t.value = LS.g(t.dataset.eslab) || ''; t.addEventListener('input', () => { LS.s(t.dataset.eslab, t.value); faraz(); }); });
  function faraz() { const q = d.getElementById('faraz-qayt'), v = (LS.g('f10:faraz:' + (q && q.dataset.k || '1.1')) || '').trim(); if (q) q.textContent = v ? (d.documentElement.lang === 'en' ? '“' + v + '”' : '«' + v + '»') : window.YAF_ALIF ? YAF_ALIF.A('hali yozilmagan') : 'hali yozilmagan'; } faraz();
  const w = d.querySelector('.lab-wrap'); if (w) { const y = w.querySelector('.lab-yop'), k = v => { w.classList.toggle('keng', v); y.hidden = !v; d.body.style.overflow = v ? 'hidden' : ''; if (!v) w.scrollIntoView({ block: 'center' }); }; addEventListener('message', e => { if (e.data && e.data.f10 === 'keng' && e.source === w.querySelector('iframe').contentWindow) k(!w.classList.contains('keng')); }); y.onclick = () => k(false); d.addEventListener('keydown', e => { if (e.key === 'Escape' && w.classList.contains('keng')) k(false); }); }
})();
