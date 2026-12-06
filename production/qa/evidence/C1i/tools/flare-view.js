// C1i: hold the page still at a given view, for the sun-glare comparison. ARGS: {pos: [x, y, z], target: [x, y, z], hour?, frames?}
// The page is frozen afterwards (perf.drive at a rate that never fires), so flare-probe.js can redraw the last pass alone over the same scene buffer.
(() => {
  const D = window.__dao, a = ARGS;
  D.perf.drive(0);
  if (a.hour !== undefined) { D.setHour(a.hour); D.settle(40); }
  D.anchor = false;
  D.setView(a.pos, a.target);
  for (let i = 0; i < (a.frames || 40); i++) D.bench(1);   // the level of detail fades and the shadow map settle
  D.perf.drive(1e-6);
  const u = D.dbg.post.final.material.uniforms, c = D.underCamera;
  return JSON.stringify({
    level: D.perf.stats.level, hour: +D.perf.stats.hour || a.hour, size: D.perf.stats.size, calls: D.perf.stats.calls,
    flareRGB: u.flareC.value.toArray().map(v => +v.toFixed(3)), sunUV: u.sunUv.value.toArray().map(v => +v.toFixed(3)), shN: u.shN.value,
    cam: c.position.toArray().map(v => +v.toFixed(2)), season: D.W.seaWant, day: D.W.day,
  });
})()
