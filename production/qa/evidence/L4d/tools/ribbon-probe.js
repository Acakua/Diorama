
(() => { const D = window.__dao, art = D.anim.pathArt; let root = art.stones[0]; while (root.parent) root = root.parent;
  const found = []; root.traverse(o => { if (o.isMesh && o.material && o.material.customProgramCacheKey && String(o.material.customProgramCacheKey()).startsWith('paths')) found.push(o); });
  window.__ribbon = found.find(o => o.material.transparent);
  return JSON.stringify(found.map(o => ({name: o.name, key: o.material.customProgramCacheKey(), transparent: o.material.transparent, alphaTest: o.material.alphaTest, depthWrite: o.material.depthWrite, renderOrder: o.renderOrder, parent: o.parent && o.parent.name}))); })()
