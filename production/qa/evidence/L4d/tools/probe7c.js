
(() => {
  const D = window.__dao, Wd = D.world, out = {}, h = Wd.hAt, r3 = v => +v.toFixed(3);
  const [twx, twz] = Wd.hl(-2.85, -1.9);
  out.ty = r3((h(twx, twz) - Wd.H.y) / Wd.HS);
  const [dx, dz] = Wd.DECK; out.deck = [];
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) out.deck.push([sx, sz, r3(h(dx + sx * .9, dz + sz * .7)), r3(h(dx + sx * .8, dz + sz * .62))]);
  const la = [7.6, -6.4], lb = [8.4, -5.4]; out.laundry = [r3(h(...la)), r3(h(...lb))];
  out.circle = []; const C = Wd.CIRCLE;
  for (const i of [2, 3, 4, 5, 6, 8, 9, 10]) { const a = i / 11 * 6.283 + .2; out.circle.push([r3(a), r3(h(C[0] + Math.cos(a) * 1.65, C[1] + Math.sin(a) * 1.65)), r3(h(C[0] + Math.cos(a) * 2.15, C[1] + Math.sin(a) * 2.15))]); }
  out.circleCentre = r3(h(C[0], C[1]));
  const G = Wd.GARDEN; out.gardenH = [];
  for (let z = G.z - G.hz; z <= G.z + G.hz + .01; z += .75) { const row = []; for (let x = G.x - G.hx; x <= G.x + G.hx + .01; x += .95) row.push(r3(h(x, z))); out.gardenH.push(row); }
  out.wood = { pile: r3(h(7.4, -3.9)), chop: r3(h(6.9, -2.6)), barrow: r3(h(7.4 + .35 + 1.15, -3.9 - .92)), kind: r3(h(7.4 + .35 - 1.05, -3.9 - 1.05)), lantern: r3(h(7.4 + .35 + .95, -3.9 - .72)), front: r3(h(7.4, -3.9 + .42)), logs2: r3(h(7.4 + 1.25, -3.9 - .75)) };
  const hg = D.anim.houseG; out.houseG = { p: hg.position.toArray().map(r3), r: hg.rotation.toArray().slice(0, 3).map(r3), s: hg.scale.toArray().map(r3), parentIsIsland: hg.parent === D.crit.koi[0].g.parent };
  const wh = D.anim.wheel; out.wheel = { p: wh.position.toArray().map(r3), parent: wh.parent === hg };
  const w2 = D.anim.wheel2; out.wheel2 = { p: w2.position.toArray().map(r3), s: w2.scale.x };
  out.swing = { p: D.place.swing.g.position.toArray().map(r3) };
  out.moon = { p: D.place.garden.g.position.toArray().map(r3), ry: r3(D.place.garden.g.rotation.y) };
  out.nLamps = D.place.lamps.length;
  out.streamAtWheel = Wd.STREAM.filter(s => Math.abs(s.z + 2.33) < .25).map(s => [r3(s.x), r3(s.y), r3(s.z), r3(s.w)]);
  return JSON.stringify(out);
})()
