
// zoom out along the opening direction from 20 to 90 units and back in half-unit steps; at each step, how many props, small structures (and the house) changed their level of detail
(async () => { const D = window.__dao, level = ARGS; D.perf.setQ(level); D.anchor = false; D.perf.drive(1e-6); const h = [-.62, .56, .69], hl = Math.hypot(...h);
  const arts = [...D.anim.propArt.all.map(a => ['prop ' + a.k, a]), ...D.anim.smallArt.all.map(a => ['small ' + a.k, a])], state = () => arts.map(([, a]) => a.l).concat([D.anim.houseArt.l]);
  const run = dists => { const rows = []; let prev = null; for (const d of dists) { D.setView(h.map(v => v / hl * d + (v === h[1] ? 1 : 0)), [0, 1, 0]); D.bench(1); const s = state(); if (prev) { const ch = []; s.forEach((v, i) => { if (v !== prev[i]) ch.push((i < arts.length ? arts[i][0] : 'house') + ':' + prev[i] + '>' + v); }); if (ch.length) rows.push([d, ch.length, ch.join(' ')]); } prev = s; } return rows; };
  const out = [], inn = []; for (let d = 20; d <= 90; d += .5) out.push(d); for (let d = 90; d >= 20; d -= .5) inn.push(d);
  const r = { level, out: run(out), in: run(inn) }; D.perf.drive(0); D.setView(h.map(v => v / hl * 57), [0, 1, 0]); return JSON.stringify(r); })()
