
(async () => { const D = window.__dao, A = D.anim, Q0 = D.perf.QUAL.high, out = {};
  const bench = async () => { for (let i = 0; i < 3; i++) { D.bench(10); await new Promise(r => setTimeout(r, 30)); }
    const runs = []; for (let i = 0; i < 7; i++) { runs.push(D.bench(40)); await new Promise(r => setTimeout(r, 30)); } runs.sort((a, b) => a.ms - b.ms); return [runs[3].ms, runs[3].calls, runs[3].tris]; };
  const apply = (lod, far) => { Q0.lod = lod; Q0.grassFar = far; D.perf.setQ('high'); A.ground.sig[0] = NaN; };
  const cases = { 'as shipped': [1, .93], 'ground all fine': [50, .93], 'grass not thinned': [1, 1], 'both off (old load)': [50, 1] };
  for (let round = 0; round < 3; round++) for (const name in cases) { apply(...cases[name]); await new Promise(r => setTimeout(r, 300)); (out[name] = out[name] || []).push(await bench()); }
  apply(1, .93);
  return JSON.stringify(out); })()
