
(() => { const D = window.__dao, A = D.anim.pathArt; if (!A) return JSON.stringify({ art: false, log: window.__log });
  const scene = D.deep.cards.im.parent, found = {}; scene.traverse(o => { if (o.name && o.name.startsWith('path ')) found[o.name] = [o.geometry.index.count / 3, o.geometry.drawRange.count === Infinity ? 'all' : o.geometry.drawRange.count / 3, o.visible, o.count || 0]; });
  return JSON.stringify({ art: true, lod: A.l, tier: D.anim.pathTier, found, log: window.__log }); })()
