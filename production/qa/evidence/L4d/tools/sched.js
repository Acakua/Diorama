
(() => {
  const D = window.__dao, out = [];
  for (let h = 6; h <= 21; h += 0.5) { D.setHour(h); D.settle(40); const A = D.agent; out.push([h, A.cur, A.inside ? 1 : 0, +A.x.toFixed(1), +A.z.toFixed(1), A.walking ? 1 : 0]); }
  D.setHour(12); D.settle(20);
  return JSON.stringify(out);
})()
