
(() => { const D = window.__dao, A = D.anim.pathArt, m = A.stones[0].material, R = D.dbg.renderer; const out = { key: m.customProgramCacheKey(), obc: String(m.onBeforeCompile).slice(0, 160), snowFlag: m.userData.snow || 0 };
  const progs = R.info.programs.filter(p => p.cacheKey.includes('paths')); out.progs = progs.length;
  const props = R.properties.get(m); const prog = props.currentProgram; if (prog) { const gl = R.getContext(); const src = gl.getShaderSource(prog.fragmentShader); const i = src.indexOf('uSnow*'); out.frag = i < 0 ? 'no uSnow*' : src.slice(i - 120, i + 220); out.count = src.split('uSnow').length - 1; }
  return JSON.stringify(out); })()
