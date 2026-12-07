// G1: how fast an island grows under a set of prices. A shoot.mjs step: {file: 'pace.js', args: {visits, levels?, costs?, fresh?}}.
// Runs the page's own simStart (a fresh island visited `visits` times; every visit finds each basket filled once, sends what orders it can, sells the rest, claims goals and
// builds whatever open project it can pay for, lowest level first, cheapest first). levels / costs / fresh, when given, are laid over the page's rules for the run and taken
// off again: levels = the ten point thresholds, costs = {zone: [{coins, wood, cry}, ...]}, fresh = values laid over a new island's first state. Returns the visit at which each
// milestone falls. A visit stands for one return to full baskets (the slowest basket fills in 6 real hours): three or four a day, as the game's brief has it.
(() => { const D = __dao, G = D.rules, A = ARGS || {}, keep = { levels: G.levels.slice(), costs: {} };
  for (const z in G.zones) keep.costs[z] = G.zones[z].tiers.map(t => ({ ...t.cost }));
  if (A.levels) G.levels.splice(0, G.levels.length, ...A.levels);
  if (A.costs) for (const z in A.costs) A.costs[z].forEach((c, i) => { if (G.zones[z] && G.zones[z].tiers[i]) G.zones[z].tiers[i].cost = c; });
  let rows; try { rows = D.simStart(A.visits || 60); } finally { G.levels.splice(0, G.levels.length, ...keep.levels); for (const z in keep.costs) keep.costs[z].forEach((c, i) => { G.zones[z].tiers[i].cost = c; }); }
  const first = f => { const r = rows.find(f); return r ? r.visit : null; }, names = z => G.zones[z].tiers.map(t => t.name), house = names('house');
  const tier1 = Object.keys(G.zones).map(z => G.zones[z].tiers[0].name), seen = new Set(); let allTier1 = null, total = 0; for (const z in G.zones) total += G.zones[z].tiers.length;
  for (const r of rows) { for (const b of r.built) seen.add(b); if (allTier1 === null && tier1.every(n => seen.has(n))) allTier1 = r.visit; }
  const builtBy = v => rows.filter(r => r.visit <= v).reduce((n, r) => n + r.built.length, 0);
  return JSON.stringify({ visits: rows.length, total,
    firstBuild: first(r => r.built.length > 0), house: house.map(n => first(r => r.built.includes(n))), allFirstTiers: allTier1,
    level: [2, 3, 4, 5, 6, 7, 8, 9, 10].map(l => first(r => r.level >= l)), allProjects: first(r => r.projects >= total),
    builtByVisit: { 1: builtBy(1), 2: builtBy(2), 3: builtBy(3), 4: builtBy(4), 7: builtBy(7), 14: builtBy(14), 28: builtBy(28), 56: builtBy(56), 84: builtBy(84) },
    coinsAt: [1, 5, 10, 20, 40, 60, 80].map(v => rows[v - 1] ? rows[v - 1].coins : null),
    perVisit: rows.map(r => r.built.length).join('') ,
    rows: A.rows ? rows : undefined }); })()
