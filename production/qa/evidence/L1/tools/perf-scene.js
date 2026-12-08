// L1 (M1's perf-scene.js, with the weather as an argument): what a frame costs in one staged scene. A shoot.mjs step: {file: 'perf-scene.js', args: {level, frames, hour, wx, view: [pos, target]}}.
// The page is put at the hour (clear weather), settled, and looked at from the given place; then `frames` frames are drawn by hand, one after the other with no wait for the
// display's refresh (16.7 ms of game time each, the page's own shadow rhythm). GPU time: the page's timer queries, one sum a frame over all its stages. JS time: the page's own
// figure for a frame's logic and draw commands. wall: the time one hand-drawn frame takes to return (JS, without the GPU's work). Medians and 95th percentiles.
// The same script runs on the page before M1, on the control page and on the page after: nothing of M1 is asked for but `lean`, which only waits (after page) until the
// second set of programs is compiled, so that no compile falls into the measure. The GPU is shared with whatever else the machine runs: figures compare within one run only.
(async () => { const D = __dao, A = ARGS || {}, P = D.perf.Perf, sleep = ms => new Promise(r => setTimeout(r, ms));
  const st = a => { const b = a.filter(isFinite).sort((x, y) => x - y); if (!b.length) return null; const q = p => +b[Math.min(b.length - 1, Math.floor(b.length * p))].toFixed(3); return { med: q(.5), p95: q(.95), n: b.length }; };
  if (A.level && D.perf.stats.level !== A.level) { D.perf.setQ(A.level); await sleep(1500); }
  { const was = D.W.wxWant || 'clear'; D.W.wxWant = A.wx || 'clear'; D.setHour(A.hour); D.settle(60); await sleep(was !== D.W.wxWant ? 10000 : 900); D.setHour(A.hour); D.settle(60); }
  if (A.view) D.setView(A.view[0], A.view[1]);
  let leanWait = 0; const L = D.lean; if (L) { const t0 = performance.now(); while (!(L.ready && !L.q.length) && performance.now() - t0 < 45000) await sleep(250); leanWait = Math.round(performance.now() - t0); await sleep(600); }
  if (A.view) D.setView(A.view[0], A.view[1]);
  D.perf.drive(1e-6); for (let i = 0; i < 40; i++) { D.bench(1); if (i % 5 === 4) await sleep(8); }   // warm
  await sleep(60); P.poll(); P.reset(); const wall = [], n = A.frames || 150;
  for (let i = 0; i < n; i++) { const t = performance.now(); D.bench(1); wall.push(performance.now() - t); if (i % 5 === 4) await sleep(8); }
  await sleep(100); D.bench(1); await sleep(50); P.poll(); const s = D.perf.stats;
  const out = { level: s.level, hour: A.hour, size: s.size, calls: s.calls, tris: s.tris, gpu: st(P.frames), js: st(P.cframes), wall: st(wall), leanWait,
    lightsOn: (() => { let c = 0; let sc = D.underCamera; while (sc.parent) sc = sc.parent; sc.traverseVisible(o => { if (o.isPointLight && o.intensity > 0) c++; }); return c; })() };
  D.perf.drive(0); return JSON.stringify(out); })()
