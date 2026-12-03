
(() => {
  const m = window.__dao.crit2.mand[1];
  m.far = false;
  m.x = 0.3; m.z = 0.12;
  m.state = 'up';
  m.st = 0.6;
  m.goal = [-0.35, -0.1];
  return JSON.stringify({ x: m.x, z: m.z, state: m.state });
})()
