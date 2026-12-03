(() => {
  const D = window.__dao, C = D.crit, C2 = D.crit2, GA = D.growArt;
  return JSON.stringify({
    bands: Object.fromEntries(Object.entries(GA.bands).map(([z, list]) => [z, list.map(b => [b.from, isFinite(b.to) ? b.to : 'inf'])]).filter(([z]) => ['pals', 'coop', 'dock', 'garden'].includes(z))),
    zones: Object.keys(GA.bands), hooks: Object.keys(GA.hooks),
    flags: { bird: C2.birdOn, morpho: C.morphoOn, sal: C.salOn, sheep: C2.sheepOn, moss: C.mossOn, owl: C.owlOn, moth: C2.mothOn, dragon: C2.dragonOn },
    koiVisible: C.koi.map(k => k.g.visible), tiers: Object.fromEntries(Object.keys(GA.hooks).map(z => [z, D.grow.tier(z)]))
  });
})()