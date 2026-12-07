// D1: Tomori seated at the dock, watched over time: every `every` agent steps (0.05 s each) the page's cloth and boots against the drawn deck (as page-cloth.js counts them),
// and how far the ends of the skirt's chains moved since the sample before (a still cloth moves by the island's bob only: the bob is taken out).
// ARGS: {samples, every}. Needs the page held (page-tomo.js).
(async () => {
  const THREE = await import('three');
  const D = window.__dao, V = D.V, q = ARGS, W = D.world, a = W.N.dbank, b = W.N.dockEnd, dl = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / dl, uz = (b[1] - a[1]) / dl;
  let top = D.P.root; while (top.parent) top = top.parent;
  let island = null; top.traverse(o => { if (o.name === 'path ribbon') island = o.parent; });
  const deckEnd = D.grow.tier('dock') >= 2 ? 1.2375 : .3375, half = .36, p = new THREE.Vector3(), S = V.fit.seat;
  const ends = S.skirt.filter(j => j.child && !S.skirt.some(q => q.bone === j.child)).map(j => j.child), last = ends.map(() => null);   // the end of each chain
  const out = { tier: D.grow.tier('dock'), cur: D.agent.cur, samples: 0, worst: {}, maxMove: 0, moves: [], lap: [], w: [] };
  for (let n = 0; n < q.samples; n++) {
    D.away.seen = Date.now(); D.settle(q.every); top.updateMatrixWorld(true);
    const bob = island.position.y, deckTop = .68 + bob;
    for (const name of ['C1_Skirt', 'C1_Base']) {
      const m = V.fit.part[name]; if (!m || !m.visible) continue; const cnt = m.geometry.attributes.position.count; let inPlank = 0, under = 0, deepest = 0;
      for (let i = 0; i < cnt; i++) { m.getVertexPosition(i, p); p.applyMatrix4(m.matrixWorld);
        const s = (p.x - b[0]) * ux + (p.z - b[1]) * uz, v = Math.abs((p.x - b[0]) * uz - (p.z - b[1]) * ux), d = deckTop - p.y;
        if (s < deckEnd && s > -dl - .2 && v < half) { if (d > .004 && d <= .04) inPlank++; else if (d > .04) under++; if (d > deepest) deepest = d; } }
      const w = out.worst[name] = out.worst[name] || { inPlank: 0, under: 0, deepest: 0 }; w.inPlank = Math.max(w.inPlank, inPlank); w.under = Math.max(w.under, under); w.deepest = +Math.max(w.deepest, deepest).toFixed(4);
    }
    let mv = 0; ends.forEach((e, i) => { e.getWorldPosition(p); p.y -= bob; if (last[i]) mv = Math.max(mv, p.distanceTo(last[i])); last[i] = p.clone(); });
    out.moves.push(+mv.toFixed(4)); out.maxMove = Math.max(out.maxMove, mv); out.samples++; if (S.lap !== undefined) out.lap.push(+S.lap.toFixed(2)); out.w.push(+S.w.toFixed(2));
  }
  out.maxMove = +out.maxMove.toFixed(4); out.ends = ends.length; out.cur2 = D.agent.cur; out.lap = [...new Set(out.lap)]; out.w = [...new Set(out.w)];
  return JSON.stringify(out);
})()
