
(() => {
  const D = window.__dao, scene = D.deep.cards ? D.deep.cards.im.parent : D.V.group.parent;
  const trisOf = o => { const g = o.geometry; if (!g) return 0; const a = g.index || g.attributes.position; if (!a) return 0;
    const n = Math.max(0, Math.min(a.count - g.drawRange.start, g.drawRange.count)); return Math.floor(n / 3) * (o.isInstancedMesh ? o.count : 1); };
  const sum = o => { let meshes = 0, tris = 0, vis = 0, vtris = 0; o.traverse(c => { if (c.isMesh || c.isPoints || c.isLine || c.isSprite) { meshes++; tris += trisOf(c); } });
    o.traverseVisible(c => { if (c.isMesh || c.isPoints || c.isLine || c.isSprite) { vis++; vtris += trisOf(c); } }); return { meshes, tris, vis, vtris }; };
  const row = (o, depth) => { const s = sum(o); return { d: depth, type: o.type, name: o.name || '', vis: o.visible, kids: o.children.length, ...s,
    mat: o.material ? (Array.isArray(o.material) ? o.material.map(m => m.type).join('+') : o.material.type) : '', pos: o.position.toArray().map(v => +v.toFixed(1)) }; };
  const out = [];
  const walk = (o, depth, maxDepth) => { for (const c of o.children) { const r = row(c, depth); out.push(r); if (depth < maxDepth && c.children.length && r.meshes > 1) walk(c, depth + 1, maxDepth); } };
  walk(scene, 0, 1);
  return JSON.stringify({ sceneKids: scene.children.length, rows: out });
})()
