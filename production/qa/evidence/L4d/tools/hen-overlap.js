(() => {
  const D = window.__dao, hens = D.hens.filter(h => h.g.visible);
  let closest = 9, overlapSamples = 0, pairOverlaps = 0, samples = 0, sumMin = 0;
  for (let step = 0; step < 400; step++) {
    D.settle(5);
    let stepMin = 9, pairs = 0;
    for (let i = 0; i < hens.length; i++) for (let j = i + 1; j < hens.length; j++) {
      const d = Math.hypot(hens[i].x - hens[j].x, hens[i].z - hens[j].z);
      stepMin = Math.min(stepMin, d);
      if (d < 0.44) pairs++;
    }
    samples++; sumMin += stepMin; closest = Math.min(closest, stepMin);
    if (pairs) overlapSamples++;
    pairOverlaps += pairs;
  }
  return JSON.stringify({ hens: hens.length, closest: +closest.toFixed(3), meanMin: +(sumMin / samples).toFixed(3), samplesWithOverlap: +(overlapSamples / samples).toFixed(3), meanOverlappingPairs: +(pairOverlaps / samples).toFixed(2) });
})()