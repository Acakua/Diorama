// close views of the house's small pieces. ARGS.what: 'vane' (the cat vane on the ridge) or 'ember' (the hearth, with the roof lifted when ARGS.roof); ARGS.turn: degrees round it; ARGS.d: distance; ARGS.h: hour
(() => { const D = window.__dao, a = ARGS, V3 = D.underCamera.position.constructor, p = new V3(); let o = null;
  if (a.what === 'ember') o = D.anim.ember; else D.anim.houseG.traverse(q => { if (q.isMesh && q.geometry.type === 'ExtrudeGeometry' && q.material && q.material.metalness === .6) o = q; });
  if (a.h !== undefined) D.setHour(a.h); D.toggleRoof(!!a.roof); D.settle(5); o.updateWorldMatrix(true, false); o.getWorldPosition(p);
  const an = (a.turn || 0) * Math.PI / 180, d = a.d || 4; D.setView([p.x + Math.cos(an) * d, p.y + (a.up === undefined ? 1.5 : a.up), p.z + Math.sin(an) * d], [p.x, Math.min(p.y, 8), p.z]);
  return JSON.stringify({ at: [p.x, p.y, p.z].map(v => +v.toFixed(2)), parent: o.parent.name, recv: o.receiveShadow, cast: o.castShadow, drawnAlone: o.layers.mask !== 0 }); })()
