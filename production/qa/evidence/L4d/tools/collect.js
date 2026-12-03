
(() => {
  const D = window.__dao, scene = D.deep.cards.im.parent, cam = D.underCamera;
  const trisOf = o => { const g = o.geometry; if (!g) return 0; if (o.isSprite) return 2; const a = g.index || g.attributes.position; if (!a) return 0;
    const n = Math.max(0, Math.min(a.count - g.drawRange.start, g.drawRange.count)); return (o.isPoints ? n : Math.floor(n / 3)) * (o.isInstancedMesh ? o.count : 1); };
  const rows = []; const box = new (scene.position.constructor)();
  scene.updateMatrixWorld(true);
  scene.traverse(o => {
    if (!(o.isMesh || o.isPoints || o.isLine || o.isSprite)) return;
    let vis = true, chain = [], names = [];
    for (let p = o; p && p !== scene; p = p.parent) { if (!p.visible) vis = false; chain.push(p.userData.src || null); if (p.name) names.push(p.name); }
    const ms = Array.isArray(o.material) ? o.material : [o.material];
    const m = ms[0] || {};
    o.getWorldPosition(box);
    let c = null; if (o.geometry) { if (!o.geometry.boundingSphere) o.geometry.computeBoundingSphere(); const bs = o.geometry.boundingSphere; if (bs) { const v = bs.center.clone().applyMatrix4(o.matrixWorld); c = [+v.x.toFixed(2), +v.y.toFixed(2), +v.z.toFixed(2), +bs.radius.toFixed(2)]; } }
    rows.push({ t: o.type, v: vis ? 1 : 0, tris: trisOf(o), inst: o.isInstancedMesh ? o.count : 0, mat: ms.map(x => x ? x.type : '?').join('+'), mu: m.uuid ? m.uuid.slice(0, 6) : '',
      map: m.map ? 1 : 0, tr: m.transparent ? 1 : 0, at: m.alphaTest ? 1 : 0, vc: m.vertexColors ? 1 : 0, cast: o.castShadow ? 1 : 0, recv: o.receiveShadow ? 1 : 0, fc: o.frustumCulled ? 1 : 0, ro: o.renderOrder,
      layer: o.layers.mask, chain, names, c, geo: o.geometry ? o.geometry.type : '', owner: (() => { for (let p = o; p && p !== scene; p = p.parent) if (p.userData.owner) return p.userData.owner; return ''; })(), parts: o.userData.parts || null, col: m.color ? m.color.getHexString() : '', em: m.emissive ? m.emissive.getHexString() : '', rough: m.roughness, tex: [m.map && 'map', m.bumpMap && 'bump', m.normalMap && 'normal', m.alphaMap && 'alpha', m.emissiveMap && 'emissive'].filter(Boolean).join('+') });
  });
  return JSON.stringify({ level: D.perf.stats.level, n: rows.length, rows });
})()
