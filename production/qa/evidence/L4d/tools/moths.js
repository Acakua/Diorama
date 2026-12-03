
(() => {
  const D = window.__dao, M = D.crit2.moths;
  return JSON.stringify({
    visible: [M.R && M.R.visible, M.L && M.L.visible],
    items: M.items.map(it => [+it.x.toFixed(2), +it.y.toFixed(2), +it.z.toFixed(2)]),
    keys: Object.keys(M.items[0]),
  });
})()
