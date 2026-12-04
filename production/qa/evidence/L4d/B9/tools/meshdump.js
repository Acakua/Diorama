
(() => { const D = window.__dao, G = D.anim.ground, P = G.g.attributes.position.array, A = G.ix.array, out = { tiles: [], tris: [] };
  for (const T of G.tiles) { const corners = [[T.i0, T.j0], [T.i0, T.j1], [T.i1, T.j1], [T.i1, T.j0]].map(([i, j]) => { const v = G.vi(i, j) * 3; return [+P[v].toFixed(3), +P[v + 2].toFixed(3)]; });
    out.tiles.push({ b: T.b, s: T.s, l: T.l, at: T.at, n: T.idx.length, corners }); }
  // every triangle of the bands 5..9 in sectors 3..6 (a patch at the rim on the near side), as x,z of its corners
  for (const T of G.tiles) { if (T.b < 4 || T.s < 2 || T.s > 5) continue; const I = T.idx;
    for (let t = 0; t < I.length; t += 3) { const tri = []; for (let c = 0; c < 3; c++) { const v = I[t + c] * 3; tri.push(+P[v].toFixed(3), +P[v + 2].toFixed(3)); } tri.push(T.l); out.tris.push(tri); } }
  return JSON.stringify(out); })()
