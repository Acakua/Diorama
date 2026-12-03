(() => {
  const D = window.__dao, GA = D.growArt, W = D.W;
  W.grow.pal = 10;
  let top = 0;
  for (const b of GA.bands.house) { top = Math.max(top, b.from); if (isFinite(b.to)) top = Math.max(top, b.to); }
  W.grow.t.house = top;
  GA.apply('house');
  GA.apply('pals');
  return JSON.stringify({ house: D.grow.tier('house'), pal: W.grow.pal, owl: D.crit.owlOn, moss: D.crit.mossOn });
})()