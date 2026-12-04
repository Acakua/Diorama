
// look at Tomori from d units away (the hero direction), with her outline forced on, off, or left to vrmLod
(() => { const D = window.__dao, a = ARGS, AG = D.agent, V = D.V; D.anchor = false;
  if (a.d) { const t = [AG.x, AG.y + .8, AG.z], h = a.dir || [-.62, .4, .69], l = Math.hypot(...h); D.setView(t.map((v, i) => v + h[i] / l * a.d), t); }
  V.outForce = a.force === null ? undefined : a.force;
  for (let i = 0; i < 3; i++) { D.dbg.U.time.value = window.__t0; D.bench(1); }
  return JSON.stringify({ calls: D.perf.stats.calls, px: +V.outPx.toFixed(4), on: V.outOn, cur: AG.cur }); })()
