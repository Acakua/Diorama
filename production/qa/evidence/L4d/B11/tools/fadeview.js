// zoom across a level change with hand-driven frames (16.7 ms each) and stop in the middle of the fade
// ARGS: {d: distance of the camera from the house, frames: how many frames to draw after moving there}; the camera keeps the opening direction
(() => { const D = window.__dao, a = ARGS, W = D.world, t = [W.H.x, W.H.y + 2.5 * W.HS, W.H.z], c = window.__cam0 || (window.__cam0 = D.underCamera.position.clone()), L = D.dbg.LodFade;
  const v = [c.x - t[0], c.y - t[1], c.z - t[2]], len = Math.hypot(...v), k = a.d / len;
  if (!window.__held) { window.__held = true; D.perf.drive(1e-6); }
  D.setView([t[0] + v[0] * k, t[1] + v[1] * k, t[2] + v[2] * k], t);
  const seen = []; for (let i = 0; i < a.frames; i++) { D.bench(1); seen.push(L.live.length + '/' + D.perf.stats.calls); }
  const H = D.anim.houseArt, P = D.anim.propArt, S = D.anim.smallArt;
  return JSON.stringify({ d: a.d, level: D.perf.stats.level, fades: L.n, live: L.live.length, k: L.live.map(F => +F.k.toFixed(2)), house: H && H.l, seen: seen.join(' '),
    props: P && P.all.map(A => A.l).join(''), small: S && S.all.map(A => A.l).join(''), fold: D.perf.foldStatic().buckets.map(b => b.folded + '/' + b.src).join(' ') }); })()
