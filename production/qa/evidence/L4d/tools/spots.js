
(() => {
  const D = window.__dao, G = D.world.GARDEN, out = { garden: [], wood: [], other: [] };
  const S = D.spots || [];
  for (const s of S) {
    for (const p of [s.p0, s.p1]) {
      const e = [s.a, +p.x.toFixed(2), +p.z.toFixed(2)];
      if (Math.abs(p.x - G.x) < G.hx + .5 && Math.abs(p.z - G.z) < G.hz + .5) out.garden.push([s.a, +(p.x - G.x).toFixed(2), +(p.z - G.z).toFixed(2)]);
      else if (Math.hypot(p.x - 7.4, p.z + 3.9) < 2.5) out.wood.push(e);
      else out.other.push(e);
    }
  }
  const N = D.world.N; out.nodes = {};
  for (const k in N) { const q = N[k]; if (Math.abs(q[0] - G.x) < G.hx + .6 && Math.abs(q[1] - G.z) < G.hz + .6) out.nodes[k] = [+(q[0] - G.x).toFixed(2), +(q[1] - G.z).toFixed(2)]; if (Math.hypot(q[0] - 7.4, q[1] + 3.9) < 2.5) out.nodes[k] = q; }
  return JSON.stringify(out);
})()
