(() => {
  const D = window.__dao, K = D.life.cat, A = D.agent;
  const moss = D.crit.moss.map(m => [+m.x.toFixed(2), +m.z.toFixed(2), m.g.visible]);
  return JSON.stringify({ cat: [+K.g.position.x.toFixed(2), +K.g.position.y.toFixed(2), +K.g.position.z.toFixed(2)], nap: !!K.nap, sit: K.sit,
    agent: [+A.x.toFixed(2), +A.z.toFixed(2), A.cur, A.inside], moss });
})()