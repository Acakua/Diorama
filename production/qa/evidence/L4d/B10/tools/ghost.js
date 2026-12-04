
// drawn but showing nothing: see-through materials at (almost) zero opacity, instanced meshes of count 0, empty ranges
(() => { const D = window.__dao, cam = D.underCamera; let scene = null; for (let p = D.anim.houseG; p; p = p.parent) scene = p; const rows = [];
  scene.traverseVisible(o => { if (!(o.isMesh || o.isPoints || o.isLine || o.isSprite) || !o.layers.test(cam.layers)) return;
    const ms = (Array.isArray(o.material) ? o.material : [o.material]).filter(m => m && m.visible); let owner = '', part = ''; for (let p = o; p && p !== scene; p = p.parent) { if (!part && p.name) part = p.name; if (!owner && p.userData.owner) owner = p.userData.owner; }
    const g = o.geometry, a = g && (g.index || g.attributes.position), dr = g && g.drawRange, n = a ? Math.max(0, Math.min(a.count - dr.start, dr.count)) : 0;
    const why = []; if (ms.some(m => m.transparent && m.opacity <= .01)) why.push('opacity ' + ms.map(m => m.opacity).join('/')); if (o.isInstancedMesh && !o.count) why.push('count 0'); if (!o.isSprite && !n) why.push('empty range');
    if (ms.some(m => m.uniforms && m.uniforms.uA && m.uniforms.uA.value <= .001)) why.push('uA 0'); if (ms.some(m => m.uniforms && m.uniforms.uK && m.uniforms.uK.value <= .001)) why.push('uK 0');
    if (why.length) rows.push([owner, part, o.type, ms.map(m => m.type).join('+'), why.join('; '), o.isInstancedMesh ? o.count : '']); });
  return JSON.stringify(rows); })()
