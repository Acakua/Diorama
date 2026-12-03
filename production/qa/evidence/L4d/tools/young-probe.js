
(() => { const D = window.__dao, L = D.anim.leaves, out = [];
  L.all.forEach((A, v) => { if (A.card) return; const m = A.inst.instanceMatrix.array;
    for (let i = 0; i < A.inst.count; i++) { const x = m[i * 16 + 12], y = m[i * 16 + 13], z = m[i * 16 + 14], s = Math.hypot(m[i * 16], m[i * 16 + 1], m[i * 16 + 2]);
      if (Math.hypot(x + 6.25, z - 4.5) < 1.3) out.push([v, i, +x.toFixed(2), +y.toFixed(2), +z.toFixed(2), +s.toFixed(2)]); } });
  return JSON.stringify({ tier: D.grow ? D.grow.tier && D.grow.tier('meadow') : null, near: out }); })()
