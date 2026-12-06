// C1i experiment only (to choose the numbers; the page itself was edited afterwards and this file is kept as the record).
// When Tomori sits, her skirt's six spring chains still hang from her thighs: the chain roots turn with the thigh, so the front ones end up 17 cm above
// it (a ballooned lap) and the back ones 13 cm under it (inside the plank she sits on). Here each front and back root gets a hanger between it and the
// thigh; seated, the hangers bring the front roots down onto the thigh and leave the back roots behind the pelvis, and the leg colliders take their true size.
// ARGS: {front: [y, z] seated place of the front roots (model metres from the hip joint, pelvis axes), back: 0..1 how far the back roots stay behind,
//        legs: scale of the leg colliders when seated, freeBack: true = the back chains ignore the legs when seated, off: true = put everything back}
(async () => {
  const D = window.__dao, V = D.V, a = ARGS, vrm = V.vrm, sm = vrm.springBoneManager, THREE_V3 = D.underCamera.position.constructor, Q = D.underCamera.quaternion.constructor;
  if (!window.__sit) {
    const S = window.__sit = { hang: [], legs: [], update0: vrm.update.bind(vrm), args: a };
    const joints = [...sm.joints];
    for (const j of joints) {
      const m = /^C1_Skirt_([LR])_(Front|Back)_1$/.exec(j.bone.name);
      if (!m) continue;
      const leg = j.bone.parent, H = new leg.constructor(); H.name = 'C1_Hang_' + m[1] + '_' + m[2];
      leg.add(H); H.add(j.bone);
      S.hang.push({ H, p0: j.bone.position.clone(), side: m[1], kind: m[2], chain: joints.filter(q => q.bone.name.startsWith('C1_Skirt_' + m[1] + '_' + m[2])), groups: j.colliderGroups.slice() });
      sm.deleteJoint(j); sm.addJoint(j);   // the manager sorts its joints again and so comes to know the hanger
    }
    const seen = new Set();
    for (const g of sm.colliderGroups) if (/^C1_Leg/.test(g.name)) for (const c of g.colliders) if (!seen.has(c)) { seen.add(c); S.legs.push({ c, r0: c.shape.radius }); }
    // the floor she is on (her root's own height: the deck when she sits on the dock), as a plane the skirt cannot pass
    const m3 = await import('@pixiv/three-vrm');
    const plane = new m3.VRMSpringBoneCollider(new m3.VRMSpringBoneColliderShapePlane({ offset: new THREE_V3(0, 0, 0), normal: new THREE_V3(0, 1, 0) }));
    plane.name = 'C1_Floor'; vrm.humanoid.getRawBoneNode('hips').parent.add(plane);
    S.floor = { name: 'C1_Floor', colliders: [plane] }; S.skirt = joints.filter(j => /^C1_Skirt/.test(j.bone.name)); S.groups0 = new Map(S.skirt.map(j => [j, j.colliderGroups.slice()]));
    for (const h of S.hang) h.groups = h.groups.concat(S.floor);
    { const j = S.skirt[0]; sm.deleteJoint(j); sm.addJoint(j); }
    const v = new THREE_V3(), q = new Q(), X = new THREE_V3(1, 0, 0);
    S.step = () => {
      const A = S.args, P = D.P, lh = P.LL.h.rotation.x, rh = P.RL.h.rotation.x, ss = (e0, e1, x) => { const t = Math.min(1, Math.max(0, (x - e0) / (e1 - e0))); return t * t * (3 - 2 * t); };
      const w = A.off ? 0 : ss(-1.0, -1.35, Math.max(lh, rh));
      S.w = w;
      for (const h of S.hang) {
        const ang = h.side === 'L' ? lh : rh;
        if (h.kind === 'Front') v.set(h.p0.x, A.front[0], A.front[1]); else v.copy(h.p0).multiplyScalar(A.back).add(new THREE_V3(0, 0, 0));
        if (h.kind === 'Back') { const turned = h.p0.clone().applyAxisAngle(X, ang); v.lerpVectors(turned, h.p0, A.back); }   // pelvis axes: from turned with the thigh to left behind
        v.applyAxisAngle(X, -ang).sub(h.p0);   // into the thigh's own axes, as an offset of the root
        h.H.position.copy(v).multiplyScalar(w);
        const free = A.freeBack && h.kind === 'Back' && w > .5;
        for (const j of h.chain) j.colliderGroups = free ? [S.floor] : h.groups;
      }
      for (const j of S.skirt) if (!S.hang.some(h => h.chain.includes(j))) j.colliderGroups = A.floor === false ? S.groups0.get(j) : S.groups0.get(j).concat(S.floor);
      if (A.floor === false) for (const h of S.hang) for (const j of h.chain) j.colliderGroups = j.colliderGroups.filter(g => g !== S.floor);
      plane.position.y = A.floorY || 0;
      const k = 1 - w * (1 - A.legs);
      for (const l of S.legs) l.c.shape.radius = l.r0 * k;
    };
    vrm.update = dt => { S.step(); S.update0(dt); };
  }
  window.__sit.args = a;
  return JSON.stringify({ hangers: window.__sit.hang.map(h => h.H.name), legs: window.__sit.legs.length });
})()
