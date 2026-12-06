// U1i: one island state per name, built through the game's own hooks (window.__dao) so the old page and the new page show the same situation.
// Used as a shoot.mjs step: {file: 'scenario.js', args: {name, q, hour}}. Nothing here writes a file; the save in localStorage is the test profile's.
(() => {
  const A = ARGS, D = window.__dao, W = D.W, G = D.grow, out = { name: A.name };
  const woodMax = () => D.box.room('wood') + Math.floor(W.wood);
  const redraw = () => {
    D.box.step(); D.pins.sync();
    for (const k of ['orders', 'upg', 'market', 'goals', 'def', 'kitchen', 'mun']) { try { D[k].sig = ''; D[k].render && D[k].render(true); } catch (e) { out['render_' + k] = String(e).slice(0, 120); } }
    if (D.status) D.status.tick();
  };
  const basket = (k, n, p) => { W.box[k] = { n, p: p === undefined ? Math.min(1, n / D.box.cap(k)) : p, at: D.box.now() }; };
  /** A grown island in spring (as U1's played.js): every zone two tiers short of its last. */
  const grown = () => {
    W.coins = 1e6; W.wood = 1e6; W.def.cry = 1e6; W.grow.bought = 60; W.def.tw = [3, 2, 1]; W.def.ward = 3; W.def.nights = 11; W.def.lvl = 4;
    for (const z of Object.keys(D.growArt.bands)) {
      if (z === 'pals' || z === 'marks') continue;
      let n = 0;
      while (G.next(z) && n++ < 30) W.grow.t[z] = (W.grow.t[z] || 0) + 1;
      if (!n && !W.grow.t[z]) continue;
      W.grow.t[z] = Math.max(1, (W.grow.t[z] || 0) - 2);
    }
    G.dirty = true; G.check(); D.growArt.applyAll();
    W.day = 15; W.coins = 462; W.def.cry = 227; W.wood = 14; W.stock = 9; W.fish = 4; W.eggs = 7; W.potions = 3; W.sent = Math.max(W.sent || 0, 12);
    W.dish = { soup: 2, pie: 1, omelet: 0, tea: 3 }; W.dishEver = { soup: 1, pie: 1, omelet: 1, tea: 1 };
    W.orders = []; W.offers = []; W.guide = 2;
    if (D.guest.here()) D.guest.leave(Date.now());
    if (D.dawn.s && D.dawn.s.news) D.dawn.s.news.seen = 1;
  };
  const three = () => { for (const t of [0, 4, 7]) D.orders.create(t); };
  const setups = {
    /** HUD and signs: four places waiting, the wood basket and the egg basket full. */
    hud() { grown(); basket('wood', Math.floor(D.box.cap('wood')), 1); basket('eggs', Math.floor(D.box.cap('eggs')), 1); basket('potions', 2, .5); basket('fish', 3, .48); basket('stock', 0, .4); W.wood = 5; three(); },
    /** One place waits and its store has room for part of it: 13 logs wait, the wood store is 5 short of full. */
    collect() { grown(); for (const k of ['eggs', 'potions', 'fish', 'stock']) basket(k, 0, .1); W.wood = 0; const max = woodMax(); W.wood = max - 5; basket('wood', 13, Math.min(1, 13 / D.box.cap('wood'))); out.woodMax = max; },
    /** Several baskets wait and only some stores have room: the wood store is full, eggs, fish and potions go in. */
    multi() { grown(); W.wood = 0; const max = woodMax(); W.wood = max; basket('wood', 8, .8); basket('eggs', Math.floor(D.box.cap('eggs')), 1); basket('fish', 3, .75); basket('potions', 2, .7); basket('stock', 0, .2); out.woodMax = max; },
    /** Several baskets wait, the wood store takes a part: 5 of 13 logs, and everything else. */
    multiPart() { grown(); W.wood = 0; const max = woodMax(); W.wood = max - 5; basket('wood', 13, Math.min(1, 13 / D.box.cap('wood'))); basket('eggs', Math.floor(D.box.cap('eggs')), 1); basket('fish', 3, .75); basket('potions', 0, .1); basket('stock', 0, .2); out.woodMax = max; },
    /** The ledger holds as many orders as it can; two offers wait. */
    ordersFull() { grown(); for (const k of ['wood', 'eggs', 'potions', 'fish', 'stock']) basket(k, 0, .3); W.wood = 5; W.potions = 1; const cap = 2 + G.fx('order.slots'); const T = [0, 4, 7, 2, 3]; for (let i = 0; i < cap; i++) D.orders.create(T[i]); W.offers = [{ t: 10, pay: 53 }, { t: 2, pay: 32 }]; out.cap = cap; },
    /** The merchant at the landing; coins 32 short of the curio, 13 logs to sell. */
    merchant() { grown(); for (const k of ['eggs', 'potions', 'fish', 'stock']) basket(k, 0, .2); basket('wood', 0, .18); W.wood = 13; const s = D.guest.call('boat'); const g = D.guest.s; if (g.want) { g.want.k = 'wood'; g.want.n = 8; } if (g.item) W.coins = Math.max(0, D.CURIO[g.item].cost - 32); out.guest = D.guest.state(); },
    crane() { grown(); for (const k of ['wood', 'eggs', 'potions', 'fish', 'stock']) basket(k, 0, .2); D.guest.call('crane'); const g = D.guest.s; for (const k in g.need) { if (k in W.dish) W.dish[k] = g.need[k] + 1; else W[k] = g.need[k] + 2; } out.guest = D.guest.state(); },
    chest() { grown(); for (const k of ['wood', 'eggs', 'potions', 'fish', 'stock']) basket(k, 0, .2); D.guest.call('drift'); out.guest = D.guest.state(); },
    /** A fresh island (two order slots, nothing built). */
    fresh() { },
  };
  if (!setups[A.name]) return JSON.stringify({ error: 'no setup ' + A.name });
  setups[A.name]();
  if (A.q) D.perf.setQ(A.q);
  D.setHour(A.hour === undefined ? 10.5 : A.hour);
  if (A.view) D.setView(A.view[0], A.view[1]);
  redraw(); D.settle(A.settle || 30);
  out.q = A.q; out.orders = W.orders.length; out.offers = W.offers.length; out.wood = Math.floor(W.wood) + '/' + woodMax(); out.box = {};
  for (const k of Object.keys(W.box)) out.box[k] = { avail: D.box.avail(k), full: D.box.full(k), room: Math.min(999, D.box.room(k)) };
  return JSON.stringify(out);
})()
