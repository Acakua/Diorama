
(() => {
  const D = window.__dao, a = D.anim, r = v => +v.toFixed(2), out = {};
  out.chimney = a.chimneyTop ? [r(a.chimneyTop.x), r(a.chimneyTop.y), r(a.chimneyTop.z)] : null;
  out.clouds = a.clouds.map(c => [r(c.g.position.x), r(c.g.position.y), r(c.g.position.z)]);
  out.fallTop = a.fallTop && a.fallTop.toArray().map(r); out.fallBot = a.fallBot && a.fallBot.toArray().map(r);
  const A = D.agent; out.agent = [r(A.x), r(A.y), r(A.z), A.cur, A.inside];
  out.levels = Object.keys(D.perf.QUAL || {}); out.level = D.perf.stats.level;
  out.perfKeys = Object.keys(D.perf);
  return JSON.stringify(out);
})()
