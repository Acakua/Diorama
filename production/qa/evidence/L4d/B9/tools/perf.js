
(async () => { const D = window.__dao; D.setHour(12); const r = await D.perfReport(['low','high']); const R = D.dbg.renderer;
  r.info = { programs: R.info.programs.length, geometries: R.info.memory.geometries, textures: R.info.memory.textures };
  return JSON.stringify(r); })()
