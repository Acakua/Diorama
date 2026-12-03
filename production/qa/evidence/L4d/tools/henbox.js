
(() => {
  const D = window.__dao;
  const out = { hens: D.hens.map(h => [+h.x.toFixed(2), +h.z.toFixed(2), +h.h.toFixed(2), +h.g.scale.x.toFixed(2)]) };
  let scene = null;
  for (let p = D.anim.houseG; p; p = p.parent) scene = p;
  scene.traverse(o => {
    if (o.isInstancedMesh && o.name && /hen/i.test(o.name)) {
      o.geometry.computeBoundingBox();
      const b = o.geometry.boundingBox;
      out[o.name] = [b.min.toArray().map(v => +v.toFixed(3)), b.max.toArray().map(v => +v.toFixed(3))];
    }
  });
  return JSON.stringify(out);
})()
