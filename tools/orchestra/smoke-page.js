// Whole-page function smoke test for Đảo Cối Nước. ORCHESTRATOR ONLY: it injects state through __dao.
// Run in a fresh island (it changes the save):
//   PT_PORT=9336 node tools/orchestra/playtest.mjs start smoke --fresh
//   PT_PORT=9336 node tools/orchestra/playtest.mjs eval-file tools/orchestra/smoke-page.js
// Returns JSON: {pass, fail:[...], notes:{...}}. It reports observations; the orchestrator judges them.
// Shortcuts it uses (say so in any report): basket clocks moved back (box.skip), injected tiers and stores, hour jumps, tier jumps (auditAt,
// revealTest), and a 30x run. None of them proves the ordinary journey; the playtest does that.
(async () => {
  const d = window.__dao, fail = [], notes = {}, errs = [];
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const oe = console.error; console.error = (...a) => { errs.push(a.map(String).join(' ').slice(0, 200)); oe.apply(console, a) };
  addEventListener('error', e => errs.push('onerror: ' + (e.message || e).toString().slice(0, 200)));
  addEventListener('unhandledrejection', e => errs.push('rejection: ' + String(e.reason).slice(0, 200)));
  const step = async (name, fn) => { try { const r = await fn(); notes[name] = r; return r } catch (e) { fail.push(name + ': threw ' + String(e && e.message || e).slice(0, 200)); return null } };
  const nums = () => { const bad = []; for (const k of Object.keys(d.W)) { const v = d.W[k]; if (typeof v === 'number' && !Number.isFinite(v)) bad.push(k) }
    for (const k in d.W.box) for (const f of ['n', 'p', 'at']) if (!Number.isFinite(d.W.box[k][f])) bad.push('box.' + k + '.' + f); return bad };
  if (!d) return JSON.stringify({ pass: false, fail: ['no __dao'] });

  // 1. Baskets: the rules of the real-time economy, each with the wrong outcome it would catch.
  // State is injected and put back: three structures at tier 1, the baskets, the stores, Tomori's place and the crop.
  await step('box', async () => {
    const W = d.W, B = d.box, Z = ['dock', 'coop', 'garden'], near = (a, b, tol) => Math.abs(a - b) <= tol, out = {};
    const snap = JSON.stringify({ box: W.box, focus: W.focus, crop: W.crop, wood: W.wood, stock: W.stock, fish: W.fish, eggs: W.eggs, potions: W.potions, t: W.grow.t, cookQ: W.cookQ, cookAt: W.cookAt, dish: W.dish, dishEver: W.dishEver, journal: W.journal });
    const tiers = t => { for (const z of Z) { W.grow.t[z] = t[z]; d.growArt.apply(z) } d.grow.dirty = true };
    const empty = k => { const b = W.box[k]; b.n = 0; b.p = 0; b.at = Date.now() };
    const woodMax = () => 18 + d.grow.fx('wood.cap');
    try {
      // nothing is made where the structure does not stand
      tiers({ dock: 0, coop: 0, garden: 0 }); for (const k in d.BASKETS) empty(k); B.skip(10);
      out.unbuilt = { eggs: W.box.eggs.n, fish: W.box.fish.n, stock: W.box.stock.n };
      if (W.box.eggs.n || W.box.fish.n || W.box.stock.n) fail.push('box.unbuilt: a basket filled without its structure ' + JSON.stringify(out.unbuilt));
      tiers({ dock: 1, coop: 1, garden: 1 }); W.focus = 'wood'; W.crop = 'normal';
      // the rate: half the fill time gives half a fill
      for (const k in d.BASKETS) empty(k); B.skip(1);
      out.rate = { wood: W.box.wood.n, capWood: B.cap('wood') };
      if (!near(W.box.wood.n, B.cap('wood') / 2, 0.05)) fail.push('box.rate: 1 h of a 2 h fill gave ' + W.box.wood.n + ', expected ' + B.cap('wood') / 2);
      // a full basket stops (a basket that kept filling would hold about 50 fills here)
      B.skip(100); out.stops = {};
      for (const k in d.BASKETS) { const b = W.box[k]; out.stops[k] = +b.n.toFixed(2); if (b.p !== 1 || b.n > B.cap(k) + 1e-6) fail.push('box.stops.' + k + ': p ' + b.p + ', n ' + b.n + ' against a fill of ' + B.cap(k)) }
      // the speed buttons do not fill baskets (goods tied to island time would gain several units in 3 s at 30x)
      for (const k in d.BASKETS) empty(k);
      const sp = document.querySelector('.speed button[data-s="30"]'), one = document.querySelector('.speed button[data-s="1"]'); sp.click(); await wait(3000); one.click(); B.step();
      out.speed30 = { wood: W.box.wood.n, fish: W.box.fish.n };
      if (W.box.wood.n > 0.05 || W.box.fish.n > 0.05) fail.push('box.speed30: 3 s at 30x filled ' + JSON.stringify(out.speed30));
      // collecting: whole units go to the store, the fraction starts the next fill
      empty('wood'); W.wood = 0; W.box.wood.n = 5.6; W.box.wood.p = 0.56; const got = B.take('wood');
      out.take = { got, wood: W.wood, left: +W.box.wood.n.toFixed(3), p: W.box.wood.p };
      if (got !== 5 || W.wood !== 5 || !near(W.box.wood.n, 0.6, 1e-3) || W.box.wood.p !== 0) fail.push('box.take: ' + JSON.stringify(out.take));   // the basket keeps filling by the wall clock while the test runs
      // "+20%" holds on average: ten fills of a 4.8 basket bring 48 fish (rounding each fill down would bring 40)
      empty('fish'); W.fish = 0; for (let i = 0; i < 10; i++) { B.skip(d.BASKETS.fish.T); B.take('fish') }
      out.average = { cap: B.cap('fish'), tenFills: W.fish };
      if (!near(W.fish, B.cap('fish') * 10, 1)) fail.push('box.average: ten fills of ' + B.cap('fish') + ' brought ' + W.fish);
      // a full store takes only what it has room for and the rest stays at the place
      empty('wood'); W.box.wood.n = 8; W.box.wood.p = 0.8; W.wood = woodMax() - 3; const part = B.take('wood');
      out.fullStore = { part, wood: W.wood, max: woodMax(), left: W.box.wood.n, avail: B.avail('wood') };
      if (part !== 3 || W.wood !== woodMax() || B.avail('wood') !== 5) fail.push('box.fullStore: ' + JSON.stringify(out.fullStore));
      if (B.take('wood') !== 0 || B.avail('wood') !== 5) fail.push('box.fullStore: a second take with no room moved goods');
      // Tomori's place: half as much again over a whole fill, and nothing for switching just before collecting
      W.focus = 'wood'; empty('fish'); B.skip(d.BASKETS.fish.T); const plain = W.box.fish.n; B.focus('fish'); const switched = W.box.fish.n;
      empty('fish'); B.skip(d.BASKETS.fish.T); const kept = W.box.fish.n;
      out.focus = { plain, switched, kept };
      if (switched !== plain) fail.push('box.focus: switching at a full basket changed it from ' + plain + ' to ' + switched);
      if (!near(kept, plain * 1.5, 0.01)) fail.push('box.focus: a whole fill under her attention gave ' + kept + ', expected ' + plain * 1.5);
      B.focus('wood');
      // the garden ripens as one batch: nothing before its time, the whole batch at it, and the same crop sown again after collecting
      const sow = c => { W.crop = c === 'normal' ? 'quick' : 'normal'; empty('stock'); return B.sow(c) };
      sow('giant'); B.skip(7.9); const early = B.avail('stock'); B.skip(0.2); const ripe = B.avail('stock'), capG = B.cap('stock');
      const refuse = B.sow('quick'), cropKept = W.crop; W.stock = 0; const picked = B.take('stock'), again = { p: W.box.stock.p, avail: B.avail('stock') };
      sow('quick'); B.skip(1.01); const quick = B.avail('stock');
      out.crop = { early, ripe, capG, refuse, picked, again, quick, capQ: B.cap('stock') };
      if (early !== 0 || ripe !== Math.floor(capG + 1e-9)) fail.push('box.crop: giant gave ' + early + ' before 8 h and ' + ripe + ' after, a batch is ' + capG);
      if (!refuse || cropKept !== 'giant') fail.push('box.crop: sowing over a ripe bed was allowed');
      if (picked !== ripe || again.p !== 0 || again.avail !== 0) fail.push('box.crop: after picking ' + JSON.stringify({ picked, again }));
      if (quick !== Math.floor(B.cap('stock') + 1e-9)) fail.push('box.crop: quick gave ' + quick + ' after its hour');
      // a structure built for the first time arrives with one fill
      empty('eggs'); B.built('coop', 1); out.firstBuild = { eggs: B.avail('eggs'), cap: B.cap('eggs') };
      if (B.avail('eggs') !== Math.floor(B.cap('eggs') + 1e-9)) fail.push('box.firstBuild: the new coop holds ' + B.avail('eggs'));
      // the kitchen counts real minutes
      W.cookQ.length = 0; W.stock = 1; W.wood = 5; W.dish.soup = 0; d.kitchen.queue('soup'); const mins = W.cookQ[0] ? W.cookQ[0].left : -1;
      B.skip(0.9 * mins / 60 / (1 + d.grow.fx('cook.speed'))); const before = W.dish.soup; B.skip(0.2 * mins / 60); const after = W.dish.soup;
      out.kitchen = { mins, before, after, stockLeft: W.stock };
      if (before !== 0 || after !== 1) fail.push('box.kitchen: soup of ' + mins + ' min was ' + before + ' at 90% and ' + after + ' at 110%');
      // the marks on the island follow the baskets
      for (const k in d.BASKETS) empty(k); W.box.wood.n = 5; W.box.wood.p = 0.33; W.box.eggs.n = 4; W.box.eggs.p = 1; W.box.fish.n = 1.2; W.box.fish.p = 0.25; d.pins.sync();
      const shown = [...document.querySelectorAll('#pins .pin')].filter(b => !b.hidden).map(b => b.getAttribute('aria-label'));
      out.pins = shown;
      // a single fish out of a fill of nearly five gets no mark; the card can still take it
      if (shown.length !== 2 || !/5 khúc củi/.test(shown.join()) || !/4 quả trứng.*đã đầy/.test(shown.join()) || B.avail('fish') !== 1) fail.push('box.pins: ' + JSON.stringify(shown));
    } finally {
      const s = JSON.parse(snap); for (const k of ['box', 'focus', 'crop', 'wood', 'stock', 'fish', 'eggs', 'potions', 'cookQ', 'cookAt', 'dish', 'dishEver', 'journal']) W[k] = s[k];
      tiers(s.t); for (const k in W.box) W.box[k].at = Date.now(); B.draw(true); d.pins.sync(); d.mun.build(); d.mun.render(true);
    }
    return out;
  });
  // 2. Tomori's day: the schedule audit at the bare island and at every tier built.
  await step('audit.t0', () => { const r = d.auditAt(0); return typeof r === 'object' ? JSON.parse(JSON.stringify(r)) : r });
  await step('audit.tmax', () => { const r = d.auditAt(9); return typeof r === 'object' ? JSON.parse(JSON.stringify(r)) : r });
  // 3. Layout: nothing out of reach, in water or through a wall.
  const lay = await step('layout', () => d.layoutCheck());
  if (lay) for (const k of ['far', 'nodesWater', 'edgeWater', 'edgeHouse', 'edgeGarden', 'edgeTrees', 'unreach']) if (lay[k] && lay[k].length) fail.push('layout.' + k + ': ' + JSON.stringify(lay[k]).slice(0, 200));
  // 4. Every zone: camera view, reveal and the admire visit run without throwing.
  const zones = ['house', 'wheel', 'garden', 'wood', 'coop', 'dock', 'mill', 'bridge', 'yard', 'paths'];
  for (const z of zones) { await step('view.' + z, () => (d.viewTest(z), true)); await wait(50) }
  for (const z of zones) await step('admire.' + z, () => (d.admireTest(z), true));
  // 5. The crane and the ledger stepping aside.
  await step('crane', () => { const r = d.craneTest(); return r === undefined ? 'undefined' : JSON.parse(JSON.stringify(r)) });
  await wait(400); notes.ledgerAsideDuringCrane = d.ledgerAside();
  // 6. Quality levels.
  for (const q of ['low', 'mid', 'high', 'max']) await step('quality.' + q, async () => { d.perf.setQ(q); await wait(300); return { leaves: d.anim.leaves.inst.count, shadow: d.anim.leaves.inst.castShadow } });
  d.perf.setQ('mid');
  // 7. A day and a night at 30x: time moves, the day turns, no number goes bad.
  await step('run30', async () => {
    const day0 = d.W.day, sp = document.querySelector('.speed button[data-s="30"]'), store0 = { wood: d.W.wood, stock: d.W.stock }; if (sp) sp.click();
    let badAt = null;
    for (let i = 0; i < 70; i++) { await wait(500); const b = nums(); if (b.length && !badAt) badAt = b;
      if (d.W.coins < 0 || d.W.wood < 0) { badAt = badAt || ['negative coins or wood'] } }
    const one = document.querySelector('.speed button[data-s="1"]'); if (one) one.click();
    if (badAt) fail.push('run30: bad numbers ' + badAt.join(','));
    // days that turn must not take firewood or pumpkins from the stores (supper used to); a potion thrown at a weak ward is the one spend left
    if (d.W.wood < store0.wood || d.W.stock < store0.stock) fail.push('run30: the stores shrank from ' + JSON.stringify(store0) + ' to ' + JSON.stringify({ wood: d.W.wood, stock: d.W.stock }));
    return { day0, day1: d.W.day, coins: d.W.coins, wood: d.W.wood, store0 };
  });
  notes.badNumbers = nums();
  if (notes.badNumbers.length) fail.push('W has non-finite numbers: ' + notes.badNumbers.join(','));
  if (notes.run30 && !(notes.run30.day1 > notes.run30.day0)) fail.push('run30: the day did not turn in 35 s at 30x');
  if (errs.length) fail.push('console errors: ' + errs.slice(0, 5).join(' | '));
  console.error = oe;
  return JSON.stringify({ pass: fail.length === 0, fail, notes, errors: errs.length });
})()
