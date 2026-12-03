
(() => {
  const D = window.__dao, tally = {};
  let scene = null;
  for (let p = D.anim.houseG; p; p = p.parent) scene = p;
  scene.traverse(o => {
    if (!o.isMesh) return;
    let owner = '';
    for (let p = o; p && p !== scene; p = p.parent) {
      if (p.userData.owner) { owner = p.userData.owner; break; }
    }
    tally[owner || '?'] = (tally[owner || '?'] || 0) + 1;
  });
  return JSON.stringify(tally);
})()
