// what buildHouse still draws by itself (not in a fold): each mesh with its material, size and place in the tree
(() => { const D = window.__dao, cam = D.underCamera, out = []; let scene = null; for (let p = D.anim.houseG; p; p = p.parent) scene = p;
  const shown = o => { for (let p = o; p; p = p.parent) if (p.visible === false) return false; return true; };
  scene.traverse(o => { if (!(o.isMesh || o.isPoints || o.isLine || o.isSprite) || !shown(o)) return; let owner = '', part = '', path = [];
    for (let p = o; p && p !== scene; p = p.parent) { if (!part && p.name) part = p.name; if (!owner && p.userData.owner) owner = p.userData.owner; path.push(p.name || p.type); }
    if (!ARGS.owners.includes(owner)) return; const g = o.geometry, m = o.material, ms = Array.isArray(m) ? m : [m], n = g ? (g.index ? g.index.count : g.attributes.position.count) : 0;
    out.push({ part, path: path.slice(0, 4).join(' < '), type: o.type + (o.isInstancedMesh ? ' x' + o.count : ''), drawn: o.layers.test(cam.layers), tris: Math.floor(Math.min(n, g ? g.drawRange.count : 0) / 3), cast: o.castShadow, recv: o.receiveShadow, order: o.renderOrder,
      hooks: o.onBeforeRender !== Object.getPrototypeOf(o).onBeforeRender, attrs: g ? Object.keys(g.attributes).join(',') : '',
      mats: ms.map(q => ({ id: q.uuid.slice(0, 6), type: q.type.replace('Material', ''), color: q.color ? '#' + q.color.getHexString() : '', map: !!q.map, vc: !!q.vertexColors, tr: q.transparent, op: q.opacity, em: q.emissive ? '#' + q.emissive.getHexString() + '*' + (+q.emissiveIntensity).toFixed(2) : '', rough: q.roughness, metal: q.metalness, side: q.side, vis: q.visible, dw: q.depthWrite, blend: q.blending })) }); });
  return JSON.stringify(out); })()
