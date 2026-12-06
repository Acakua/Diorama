// C1i: Tomori's near and far copies at one distance, from one direction, in one held frame: the picture with the near copy and the outline forced on,
// then with the far copy forced. ARGS: {a: radians round her from her own front, d: distance, h, force: true | false | null (null = the page decides)}
// Returns where she is on the screen and which copy is drawn, so the pictures can be cropped and compared outside.
(() => { const D = window.__dao, q = ARGS, V = D.V, AG = D.agent, V3 = D.underCamera.position.constructor, hd = new V3();
  D.perf.drive(0);
  V.raw.head.getWorldPosition(hd); const t = [hd.x, hd.y - .45, hd.z], a = AG.heading + q.a; D.anchor = false;
  D.setView([t[0] + Math.sin(a) * q.d, t[1] + q.d * (q.h === undefined ? .3 : q.h), t[2] + Math.cos(a) * q.d], t);
  V.outForce = q.force === null || q.force === undefined ? undefined : q.force;
  const t0 = D.dbg.U.time.value; for (let i = 0; i < 3; i++) { D.dbg.U.time.value = t0; D.bench(1); } D.perf.drive(1e-6);
  D.underCamera.updateMatrixWorld(); const s = hd.clone().project(D.underCamera), f = new V3(AG.x, D.P.root.position.y, AG.z).project(D.underCamera);
  const far = !!(V.fit && V.fit.part.C1_Skirt_L1 && V.fit.part.C1_Skirt_L1.visible);
  return JSON.stringify({ d: q.d, head: [Math.round((s.x + 1) / 2 * innerWidth), Math.round((1 - s.y) / 2 * innerHeight)], foot: [Math.round((f.x + 1) / 2 * innerWidth), Math.round((1 - f.y) / 2 * innerHeight)], farCopy: far, outline: V.outOn, px: +V.outPx.toFixed(4), cur: AG.cur, calls: D.perf.stats.calls }); })()
