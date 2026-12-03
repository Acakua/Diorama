
(() => {
  const S = window.__dao.crit.sal, parent = S.segs[0].parent;
  parent.updateWorldMatrix(true, false);
  const e = parent.matrixWorld.elements;
  // world direction of the local +x and +z axes (xz only)
  const ax = [e[0], e[2]], az = [e[8], e[10]], cam = [0.7, 0.1];
  let best = 0, score = -9;
  for (let th = 0; th < 6.283; th += 0.05) {
    const wx = Math.cos(th) * ax[0] + Math.sin(th) * az[0], wz = Math.cos(th) * ax[1] + Math.sin(th) * az[1];
    const s = wx * cam[0] + wz * cam[1];
    if (s > score) { score = s; best = th; }
  }
  S.th = best - 1.0;
  return JSON.stringify({ best: +best.toFixed(2), th: +S.th.toFixed(2), R: +S.R.toFixed(3) });
})()
