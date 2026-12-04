
(() => {
  const D = window.__dao, Wd = D.world, out = {};
  const h = (x, z) => +Wd.hAt(x, z).toFixed(2);
  const pts = { garden: [8, 1.2], moon: [-2.6, 3.3], chop: [6.9, -2.6], pile: [7.4, -3.9], circle: [-7.9, -.6], ring: [1.6, -10.7], deck: [-9.5, -4.6], tea: [-5, 5.1], swing: [-.95, 7.5],
    bench: [-8, 4], stump: [-2.5, 6.75], rocksA: [-7.3, -6.4], rocksB: [6.3, 10.8], wheel2: [5.5, 9.3], laundry: [8, -5.9], mill: [7.1, 7.6], potTrap: [6.4, 1.7] };
  out.h = {};
  for (const k in pts) out.h[k] = [...pts[k], h(...pts[k])];
  const hw = (x, z) => { const p = Wd.hl(x, z); return [+p[0].toFixed(2), +p[1].toFixed(2), h(p[0], p[1])]; };
  out.house = { door: hw(1.0, 2.3), tub: hw(-2.9, -1.9), butt: hw(2.25, 2.2), herbs: hw(-1.42, 2.52), sign: hw(1.05, 2.55), stool: hw(-1.0, 2.12) };
  out.stream = Wd.STREAM.filter((s, i) => i % 12 === 0).map(s => [+s.x.toFixed(2), +s.y.toFixed(2), +s.z.toFixed(2), +s.w.toFixed(2)]);
  out.trees = Wd.TREES.slice(0, 6).map(t => [+t.x.toFixed(2), +t.z.toFixed(2), +(t.c || 0).toFixed(2), h(t.x, t.z)]);
  const wp = o => { if (!o) return null; o.updateWorldMatrix(true, false); const e = o.matrixWorld.elements; return [+e[12].toFixed(2), +e[13].toFixed(2), +e[14].toFixed(2)]; };
  out.nest = wp(D.crit.nest); out.basket = wp(D.crit.lbasketG); out.perch = D.crit.owl && wp(D.crit.owl.perch);
  out.floor = Wd.FLOOR;
  return JSON.stringify(out);
})()
