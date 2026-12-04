
(() => {
  const D = window.__dao, Wd = D.world, out = {};
  out.worldKeys = Object.keys(Wd);
  const island = D.crit.koi[0].g.parent;
  out.island = island.position.toArray();
  out.GARDEN = Wd.GARDEN; out.COOP = Wd.COOP; out.H = Wd.H; out.HS = Wd.HS;
  out.wheel = Wd.HOUSE.wheel;
  out.lamps = (D.place.lamps || []).map(p => p.map(v => +v.toFixed(2)));
  out.N = {};
  for (const k of ['bench', 'tree', 'gate', 'circle', 'wj', 'hj', 'yard', 'doorOut', 'wood', 'grove', 'deck', 'dbank', 'g1']) if (Wd.N[k]) out.N[k] = Wd.N[k].map(v => +v.toFixed(2));
  const wheel = D.anim.wheel; wheel.updateWorldMatrix(true, false);
  out.wheelWorld = [wheel.matrixWorld.elements[12], wheel.matrixWorld.elements[13], wheel.matrixWorld.elements[14]].map(v => +v.toFixed(2));
  out.views = {};
  for (const z of ['house', 'wheel', 'garden', 'wood', 'coop', 'dock', 'mill', 'bridge', 'yard', 'paths', 'stones', 'meadow']) {
    try { const v = D.viewTest(z); out.views[z] = v && { pos: v.pos.map(q => +q.toFixed(2)), target: v.target.map(q => +q.toFixed(2)) }; } catch (e) { out.views[z] = String(e); }
  }
  out.zones = Object.keys(D.growArt.bands);
  out.tiers = {};
  for (const z of out.zones) out.tiers[z] = D.growArt.shown[z];
  return JSON.stringify(out);
})()
