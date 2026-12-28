/* Fizika 10: mavzu bayonini ovozli tinglash.
   Yozuvlar: ovoz/b/N-N-{til}.js (F10_OVOZ sxemasi, har bo'limga bitta MP3). Matndagi bloklar data-ov="kalit" bilan bog'langan.
   Yozuvlar ro'yxati ulanmagan sahifada hech narsa chiqmaydi. Ovoz faqat foydalanuvchi bosganda yuklanadi va boshlanadi. */
(() => {
  'use strict';
  const d = document, til = (d.documentElement.lang || 'uz').slice(0, 2);
  const R = (window.F10_OVOZ || []).filter(x => x.tur === 'bayon' && x.til === til).sort((a, b) => a.tartib - b.tartib)
    .map(x => ({ ...x, seg: Object.entries(x.t).map(([k, [a]]) => [k, a]) }));
  const hero = d.querySelector('.page-hero .container');
  if (!R.length || !hero) return;

  const M = {
    uz: { nom: 'Ovozli bayon', ijro: 'Ijro', pauza: 'Pauza', davom: 'Davom ettirish', bosh: 'Boshidan tinglash', qayta: 'Qayta urinish', old: 'Oldingi bo‘lim', key: 'Keyingi bo‘lim', yop: 'Pleyerni yopish', bolim: 'Bo‘lim', tezlik: 'Tezlik',
      yuk: 'Ovoz yuklanmoqda…', sekin: 'Ovoz sekin yuklanmoqda. Internet aloqasini tekshiring.', xato: 'Ovoz ijro etilmadi. «Qayta urinish»ni bosing.', yoq: 'Bu bo‘limning ovoz fayli topilmadi. «Qayta urinish»ni bosing yoki boshqa bo‘limni tanlang.', aloqa: 'Internet aloqasi yo‘q. Aloqa tiklangach, «Qayta urinish»ni bosing.', tugadi: 'Bayon tugadi.', lab: 'Laboratoriya ovozi boshlandi, bayon pauza qilindi.' },
    ru: { nom: 'Озвученный урок', ijro: 'Воспроизвести', pauza: 'Пауза', davom: 'Продолжить', bosh: 'Слушать сначала', qayta: 'Повторить попытку', old: 'Предыдущий раздел', key: 'Следующий раздел', yop: 'Закрыть плеер', bolim: 'Раздел', tezlik: 'Скорость',
      yuk: 'Звук загружается…', sekin: 'Звук загружается медленно. Проверьте подключение к интернету.', xato: 'Не удалось воспроизвести звук. Нажмите «Повторить попытку».', yoq: 'Звуковой файл этого раздела не найден. Нажмите «Повторить попытку» или выберите другой раздел.', aloqa: 'Нет подключения к интернету. Когда связь появится, нажмите «Повторить попытку».', tugadi: 'Урок прослушан до конца.', lab: 'Включился звук лаборатории, урок поставлен на паузу.' },
    en: { nom: 'Narrated lesson', ijro: 'Play', pauza: 'Pause', davom: 'Resume', bosh: 'Listen from the start', qayta: 'Try again', old: 'Previous section', key: 'Next section', yop: 'Close player', bolim: 'Section', tezlik: 'Speed',
      yuk: 'Loading audio…', sekin: 'The audio is loading slowly. Check your internet connection.', xato: 'The audio could not be played. Press “Try again”.', yoq: 'The audio file for this section was not found. Press “Try again” or choose another section.', aloqa: 'No internet connection. When it is back, press “Try again”.', tugadi: 'End of the lesson.', lab: 'The lab audio started, so the lesson is paused.' },
  }[til];
  const ik = s => `<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">${s}</svg>`;
  const IK = {
    ijro: ik('<path d="M7 4v16l13-8z"/>'), pauza: ik('<path d="M6 4h4v16H6zM14 4h4v16h-4z"/>'), old: ik('<path d="M6 5h2v14H6zM20 5v14L9 12z"/>'), key: ik('<path d="M16 5h2v14h-2zM4 5v14l11-7z"/>'),
    bosh: ik('<path d="M12 5V1L6 6l6 5V7a6 6 0 1 1-6 6H4a8 8 0 1 0 8-8z"/>'), yop: ik('<path d="M6.4 5 5 6.4 10.6 12 5 17.6 6.4 19l5.6-5.6 5.6 5.6 1.4-1.4-5.6-5.6L19 6.4 17.6 5 12 10.6z"/>'),
  };
  const xot = { g: k => { try { return localStorage.getItem(k); } catch (e) { return null; } }, s: (k, v) => { try { localStorage.setItem(k, v); } catch (e) { /* xotira yopiq */ } } };

  /* ---------- Ko'rinish: sarlavhadagi tugma va pastki pleyer ---------- */
  const joy = d.createElement('div'); joy.className = 'hero-tools';
  joy.innerHTML = `<button type="button" class="voice-btn" data-b="asosiy">${IK.ijro}<span></span></button>`;
  hero.prepend(joy);
  const p = d.createElement('div'); p.className = 'yaf-player f7-player bayon'; p.hidden = true;
  p.setAttribute('role', 'region'); p.setAttribute('aria-label', M.nom);
  const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
  let ro = '', g = '';
  R.forEach((x, k) => { const y = x.guruh || ''; if (y !== g) { if (g) ro += '</optgroup>'; if (y) ro += `<optgroup label="${esc(y)}">`; g = y; } ro += `<option value="${k}">${esc(x.nomi)}</option>`; });
  if (g) ro += '</optgroup>';
  const tug = (b, nom, c = '') => `<button type="button" data-b="${b}"${c ? ` class="${c}"` : ''} title="${nom}" aria-label="${nom}">${IK[b] || IK.ijro}</button>`;
  p.innerHTML = `<label class="bol"><span class="sr">${M.bolim}</span><select data-s="bolim">${ro}</select></label><span class="tm"></span>`
    + tug('old', M.old) + tug('asosiy', M.ijro, 'main') + tug('key', M.key) + tug('bosh', M.bosh)
    + `<label class="rate"><span class="sr">${M.tezlik}</span><select data-s="tezlik">${[.75, 1, 1.25, 1.5].map(v => `<option value="${v}">${til === 'en' ? v : String(v).replace('.', ',')}×</option>`).join('')}</select></label>`
    + tug('yop', M.yop) + '<p class="hol" role="status"></p>';
  d.body.appendChild(p);
  const $ = s => p.querySelector(s), bolimT = $('[data-s=bolim]'), tezlikT = $('[data-s=tezlik]'), vaqtT = $('.tm'), holT = $('.hol');
  const asosiy = [joy.firstChild, $('[data-b=asosiy]')];

  /* ---------- Holat ----------
     h: kutish | tayyor (bo'lim tanlangan) | yuk | ijro | pauza | xato | tugadi */
  const a = new Audio(); a.preload = 'auto';
  let h = 'kutish', i = 0, sid = 0, qaytish = 0, faol = null, kuzat = true, sekin = 0, oldindan = -1;
  const ovozda = () => h === 'ijro' || h === 'yuk';
  const daq = s => { s = Math.max(0, Math.floor(s || 0)); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
  const ayt = s => { if (holT.textContent !== s) holT.textContent = s; };
  function vaqt() { vaqtT.textContent = daq(ovozda() || h === 'pauza' ? a.currentTime : h === 'xato' ? qaytish : 0) + ' / ' + daq(R[i].fayl); }
  function hol(y, xabar = '') {
    h = y; clearTimeout(sekin);
    if (y === 'yuk') sekin = setTimeout(() => ayt(M.sekin), 8000);
    const nom = ovozda() ? M.pauza : y === 'pauza' ? M.davom : y === 'xato' ? M.qayta : M.ijro, rasm = ovozda() ? IK.pauza : y === 'xato' ? IK.bosh : IK.ijro;
    asosiy.forEach((b, k) => { b.querySelector('svg').outerHTML = rasm; if (k) { b.title = nom; b.setAttribute('aria-label', nom); } else b.lastChild.textContent = M.nom + ': ' + nom; b.classList.toggle('on', !k && ovozda()); });
    $('[data-b=old]').setAttribute('aria-disabled', String(!i)); $('[data-b=key]').setAttribute('aria-disabled', String(i === R.length - 1));
    p.hidden = y === 'kutish'; d.body.classList.toggle('has-player', y !== 'kutish');
    bolimT.value = String(i); ayt(xabar); vaqt();
  }

  /* ---------- Matndagi faol joy ---------- */
  const blok = k => [...d.querySelectorAll('[data-ov]')].filter(e => e.dataset.ov === k);
  function belgila(k) {
    if (k === faol) return;
    faol = k; d.querySelectorAll('.reading').forEach(e => e.classList.remove('reading'));
    if (!k) return;
    blok(k).forEach(e => e.classList.add('reading')); korsat();
  }
  function korsat() {   // faol blok ko'rinmasa, uni sarlavha va pleyer orasiga keltiradi
    const e = blok(faol).filter(x => x.getClientRects().length); if (!e.length) return;
    const bosh = d.querySelector('.site-header'), T = (bosh ? Math.max(0, bosh.getBoundingClientRect().bottom) : 0) + 14, joyi = (p.hidden ? innerHeight : p.getBoundingClientRect().top) - 14 - T;
    const r = e.map(x => { const f = x.closest('figure'), q = f && f.getBoundingClientRect(); return q && q.height <= joyi ? q : x.getBoundingClientRect(); });
    const y1 = Math.min(...r.map(q => q.top)), y2 = Math.max(...r.map(q => q.bottom));
    if (y1 >= T - 1 && y2 <= T + joyi + 1) { kuzat = true; return; }
    const f = d.activeElement; if (!kuzat || (f && !p.contains(f) && f.matches('iframe,textarea,select,input:not([type=radio],[type=checkbox])'))) return;   // foydalanuvchi sahifani o'zi aylantirgan, yozayotgan yoki laboratoriyada ishlayotgan bo'lsa, sahifa siljimaydi
    const dy = y1 - T - Math.max(0, joyi - (y2 - y1)) / 2;   // uzoq masofaga darhol o'tadi: yo'ldagi rasm va 3D oynalar bekorga yuklanmaydi
    scrollBy({ top: dy, behavior: Math.abs(dy) > 2 * innerHeight || matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth' });
  }
  const qolda = e => { if (!p.contains(e.target)) kuzat = false; };
  addEventListener('wheel', qolda, { passive: true }); addEventListener('touchmove', qolda, { passive: true });
  addEventListener('pointerdown', e => { if (e.clientX >= d.documentElement.clientWidth || (!joy.contains(e.target) && e.target.closest?.('a,button,input,select,textarea,label,summary,canvas,[role=tab]'))) qolda(e); });
  addEventListener('keydown', e => { if (/^(Page(Up|Down)|Arrow(Up|Down)|Home|End)$/.test(e.key)) qolda(e); });
  function segment() { let k = R[i].seg[0][0]; for (const [n, t] of R[i].seg) if (a.currentTime >= t - .06) k = n; return k; }

  /* ---------- Ijro ---------- */
  function boshla(n, t = 0, qayta = false) {   // n-bo'limni t soniyadan ijro etish; qayta: xatodan keyin keshsiz yuklash
    const s = ++sid; i = n; qaytish = t; labniToxtat();
    a.src = R[i].src + (qayta ? '?q=' + Date.now() : ''); a.defaultPlaybackRate = a.playbackRate = +tezlikT.value;
    if (t) a.addEventListener('loadedmetadata', () => { if (s === sid) a.currentTime = t; }, { once: true });
    hol('yuk', M.yuk); if (!t) belgila(R[i].seg[0][0]);
    yurgiz(s);
  }
  function yurgiz(s = sid) {
    a.play().catch(e => { if (s !== sid || e.name === 'AbortError') return; if (e.name === 'NotAllowedError') hol('pauza'); else xato(s); });
  }
  function xato(s) {
    if (s !== sid || h === 'xato') return;
    qaytish = a.currentTime || qaytish; hol('xato', navigator.onLine === false ? M.aloqa : M.xato);
    if (/^http/.test(location.protocol)) fetch(R[i].src, { method: 'HEAD', cache: 'no-store' }).then(r => (r.ok ? '' : M.yoq), () => M.aloqa).then(x => { if (x && s === sid && h === 'xato') ayt(x); });
  }
  function pauza(xabar) { if (!ovozda()) return; hol('pauza', xabar); a.pause(); }
  function davom() { labniToxtat(); hol(a.readyState > 2 ? 'ijro' : 'yuk', a.readyState > 2 ? '' : M.yuk); yurgiz(); }
  function tanla(n) {   // ijro paytida darhol o'sha bo'limga o'tadi, aks holda bo'limni tayyorlab qo'yadi
    if (n < 0 || n >= R.length) return;
    if (ovozda()) return boshla(n);
    sid++; a.pause(); i = n; hol('tayyor'); belgila(R[i].seg[0][0]);
  }
  function yop() { const f = p.contains(d.activeElement); sid++; a.pause(); a.removeAttribute('src'); a.load(); i = 0; belgila(null); hol('kutish'); if (f) joy.firstChild.focus(); }
  const AMAL = {
    asosiy() { if (ovozda()) pauza(); else if (h === 'pauza') davom(); else if (h === 'xato') boshla(i, qaytish, true); else boshla(h === 'tayyor' ? i : 0); },
    bosh() { if (h === 'pauza' || h === 'ijro') { sid++; a.currentTime = 0; belgila(R[i].seg[0][0]); davom(); } else boshla(h === 'tugadi' ? 0 : i, 0, h === 'xato'); },
    old() { tanla(i - 1); }, key() { tanla(i + 1); }, yop,
  };
  [joy, p].forEach(x => x.addEventListener('click', e => {
    const b = e.target.closest('[data-b]'); if (!b) return;
    const yangi = h === 'kutish'; kuzat = true; AMAL[b.dataset.b]();
    if (yangi && !e.detail) $('.main').focus();   // klaviaturadan boshlansa, fokus pleyerga o'tadi
    if (faol && b.dataset.b !== 'yop') korsat();
  }));
  bolimT.addEventListener('change', () => { kuzat = true; tanla(+bolimT.value); });
  const v = xot.g('f10-tezlik'); tezlikT.value = [...tezlikT.options].some(o => o.value === v) ? v : '1';
  tezlikT.addEventListener('change', () => { a.defaultPlaybackRate = a.playbackRate = +tezlikT.value; xot.s('f10-tezlik', tezlikT.value); });

  a.addEventListener('playing', () => { if (!a.paused && a.getAttribute('src')) hol('ijro'); });
  a.addEventListener('waiting', () => { if (!a.paused && h === 'ijro') hol('yuk', M.yuk); });
  a.addEventListener('pause', () => { if (a.paused && !a.ended && ovozda()) hol('pauza'); });   // tashqi pauza: qo'ng'iroq, quloqchin tugmasi
  a.addEventListener('error', () => { if (a.getAttribute('src')) xato(sid); });
  a.addEventListener('timeupdate', () => {
    if (h !== 'ijro') return;
    vaqt(); belgila(segment());
    if (oldindan < i && i + 1 < R.length && R[i].fayl - a.currentTime < 25 && /^http/.test(location.protocol)) { oldindan = i; fetch(R[i + 1].src).then(r => r.blob()).catch(() => { }); }   // keyingi bo'lim keshga oldindan olinadi
  });
  a.addEventListener('ended', () => { if (i + 1 < R.length) boshla(i + 1); else { belgila(null); hol('tugadi', M.tugadi); } });
  addEventListener('pagehide', () => pauza());   // boshqa sahifa yoki tilga o'tilganda ovoz to'xtaydi

  /* ---------- Sahifadagi laboratoriya ovozi bilan navbat: ikkisi birga eshitilmaydi ---------- */
  const lab = d.querySelector('.lab-wrap iframe');
  function labniToxtat() {   // 1.1 laboratoriyasi holatini F10LAB.demo() aytadi, qolganlarida namoyish tugmasining yozuvi ko'rsatadi
    try {
      const w = lab.contentWindow, b = w.document.getElementById('d-play'); if (!w.F10LAB) return;
      if (w.F10LAB.demo ? w.F10LAB.demo().h === 'ijro' : !w.document.getElementById('d-stop').disabled && b.textContent === w.F10_L.i.pauza[til]) b.click();
    } catch (e) { /* laboratoriya ochilmagan */ }
  }
  function labniKuzat() {
    try {
      const w = lab.contentWindow, P = w.HTMLMediaElement.prototype; if (P.f10b) return; P.f10b = true;
      for (const [o, n] of [[P, 'play'], [w.SpeechSynthesis?.prototype, 'speak']]) if (o) { const eski = o[n]; o[n] = function () { pauza(M.lab); return eski.apply(this, arguments); }; }
    } catch (e) { /* file: rejimida oynaga ruxsat yo'q */ }
  }
  if (lab) { lab.addEventListener('load', labniKuzat); labniKuzat(); }

  hol('kutish');
  window.F10B = { ovoz: a, holat: () => ({ h, i, bolim: R[i].bolim, seg: faol, t: a.currentTime, d: a.duration, kuzat }) };
})();
