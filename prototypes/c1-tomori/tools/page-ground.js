// C1 round 3: what lies under Tomori's feet. For each foot bone: its height above the agent's ground (AG.y), and what a ray
// dropped from above meets first at that spot (height above AG.y, the mesh's name), everything but Tomori herself.
(async () => {
  const THREE = await import('three');
  const D = window.__dao, V = D.V, AG = D.agent;
  let top = D.P.root; while (top.parent) top = top.parent;
  top.updateMatrixWorld(true);
  const under = o => { for (let p = o; p; p = p.parent) if (p === D.P.root) return true; return false; };
  const caster = new THREE.Raycaster(); caster.camera = D.underCamera; // sprites ask for one
  const drop = (x, z) => {
    caster.set(new THREE.Vector3(x, AG.y + 1.2, z), new THREE.Vector3(0, -1, 0)); caster.far = 3;
    const hits = caster.intersectObject(top, true).filter(h => !under(h.object) && h.object.visible && !h.object.isPoints && !h.object.isLine && !h.object.isSprite);
    return hits.slice(0, 4).map(h => ({ dy: +(h.point.y - AG.y).toFixed(3), name: (h.object.name || h.object.userData.owner || h.object.parent?.name || h.object.type).slice(0, 28), inst: h.instanceId }));
  };
  const out = { cur: AG.cur, walking: !!AG.walking, at: [AG.x, AG.y, AG.z].map(v => +v.toFixed(3)), scale: +V.s.toFixed(4), rootScale: +D.P.root.scale.y.toFixed(3) };
  const p = new THREE.Vector3();
  for (const name of ['leftFoot', 'rightFoot', 'leftToes', 'rightToes']) {
    const b = V.raw[name] || V.b[name]; if (!b) continue;
    b.getWorldPosition(p);
    out[name] = { dy: +(p.y - AG.y).toFixed(3), ground: drop(p.x, p.z) };
  }
  out.center = drop(AG.x, AG.z);
  return JSON.stringify(out);
})()
