// every source Fold knows that is not folded now, and the bucket it waits in: how many sources the bucket has, how many are on show, the material and the receive-shadow flag
(() => { const D = window.__dao, F = D.dbg.Fold, out = [], tag = m => m.type.replace('Material', '') + (m.color ? ' #' + m.color.getHexString() : '') + (m.map ? ' map' : '') + (m.vertexColors ? ' vc' : '') + (m.transparent ? ' tr' : '');
  const shown = o => { for (let p = o; p; p = p.parent) if (p.visible === false) return false; return true; };
  for (const S of F.reg.values()) { const o = S.o, B = S.b; if (S.folded || !shown(o)) continue; let owner = '', part = '';
    for (let p = o; p; p = p.parent) { if (!part && p.name) part = p.name; if (!owner && p.userData.owner) owner = p.userData.owner; }
    out.push({ owner, part, mat: tag(B.mat), recv: B.recv, shape: B.shape, inBucket: B.src.length, onShow: B.src.filter(s => shown(s.o)).length, folded: B.src.filter(s => s.folded).length, dead: S.dead,
      still: S.chain.every(N => N.same), tris: Math.floor((o.geometry.index ? o.geometry.index.count : o.geometry.attributes.position.count) / 3) }); }
  const not = []; let scene = null; for (let p = D.anim.houseG; p; p = p.parent) scene = p;
  return JSON.stringify(out); })()
