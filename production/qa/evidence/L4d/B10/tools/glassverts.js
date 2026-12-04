
// vertices that lie on the sheet's glass strip, per mesh: their vertex colours (as stored, 0..255)
(() => { const D = window.__dao, K = D.anim.arch, out = {}, uvS = K.uvScale;
  const scan = (name, g) => { const uv = g.attributes.uv, c = g.attributes.color; if (!uv || !c) return; const cols = {}; let n = 0, vmin = 9, vmax = -9, umin = 9, umax = -9;
    for (let i = 0; i < uv.count; i++) { const v = uv.array[i * 2 + 1] / uvS, u = uv.array[i * 2] / uvS; if (v <= .95) continue; n++; vmin = Math.min(vmin, v); vmax = Math.max(vmax, v); umin = Math.min(umin, u); umax = Math.max(umax, u); const k = [c.array[i * 3], c.array[i * 3 + 1], c.array[i * 3 + 2]].map(x => Math.round(x / 16) * 16).join(','); cols[k] = (cols[k] || 0) + 1; }
    if (n) out[name] = { n, of: uv.count, u: [+umin.toFixed(3), +umax.toFixed(3)], v: [+vmin.toFixed(3), +vmax.toFixed(3)], cols: Object.entries(cols).sort((a, b) => b[1] - a[1]).slice(0, 8) }; };
  for (const A of D.anim.propArt.all) if (!A.o.isInstancedMesh) scan('prop ' + A.k, A.o.geometry);
  for (const A of D.anim.smallArt.all) if (!A.o.isInstancedMesh) scan('small ' + A.k, A.o.geometry);
  scan('house body0', D.anim.houseArt.lods[0].body.geometry); scan('house roof0', D.anim.houseArt.lods[0].roof.geometry);
  return JSON.stringify({ colScale: K.colScale, uvScale: uvS, out }); })()
