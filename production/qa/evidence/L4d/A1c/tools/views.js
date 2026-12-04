// A1c view helpers: a camera given in an object's own frame, and a few freezes for things that move
(() => { const D = window.__dao, T = D.anim.propArt.v.constructor;
  window.__local = (obj, cam, tgt) => { obj.updateWorldMatrix(true, false); const a = new T(...cam).applyMatrix4(obj.matrixWorld), b = new T(...tgt).applyMatrix4(obj.matrixWorld); D.anchor = false; D.setView([a.x, a.y, a.z], [b.x, b.y, b.z]); return [a.toArray().map(x => +x.toFixed(2)), b.toArray().map(x => +x.toFixed(2))]; };
  window.__world = (cam, tgt) => { D.anchor = false; D.setView(cam, tgt); return [cam, tgt]; };
  window.__grass = show => { let scene = null, n = 0; for (let p = D.anim.houseG; p; p = p.parent) scene = p;
    scene.traverse(o => { if (!o.isMesh) return; for (let p = o; p && p !== scene; p = p.parent) { if (p.userData.owner === 'buildGrass') { (Array.isArray(o.material) ? o.material : [o.material]).forEach(m => { m.visible = show; }); n++; break; } if (p.userData.owner) break; } }); return n; };
  return 1; })()