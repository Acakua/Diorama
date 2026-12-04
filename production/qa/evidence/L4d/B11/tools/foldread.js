// what foldprobe.js saw since ARGS.since (ms since load; 0 = everything, -1 = since window.__buyAt): the copies, and the slowest Fold.step and scene render
(() => { const P = window.__fp, a = ARGS, since = a.since < 0 ? window.__buyAt : a.since || 0, D = window.__dao;
  const bakes = P.bakes.filter(b => b[0] >= since), steps = P.steps.filter(s => s[0] >= since), renders = P.renders.filter(r => r[0] >= since);
  const top = (list, i, n) => list.slice().sort((x, y) => y[i] - x[i]).slice(0, n), sum = (list, i) => +list.reduce((s, x) => s + x[i], 0).toFixed(2);
  const over = (list, i, ms) => list.filter(x => x[i] > ms).length;
  return JSON.stringify({ now: +(performance.now() - P.t0).toFixed(0), hooked: P.hooked, fold: D.perf.foldStatic(),
    bakes: { n: bakes.length, sumMs: sum(bakes, 1), maxMs: bakes.length ? top(bakes, 1, 1)[0][1] : 0, top: top(bakes, 1, 6), last: bakes.length ? bakes[bakes.length - 1][0] : 0 },
    steps: { n: steps.length, sumMs: sum(steps, 1), top: top(steps, 1, 6), over2: over(steps, 1, 2), over5: over(steps, 1, 5), over10: over(steps, 1, 10) },
    renders: { n: renders.length, top: top(renders, 1, 6), over20: over(renders, 1, 20) }, gaps: P.gaps.filter(g => g[0] >= since).slice(0, 40) }); })()
