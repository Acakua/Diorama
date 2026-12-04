
(() => { const D = window.__dao, G = D.anim.houseG, T = D.anim.propArt.v.constructor; G.updateWorldMatrix(true, true);
  const inv = G.matrixWorld.clone().invert(), out = {};
  G.traverse(o => { if (o.name !== 'roof0') return; const P = o.geometry.attributes.position, v = new T(), I = o.geometry.index, dr = o.geometry.drawRange, seen = new Set();
    for (let k = dr.start; k < dr.start + dr.count; k++) { const i = I.getX(k); if (seen.has(i)) continue; seen.add(i); v.fromBufferAttribute(P, i).applyMatrix4(o.matrixWorld).applyMatrix4(inv);
      if (Math.abs(v.x + 1.5) < .2 && Math.abs(v.z) < .2 && v.y > 3.6 && v.y < 5) { const key = v.y.toFixed(3); (out[key] = out[key] || []).push([+v.x.toFixed(3), +v.z.toFixed(3)]); } } });
  return JSON.stringify(out); })()
