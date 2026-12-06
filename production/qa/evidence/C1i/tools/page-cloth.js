// C1i: where Tomori's skirt is against the dock she sits on, from the drawn (skinned) vertices of the copy that is shown.
// The deck as drawn (measured with page-deck.js): its top at 0.68 over the island's origin, 0.72 wide, to 0.3375 past N.dockEnd at dock tier 1 and to 1.2375 from tier 2.
// Counts the vertices of the visible skirt that are inside the deck's outline and below its top: "in" the plank's thickness, or "under" it.
// ARGS: {tag}. A vertex in front of the deck's end or beside it is not counted: there the cloth may hang.
(async () => {
  const THREE = await import('three');
  const D = window.__dao, V = D.V, q = ARGS, W = D.world, a = W.N.dbank, b = W.N.dockEnd, dl = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / dl, uz = (b[1] - a[1]) / dl;
  let top = D.P.root; while (top.parent) top = top.parent;
  let island = null; top.traverse(o => { if (o.name === 'path ribbon') island = o.parent; });
  const bob = island ? island.position.y : 0, deckTop = .68 + bob, deckEnd = D.grow.tier('dock') >= 2 ? 1.2375 : .3375, half = .36,   // the drawn planks' top is 0.68 (page-deck.js); the agent's floor there is 0.70
    out = { tag: q.tag, cur: D.agent.cur, tier: D.grow.tier('dock'), bob: +bob.toFixed(3), parts: {} };
  top.updateMatrixWorld(true);
  const p = new THREE.Vector3();
  for (const name of ['C1_Skirt', 'C1_Skirt_L1', 'C1_Base', 'C1_Base_L1']) {
    const m = V.fit && V.fit.part[name]; if (!m || !m.visible) continue;
    const n = m.geometry.attributes.position.count, r = { verts: n, inPlank: 0, under: 0, deepest: 0, over: 0, lowest: 9 };
    for (let i = 0; i < n; i++) {
      m.getVertexPosition(i, p); p.applyMatrix4(m.matrixWorld);
      const s = (p.x - b[0]) * ux + (p.z - b[1]) * uz, v = Math.abs((p.x - b[0]) * uz - (p.z - b[1]) * ux), d = deckTop - p.y;
      if (p.y < r.lowest) r.lowest = p.y;
      if (s < deckEnd && s > -dl - .2 && v < half) { if (d > .004 && d <= .04) r.inPlank++; else if (d > .04) r.under++; else r.over++; if (d > r.deepest) r.deepest = d; }
    }
    r.deepest = +r.deepest.toFixed(3); r.lowest = +(r.lowest - deckTop).toFixed(3); out.parts[name] = r;
  }
  const knee = new THREE.Vector3(), hip = new THREE.Vector3();
  V.vrm.humanoid.getNormalizedBoneNode('leftLowerLeg').getWorldPosition(knee); V.vrm.humanoid.getNormalizedBoneNode('leftUpperLeg').getWorldPosition(hip);
  out.kneeAlongDeck = +(((knee.x - b[0]) * ux + (knee.z - b[1]) * uz)).toFixed(3); out.hipAlongDeck = +(((hip.x - b[0]) * ux + (hip.z - b[1]) * uz)).toFixed(3);
  out.thighAxisOverDeck = +(hip.y - deckTop).toFixed(3); out.kneeOverDeck = +(knee.y - deckTop).toFixed(3);
  return JSON.stringify(out);
})()
