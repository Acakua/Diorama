
(() => {
  const D = window.__dao, G = D.anim.ground, cam = D.underCamera, A = G.ix.array, SN = 680, lip0 = 1 + 240 * SN;
  const check = () => {
    const n = G.tris * 3, edges = new Map(); let degenerate = 0;
    for (let t = 0; t < n; t += 3) {
      const a = A[t], b = A[t + 1], c = A[t + 2];
      if (a === b || b === c || a === c) degenerate++;
      for (const [u, v] of [[a, b], [b, c], [c, a]]) { const key = u * 200000 + v; edges.set(key, (edges.get(key) || 0) + 1); }
    }
    let open = 0, openOnLip = 0, doubled = 0;
    for (const [key, count] of edges) {
      if (count > 1) doubled++;
      const u = Math.floor(key / 200000), v = key % 200000;
      if (!edges.has(v * 200000 + u)) { if (u >= lip0 && v >= lip0) openOnLip++; else open++; }
    }
    return { tris: G.tris, open, openOnLip, doubled, degenerate };
  };
  // a seeded walk through camera poses: far, default, near, inside the island's rim, looking along the ground
  let seed = 12345; const rnd = () => (seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296;
  const out = { poses: 0, bad: [], minTris: 1e9, maxTris: 0, levels: {}, lipEdges: new Set() };
  for (let i = 0; i < 600; i++) {
    const dist = [140, 100, 72, 57, 40, 28, 18, 10, 5, 2.5][i % 10] * (0.8 + 0.4 * rnd()), az = rnd() * 6.283, el = 0.05 + rnd() * 1.3;
    const target = [(rnd() - .5) * 20, rnd() * 1.5, (rnd() - .5) * 20];
    D.setView([target[0] + Math.cos(az) * Math.cos(el) * dist, target[1] + Math.sin(el) * dist, target[2] + Math.sin(az) * Math.cos(el) * dist], target);
    D.perf.setQ(['high', 'high', 'max', 'mid', 'low'][i % 5]);
    G.step();
    const r = check(); out.poses++; out.minTris = Math.min(out.minTris, r.tris); out.maxTris = Math.max(out.maxTris, r.tris); out.lipEdges.add(r.openOnLip);
    const key = G.tiles.reduce((s, T) => { s[T.l]++; return s; }, [0, 0, 0]).join('/');
    out.levels[key] = (out.levels[key] || 0) + 1;
    if (r.open || r.doubled || r.degenerate) out.bad.push({ i, dist: +dist.toFixed(1), ...r });
  }
  out.lipEdges = [...out.lipEdges]; out.levels = Object.keys(out.levels).length; out.fills = G.fills;
  D.perf.setQ('high');
  return JSON.stringify(out);
})()
