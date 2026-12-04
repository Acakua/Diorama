
// every GL draw of one hand-driven frame (with the shadow map redrawn): pass, owner, part, indices, instances; `info` is what three counted
(() => { const D = window.__dao, R = D.dbg.renderer, gl = R.getContext(), cam = D.underCamera; let scene = null; for (let p = D.anim.houseG; p; p = p.parent) scene = p;
  const orig = R.renderBufferDirect, rows = []; let cur = ['post', '', ''];
  R.renderBufferDirect = function (camera, sc, geometry, material, object, group) {
    let owner = '', part = ''; for (let p = object; p && p !== scene; p = p.parent) { if (!part && p.name) part = p.name; if (!owner && p.userData && p.userData.owner) owner = p.userData.owner; }
    cur = [camera === cam ? 'scene' : camera.isOrthographicCamera && sc === null ? 'shadow' : 'other', owner || object.type, part];
    const r = orig.apply(this, arguments); cur = ['post', '', '']; return r; };
  const names = ['drawElements', 'drawArrays', 'drawElementsInstanced', 'drawArraysInstanced'], keep = {};
  for (const n of names) { keep[n] = gl[n]; gl[n] = function (...a) { rows.push([cur[0], cur[1], cur[2], n === 'drawArrays' || n === 'drawArraysInstanced' ? a[2] : a[1], n.endsWith('Instanced') ? a[a.length - 1] : 1]); return keep[n].apply(gl, a); }; }
  let info = 0;
  try { D.bench(1); info = D.perf.stats.calls; } finally { for (const n of names) gl[n] = keep[n]; R.renderBufferDirect = orig; }
  const sum = {}; for (const r of rows) { const k = r[0] + (r[3] && r[4] ? '' : ' EMPTY'); sum[k] = (sum[k] || 0) + 1; }
  return JSON.stringify({ sum, gl: rows.length, info, rows }); })()
