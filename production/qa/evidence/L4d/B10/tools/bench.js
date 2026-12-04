
// median of seven bench(40) at the low and the high level (ms a frame, with the shadow map redrawn every frame)
(async () => { const D = window.__dao, out = {};
  for (const level of ['low', 'high']) { D.perf.setQ(level); D.setHour(12);
    for (let i = 0; i < 4; i++) { D.bench(10); await new Promise(r => setTimeout(r, 40)); }
    const runs = []; for (let i = 0; i < 7; i++) { runs.push(D.bench(40)); await new Promise(r => setTimeout(r, 40)); }
    runs.sort((a, b) => a.ms - b.ms); out[level] = { ms: runs[3].ms, min: runs[0].ms, max: runs[6].ms, calls: runs[3].calls, tris: runs[3].tris }; }
  D.perf.setQ('low'); return JSON.stringify(out); })()
