
(() => { const D = window.__dao, A = D.anim.pineArt, cam = D.underCamera.position; let d = 1e9; for (const t of D.world.PINES) d = Math.min(d, Math.hypot(cam.x - t.x, cam.y - 3, cam.z - t.z));
  return JSON.stringify({ lod: A.l, near: +d.toFixed(1), level: D.perf.stats.level, runs: A.meshes.map(m => m.userData.run) }); })()
