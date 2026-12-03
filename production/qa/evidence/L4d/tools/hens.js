
(() => {
  const D = window.__dao;
  return JSON.stringify(D.hens.map(h => [+h.x.toFixed(2), +h.z.toFixed(2), +h.g.position.y.toFixed(2)]));
})()
