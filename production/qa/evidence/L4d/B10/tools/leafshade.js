
// drop the falling leaves in two rows beside the house, one row in its shadow and one in the sun, and look at them (after: Air.shaded picks the row; before: there is no such function, the rows are found by the same geometry in the test)
(() => { const D = window.__dao, F = D.anim.fallLeaves, W = D.world, A = D.dbg.Air, a = ARGS; D.anchor = false;
  const pts = a.pts; F.items.forEach((l, j) => { const p = pts[j % pts.length]; l.delay = 0; l.x = p[0] + ((j * 7) % 5 - 2) * .09; l.z = p[2] + ((j * 3) % 5 - 2) * .09; l.y = p[1] + (Math.floor(j / pts.length) % 3) * .22; l.rx = j; l.rz = j * 1.3; l.v = 0; l.sh = undefined; });
  D.setView(a.cam, a.look);
  return JSON.stringify({ n: F.items.length, shaded: A && A.shaded ? F.items.filter(l => A.shaded(l.x, l.y, l.z)).length : null }); })()
