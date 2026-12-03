
(() => { const D = window.__dao, A = D.anim.houseArt; if (!A) return JSON.stringify({ art: false, log: window.__log });
  return JSON.stringify({ art: true, lod: A.l, tier: D.anim.houseTier, ranges: A.lods.map(q => [q.body.geometry.drawRange, q.roof.geometry.drawRange]), log: window.__log }); })()
