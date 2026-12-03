
(() => {
  const D = window.__dao, out = [];
  for (const h of [16.5, 16.8, 17, 17.2, 17.35]) {
    D.setHour(h);
    D.settle(10);
    out.push([h, D.agent.cur, D.agent.walking, D.agent.goal || null]);
  }
  return JSON.stringify(out);
})()
