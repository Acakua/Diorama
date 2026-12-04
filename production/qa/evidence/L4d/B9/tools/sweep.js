
(async () => {
  const D = window.__dao, G = D.anim.ground, out = { frames: 0, fills: 0, sent: 0, sentMax: 0, stepMs: 0, stepMax: 0, fillMs: 0, fillMax: 0, trisMin: 1e9, trisMax: 0 };
  D.perf.setQ('low'); D.anchor = false;
  const step0 = G.step.bind(G), fill0 = G.fill.bind(G);
  G.fill = function () { const t = performance.now(); fill0(); const d = performance.now() - t; out.fills++; out.sent += G.sent; out.sentMax = Math.max(out.sentMax, G.sent); out.fillMs += d; out.fillMax = Math.max(out.fillMax, d); };
  G.step = function () { const t = performance.now(); step0(); const d = performance.now() - t; out.stepMs += d; out.stepMax = Math.max(out.stepMax, d); out.frames++; out.trisMin = Math.min(out.trisMin, G.tris); out.trisMax = Math.max(out.trisMax, G.tris); };
  const frames = 360;
  for (let i = 0; i < frames; i++) {
    const u = i / frames, dist = 57 * Math.pow(8 / 57, Math.sin(u * Math.PI)), az = -0.73 + u * 2.4, el = 0.6 - 0.25 * Math.sin(u * Math.PI);
    const target = [3 * Math.sin(u * 6), 1, 3 * Math.cos(u * 5)];
    D.setView([target[0] + Math.sin(az) * Math.cos(el) * dist, target[1] + Math.sin(el) * dist, target[2] + Math.cos(az) * Math.cos(el) * dist], target);
    await new Promise(r => requestAnimationFrame(r));
  }
  G.step = step0; G.fill = fill0;
  out.stepMs = +(out.stepMs / out.frames).toFixed(4); out.stepMax = +out.stepMax.toFixed(3); out.fillMs = +(out.fillMs / Math.max(1, out.fills)).toFixed(3); out.fillMax = +out.fillMax.toFixed(3);
  out.sentAvgKB = +(out.sent * 4 / 1024 / Math.max(1, out.fills)).toFixed(1); out.sentMaxKB = +(out.sentMax * 4 / 1024).toFixed(1); delete out.sent; delete out.sentMax;
  out.cache = G.tiles.reduce((s, T) => s + T.cache.size, 0);
  return JSON.stringify(out);
})()
