
(() => { const D = window.__dao, A = D.anim.pathArt; if (!A) return JSON.stringify({ art: false, log: window.__log });
  const scene = D.deep.cards.im.parent; let ribbon = null; scene.traverse(o => { if (o.name === 'path ribbon') ribbon = o; });
  return JSON.stringify({ art: true, lod: A.l, tier: D.anim.pathTier, range: ribbon.geometry.drawRange, tris: ribbon.geometry.index.count / 3, stones: A.stones.map(m => [m.count, m.visible, m.geometry.index.count / 3]), log: window.__log }); })()
