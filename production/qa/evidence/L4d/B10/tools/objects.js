
// every object the scene pass draws now: owner, part, own name, type, material(s), triangles, shadow flag
(() => { const D = window.__dao, cam = D.underCamera; let scene = null; for (let p = D.anim.houseG; p; p = p.parent) scene = p;
  scene.updateMatrixWorld();
  const THREEF = cam.constructor; const rows = [];
  const fr = D.dbg.frustum ? D.dbg.frustum() : null;
  scene.traverseVisible(o => { if (!(o.isMesh || o.isPoints || o.isLine || o.isSprite) || !o.layers.test(cam.layers)) return;
    const g = o.geometry, a = g && (g.index || g.attributes.position), dr = g && (o.userData.drawRange ? o.userData.drawRange() : g.drawRange), n = a ? Math.max(0, Math.min(a.count - dr.start, dr.count)) : 0, inst = o.isInstancedMesh ? o.count : 1; if (!inst || !n && !o.isSprite) return;
    const ms = (Array.isArray(o.material) ? o.material : [o.material]).filter(m => m && m.visible); if (!ms.length) return;
    let owner = '', part = '', chain = []; for (let p = o; p && p !== scene; p = p.parent) { chain.push(p.name || p.type[0]); if (!part && p.name) part = p.name; if (!owner && p.userData.owner) owner = p.userData.owner; }
    rows.push([owner, part, o.type.replace('Instanced', 'I'), ms.map(m => m.type.replace('Material', '').replace('Mesh', '') + (m.name ? ':' + m.name : '') + (m.color ? '#' + m.color.getHexString() : '') + (m.map ? 'T' : '') + (m.vertexColors ? 'V' : '') + (m.transparent ? 't' : '') + (m.side === 1 ? 'B' : m.side === 2 ? 'D' : '')).join('+'), o.isSprite ? 2 : Math.floor(n / 3) * inst, o.castShadow ? 1 : 0, o.frustumCulled ? 1 : 0, chain.slice(0, 5).join('<'), o.renderOrder, o.id]); });
  return JSON.stringify(rows); })()
