
(async () => { const D = window.__dao, Q0 = D.perf.QUAL.high; const mode = 'on';
  if (mode === 'off' && D.anim.ground) { Q0.lod = 50; Q0.grassFar = 1; }
  D.perf.setQ('high'); D.setHour(12); if (D.anim.ground) D.anim.ground.sig[0] = NaN;
  await new Promise(r => setTimeout(r, 500));
  for (let i = 0; i < 4; i++) { D.bench(10); await new Promise(r => setTimeout(r, 30)); }
  const runs = []; for (let i = 0; i < 11; i++) { runs.push(D.bench(40)); await new Promise(r => setTimeout(r, 30)); }
  runs.sort((a, b) => a.ms - b.ms);
  return JSON.stringify({ ms: runs[5].ms, lo: runs[1].ms, hi: runs[9].ms, calls: runs[5].calls, tris: runs[5].tris }); })()
