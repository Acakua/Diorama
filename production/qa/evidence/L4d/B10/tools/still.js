
// hold the page still for a pair of pictures: the rAF loop stands aside, and every hand-driven frame starts from the same clock
(() => { const D = window.__dao, a = ARGS;
  if (a.freeze) { D.perf.drive(1e-6); window.__t0 = D.dbg.U.time.value; return 'frozen'; }
  if (a.thaw) { D.perf.drive(0); return 'thawed'; }
  if (a.fold !== undefined) D.perf.foldStatic(a.fold);
  for (let i = 0; i < (a.frames || 2); i++) { D.dbg.U.time.value = window.__t0; D.bench(1); }
  return D.perf.stats.calls; })()
