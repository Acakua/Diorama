
// hold the page still and look at Tomori herself (her head bone, wherever she is), from ARGS.d away at ARGS.a radians about her
(() => { const D = window.__dao, q = ARGS, V = D.V, V3 = D.underCamera.position.constructor, h = new V3(); if (!window.__frozen) { D.perf.drive(1e-6); window.__frozen = 1; window.__t0 = D.dbg.U.time.value; }
  V.raw.head.getWorldPosition(h); const t = [h.x, h.y - (q.drop === undefined ? .32 : q.drop), h.z]; D.anchor = false;
  D.setView([t[0] + Math.sin(q.a) * q.d, t[1] + q.d * (q.h === undefined ? .18 : q.h), t[2] + Math.cos(q.a) * q.d], t);
  if (q.force !== undefined) V.outForce = q.force === null ? undefined : q.force;
  D.perf.drive(0); for (let i = 0; i < 2; i++) { D.dbg.U.time.value = window.__t0; D.bench(1); } D.perf.drive(1e-6); // un-held for the two frames, so that they redraw the shadow map
  return JSON.stringify({ cur: D.agent.cur, head: h.toArray().map(v => +v.toFixed(2)), out: V.outOn, px: V.outPx && +V.outPx.toFixed(3), calls: D.perf.stats.calls }); })()
