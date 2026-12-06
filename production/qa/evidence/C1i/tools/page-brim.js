// C1i: do Tomori's forearms and hands pass through the brim of her hat? The brim's rim is taken from the drawn (skinned) hat: the outer vertices, a plane through
// them and their mean radius. For each arm the line elbow - wrist - fingertip is followed; where it crosses the rim's plane, the crossing's distance from the hat's
// axis is compared with the rim's radius: inside = through the brim. ARGS: {tag}
(async () => {
  const THREE = await import('three');
  const D = window.__dao, V = D.V, h = V.vrm.humanoid, hat = V.fit.part.C1_Hat_L1 && V.fit.part.C1_Hat_L1.visible ? V.fit.part.C1_Hat_L1 : V.fit.part.C1_Hat, P = [], p = new THREE.Vector3();
  let top = D.P.root; while (top.parent) top = top.parent; top.updateMatrixWorld(true);
  const head = h.getNormalizedBoneNode('head'), inv = head.matrixWorld.clone().invert(), n0 = hat.geometry.attributes.position.count;
  for (let i = 0; i < n0; i++) { hat.getVertexPosition(i, p); p.applyMatrix4(hat.matrixWorld); P.push(p.clone()); }
  // the rim: the vertices farthest from the head's own up axis
  const hp = new THREE.Vector3().setFromMatrixPosition(head.matrixWorld), up = new THREE.Vector3(0, 1, 0).transformDirection(head.matrixWorld);
  const rad = P.map(q => { const d = q.clone().sub(hp); return d.sub(up.clone().multiplyScalar(d.dot(up))).length(); }), rmax = Math.max(...rad), rim = P.filter((q, i) => rad[i] > rmax * .9);
  const c = rim.reduce((a, q) => a.add(q), new THREE.Vector3()).multiplyScalar(1 / rim.length);
  // plane through the rim: the normal is the direction of least spread (power iteration on the inverse is overkill; three small sweeps of a 3x3 Jacobi do)
  const C = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]; for (const q of rim) { const d = [q.x - c.x, q.y - c.y, q.z - c.z]; for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) C[i][j] += d[i] * d[j]; }
  let n = up.clone(); for (let it = 0; it < 60; it++) { const v = [n.x, n.y, n.z], w = [0, 0, 0]; for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) w[i] += C[i][j] * v[j]; const tr = C[0][0] + C[1][1] + C[2][2]; n.set(tr * v[0] - w[0], tr * v[1] - w[1], tr * v[2] - w[2]).normalize(); }
  if (n.dot(up) < 0) n.negate();
  const R = rim.reduce((a, q) => { const d = q.clone().sub(c); return a + d.sub(n.clone().multiplyScalar(d.dot(n))).length(); }, 0) / rim.length;
  const out = { tag: ARGS.tag, cur: D.agent.cur, startle: +(D.agent.startle || 0).toFixed(2), rimRadius: +R.toFixed(3), rimVerts: rim.length, arms: {} };
  for (const side of ['left', 'right']) {
    const e = new THREE.Vector3(), w = new THREE.Vector3(), f = new THREE.Vector3();
    h.getNormalizedBoneNode(side + 'LowerArm').getWorldPosition(e); h.getNormalizedBoneNode(side + 'Hand').getWorldPosition(w);
    const tipB = h.getNormalizedBoneNode(side + 'MiddleDistal') || h.getNormalizedBoneNode(side + 'MiddleProximal'); tipB.getWorldPosition(f); f.add(f.clone().sub(w).normalize().multiplyScalar(.02));
    const H = q => q.clone().sub(c).dot(n), Rd = q => { const d = q.clone().sub(c); return d.sub(n.clone().multiplyScalar(d.dot(n))).length(); };
    const a = { wristOverRim: +H(w).toFixed(3), tipOverRim: +H(f).toFixed(3), wristFromAxis: +Rd(w).toFixed(3), tipFromAxis: +Rd(f).toFixed(3), through: false, clear: null };
    for (const [u, v] of [[e, w], [w, f]]) { const hu = H(u), hv = H(v); if (hu * hv < 0) { const t = hu / (hu - hv), x = u.clone().lerp(v, t), r = Rd(x); a.crossAt = +r.toFixed(3); a.through = r < R; a.clear = +(r - R).toFixed(3); } }
    if (a.clear === null) a.clear = H(f) < 0 ? 'stays under the brim' : 'stays over it';
    out.arms[side] = a;
  }
  return JSON.stringify(out);
})()
