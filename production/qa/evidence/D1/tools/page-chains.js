// D1: where the joints of Tomori's skirt chains are, in her own frame: [forward along her heading, to her left, over the drawn deck top (0.68 + bob)], in world units.
// Also the hangers' offsets, the seat's numbers and her knees and ankles, to read a seated pose by numbers.
(async () => {
  const THREE = await import('three');
  const D = window.__dao, V = D.V, AG = D.agent, S = V.fit && V.fit.seat;
  let top = D.P.root; while (top.parent) top = top.parent;
  let island = null; top.traverse(o => { if (o.name === 'path ribbon') island = o.parent; });
  const bob = island ? island.position.y : 0, deckTop = .68 + bob, fx = Math.sin(AG.heading), fz = Math.cos(AG.heading), p = new THREE.Vector3();
  const loc = o => { o.getWorldPosition(p); const dx = p.x - AG.x, dz = p.z - AG.z; return [+(dx * fx + dz * fz).toFixed(3), +(dx * fz - dz * fx).toFixed(3), +(p.y - deckTop).toFixed(3)]; };
  const out = { cur: AG.cur, w: S && +S.w.toFixed(3), seatTop: S && +(S.top - deckTop).toFixed(3), chains: {}, bones: {} };
  if (S) for (const j of S.skirt) { const m = /^C1_Skirt_([LR]_[A-Za-z]+)_(\d)$/.exec(j.bone.name); const key = m ? m[1] : j.bone.name; (out.chains[key] = out.chains[key] || []).push(loc(j.bone).concat(j.child ? [] : ['end'])); }
  if (S) for (const j of S.skirt) if (j.child && !S.skirt.some(q => q.bone === j.child)) { const m = /^C1_Skirt_([LR]_[A-Za-z]+)_(\d)$/.exec(j.bone.name); if (m) out.chains[m[1]].push(loc(j.child)); }
  for (const n of ['hips', 'leftUpperLeg', 'leftLowerLeg', 'leftFoot', 'leftToes', 'rightUpperLeg', 'rightLowerLeg', 'rightFoot', 'rightToes']) { const b = V.vrm.humanoid.getNormalizedBoneNode(n); if (b) out.bones[n] = loc(b); }
  out.settings = S ? S.skirt.slice(0, 3).map(j => ({ n: j.bone.name, r: +j.settings.hitRadius.toFixed(3), st: j.settings.stiffness, g: j.settings.gravityPower, drag: j.settings.dragForce, groups: j.colliderGroups.map(g => g.name) })) : null;
  out.cols = S ? [...new Set(S.skirt.flatMap(j => j.c1Groups))].map(g => ({ g: g.name, c: g.colliders.map(c => [c.name, c.shape.radius && +c.shape.radius.toFixed(3), loc(c)]) })) : null;
  return JSON.stringify(out);
})()
