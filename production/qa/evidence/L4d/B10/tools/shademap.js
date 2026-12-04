
// where the house's shadow falls at chest height, by Air.shaded: points of a grid round the house (island frame)
(() => { const D = window.__dao, A = D.dbg.Air, W = D.world, out = []; const y = W.H.y + 1.2;
  for (let x = -6; x <= 9; x += .5) for (let z = -9; z <= 3; z += .5) { if (A.shaded(x, y, z) && !A.shaded(x, y + 30, z)) { const l = W.hinv(x, z); if (Math.abs(l[0]) > W.HOUSE.hx + .3 || l[1] < -W.HOUSE.hz - .3 || l[1] > W.HOUSE.porch + .3) out.push([x, z]); } }
  const S = D.dbg.U.sunD.value; return JSON.stringify({ sun: [S.x, S.y, S.z].map(v => +v.toFixed(2)), y, out }); })()
