
(() => { const D = window.__dao, A = D.anim.houseArt, o = A.lods[0].roof, g = o.geometry, P = g.attributes.position, V3 = D.underCamera.position.constructor, v = new V3(), out = {};
  o.updateWorldMatrix(true, false); const keep = D.growArt.shown.house;
  for (let t = 0; t <= 6; t++) { A.apply(t); const run = o.userData.run, ix = g.index.array; let top = -9; for (let k = run[0]; k < run[0] + run[1]; k++) { v.fromBufferAttribute(P, ix[k]).applyMatrix4(o.matrixWorld); top = Math.max(top, v.y); } out[t] = +top.toFixed(2); }
  A.apply(keep === undefined ? D.grow.tier('house') : keep); return JSON.stringify(out); })()
