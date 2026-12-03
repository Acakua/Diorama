
(() => { const GA = window.__dao.growArt, mode = 'max', out = {};
  for (const z in GA.bands) { let mx = 0; for (const b of GA.bands[z]) { mx = Math.max(mx, b.from); if (isFinite(b.to)) mx = Math.max(mx, b.to); }
    if (mode === 'max') { GA.apply(z, mx); out[z] = mx; } else { GA.apply(z); out[z] = 'saved'; } }
  if (mode !== 'max') GA.applyAll();
  return JSON.stringify(out); })()
;(()=>{window.__dao.growArt.apply('meadow',3);return 1})()