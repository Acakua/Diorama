(() => { const D = window.__dao, GA = D.growArt, want = {"coop": 3, "_tw": [10, 10, 10]}, out = {};
  for (const z in GA.bands) { let mx = 0; for (const b of GA.bands[z]) { mx = Math.max(mx, b.from); if (isFinite(b.to)) mx = Math.max(mx, b.to); }
    const t = (z in want) ? want[z] : (want._all === 'saved' ? undefined : mx); GA.apply(z, t); out[z] = t === undefined ? 'saved' : t; }
  if (want._tw) { D.W.def.tw = want._tw; }
  GA.apply('marks');
  return JSON.stringify(out); })()