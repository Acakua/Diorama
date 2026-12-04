
(() => {
  const D = window.__dao; let pts = null;
  D.crit.koi[0].g.parent.parent.traverse(o => { if (o.isPoints && o.userData.owner === 'buildMagic') pts = o; });
  if (!pts) return JSON.stringify({ none: true });
  const g = pts.geometry, names = Object.keys(g.attributes), out = { names };
  let err = null; try { D.anim.wheelSplash(0.5); } catch (e) { err = String(e); }
  out.err = err;
  const pos = g.attributes.position.array, live = [];
  for (const k of names) { const a = g.attributes[k]; out[k] = [a.itemSize, a.count]; }
  return JSON.stringify(out);
})()
