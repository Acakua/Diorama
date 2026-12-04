
(() => { const D = window.__dao, L = D.anim.softLod, out = { n: L.length, innerVisible: null, rows: [] };
  let scene = null; for (let p = D.anim.houseG; p; p = p.parent) scene = p;
  for (const s of L) { let vis = true, inner = false; for (let p = s.o; p; p = p.parent) { if (!p.visible) vis = false; if (p.name === 'inner') inner = true; }
    out.rows.push([s.o.name, s.o.parent.name, s.g.map(g => g.index.count / 3).join('/'), s.g.indexOf(s.o.geometry), vis ? 'shown' : 'hidden', inner ? 'inner' : 'OUTSIDE', s.o.castShadow ? 'cast' : 'nocast']); }
  return JSON.stringify(out); })()
