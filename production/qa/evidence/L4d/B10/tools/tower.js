
(() => { const D = window.__dao, A = D.anim.houseArt, U = D.dbg.U, o = A.lods[0].roof, g = o.geometry, P = g.attributes.position, Nn = g.attributes.normal, V3 = D.underCamera.position.constructor;
  o.updateWorldMatrix(true, false); const v = new V3(), n = new V3(), tw = U.tower.value, out = { tower: tw.toArray(), eave: U.houseE.value.z, island: o.matrixWorld.elements[13], rows: [] };
  const run = o.userData.run, ix = g.index.array, seen = new Set(), bins = {};
  for (let k = run[0]; k < run[0] + run[1]; k++) { const i = ix[k]; if (seen.has(i)) continue; seen.add(i);
    v.fromBufferAttribute(P, i).applyMatrix4(o.matrixWorld); n.fromBufferAttribute(Nn, i).transformDirection(o.matrixWorld);
    const r = Math.hypot(v.x - tw.x, v.z - tw.y); if (r > tw.z * 2.2) continue;
    const b = Math.round(v.y * 2) / 2; const e = bins[b] || (bins[b] = { n: 0, rmax: 0, ny0: 9, ny1: -9, nySum: 0 }); e.n++; e.rmax = Math.max(e.rmax, r); e.ny0 = Math.min(e.ny0, n.y); e.ny1 = Math.max(e.ny1, n.y); e.nySum += n.y; }
  for (const b of Object.keys(bins).sort((a, c) => a - c)) { const e = bins[b]; out.rows.push([+b, e.n, +e.rmax.toFixed(2), +e.ny0.toFixed(2), +(e.nySum / e.n).toFixed(2), +e.ny1.toFixed(2)]); }
  return JSON.stringify(out); })()
