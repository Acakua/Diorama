// the tower's cone from ARGS.side ('front' = the opening camera's side, 'back', 'left', 'right'), ARGS.d units away; winter if ARGS.winter; the page is then held still
(() => { const D = window.__dao, a = ARGS, tw = D.dbg.U.tower.value, t = [tw.x, 8, tw.y], c = window.__cam0 || (window.__cam0 = D.underCamera.position.clone());
  let v = [c.x - t[0], 0, c.z - t[2]]; const l = Math.hypot(v[0], v[2]); v = [v[0] / l, 0, v[2] / l];
  const turn = { front: 0, right: Math.PI / 2, back: Math.PI, left: -Math.PI / 2 }[a.side || 'front'], cs = Math.cos(turn), sn = Math.sin(turn), d = a.d || 15;
  const w = [v[0] * cs - v[2] * sn, 0, v[0] * sn + v[2] * cs];
  if (a.winter !== undefined) { D.W.seaWant = a.winter ? 3 : 2; D.W.wxWant = 'clear'; }
  if (a.h !== undefined) D.setHour(a.h);
  D.setView([t[0] + w[0] * d, t[1] + (a.up === undefined ? 5 : a.up), t[2] + w[2] * d], t);
  return JSON.stringify({ snow: +D.dbg.U.snow.value.toFixed(2) }); })()
