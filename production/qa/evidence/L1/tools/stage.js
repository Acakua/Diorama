// L1: put the island in the state of one of Astra's frames and hold it for the picture. A shoot.mjs step:
//   {file: 'stage.js', args: {q, hour, wx, sea, errand, ramp, view, hud}}
// q: 'low' | 'high'; hour; wx: 'clear' | 'rain' | ...; sea: season 0..3; act: one of Tomori's own activities ('water', 'fish') she is put to at that hour although her day
// would have her elsewhere then (in play she is at the dock at 17:30 only when Nao asks her to fetch fish, with the errand's amber ring on the ground: the frame is staged
// without that ring; the time slider is held meanwhile, which is what keeps her day from calling her away); ramp: seconds the weather is given to set in (the hour
// is set back by as much, so that the picture is taken at `hour`); view: 'follow' (the page's own «Đi theo Tomori» place) | 'home' | {front: [metres off the house's front, height,
// metres to the side, height looked at]} | {shot: [name, angle round her, distance, camera height, height looked at, metres ahead]} (a shot of «Góc phim») | [[x, y, z], [x, y, z]]; roof: true lifts the roof off; hud: false hides it. Tomori is walked to the place by the page's own settle (the hour stands still meanwhile).
// The island is then held (frames are drawn by hand; release with {file: 'release.js'}). Returns what stands there and the view in numbers, to set the same view again.
(async () => { const D = __dao, A = ARGS, W = D.W, AG = D.agent, $ = id => document.getElementById(id), sleep = ms => new Promise(r => setTimeout(r, ms));
  D.perf.drive(0);
  { const g = $('lGuideOk'); if (g && $('lGuide') && !$('lGuide').hidden) g.click(); const dn = $('dawn'); if (dn && !dn.hidden && $('dawnOk')) $('dawnOk').click();
    for (const [panel, button] of [['ledger', 'bLedger'], ['journal', 'bJournal'], ['perf', 'bPerf'], ['wxp', 'bWx']]) { const p = $(panel), b = $(button); if (p && b && !p.hidden) b.click(); }
    const la = $('lAway'); if (la) la.hidden = true; if (D.card) D.card.hide(); if (D.slip && D.slip.hide) D.slip.hide(); if (D.guest && D.guest.open) D.guest.hide(); }
  if (A.q && D.perf.stats.level !== A.q) { D.perf.setQ(A.q); await sleep(1200); }
  if (D.cam && D.cam.view) { const v = D.cam.view(); if (v.follow) $('bFollow').click(); if (v.cine) $('bCine').click(); }
  D.job.q.length = 0; if (D.job.trayHide) D.job.trayHide();
  const was = window.__l1wx === undefined ? (W.wxWant || 'unknown') : window.__l1wx; W.wxWant = A.wx || 'clear'; window.__l1wx = W.wxWant; if (A.sea !== undefined) W.seaWant = A.sea;
  const ramp = Math.max(A.ramp || 0, was !== W.wxWant ? 10 : 0);   // the weather before was another: ten seconds for the rain to stop or to set in
  D.setHour(A.hour - ramp / 40); D.settle(60); if (ramp) await sleep(ramp * 1000);   // one island hour is 40 s at 1x
  let walked = 0;
  const scrub = $('scrub'); scrub.dispatchEvent(new Event('change'));
  if (A.act) { scrub.value = A.hour; scrub.dispatchEvent(new Event('input')); D.goto(A.act); await sleep(60);
    for (let i = 0; i < 40 && (AG.walking || AG.cur !== A.act); i++) { D.settle(50); walked += 2.5; await sleep(20); } D.settle(40); await sleep(200); }
  else { D.settle(400); await sleep(200); }   // twenty seconds for her to get where the hour has her
  if (A.beat) D.settle(A.beat);   // some moments later in what she is doing (the watering cans drift round her: one may hang before her face)
  D.toggleRoof(!!A.roof);   // the roof lifted off, as «Mở mái» and the follow view indoors show the room
  { const dn = $('dawn'); if (dn && !dn.hidden && $('dawnOk')) $('dawnOk').click(); }
  if (A.q && D.perf.stats.level !== A.q) { D.perf.setQ(A.q); await sleep(1200); }
  const H = D.world.H, HS = D.world.HS, HO = D.world.HOUSE; let pos, target;
  if (Array.isArray(A.view)) { pos = A.view[0]; target = A.view[1]; }
  else if (A.view === 'follow') { const off = D.cam.beside(), m = D.cam.mid(D.cam.a.clone()); if (off) { pos = [m.x + off.x, m.y + off.y, m.z + off.z]; target = m.toArray(); } }
  else if (A.view && A.view.shot) { D.cam.map(); const f = D.cam.fit(A.view.shot), S = f[0]; pos = D.cam.place(S, AG.heading, D.cam.p.clone()).toArray(); target = D.cam.aim(S, D.cam.q.clone()).toArray(); }   // one of the film's own shots of her
  else if (A.view && A.view.front) { const [d, h, side, th] = A.view.front, c = Math.cos(H.rot), s = Math.sin(H.rot), fz = (HO.hz + .3) * HS;   // the house's own axes: +z out of the front door
      const P = (x, y, z) => [H.x + x * c + z * s, H.y + y, H.z - x * s + z * c]; pos = P(side, h, fz + d); target = P(A.view.front[4] || 0, th, fz - .4); }
  if (pos) D.setView(pos, target);
  D.settle(1);   // the depth of field is set to the distance looked at (in play it comes to it over a second)
  if (pos) D.setView(pos, target);
  D.perf.drive(1e-6); for (let i = 0; i < 4; i++) D.bench(1);
  const hud = $('hud'); if (A.hud === false) hud.classList.add('off'); else { hud.classList.remove('off'); document.body.classList.remove('idle'); window.dispatchEvent(new PointerEvent('pointermove', { clientX: 400, clientY: 500 })); }
  D.bench(1); const v = D.cam && D.cam.view ? D.cam.view() : null, r = n => +n.toFixed(3);
  return JSON.stringify({ level: D.perf.stats.level, clock: $('clock').textContent, wx: W.wxWant, season: W.seaWant, cur: AG.cur, walking: !!AG.walking, inside: !!AG.inside, walked,
    at: [r(AG.x), r(AG.y), r(AG.z)], heading: r(AG.heading), view: v ? [v.pos.map(r), v.target.map(r)] : [pos, target] }); })()
