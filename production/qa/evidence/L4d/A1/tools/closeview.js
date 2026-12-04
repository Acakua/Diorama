// a zone from a chosen side: the zone's target (kept in window.__zt by the plan's first step, after Grow.view's own camera move has ended), args: zone, d (distance), dir, off
(() => { const D = window.__dao, a = ARGS; D.anchor = false; const t = window.__zt[a.zone], d = a.d || 9, dir = a.dir || [-0.62, 0.56, 0.69], l = Math.hypot(...dir), o = a.off || [0, 0, 0];
  const tt = [t[0] + o[0], t[1] + o[1], t[2] + o[2]];
  D.setView([tt[0] + dir[0] / l * d, tt[1] + dir[1] / l * d, tt[2] + dir[2] / l * d], tt);
  return JSON.stringify(tt.map(x => +x.toFixed(2))); })()
