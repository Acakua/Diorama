// M1: the draws of one frame, in the order the renderer makes them. A shoot.mjs step: {file: 'draw-list.js', args: {level}}.
// For each draw of the scene pass (the shadow pass is counted apart): the owner (the builder of the thing), the material, its program, triangles, instances,
// and the properties three.js keys its programs on (instanced, skinned, receives shadows, vertex colours, tangents, morphs). A material drawn for objects that
// differ in those makes the renderer look its program up again at every switch: such materials are listed. Reads only.
(() => { const D = __dao, A = ARGS || {}, R = D.dbg.renderer, cam = D.underCamera; if (A.level) D.perf.setQ(A.level);
  D.perf.drive(1e-6); for (let i = 0; i < 14; i++) D.bench(1);
  const orig = R.renderBufferDirect, list = []; let shadow = 0, pass = '';
  R.renderBufferDirect = function (camera, scene, geometry, material, object, group) { const P = R.properties.get(material), prog = P.currentProgram;
    if (camera !== cam) { shadow++; return orig.apply(this, arguments); }
    let owner = '', part = ''; for (let p = object; p; p = p.parent) { if (!part && p.name) part = p.name; if (!owner && p.userData && p.userData.owner) owner = p.userData.owner; }
    const a = geometry.index || geometry.attributes.position, dr = geometry.drawRange, n = a ? Math.max(0, Math.min(a.count - dr.start, dr.count)) : 0, inst = object.isInstancedMesh ? object.count : 1;
    const ret = orig.apply(this, arguments), after = R.properties.get(material).currentProgram;
    list.push({ owner, part: part.slice(0, 26), type: object.type, mat: material.type.replace('Material', ''), mid: material.id, mname: (material.name || '').slice(0, 20), prog: after ? after.id : -1, relinked: prog !== after ? 1 : 0, tris: Math.floor((group ? group.count : n) / 3) * inst, inst,
      tr: material.transparent ? 1 : 0, at: material.alphaTest > 0 ? 1 : 0, key: [object.isInstancedMesh ? 'I' : '', object.isSkinnedMesh ? 'S' : '', object.receiveShadow ? 'R' : '', geometry.attributes.color ? 'C' + geometry.attributes.color.itemSize : '', geometry.attributes.tangent ? 'T' : '', geometry.morphAttributes && geometry.morphAttributes.position ? 'M' : '', object.isBatchedMesh ? 'B' : ''].join(''),
      maps: ['map', 'normalMap', 'bumpMap', 'emissiveMap', 'roughnessMap', 'alphaMap', 'envMap'].filter(k => material[k]).join(','), nU: P.uniformsList ? P.uniformsList.length : 0 });
    return ret; };
  D.bench(1); const calls = D.perf.stats.calls; R.renderBufferDirect = orig; D.perf.drive(0);
  const byMat = new Map(); for (const d of list) { if (!byMat.has(d.mid)) byMat.set(d.mid, new Set()); byMat.get(d.mid).add(d.key + '|' + d.prog); }
  let matSwitch = 0, progSwitch = 0; for (let i = 1; i < list.length; i++) { if (list[i].mid !== list[i - 1].mid) matSwitch++; if (list[i].prog !== list[i - 1].prog) progSwitch++; }
  const lights = []; let sc = cam; while (sc.parent) sc = sc.parent; if (sc === cam) { sc = D.P.root; while (sc.parent) sc = sc.parent; } sc.traverse(o => { if (o.isLight) lights.push([o.type, o.visible ? 1 : 0, +o.intensity.toFixed(2), o.castShadow ? 1 : 0]); });
  let objects = 0, visible = 0, autoUpd = 0; sc.traverse(o => { objects++; if (o.matrixAutoUpdate) autoUpd++; }); sc.traverseVisible(() => { visible++; });
  return JSON.stringify({ level: D.perf.stats.level, calls, sceneDraws: list.length, shadowDraws: shadow, materials: byMat.size, programs: new Set(list.map(d => d.prog)).size, programsCompiled: R.info.programs.length, materialSwitches: matSwitch, programSwitches: progSwitch,
    mixedKeyMaterials: [...byMat].filter(([, s]) => s.size > 1).map(([id, s]) => ({ id, keys: [...s] })), relinked: list.filter(d => d.relinked).length, lights, objects, visible, matrixAutoUpdate: autoUpd, list }); })()
