// a played-up island in the save: every zone at its last tier, less ARGS.less[zone] tiers, with the purse to buy the rest; Grow.check then raises the level and saves
(() => { const D = window.__dao, W = D.W, G = D.grow, a = ARGS, out = {};
  W.coins = 1e6; W.wood = 1e6; W.def.cry = 1e6; W.grow.bought = 200; W.def.tw = [10, 10, 10];
  for (const z of Object.keys(D.growArt.bands)) { if (z === 'pals' || z === 'marks') continue; let n = 0; while (G.next(z) && n++ < 30) W.grow.t[z] = (W.grow.t[z] || 0) + 1;
    if (!n && !W.grow.t[z]) continue; W.grow.t[z] = Math.max(0, (W.grow.t[z] || 0) - ((a.less || {})[z] || 0)); out[z] = W.grow.t[z]; }
  G.dirty = true; G.check(); D.growArt.applyAll();
  return JSON.stringify({ tiers: out, level: W.grow.lv, pal: W.grow.pal, saved: JSON.parse(localStorage.getItem('dao-world') || '{}').grow }); })()
