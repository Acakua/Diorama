(() => { const D = window.__dao, out = { spots: [], nodes: {} };
  for (const s of D.spots) out.spots.push([s.a, +s.p0.x.toFixed(2), +s.p0.z.toFixed(2), +s.p1.x.toFixed(2), +s.p1.z.toFixed(2), s.r]);
  for (const k in D.world.N) { const q = D.world.N[k]; if (Math.hypot(q[0] - 5.2, q[1] - 5.0) < 4) out.nodes[k] = q; }
  return JSON.stringify(out); })()