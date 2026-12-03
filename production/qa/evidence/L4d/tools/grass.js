
(() => {
  const D = window.__dao, show = true;
  let scene = null, count = 0;
  for (let p = D.anim.houseG; p; p = p.parent) scene = p;
  scene.traverse(o => {
    if (!o.isMesh) return;
    for (let p = o; p && p !== scene; p = p.parent) {
      if (p.userData.owner === 'buildGrass') {
        const list = Array.isArray(o.material) ? o.material : [o.material];
        list.forEach(m => { m.visible = show; });
        count++;
        break;
      }
      if (p.userData.owner) break;
    }
  });
  return count;
})()
