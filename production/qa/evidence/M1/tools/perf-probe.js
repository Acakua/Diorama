// M1: what a frame costs, and what each part of the scene costs. A shoot.mjs step: {file: 'perf-probe.js', args: {level, frames, hide: 'owners' | null, scale: [..]}}.
// Frames are drawn by hand (16.7 ms of game time each) with the page's own shadow rhythm; GPU time comes from the page's timer queries (one sum a frame, all stages),
// CPU time is the page's own figure for the frame's JS (logic + building the draw commands). Medians over `frames` frames. "hide" moves every drawn mesh of one builder
// (userData.owner) to a layer the camera does not see, measures, and puts it back: the difference to the full frame is what that builder's things cost here.
// Observations only: the GPU is shared with whatever else runs on the machine, so every figure is a relative one, taken within one run.
(async () => { const D = __dao, A = ARGS || {}, P = D.perf.Perf, cam = D.underCamera, sleep = ms => new Promise(r => setTimeout(r, ms));
  let scene = cam; while (scene.parent) scene = scene.parent; if (scene === cam) { scene = D.P.root; while (scene.parent) scene = scene.parent; }
  const med = a => { const b = a.filter(isFinite).sort((x, y) => x - y); return b.length ? +b[b.length >> 1].toFixed(3) : null; };
  const measure = async (n) => { D.perf.drive(1e-6); for (let i = 0; i < 12; i++) D.bench(1); await sleep(40); P.poll(); P.reset();
    for (let i = 0; i < n; i++) { D.bench(1); if (i % 5 === 4) await sleep(8); }
    await sleep(80); D.bench(1); await sleep(40); P.poll(); const s = D.perf.stats;
    const out = { gpu: med(P.frames), cpu: med(P.cframes), n: P.frames.length, calls: s.calls, tris: s.tris, scene: +(P.gpu.scene || 0).toFixed(3), sceneS: +(P.gpu.sceneS || 0).toFixed(3), cpuScene: +(P.cpu.scene || 0).toFixed(3), logic: +P.logic.toFixed(3), size: s.size };
    D.perf.drive(0); return out; };
  if (A.level) D.perf.setQ(A.level);
  const n = A.frames || 60, out = { level: D.perf.stats.level, full: await measure(n) };
  if (A.scale) { out.scale = {}; for (const k of A.scale) { D.perf.apply({ scale: k, mp: 0 }); out.scale[k] = await measure(n); } D.perf.setQ(A.level || D.perf.stats.level); }
  if (A.hide === 'owners') { const groups = new Map();
    scene.traverseVisible(o => { if (!(o.isMesh || o.isPoints || o.isLine) || !o.geometry || !o.layers.test(cam.layers)) return; const k = o.userData.owner || '?'; if (!groups.has(k)) groups.set(k, []); groups.get(k).push(o); });
    out.owners = {};
    for (const [k, list] of groups) { const keep = list.map(o => o.layers.mask); for (const o of list) o.layers.set(7); const m = await measure(Math.round(n * .6)); list.forEach((o, i) => { o.layers.mask = keep[i]; });
      out.owners[k] = { meshes: list.length, gpu: m.gpu, cpu: m.cpu, calls: m.calls, tris: m.tris, scene: m.scene }; }
    out.again = await measure(n); }
  return JSON.stringify(out); })()
