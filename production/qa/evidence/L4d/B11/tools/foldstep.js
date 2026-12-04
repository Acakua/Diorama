// the steady cost of Fold.step: ARGS.n calls in a row on a page at rest (every 90th call also scans the island), in microseconds a call
(() => { const F = window.__dao.dbg.Fold, n = ARGS.n, runs = [];
  for (let r = 0; r < 7; r++) { const t = performance.now(); for (let i = 0; i < n; i++) F.step(); runs.push((performance.now() - t) / n * 1000); }
  runs.sort((a, b) => a - b);
  return JSON.stringify({ usPerStep: +runs[3].toFixed(1), min: +runs[0].toFixed(1), max: +runs[6].toFixed(1), fold: window.__dao.perf.foldStatic().bakes }); })()
