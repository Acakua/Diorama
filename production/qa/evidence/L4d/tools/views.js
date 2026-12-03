
(() => { const D = window.__dao, out = {}; D.anchor = false;
  for (const z of ['house','wheel','garden','wood','coop','dock','mill','bridge','yard','paths','meadow','stones','deep']) { try { out[z] = D.viewTest(z); } catch (e) { out[z] = String(e); } }
  const Wd = D.world, r = v => Array.isArray(v) ? v.slice(0, 6).map(x => typeof x === 'number' ? +x.toFixed(2) : (Array.isArray(x) ? x.slice(0, 4).map(y => typeof y === 'number' ? +y.toFixed(2) : '.') : '.')) : v;
  const world = {}; for (const k of ['H','HS','HOUSE','GARDEN','COOP','HENS','RING','CIRCLE','DECK','R','FLOOR']) { const v = Wd[k]; world[k] = (v && typeof v === 'object' && !Array.isArray(v)) ? Object.fromEntries(Object.entries(v).slice(0, 12).map(([a, b]) => [a, r(b)])) : r(v); }
  world.stream = Wd.STREAM ? Wd.STREAM.length : null; world.trees = (Wd.TREES || []).slice(0, 3); world.nTrees = (Wd.TREES || []).length; world.nPines = (Wd.PINES || []).length;
  const ag = D.agent; world.agent = [ag.x, ag.y, ag.z].map(v => +v.toFixed(2));
  return JSON.stringify({ views: out, world }); })()
