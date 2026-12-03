(() => {
  const D = window.__dao;
  let scene = null;
  for (let p = D.anim.houseG; p; p = p.parent) scene = p;
  const found = [];
  scene.traverse(o => { if (o.userData && o.userData.owner === 'loadCritters' && o.isMesh) found.push([o.name, o.visible, o.isInstancedMesh ? o.count : 1, o.geometry.drawRange.count / 3]); });
  return JSON.stringify({ found, rest: Object.keys(D.crit.rest), henFlames: D.crit.henTails.visible });
})()