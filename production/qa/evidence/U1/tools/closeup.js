(async () => {
  const D = window.__dao, W = D.W, G = D.guest, a = ARGS;
  W.wxWant = 'clear';
  if (G.state().here !== a.kind) G.call(a.kind);
  D.perf.setQ(a.q);
  D.setHour(a.hour);
  for (let i = 0; i < 80 && !(G.vis.k === a.kind && G.vis.t >= 1); i++) await new Promise(r => setTimeout(r, 250));
  D.settle(6);
  D.anchor = false;
  const o = G.obj[a.kind === 'drift' ? 'drift' : a.kind] || G.obj.boat, n = G.near[a.kind];
  const lift = G.p.y - n.y;   // the island's own height in the world
  const p = [n.x, n.y + (Math.abs(lift) < 6 ? lift : 2.05), n.z];
  D.setView([p[0] + a.cam[0], p[1] + a.cam[1], p[2] + a.cam[2]], [p[0] + a.look[0], p[1] + a.look[1], p[2] + a.look[2]]);
  return JSON.stringify({ here: G.state().here, vis: G.vis, p });
})()