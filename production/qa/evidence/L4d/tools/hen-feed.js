
(() => {
  const D = window.__dao, A = D.agent;
  D.setHour(17);
  D.settle(40);
  const hens = D.hens.filter(h => h.g.visible);
  let closest = 9, below = 0, samples = 0, sumMin = 0, held = 0;
  for (let step = 0; step < 1500; step++) {
    A.cur = 'feed'; A.walking = false;
    D.settle(1);
    if (A.cur == 'feed' && !A.walking) held++;
    if (step < 200 || step % 5) continue;
    let stepMin = 9;
    for (let i = 0; i < hens.length; i++) for (let j = i + 1; j < hens.length; j++) {
      stepMin = Math.min(stepMin, Math.hypot(hens[i].x - hens[j].x, hens[i].z - hens[j].z));
    }
    samples++; sumMin += stepMin; closest = Math.min(closest, stepMin);
    if (stepMin < 0.44) below++;
  }
  const far = Math.max(...hens.map(h => Math.hypot(h.x - A.x, h.z - A.z)));
  const near = Math.min(...hens.map(h => Math.hypot(h.x - A.x, h.z - A.z)));
  D.setHour(17);
  return JSON.stringify({ hens: hens.length, held, samples, closest: +closest.toFixed(3), meanMin: +(sumMin / Math.max(1, samples)).toFixed(3), below: +(below / Math.max(1, samples)).toFixed(3), nearestToTomori: +near.toFixed(2), farthestFromTomori: +far.toFixed(2) });
})()
