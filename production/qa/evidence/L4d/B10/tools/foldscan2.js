
// static fold candidates without the frozen test: sample every chain's local transforms twice, half a second apart
(async () => { const D = window.__dao, cam = D.underCamera; let scene = null; for (let p = D.anim.houseG; p; p = p.parent) scene = p;
  let island = D.anim.houseG; while (island.parent !== scene) island = island.parent;
  const snap = o => { const s = []; for (let p = o; p && p !== island; p = p.parent) s.push(...p.position.toArray(), ...p.quaternion.toArray(), ...p.scale.toArray()); return s; };
  const list = []; island.traverse(o => { if (o.isMesh && !o.isInstancedMesh && !o.isSkinnedMesh) list.push([o, snap(o), o.geometry.attributes.position.version]); });
  await new Promise(r => setTimeout(r, 700));
  const by = new Map(), reject = { moving: 0, multi: 0, inner: 0, order: 0, volatile: 0 }, solo = [];
  for (const [o, s0, v0] of list) { const s1 = snap(o);
    let vis = true, inner = false; for (let p = o; p && p !== island; p = p.parent) { if (!p.visible) vis = false; if (p.name === 'inner') inner = true; }
    let owner = '', part = ''; for (let p = o; p && p !== scene; p = p.parent) { if (!part && p.name) part = p.name; if (!owner && p.userData.owner) owner = p.userData.owner; }
    const tag = owner + '/' + part;
    if (inner) { reject.inner++; continue; }
    if (Array.isArray(o.material)) { reject.multi++; if (vis) solo.push('multi ' + tag); continue; }
    if (s0.some((v, i) => Math.abs(v - s1[i]) > 1e-7)) { reject.moving++; if (vis) solo.push('moving ' + tag); continue; }
    if (o.geometry.attributes.position.version !== v0) { reject.volatile++; if (vis) solo.push('volatile ' + tag); continue; }
    if (o.renderOrder) { reject.order++; if (vis) solo.push('order ' + tag); continue; }
    const m = o.material, hooks = o.hasOwnProperty('onBeforeRender') || o.hasOwnProperty('onBeforeShadow') || o.hasOwnProperty('onAfterRender') ? 1 : 0;
    const k = m.uuid + '|' + (o.receiveShadow ? 1 : 0) + '|' + Object.keys(o.geometry.attributes).sort().join(',');
    if (!by.has(k)) by.set(k, { mat: m.type.replace('Material', '').replace('Mesh', '') + '#' + (m.color ? m.color.getHexString() : '') + (m.map ? 'T' : '') + (m.vertexColors ? 'V' : '') + (m.transparent ? 't' : '') + (m.side === 2 ? 'D' : '') + ' r' + m.roughness, attrs: Object.keys(o.geometry.attributes).sort().join(','), recv: o.receiveShadow, n: 0, vis: 0, hooks: 0, verts: 0, visVerts: 0, who: {} });
    const e = by.get(k); e.n++; e.hooks += hooks; e.verts += o.geometry.attributes.position.count; if (vis) { e.vis++; e.visVerts += o.geometry.attributes.position.count; e.who[tag + (o.castShadow ? ' c' : '') + (o.frustumCulled ? '' : ' nf')] = (e.who[tag] || 0) + 1; } }
  return JSON.stringify({ total: list.length, reject, solo, buckets: [...by.values()].sort((a, b) => b.vis - a.vis) }); })()
