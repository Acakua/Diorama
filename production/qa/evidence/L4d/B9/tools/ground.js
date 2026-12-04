
(() => { const G = window.__dao.anim.ground, n = [0, 0, 0];
  for (const T of G.tiles) n[T.l]++;
  return JSON.stringify({ tris: G.tris, full: G.full, fills: G.fills, levels: n, seen: G.tiles.filter(T => T.seen).length }); })()
