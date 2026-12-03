
(() => { const D = window.__dao, L = D.anim.leaves, out = [];
  for (const A of L.all) { const g = A.inst.geometry, n = g.index ? g.index.count / 3 : g.attributes.position.count / 3;
    out.push({ count: A.inst.count, trisGeo: n, drawRange: [g.drawRange.start, g.drawRange.count], card: !!A.card, hasLeafCard: !!g.attributes.leafCard, pines: Array.from(A.k).filter(k => k === 1).length, cast: A.inst.castShadow }); }
  return JSON.stringify(out); })()
