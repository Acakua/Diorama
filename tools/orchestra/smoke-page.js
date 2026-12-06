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
      const shown = [...document.querySelectorAll('#pins .sign')].filter(b => !b.hidden).map(b => b.getAttribute('aria-label'));
      out.pins = shown;
      // a single fish out of a fill of nearly five gets no mark; the card can still take it
      if (shown.length !== 2 || !/5 khúc củi/.test(shown.join()) || !/4 quả trứng.*đã đầy/.test(shown.join()) || B.avail('fish') !== 1) fail.push('box.pins: ' + JSON.stringify(shown));
    } finally {
      const s = JSON.parse(snap); for (const k of ['box', 'focus', 'crop', 'wood', 'stock', 'fish', 'eggs', 'potions', 'cookQ', 'cookAt', 'dish', 'dishEver', 'journal']) W[k] = s[k];
      tiers(s.t); for (const k in W.box) W.box[k].at = Date.now(); B.draw(true); d.pins.sync(); d.mun.build(); d.mun.render(true);
    }
    return out;
  });
  // 1b. The morning after a night (I2): the mist gathers by the wall clock, shards fall at the rim, a hard night chips one place.
  // Nights are injected as plain results (Dawn.night) and the save's state is put back.
  await step('dawn', async () => {
    const W = d.W, D = d.dawn, out = {}, snap = JSON.stringify({ dawn: (W._extra || {}).dawn || null, def: W.def, wood: W.wood, potions: W.potions, journal: W.journal });
    const night = (pct, o = {}) => D.night({ ward: { hp: pct, max: 100 }, time: o.time || 300, kills: o.kills || 33, buff: o.buff || null, pot: !!o.pot }, pct > 0, 0);
    const clear = () => { const s = D.s; s.shards.length = 0; s.chip = null; s.news = null };
    try {
      // the mist: a fought night keeps the next island nights quiet for two real hours (without the gate a page left at 30x fights every 32 s)
      const s = D.s; s.at = Date.now(); s.id = 5;
      out.mist = { same: D.due(5), next: D.due(6, 21.2), left: D.left() };
      if (!out.mist.same || out.mist.next || !(out.mist.left > 0)) fail.push('dawn.mist: right after a fought night ' + JSON.stringify(out.mist));
      D.skip(2.01); out.mist.late = D.due(6, 23); out.mist.gathered = D.due(6, 21.2); out.mist.leftAfter = D.left();
      if (out.mist.late) fail.push('dawn.mist: a night began at 23:00, past its first half hour');
      if (!out.mist.gathered || !(out.mist.leftAfter > 0)) fail.push('dawn.mist: after two hours ' + JSON.stringify(out.mist));
      // shards: four, three, two by how sound the dome is at dawn, one when it broke; the bonus is not paid into the store any more
      W.def.nights = 8; const worth = D.worth(), cry0 = W.def.cry; out.fell = {};
      for (const [name, pct, want] of [['sound', 100, 4], ['half', 50, 3], ['weak', 20, 2], ['broke', 0, 1]]) { clear(); const n = night(pct); out.fell[name] = n;
        if (n !== want || D.s.shards.length !== want || D.s.shards.some(q => q.n !== worth)) fail.push('dawn.fell.' + name + ': ' + n + ' shards ' + JSON.stringify(D.s.shards) + ', expected ' + want + ' of ' + worth) }
      if (W.def.cry !== cry0) fail.push('dawn.fell: a night paid ' + (W.def.cry - cry0) + ' crystals straight into the store');
      // the rim holds six: a full rim takes no more and the note says so
      clear(); night(100); const second = night(100), third = night(100); out.rim = { second, third, lying: D.s.shards.length, cap: D.s.news.cap, slots: D.s.shards.map(q => q.i).sort().join('') };
      if (second !== 2 || third !== 0 || D.s.shards.length !== 6 || !D.s.news.cap || out.rim.slots !== '012345') fail.push('dawn.rim: ' + JSON.stringify(out.rim));
      // picking one up: its crystals reach the store once
      const slot = D.s.shards[0].i, got = D.take(slot), again = D.take(slot); out.take = { got, again, cry: W.def.cry - cry0, lying: D.s.shards.length };
      if (got !== worth || again !== 0 || W.def.cry !== cry0 + worth || D.s.shards.length !== 5) fail.push('dawn.take: ' + JSON.stringify(out.take));
      W.def.cry = cry0;
      // a chip: none in the first two nights, never a second while one waits, and only a hard night chips
      clear(); W.def.nights = 0; let early = 0; for (let i = 0; i < 40; i++) { W.def.nights = 0; night(0); if (D.s.chip) early++; D.s.shards.length = 0 }
      W.def.nights = 8; let easy = 0, hard = 0; for (let i = 0; i < 40; i++) { D.s.chip = null; D.s.shards.length = 0; night(100); if (D.s.chip) easy++ }
      for (let i = 0; i < 40; i++) { D.s.chip = null; D.s.shards.length = 0; night(30); if (D.s.chip) hard++ }
      D.s.chip = { k: 'tw', i: 1 }; let stacked = 0; for (let i = 0; i < 40; i++) { D.s.shards.length = 0; night(0); if (D.s.chip.k !== 'tw' || D.s.chip.i !== 1) stacked++ }
      out.chip = { early, easy, hard, stacked, tw: [D.tw(0), D.tw(1)], dome: D.dome() };
      if (early || easy || !hard || hard === 40 || stacked) fail.push('dawn.chip: ' + JSON.stringify(out.chip));
      if (D.tw(1) !== 0.8 || D.tw(0) !== 1 || D.dome() !== 1) fail.push('dawn.chip: a chipped tower should keep 0.8 and leave the rest alone ' + JSON.stringify(out.chip));
      // mending: refused without the firewood (nothing spent), done with it
      W.wood = 3; const why = D.fix(), kept = !!D.s.chip && W.wood === 3; W.wood = 9; const ok = D.fix(); out.mend = { why, kept, ok, wood: W.wood, chip: D.s.chip };
      if (!why || !kept || ok !== '' || W.wood !== 5 || D.s.chip) fail.push('dawn.mend: ' + JSON.stringify(out.mend));
      D.s.chip = { k: 'ward' }; W.potions = 0; const whyP = D.fix(); W.potions = 2; D.fix(); out.mendDome = { whyP, potions: W.potions, dome: D.dome() };
      if (!whyP || W.potions !== 1 || D.dome() !== 1) fail.push('dawn.mendDome: ' + JSON.stringify(out.mendDome));
      // the morning note: three to five lines, and the marks on the island follow the state
      clear(); night(45, { pot: true, buff: 'soup' }); D.s.chip = { k: 'tw', i: 0 }; D.sync(); out.note = D.lines(D.s.news);
      const marks = [...document.querySelectorAll('#pins .sign')].filter(b => !b.hidden).map(b => b.getAttribute('aria-label')), shown = !document.getElementById('dawn').hidden;
      out.marks = marks.filter(t => /mảnh tinh thể|Sửa/.test(t));
      if (out.note.length < 3 || out.note.length > 5) fail.push('dawn.note: ' + out.note.length + ' lines');
      if (out.marks.filter(t => /Nhặt mảnh tinh thể/.test(t)).length !== 3 || out.marks.filter(t => /^Sửa tháp 1/.test(t)).length !== 1 || !shown) fail.push('dawn.marks: ' + JSON.stringify({ marks: out.marks, shown }));
      // a save edited by hand keeps only sane values
      out.clean = D.clean({ at: 'x', id: -4, shards: [{ i: 9, n: 5 }, { i: 1, n: -3 }, { i: 1, n: 2 }, null], chip: { k: 'tw', i: 7 }, news: 'bad' });
      if (out.clean.at !== 0 || out.clean.id !== 0 || JSON.stringify(out.clean.shards) !== '[{"i":1,"n":1}]' || out.clean.chip || out.clean.news) fail.push('dawn.clean: ' + JSON.stringify(out.clean));
    } finally {
      const k = JSON.parse(snap); W._extra = W._extra || {}; if (k.dawn) W._extra.dawn = k.dawn; else delete W._extra.dawn; W.def = k.def; W.wood = k.wood; W.potions = k.potions; W.journal = k.journal; D.sync();
    }
    return out;
  });
  // 1c. Guests and drifting things (I3): they come and go by the wall clock, trade by fixed rules, and what they leave stays on the shelf.
  // Guests are called to the landing by hand (Guest.arrive) and the save's state is put back.
  await step('guest', async () => {
    const W = d.W, G = d.guest, C = d.CURIO, out = {}, H = 36e5, snap = JSON.stringify({ guest: (W._extra || {}).guest || null, coins: W.coins, wood: W.wood, stock: W.stock, fish: W.fish, eggs: W.eggs, potions: W.potions, cry: W.def.cry, sent: W.sent, journal: W.journal, orders: W.orders });
    const reset = () => { W._extra.guest = null; return G.s };
    G.mute = true;
    try {
      // no guest before three paper-crane orders are sent
      W._extra = W._extra || {}; W.sent = 2; let s = reset(); G.step(); out.before = { here: G.here(), next: s.next };
      if (G.here() || s.next) fail.push('guest.before: a guest was planned before the third order ' + JSON.stringify(out.before));
      // the first guest is planned twenty to forty minutes ahead, then the chest, the merchant and the crane come in that order
      W.sent = 3; G.step(); const wait = (s.next - Date.now()) / 6e4; const order = [];
      for (let i = 0; i < 3; i++) { G.skip((s.next - Date.now()) / H + 0.01); G.step(); order.push(G.here()); G.skip((s.till - Date.now()) / H + 0.01); G.step() }
      out.first = { wait: +wait.toFixed(1), order, afterLeave: G.here() };
      if (!(wait >= 19.9 && wait <= 40.1) || order.join() !== 'drift,boat,crane' || G.here()) fail.push('guest.first: ' + JSON.stringify(out.first));
      // a guest stays 2.5 to 3.5 real hours and the next comes 1.5 to 3 hours after it left (the speed buttons and island days do not count)
      const stays = [], gaps = []; for (let i = 0; i < 30; i++) { G.skip((s.next - Date.now()) / H + 0.001); G.step(); stays.push((s.till - s.from) / H); G.skip((s.till - Date.now()) / H + 0.001); const till = s.till; G.step(); gaps.push((s.next - till) / H) }
      out.times = { stayMin: +Math.min(...stays).toFixed(2), stayMax: +Math.max(...stays).toFixed(2), gapMin: +Math.min(...gaps).toFixed(2), gapMax: +Math.max(...gaps).toFixed(2) };
      if (out.times.stayMin < 2.5 || out.times.stayMax > 3.5 || out.times.gapMin < 1.5 || out.times.gapMax > 3) fail.push('guest.times: ' + JSON.stringify(out.times));
      // a long absence runs through the guests that came and went: after 30 days the state is in the present, not 30 days behind
      s = reset(); W.sent = 3; G.step(); G.skip(30 * 24); G.step(); out.longAway = { here: G.here(), n: s.n, nextInH: s.k ? 0 : +((s.next - Date.now()) / H).toFixed(2), leftH: s.k ? +((s.till - Date.now()) / H).toFixed(2) : 0 };
      if (s.n < 100 || (s.k ? !(s.till > Date.now()) : !(s.next > Date.now() && s.next - Date.now() <= 3 * H))) fail.push('guest.longAway: ' + JSON.stringify(out.longAway));
      // the merchant: buys only what he asked for, at twice the boat's usual price, and no more than he asked for
      s = reset(); W.sent = 3; W.orders = []; W.wood = 12; W.stock = 0; W.fish = 0; W.eggs = 0; W.potions = 0; W.coins = 100; s.n = 5; G.arrive(Date.now(), 'boat');
      const want = { ...s.want }, tooMany = G.sell(9), sold = G.sell(8), more = G.sell(1);
      out.sell = { want, tooMany, sold, more, coins: W.coins, wood: W.wood };
      if (want.k !== 'wood' || want.n !== 8 || want.pay !== 2 * d.market.P.wood || !tooMany || sold !== '' || !more || W.coins !== 100 + 8 * want.pay || W.wood !== 4) fail.push('guest.sell: ' + JSON.stringify(out.sell));
      // a rare thing: refused without the coins (nothing changes), bought once with them, and its effect is the island's from then on
      const id = s.item, room0 = d.grow.fx('market.room'); W.coins = C[id].cost - 1; const poor = G.buy(), still = s.item === id && !s.own.length && W.coins === C[id].cost - 1;
      W.coins = C[id].cost + 7; const ok = G.buy(), again = G.buy();
      out.buy = { id, poor, still, ok, again, coins: W.coins, own: s.own.slice(), room: [room0, d.grow.fx('market.room')] };
      if (id !== 'compass' || !poor || !still || ok !== '' || !again || W.coins !== 7 || s.own.join() !== 'compass' || d.grow.fx('market.room') !== room0 + 3) fail.push('guest.buy: ' + JSON.stringify(out.buy));
      // chests of crystals: two a stay, each 90 coins for 25 crystals
      W.coins = 500; const cry0 = W.def.cry, c1 = G.chest(), c2 = G.chest(), c3 = G.chest(); out.chest = { c1, c2, c3, coins: W.coins, cry: W.def.cry - cry0 };
      if (c1 !== '' || c2 !== '' || !c3 || W.coins !== 500 - 180 || W.def.cry !== cry0 + 50) fail.push('guest.chest: ' + JSON.stringify(out.chest));
      // the next merchant brings the next thing, never one already on the shelf
      G.leave(Date.now()); G.arrive(Date.now(), 'boat'); out.nextItem = s.item; if (s.item !== 'chime') fail.push('guest.nextItem: ' + s.item);
      // the crane: refused while the goods are short (nothing taken), then the goods go, the rare thing stays and the crane leaves within 90 s
      G.leave(Date.now()); G.arrive(Date.now(), 'crane'); const need = { ...s.need }, gift = s.item; W.wood = 3; const short = G.trade(), kept = W.wood === 3 && !s.done;
      W.wood = 10; const done = G.trade(), twice = G.trade(); out.crane = { need, gift, short, kept, done, twice, wood: W.wood, own: s.own.slice(), leavesInS: Math.round((s.till - Date.now()) / 1000) };
      if (gift !== 'feather' || need.wood !== 8 || !short || !kept || done !== '' || !twice || W.wood !== 2 || !s.own.includes('feather') || out.crane.leavesInS > 90) fail.push('guest.crane: ' + JSON.stringify(out.crane));
      // the chest adrift: opened once, its coins reach the store, and it is gone
      G.leave(Date.now()); G.arrive(Date.now(), 'drift'); s.box = { coins: 25 }; W.coins = 10; const box = G.unpack(), empty = G.unpack(); out.drift = { box, empty, coins: W.coins, here: G.here() };
      if (!box || box.coins !== 25 || empty !== null || W.coins !== 35 || G.here()) fail.push('guest.drift: ' + JSON.stringify(out.drift));
      // a guest whose time is up is gone: nothing can be traded after it
      G.leave(Date.now()); G.arrive(Date.now(), 'boat'); W.wood = 9; G.skip(4); const late = G.sell(1); out.late = { late, wood: W.wood }; if (!late || W.wood !== 9) fail.push('guest.late: ' + JSON.stringify(out.late));
      // the mark on the island and the shelf in the ledger follow the state
      G.step(); G.leave(Date.now()); G.arrive(Date.now(), 'boat'); G.sync();
      out.mark = [...document.querySelectorAll('#pins .sign')].filter(b => !b.hidden).map(b => b.getAttribute('aria-label')).filter(t => /Lái buôn/.test(t));
      if (out.mark.length !== 1) fail.push('guest.mark: ' + JSON.stringify(out.mark));
      // a save edited by hand keeps only sane values, and a broken guest is sent away
      out.clean = G.clean({ k: 'boat', from: 5, till: 'x', own: ['compass', 'compass', 'nothing', 7], want: { k: 'gold', n: 3 }, item: 'feather' });
      if (out.clean.k || out.clean.own.join() !== 'compass' || out.clean.want || out.clean.item) fail.push('guest.clean: ' + JSON.stringify(out.clean));
    } finally {
      const k = JSON.parse(snap); if (k.guest) W._extra.guest = k.guest; else delete W._extra.guest; W.coins = k.coins; W.wood = k.wood; W.stock = k.stock; W.fish = k.fish; W.eggs = k.eggs; W.potions = k.potions; W.def.cry = k.cry; W.sent = k.sent; W.journal = k.journal; W.orders = k.orders;
      d.grow.dirty = true; G.lost = ''; G.mute = false; G.sync();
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
