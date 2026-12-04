
(() => { const D = window.__dao, C = D.crit2, o = C.mound, T = D.anim.propArt.v.constructor, v = new T(); const out = { has: !!o };
  if (o) { o.getWorldPosition(v); let vis = true; for (let p = o; p; p = p.parent) if (!p.visible) vis = false; out.vis = vis; out.world = v.toArray().map(x => +x.toFixed(3)); out.count = o.count; out.m0 = Array.from(o.instanceMatrix.array.slice(0, 16)).map(x => +x.toFixed(3)); o.geometry.computeBoundingBox(); out.box = [o.geometry.boundingBox.min.toArray(), o.geometry.boundingBox.max.toArray()].map(a => a.map(x => +x.toFixed(3))); }
  const m = C.mand[0]; m.m.getWorldPosition(v); out.mand = v.toArray().map(x => +x.toFixed(3)); out.local = [m.x, m.y, m.z, m.m.position.toArray()];
  out.gardenY = D.place.garden.g.position.toArray().map(x => +x.toFixed(3)); out.gScale = D.place.garden.g.scale.toArray();
  out.moths = C.moths.items.map(q => [q.x, q.y, q.z].map(x => +x.toFixed(2)));
  out.moss = D.crit.moss.map(q => { q.g.getWorldPosition(v); return v.toArray().map(x => +x.toFixed(2)); });
  return JSON.stringify(out); })()
