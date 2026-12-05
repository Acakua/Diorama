// C1 round 3: how far each of Tomori's four sole points (ankle and toe joints, less their rest heights) is above what is drawn under it.
// A negative gap is a sole under the ground. ARGS: {tag} for the pose as it is, or {walk: n} to measure n agent steps of 0.05 s in a row.
(async () => {
  const THREE = await import('three');
  const D = window.__dao, V = D.V, AG = D.agent, q = ARGS;
  let top = D.P.root; while (top.parent) top = top.parent;
  let island = null; top.traverse(o => { if (o.name === 'path ribbon') island = o.parent; });
  const under = o => { for (let p = o; p; p = p.parent) if (p === D.P.root) return true; return false; };
  const caster = new THREE.Raycaster(); caster.camera = D.underCamera;
  const drawn = (x, y, z) => { // the first thing drawn below a point a little above the sole, that faces up
    caster.set(new THREE.Vector3(x, y + 0.3, z), new THREE.Vector3(0, -1, 0)); caster.far = 0.8;
    const hits = caster.intersectObject(island, true).filter(h => !under(h.object) && h.object.isMesh && (h.object.visible || /stones/.test(h.object.name)) && h.face && (h.object.isInstancedMesh || h.face.normal.y > 0.3) && !/flowers/.test(h.object.name)); // an instanced stone's face normal is in its own space: every hit from above counts
    return hits.length ? [hits[0].point.y, (hits[0].object.name || hits[0].object.userData.owner || 'mesh').slice(0, 14)] : [NaN, 'none'];
  };
  const rest = ['leftFoot', 'leftToes', 'rightFoot', 'rightToes'].map(n => [V.vrm.humanoid.getNormalizedBoneNode(n), (n.endsWith('Foot') ? 0.116 : 0.055) * V.s * D.world.HS]); // rest heights of the joints in the source model, metres
  const names = ['Lankle', 'Ltoe', 'Rankle', 'Rtoe'], p = new THREE.Vector3(), rows = [];
  const measure = tag => {
    top.updateMatrixWorld(true);
    const row = { tag, cur: AG.cur, walking: !!AG.walking, bob: +island.position.y.toFixed(3), rootOverAgent: +(D.P.root.position.y - AG.y).toFixed(3) };
    let low = 9;
    rest.forEach(([b, h], i) => { b.getWorldPosition(p); const sole = p.y - h, [s, what] = drawn(p.x, sole, p.z), gap = +(sole - s).toFixed(3); row[names[i]] = [gap, what]; if (gap < low) low = gap; });
    row.lowest = low; rows.push(row);
  };
  if (q.walk) for (let i = 0; i < q.walk; i++) { D.perf.drive(0); D.settle(1); measure('step ' + i); }
  else measure(q.tag || 'now');
  D.perf.drive(1e-6);
  return JSON.stringify(rows);
})()
