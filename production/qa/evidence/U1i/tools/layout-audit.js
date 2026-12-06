// U1i layout audit: U1's, pointed at the real page (dao-coi-nuoc.html). Changes from U1's file: #dawn is #dawn, the speed strip is .speed,
// farmIcon is read from window.__dao, and the result is a JSON string. The nine rules and their thresholds are U1's, unchanged.
// U1 layout audit, run inside the page (shoot.mjs {file}). Returns measurements only; the
// thresholds are applied here so the JSON says pass/fail per rule. Rules come from baseline-astra U1-01/02/05.
(() => {
  const vw = innerWidth, vh = innerHeight, phone = vw <= 700;
  const seen = el => {
    if (!el.isConnected) return false;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity < 0.05) return false;
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) return false;
    if (r.right <= 0 || r.bottom <= 0 || r.left >= vw || r.top >= vh) return false;
    for (let p = el.parentElement; p; p = p.parentElement) {
      const pc = getComputedStyle(p);
      if (pc.display === 'none' || pc.visibility === 'hidden') return false;
      if (/(auto|scroll|hidden)/.test(pc.overflowY + pc.overflowX)) {   // scrolled out of its own box
        const pr = p.getBoundingClientRect();
        if (r.bottom <= pr.top + 1 || r.top >= pr.bottom - 1 || r.right <= pr.left + 1 || r.left >= pr.right - 1) return false;
      }
    }
    return true;
  };
  const box = el => { const r = el.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)]; };
  const name = el => (el.id ? '#' + el.id : el.tagName.toLowerCase() + (el.className && el.className.baseVal === undefined ? '.' + String(el.className).trim().split(/\s+/).join('.') : '')) + ' «' + (el.innerText || el.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 28) + '»';
  const hit = (a, b) => a.left < b.right - 1 && a.right > b.left + 1 && a.top < b.bottom - 1 && a.bottom > b.top + 1;
  const all = sel => [...document.querySelectorAll(sel)].filter(el => !el.closest('#dev')).filter(seen);
  const out = { view: [vw, vh] };

  // 1. one amber action in view
  const primaries = all('.go');
  out.primary = { n: primaries.length, which: primaries.map(name), pass: primaries.length <= 1 };

  // 2. nothing lies on the clock or the line of narration
  const strip = all('#clock, #line, .speed');
  const overlays = all('.card, .sign, .receipt, .notice, #slip, #dawn, #ledger, #journal, .panel, #menu, #nightHud, #status, .tools');
  const lying = [];
  for (const s of strip) for (const o of overlays) {
    if (hit(s.getBoundingClientRect(), o.getBoundingClientRect())) lying.push(name(o) + ' on ' + name(s));
  }
  out.strip = { shown: strip.map(el => el.id), lying, pass: lying.length === 0 };

  // 3. signs and receipts keep clear of the edges and of each other
  const marks = all('.sign, .receipt, .notice.at').filter(el => !el.closest('.card, #slip, #ledger'));   // a receipt inside a card, the slip or the ledger is part of it
  const edge = phone ? 12 : 8;
  const tight = marks.filter(el => !el.classList.contains('away')).filter(el => { const r = el.getBoundingClientRect(); return r.left < edge - 0.5 || r.right > vw - edge + 0.5 || r.top < edge - 0.5; }).map(el => name(el) + ' ' + box(el));
  const cut = marks.filter(el => { const r = el.getBoundingClientRect(); return r.left < 0 || r.right > vw || r.top < 0 || r.bottom > vh; }).map(name);
  const crossing = [];
  marks.forEach((a, i) => marks.slice(i + 1).forEach(b => { if (!a.contains(b) && !b.contains(a) && hit(a.getBoundingClientRect(), b.getBoundingClientRect())) crossing.push(name(a) + ' × ' + name(b)); }));
  // Nao's slip and the night banner are always up, so no sign may sit under them. A panel the player opened
  // (book, journal, news, menu, a card) lies over the scene on purpose: signs under it are listed, not failed.
  const covered = [], under = [];
  for (const m of marks) {
    for (const o of all('#slip, #nightHud, #status, .tools')) if (hit(m.getBoundingClientRect(), o.getBoundingClientRect())) covered.push(name(m) + ' under ' + name(o));
    for (const o of all('.card, #dawn, #ledger, #journal, .panel, #menu')) if (hit(m.getBoundingClientRect(), o.getBoundingClientRect())) under.push(name(m) + ' under ' + name(o));
  }
  out.signs = { n: marks.length, edge, tight, cut, crossing, covered, underOpenPanel: under, pass: !tight.length && !cut.length && !crossing.length && !covered.length };

  // 3b. every card, slip and panel lies wholly inside the view
  const outside = all('.card, #slip, #dawn, .panel, #menu, #ledger, #journal, #status, #nightHud, .notice').filter(el => { const r = el.getBoundingClientRect(); return r.left < -0.5 || r.top < -0.5 || r.right > vw + 0.5 || r.bottom > vh + 0.5; }).map(el => name(el) + ' ' + box(el));
  out.inside = { outside, pass: outside.length === 0 };

  // 4. press targets (phone: 44 px; desktop: 28 px)
  const want = phone ? 44 : 28;
  const small = all('button, a[href], [role=button], [role=tab], .sign[tabindex], .sign.js')
    .map(el => ({ el, r: el.getBoundingClientRect() }))
    .filter(({ r }) => r.height < want - 0.5 || r.width < want - 0.5)
    .map(({ el, r }) => name(el) + ' ' + Math.round(r.width) + '×' + Math.round(r.height));
  out.targets = { want, small, pass: small.length === 0 };

  // 5. type: nothing under 12 px, body copy on paper at 13 px or more
  const tiny = new Map();
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let least = 99;
  for (let n = walker.nextNode(); n; n = walker.nextNode()) {
    if (!n.nodeValue.trim()) continue;
    const el = n.parentElement;
    if (el.closest('#dev, script, style, .sr') || !seen(el)) continue;
    const px = parseFloat(getComputedStyle(el).fontSize);
    least = Math.min(least, px);
    if (px < 12) tiny.set(name(el), px);
  }
  out.type = { least, tiny: [...tiny].map(([k, v]) => k + ' ' + v + 'px'), pass: tiny.size === 0 };

  // 6. text cut by its own box, and the page never scrolls sideways
  const clipped = all('.paper *, .glass *, .sign *, .receipt *').filter(el => !el.closest('.sr') && el.children.length === 0 && el.scrollWidth > el.clientWidth + 1 && /hidden|clip/.test(getComputedStyle(el).overflowX)).map(name);
  out.clip = { clipped, sideways: document.documentElement.scrollWidth - vw, pass: clipped.length === 0 && document.documentElement.scrollWidth <= vw };

  // 7. a sheet opens at 45% of the height at most, with its close button in view; the book takes 70%
  const sheet = all('.card.sheet')[0], book = all('#ledger, #journal')[0];
  if (phone && sheet) {
    const r = sheet.getBoundingClientRect(), x = sheet.querySelector('.x'), xr = x && x.getBoundingClientRect();
    const share = +(r.height / vh).toFixed(3);
    const limit = sheet.classList.contains('tall') ? 0.7 : 0.45;
    const line = document.querySelector('#line');
    out.sheet = { share, limit, top: Math.round(r.top), close: !!x && seen(x) && xr.top >= r.top && xr.bottom <= vh, lineFolded: !line || !seen(line), scrolls: [...sheet.querySelectorAll('*')].some(el => el.scrollHeight > el.clientHeight + 2 && /auto|scroll/.test(getComputedStyle(el).overflowY)) };
    out.sheet.pass = share <= limit + 0.001 && out.sheet.close && out.sheet.lineFolded;
  }
  if (phone && book) {
    const r = book.getBoundingClientRect();
    out.book = { share: +(r.height / vh).toFixed(3), sceneKept: Math.round(r.top), pass: r.height / vh <= 0.701 };
  }
  // 8. a closed thing never shows an open button, and a shut button always has its reason (round 3, after review-astra-2 P1:
  //    «Nhận đơn» drawn as an open ink button under «Sổ đang nhận đủ 3 đơn»). Checked on everything that is drawn, scrolled into view or not.
  {
    const live = el => !el.closest('[hidden], #dev');
    const probe = document.createElement('div');
    const icon = window.farmIcon || (window.__dao && window.__dao.farmIcon);
    probe.innerHTML = icon ? icon('lock') : '';
    const lockMarkup = probe.firstChild ? probe.firstChild.innerHTML : null;
    const hasLock = el => !!lockMarkup && [...el.querySelectorAll('svg.ic')].some(svg => svg.innerHTML === lockMarkup);
    const actions = root => [...root.querySelectorAll('button:not(.link):not(.x):not(.grab)')];
    const open = [], unexplained = [];
    const mustBeShut = (root, because) => { for (const b of actions(root)) if (!b.disabled) open.push(name(b) + ' is open ' + because); };
    // a) a row or an order marked shut, b) a list marked closed
    for (const li of document.querySelectorAll('li.shut')) if (live(li)) mustBeShut(li, 'in a shut row');
    const closedLists = [...document.querySelectorAll('[data-closed]')].filter(live);
    for (const list of closedLists) mustBeShut(list, 'in a list marked closed (' + list.dataset.closed + ')');
    // c) a note with the lock at the head of a list closes that whole list, marked or not
    for (const note of document.querySelectorAll('p.note')) {
      if (!live(note) || !hasLock(note)) continue;
      const list = note.nextElementSibling;
      if (list && list.matches('ul, ol')) mustBeShut(list, 'under the note «' + note.innerText.trim().slice(0, 34) + '»');
    }
    // d) a reason with the lock closes the action it stands beside
    for (const reason of document.querySelectorAll('.why')) {
      if (!live(reason) || !hasLock(reason)) continue;
      const row = reason.closest('li, .acts');
      if (row) mustBeShut(row, 'beside «' + reason.innerText.trim().slice(0, 34) + '»');
      else {   // a state line above its button (work-place card)
        const next = (reason.closest('p') || reason).nextElementSibling;
        if (next && next.matches('button') && !next.disabled) open.push(name(next) + ' is open under «' + reason.innerText.trim().slice(0, 34) + '»');
      }
    }
    // e) every shut action says why: beside it, on the line above it, at the head of its closed list, or with a lock of its own
    const shutButtons = [...document.querySelectorAll('button:disabled')].filter(live);
    for (const b of shutButtons) {
      if (hasLock(b)) continue;
      const row = b.closest('li, .acts');
      const beside = row && [...row.querySelectorAll('.why')].some(hasLock);
      const above = b.previousElementSibling && hasLock(b.previousElementSibling);
      const list = b.closest('[data-closed]');
      const head = list && list.previousElementSibling && list.previousElementSibling.matches('p.note') && hasLock(list.previousElementSibling);
      if (!beside && !above && !head) unexplained.push(name(b));
    }
    out.locked = { shut: shutButtons.length, closedLists: closedLists.map(l => l.dataset.closed), open, unexplained, pass: !open.length && !unexplained.length };
  }

  out.pass = Object.values(out).every(v => !v || typeof v !== 'object' || Array.isArray(v) || v.pass !== false);
  return JSON.stringify(out);
})()
