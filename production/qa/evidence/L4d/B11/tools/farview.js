// look at far isle ARGS.i from above the island (the view's target cannot leave the island, so the camera stands at its middle, ARGS.y up, and looks out), at hour ARGS.h; the page is then held still
(() => { const D = window.__dao, a = ARGS, s = D.deep.isles[a.i], p = s.g.position, c = [0, a.y === undefined ? 12 : a.y, 0], t = a.t || .2;
  if (a.h !== undefined) D.setHour(a.h);
  D.setView(c, [c[0] + (p.x - c[0]) * t, c[1] + (p.y + (a.ty || 0) - c[1]) * t, c[2] + (p.z - c[2]) * t]);
  D.perf.drive(1e-6); window.__t0 = D.dbg.U.time.value; for (let i = 0; i < 3; i++) { D.dbg.U.time.value = window.__t0; D.bench(1); }
  return JSON.stringify({ n: D.deep.isles.length, at: [p.x, p.y, p.z].map(v => +v.toFixed(1)), away: +Math.hypot(p.x - c[0], p.y - c[1], p.z - c[2]).toFixed(1), night: +D.dbg.U.night.value.toFixed(2) }); })()
