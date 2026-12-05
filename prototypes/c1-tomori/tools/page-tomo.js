
// C1 (after B10's tomofreeze.js): hold the page still and look at Tomori herself.
// ARGS: {a: radians round her from her own front, d: distance, h: camera height as a share of d, drop: aim this far below her head, ground: aim this far above the ground under her instead,
//        sea: season 0..3, roof: lift the house roof, focus: Nao's request (wood, fish, ...), hour: jump to that hour's activity first, act: activity to send her to first, until: 'walking' | 'standing' = let agent steps pass until she does, steps: agent steps of 0.05 s to let pass (after until), time: set the scene clock (the island's bob is sin(.31 t) * .06: 5.067 is its top, 15.2 its bottom, 0 level), hero: true = the page's opening view instead, force: outline on/off/null}
(() => { const D = window.__dao, q = ARGS, V = D.V, AG = D.agent, V3 = D.underCamera.position.constructor, h = new V3();
  if (window.__frozen) { D.perf.drive(0); window.__frozen = 0; }
  if (q.sea !== undefined) { D.W.seaWant = q.sea; D.W.wxWant = 'clear'; for (let i = 0; i < 4; i++) D.bench(1); }
  if (q.roof !== undefined) D.toggleRoof(q.roof);
  if (q.focus) D.W.focus = q.focus;
  if (q.hour !== undefined) { D.setHour(q.hour); D.settle(40); }
  if (q.time !== undefined) { D.dbg.U.time.value = q.time; D.perf.drive(0); D.bench(1); D.settle(1); }
  if (q.act) D.goto(q.act);
  if (q.until) { const want = q.until === 'walking'; for (let i = 0; i < 900 && !!AG.walking !== want; i++) D.settle(1); } // let time pass until she walks (or stands)
  if (q.steps) D.settle(q.steps);
  D.perf.drive(1e-6); window.__frozen = 1; window.__t0 = D.dbg.U.time.value;
  V.raw.head.getWorldPosition(h); const bob = Math.sin(D.dbg.U.time.value * .31) * .06;
  const t = q.ground === undefined ? [h.x, h.y - (q.drop === undefined ? .32 : q.drop), h.z] : [AG.x, AG.y + bob + q.ground, AG.z]; D.anchor = false; // ground: aim this far above the drawn ground under her instead (the same camera whatever her own height)
  if (q.hero) { const dir = [-.62, .56, .69], l = Math.hypot(...dir), d = q.d || 57; D.setView(dir.map((v, i) => v / l * d + (i === 1 ? 1 : 0)), [0, 1, 0]); }
  else { const a = AG.heading + (q.a || 0); D.setView([t[0] + Math.sin(a) * q.d, t[1] + q.d * (q.h === undefined ? .18 : q.h), t[2] + Math.cos(a) * q.d], t); }
  if (q.force !== undefined) V.outForce = q.force === null ? undefined : q.force;
  D.perf.drive(0); for (let i = 0; i < (q.frames || 3); i++) { D.dbg.U.time.value = window.__t0; D.bench(1); } D.perf.drive(1e-6); // un-held for the frames, so that they redraw the shadow map
  D.underCamera.updateMatrixWorld(); const s = h.clone().project(D.underCamera); // where her head is in the picture, for cropping
  return JSON.stringify({ scr: [Math.round((s.x + 1) / 2 * innerWidth), Math.round((1 - s.y) / 2 * innerHeight)], cur: AG.cur, walking: !!AG.walking, phase: +(AG.phase % 6.2832).toFixed(2), lift: +(D.P.root.position.y - AG.y).toFixed(3), inside: !!AG.inside, head: h.toArray().map(v => +v.toFixed(2)), out: V.outOn, px: V.outPx && +V.outPx.toFixed(3), calls: D.perf.stats.calls, tris: D.perf.stats.tris, log: (window.__log || []).slice(-4) }); })()
