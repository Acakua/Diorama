// D1 experiment only (to choose the shape and the numbers; the page itself was edited afterwards and this file is kept as the record).
// Needs the work copy of the page (stage/page-work.html: the page plus dbg.J, dbg.SEAT, dbg.ACT). Seated with her legs out along the dock, the front chains of
// Tomori's skirt slide off the outer side of her thighs before the knee and the hem lies folded on the planks. Here:
//   pose: leg numbers that replace fishPose's on the long dock (the arms stay fishPose's own);
//   lap:  a body the front (and side) chains cannot enter: under the cloth-side surface of both legs taken together, hip to ankle (pad = cloth over the leg, half = extra half width);
//   yaw:  {Front, Side, Back}: turn of each chain's root about her vertical when seated, toward her middle (radians), through a hanger.
// ARGS: {pose, lap: {pad, wide, side: bool}, yaw: {Front, Side}, off: true = put everything back}
(async () => {
  const D = window.__dao, V = D.V, AG = D.agent, a = ARGS, dbg = D.dbg, THREE = dbg.THREE, S = V.fit.seat, vrm = V.vrm, hum = vrm.humanoid;
  const L = window.__lab = window.__lab || { pose0: dbg.ACT.fish.pose, update0: vrm.update.bind(vrm), groups0: new Map(), hang: [] };
  // put back
  dbg.ACT.fish.pose = L.pose0; vrm.update = L.update0; for (const [j, g] of L.groups0) { j.c1Groups = g; j.colliderGroups = g; } L.groups0.clear();
  for (const h of L.hang) h.H.quaternion.identity();
  if (a.off) return 'off';
  if (a.pose) dbg.ACT.fish.pose = t => { const p = L.pose0(t); if (D.grow.tier('dock') < 2) return p; const sw = Math.sin(t * .8); for (const k in a.pose) p[k] = a.pose[k] + (a.sway && a.sway[k] ? a.sway[k] * sw : 0); return p; };
  const bones = ['Upper', 'Lower'].flatMap(n => ['left', 'right'].map(sd => sd + n + 'Leg')).concat(['leftFoot', 'rightFoot']).reduce((o, n) => (o[n] = hum.getNormalizedBoneNode(n), o), {});
  const P = { fx: 0, fz: 1, legs: [] }, p = new THREE.Vector3();
  const lap = a.lap && { name: 'C1_Lap', colliders: [Object.assign(new THREE.Object3D(), { name: 'C1_Lap' })] };
  if (lap) {
    const c = lap.colliders[0]; c.colliderMatrix = c.matrixWorld; const pad = a.lap.pad ?? .012, wide = a.lap.wide ?? 0;
    const along = (leg, s) => { const [h, k, f] = leg; if (s <= k.s) { const u = Math.min(1, Math.max(0, (s - h.s) / Math.max(1e-4, k.s - h.s))); return [h.y + (k.y - h.y) * u + h.r + (k.r - h.r) * u, h.v + (k.v - h.v) * u, h.r + (k.r - h.r) * u]; }
      const u = Math.min(1, (s - k.s) / Math.max(1e-4, f.s - k.s)); return [k.y + (f.y - k.y) * u + k.r + (f.r - k.r) * u, k.v + (f.v - k.v) * u, k.r + (f.r - k.r) * u]; };
    c.shape = { offset: new THREE.Vector3(), calculateCollision(m, q, r, out) {
      if (S.w < .5 || P.legs.length < 2) return 1; const dx = q.x - AG.x, dz = q.z - AG.z, s = dx * P.fx + dz * P.fz, v = dx * P.fz - dz * P.fx;
      const A = along(P.legs[0], s), B = along(P.legs[1], s); if (s < P.legs[0][0].s - .02 || s > Math.max(P.legs[0][2].s, P.legs[1][2].s)) return 1;   // left leg A (v > 0), right leg B (v < 0)
      const u = Math.min(1, Math.max(0, (v - B[1]) / Math.max(1e-4, A[1] - B[1]))), top = B[0] + (A[0] - B[0]) * u + pad, dy = q.y - top - (a.lap.r === false ? 0 : r);
      const dv = v > A[1] ? v - A[1] - A[2] - wide - r : v < B[1] ? B[1] - B[2] - wide - v - r : -1;
      if (dy >= 0 || dv >= 0) return Math.max(dy, dv);
      if (!a.lap.side || dy > dv * (a.lap.bias ?? 1)) { out.set(0, 1, 0); return dy; } const sg = v > 0 ? 1 : -1; out.set(P.fz * sg, 0, -P.fx * sg); return dv; } };
    for (const j of S.skirt) { const m = /^C1_Skirt_[LR]_(Front|Side)_/.exec(j.bone.name); if (!m || (m[1] === 'Side' && !a.lap.side)) continue; L.groups0.set(j, j.c1Groups); j.c1Groups = j.c1Groups.concat(lap); j.colliderGroups = j.c1Groups; }
  }
  // hangers for the turn: the front ones are the page's own; the side ones are made here once
  if (!L.sideMade) { L.sideMade = 1; for (const j of S.skirt) { const m = /^C1_Skirt_([LR])_Side_1$/.exec(j.bone.name); if (!m) continue; const H = new THREE.Object3D(); H.name = 'C1_Hang_' + m[1] + '_Side'; j.bone.parent.add(H); H.add(j.bone); L.hang.push({ H, left: m[1] === 'L', kind: 'Side' }); }
    for (const h of S.hang) L.hang.push({ H: h.H, left: h.left, kind: h.front ? 'Front' : 'Back' });
    vrm.springBoneManager.deleteJoint(S.skirt[0]); vrm.springBoneManager.addJoint(S.skirt[0]); }
  const ax = new THREE.Vector3(), qq = new THREE.Quaternion(), pq = new THREE.Quaternion();
  vrm.update = dt => {
    P.fx = Math.sin(AG.heading); P.fz = Math.cos(AG.heading); const sc = V.s * D.world.HS, R = [.069 * sc, .06 * sc, .052 * sc];
    P.legs = ['left', 'right'].map(sd => ['UpperLeg', 'LowerLeg', 'Foot'].map((n, i) => { bones[sd + n].getWorldPosition(p); const dx = p.x - AG.x, dz = p.z - AG.z; return { s: dx * P.fx + dz * P.fz, v: dx * P.fz - dz * P.fx, y: p.y, r: R[i] }; }));
    for (const h of L.hang) { const yaw = ((a.yaw || {})[h.kind] || 0) * S.w * (h.left ? -1 : 1); if (!yaw) { h.H.quaternion.identity(); continue; }
      // a turn about the world's vertical, written in the hanger's parent's axes
      h.H.parent.getWorldQuaternion(pq); ax.set(0, 1, 0).applyQuaternion(pq.invert()); h.H.quaternion.setFromAxisAngle(ax, yaw); }
    D.P.root.updateMatrixWorld(true);
    return L.update0(dt); };
  return JSON.stringify({ pose: !!a.pose, lap: !!lap, yaw: a.yaw || null });
})()
