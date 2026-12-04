
(() => {
  const D = window.__dao, out = [];
  const island = D.crit.koi[0].g.parent;
  const visible = o => { for (let p = o; p; p = p.parent) if (!p.visible) return false; return true; };
  island.traverse(o => {
    if (!(o.isMesh || o.isPoints || o.isSprite) || !visible(o)) return;
    const u = o.userData.owner || '';
    if (['loadProps', 'loadHouse', 'loadSmall', 'loadCritters', 'loadPaths', 'loadPines', 'loadUnder', 'loadCrowns', 'loadSoft', 'loadFar'].includes(u)) return;
    let band = ''; for (let p = o; p && !band; p = p.parent) if (/^[a-z]+ \d/.test(p.name || '')) band = p.name;
    const g = o.geometry, n = g ? (g.index ? g.index.count : (g.attributes.position ? g.attributes.position.count : 0)) / 3 : 0;
    const dr = g && g.drawRange && isFinite(g.drawRange.count) ? g.drawRange.count / 3 : n;
    const m = Array.isArray(o.material) ? o.material[0] : o.material;
        o.updateWorldMatrix(true, false);
    const e = o.matrixWorld.elements;
    out.push([u, band, o.name || '', o.type, m && (m.name || m.type), Math.round(Math.min(n, dr)) * (o.isInstancedMesh ? o.count : 1), +e[12].toFixed(1), +e[13].toFixed(1), +e[14].toFixed(1), m && m.color ? '#' + m.color.getHexString() : '']);
  });
  return JSON.stringify(out);
})()
