
// a mid-game island for the "before" shots: every zone two tiers short of its last, a believable purse, baskets partly full, three orders, a cooked shelf
(() => {
  const D = window.__dao, W = D.W, G = D.grow, out = {};
  W.coins = 1e6; W.wood = 1e6; W.def.cry = 1e6; W.grow.bought = 60; W.def.tw = [3, 2, 1]; W.def.ward = 3; W.def.nights = 11; W.def.lvl = 4;
  for (const z of Object.keys(D.growArt.bands)) {
    if (z === 'pals' || z === 'marks') continue;
    let n = 0;
    while (G.next(z) && n++ < 30) W.grow.t[z] = (W.grow.t[z] || 0) + 1;
    if (!n && !W.grow.t[z]) continue;
    W.grow.t[z] = Math.max(1, (W.grow.t[z] || 0) - 2);
    out[z] = W.grow.t[z];
  }
  G.dirty = true; G.check(); D.growArt.applyAll();
  W.day = 15; W.coins = 462; W.def.cry = 227; W.wood = 14; W.stock = 9; W.fish = 4; W.eggs = 7; W.potions = 3;
  W.dish = { soup: 2, pie: 1, omelet: 0, tea: 3 }; W.dishEver = { soup: 1, pie: 1, omelet: 1, tea: 1 };
  const now = D.box.now();
  for (const k of Object.keys(W.box)) { const cap = D.box.cap(k); W.box[k] = { n: k === 'eggs' || k === 'wood' ? cap : Math.max(1, Math.floor(cap * 0.6)), p: 0.4, at: now }; }
  W.orders = []; W.offers = [];
  try { D.orders.create(0); D.orders.create(4); D.orders.create(8); } catch (e) { out.orderErr = String(e); }
  try { D.orders.offer(); } catch (e) { out.offerErr = String(e); }
  try { D.kitchen.queue('soup'); } catch (e) { out.cookErr = String(e); }
  D.box.step(); D.pins.sync();
  for (const k of ['orders', 'upg', 'grow', 'market', 'goals', 'def', 'kitchen']) { try { D[k].sig = ''; D[k].render && D[k].render(true); } catch (e) { out['render_' + k] = String(e).slice(0, 80); } }
  D.perf.setQ('high'); D.setHour(10.5); D.settle(30);
  out.level = W.grow.lv; out.orders = W.orders.length; out.offers = W.offers.length; out.box = D.box.state();
  return JSON.stringify(out);
})()
