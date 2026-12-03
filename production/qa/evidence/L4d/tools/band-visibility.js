
(() => { const D = window.__dao, out = []; for (const B of D.anim.leaves.all) if (B.v !== undefined) { let visible = true; for (let p = B.inst; p; p = p.parent) if (!p.visible) visible = false; out.push({ v: B.v, count: B.inst.count, visible, cast: B.inst.castShadow }); }
  return JSON.stringify({ bandCrowns: out, cards: D.anim.leafShell.count }); })()
