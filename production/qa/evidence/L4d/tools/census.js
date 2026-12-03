(() => {
  const D = window.__dao;
  const label = new Map();
  const tag = (object, name) => { if (object) label.set(object, name); };
  const C = D.crit, C2 = D.crit2, L = D.life, A = D.anim;
  (D.hens || []).forEach(h => tag(h.g, 'hen'));
  tag(C.henTails, 'hen'); tag(C.henCombs, 'hen');
  (A.birds || []).forEach(b => tag(b.g, 'crane'));
  if (C.mail) tag(C.mail.g, 'crane (mail)');
  (C.koi || []).forEach(k => tag(k.g, 'koi'));
  (C.moss || []).forEach(m => tag(m.g, 'mossling'));
  if (C.sal) tag(C.sal.g, 'salamander');
  if (C.bf) { tag(C.bf.R, 'butterfly'); tag(C.bf.L, 'butterfly'); tag(C.bf.B, 'butterfly'); }
  if (C.owl) { tag(C.owl.o, 'owl'); tag(C.owl.perch, 'owl perch'); }
  tag(C.nest, 'nest + eggs'); tag(C.lbasketG, 'laundry basket');
  if (L.cat) tag(L.cat.g, 'cat');
  if (C2.sheep) tag(C2.sheep.g, 'cloud sheep');
  (C2.mand || []).forEach(m => tag(m.m, 'mandrake'));
  if (C2.moths) { tag(C2.moths.R, 'moth'); tag(C2.moths.L, 'moth'); }
  (C2.birds || []).forEach(b => tag(b.g, 'sparrow'));
  if (C2.dragon) tag(C2.dragon.g, 'dragon');
  if (C2.fest) tag(C2.fest.g, 'sky lanterns');
  for (const key of Object.keys(C)) { const v = C[key]; if (v && v.isObject3D && !label.has(v)) tag(v, 'crit.' + key); }
  for (const key of Object.keys(C2)) { const v = C2[key]; if (v && v.isObject3D && !label.has(v)) tag(v, 'crit2.' + key); }
  const owners = new Set(['buildCreatures', 'buildCreatures2', 'buildHens']);
  const out = {};
  let scene = null;
  for (let p = D.anim.houseG; p; p = p.parent) scene = p;
  scene.updateMatrixWorld();
  scene.traverseVisible(o => {
    if (!o.isMesh) return;
    let name = '', owner = '';
    for (let p = o; p && p !== scene; p = p.parent) {
      if (!name && label.has(p)) name = label.get(p);
      if (!owner && p.userData.owner) owner = p.userData.owner;
    }
    if (owner === 'loadCritters') name = ({ sheep: 'cloud sheep' })[o.name.replace(' flock', '')] || o.name.replace(' flock', '');
    if (!name) { if (!owners.has(owner)) return; name = '(' + owner + ' other)'; }
    if (!Array.isArray(o.material) && !o.material.visible) return;
    const g = o.geometry, a = g.index || g.attributes.position;
    const dr = o.userData.drawRange ? o.userData.drawRange() : g.drawRange;
    const n = Math.max(0, Math.min(a.count - dr.start, dr.count));
    const inst = o.isInstancedMesh ? o.count : 1;
    if (!inst || !n) return;
    const mats = Array.isArray(o.material) ? o.material.length : 1;
    const r = out[name] || (out[name] = { draws: 0, tris: 0, cast: 0, meshes: 0, inst: 0 });
    r.draws += mats; r.tris += Math.floor(n / 3) * inst; r.cast += o.castShadow ? mats : 0; r.meshes += 1; r.inst += o.isInstancedMesh ? inst : 0;
  });
  let total = 0;
  for (const k in out) total += out[k].draws;
  return JSON.stringify({ total, out });
})()