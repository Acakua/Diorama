
(() => { const D = window.__dao, G = D.anim.houseG, T = D.anim.propArt.v.constructor; G.updateWorldMatrix(true, true);
  const inv = G.matrixWorld.clone().invert(), out = [];
  let scene = null; for (let p = G; p; p = p.parent) scene = p;
  scene.traverse(o => { if (!o.isMesh || !o.geometry || !o.geometry.attributes.position) return; const P = o.geometry.attributes.position; const v = new T(); let n = 0, lo = [9, 9, 9], hi = [-9, -9, -9];
    const count = o.geometry.index ? o.geometry.index.count : P.count; const dr = o.geometry.drawRange; const a0 = dr.start, a1 = Math.min(count, dr.start + (isFinite(dr.count) ? dr.count : count));
    for (let k = a0; k < a1; k++) { const i = o.geometry.index ? o.geometry.index.getX(k) : k; v.fromBufferAttribute(P, i).applyMatrix4(o.matrixWorld).applyMatrix4(inv);
      if (Math.abs(v.x + 1.5) < .45 && Math.abs(v.z) < .3 && v.y > 3.8 && v.y < 5) { n++; lo = [Math.min(lo[0], v.x), Math.min(lo[1], v.y), Math.min(lo[2], v.z)]; hi = [Math.max(hi[0], v.x), Math.max(hi[1], v.y), Math.max(hi[2], v.z)]; } }
    if (n) { let owner = '', vis = true; for (let p = o; p; p = p.parent) { if (!owner && p.userData.owner) owner = p.userData.owner; if (!p.visible) vis = false; } out.push({ name: o.name, type: o.geometry.type, owner, vis, n, lo: lo.map(x => +x.toFixed(3)), hi: hi.map(x => +x.toFixed(3)), mat: o.material && o.material.type, layers: o.layers.mask }); } });
  return JSON.stringify(out); })()
