
(() => { const D = window.__dao, K = D.anim.arch, A = D.anim.propArt.all.find(a => a.k === 'stream'), g = A.o.geometry, uv = g.attributes.uv, P = g.attributes.position, c = g.attributes.color, cl = {};
  let maxWarm = 0; const scan = q => { const u = q.attributes.uv, cc = q.attributes.color; if (!u || !cc) return; for (let i = 0; i < u.count; i++) if (u.array[i * 2 + 1] > .95 * K.uvScale) maxWarm = Math.max(maxWarm, Math.abs(cc.array[i * 3] - cc.array[i * 3 + 2])); };
  for (const a of D.anim.propArt.all) if (!a.o.isInstancedMesh) scan(a.o.geometry); for (const a of D.anim.smallArt.all) scan(a.o.geometry); for (const l of D.anim.houseArt.lods) { scan(l.body.geometry); scan(l.roof.geometry); }
  for (let i = 0; i < uv.count; i++) { if (uv.array[i * 2 + 1] <= .95 * K.uvScale) continue; const x = P.getX(i), y = P.getY(i), z = P.getZ(i), k = Math.round(x / .8) + ',' + Math.round(z / .8); const e = cl[k] || (cl[k] = [0, 0, 0, 0]); e[0] += x; e[1] += y; e[2] += z; e[3]++; }
  return JSON.stringify({ maxWarm, run: A.run, clusters: Object.values(cl).map(e => [+(e[0] / e[3]).toFixed(2), +(e[1] / e[3]).toFixed(2), +(e[2] / e[3]).toFixed(2), e[3]]) }); })()
