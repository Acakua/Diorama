// C1 round 3: through the day, what is drawn under each of Tomori's feet (height above the agent's ground, the island's bob taken out).
// ARGS: the hours to visit.
(async () => {
  const THREE = await import('three');
  const D = window.__dao, V = D.V, AG = D.agent, W = D.world;
  let top = D.P.root; while (top.parent) top = top.parent;
  let island = null; top.traverse(o => { if (o.name === 'path ribbon') island = o.parent; });
  const under = o => { for (let p = o; p; p = p.parent) if (p === D.P.root) return true; return false; };
  const caster = new THREE.Raycaster(); caster.camera = D.underCamera;
  const drop = (x, z) => {
    caster.set(new THREE.Vector3(x, AG.y + island.position.y + 0.25, z), new THREE.Vector3(0, -1, 0)); caster.far = 0.6;
    const hits = caster.intersectObject(top, true).filter(h => !under(h.object) && h.object.visible && h.object.isMesh && h.face && h.face.normal.y > 0.3);
    return hits.slice(0, 3).map(h => [+(h.point.y - island.position.y - AG.y).toFixed(3), (h.object.name || h.object.userData.owner || h.object.type).slice(0, 22)]);
  };
  const rows = [], p = new THREE.Vector3();
  for (const hour of ARGS) {
    D.perf.drive(0); D.setHour(hour); D.settle(50); top.updateMatrixWorld(true);
    const row = { hour, cur: AG.cur, walking: !!AG.walking, inside: !!AG.inside, at: [AG.x, AG.z].map(v => +v.toFixed(2)), overHAt: +(AG.y - W.hAt(AG.x, AG.z)).toFixed(3), hip: +(V.b.hips.position.y * V.s).toFixed(3) };
    for (const name of ['leftFoot', 'rightFoot']) { (V.raw[name] || V.b[name]).getWorldPosition(p); row[name] = { ankle: +(p.y - AG.y).toFixed(3), under: drop(p.x, p.z) }; }
    rows.push(row);
  }
  return JSON.stringify({ bob: +island.position.y.toFixed(3), rows });
})()
