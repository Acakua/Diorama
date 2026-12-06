// C1i: redraw the last pass alone over the scene buffer that is already there, with some of its uniforms changed, and read the picture back.
// ARGS: {set: {flareC?: [r, g, b] | 0, shN?: n, flareFg?: k}, rois: {name: [x0, y0, x1, y1]} in CSS pixels of the page, keep?: true = leave the changed values in}
// Returns the mean display luma (0..255, Rec. 709 weights on the 8-bit picture) of each region. Nothing else is redrawn: no scene, no shadows, no shafts.
(() => {
  const D = window.__dao, a = ARGS, post = D.dbg.post, u = post.final.material.uniforms, R = D.dbg.renderer, gl = R.getContext(), saved = {};
  for (const k in (a.set || {})) {
    if (!u[k]) continue;
    const v = a.set[k];
    if (u[k].value && u[k].value.isColor) { saved[k] = u[k].value.clone(); if (v === 0) u[k].value.set(0, 0, 0); else u[k].value.setRGB(v[0], v[1], v[2]); }
    else { saved[k] = u[k].value; u[k].value = v; }
  }
  R.setRenderTarget(null);
  post.final.render(R);
  const W_ = gl.drawingBufferWidth, H_ = gl.drawingBufferHeight, sx = W_ / innerWidth, sy = H_ / innerHeight, out = { buffer: [W_, H_], roi: {} };
  for (const name in (a.rois || {})) {
    const [x0, y0, x1, y1] = a.rois[name], w = Math.round((x1 - x0) * sx), h = Math.round((y1 - y0) * sy), px = new Uint8Array(w * h * 4);
    gl.readPixels(Math.round(x0 * sx), H_ - Math.round(y1 * sy), w, h, gl.RGBA, gl.UNSIGNED_BYTE, px);
    let l = 0, r = 0, g = 0, b = 0;
    for (let i = 0; i < px.length; i += 4) { r += px[i]; g += px[i + 1]; b += px[i + 2]; l += .2126 * px[i] + .7152 * px[i + 1] + .0722 * px[i + 2]; }
    const n = px.length / 4;
    out.roi[name] = { luma: +(l / n).toFixed(2), rgb: [r / n, g / n, b / n].map(v => +v.toFixed(1)) };
  }
  if (!a.keep) for (const k in saved) { if (saved[k] && saved[k].isColor) u[k].value.copy(saved[k]); else u[k].value = saved[k]; }
  else { window.__flareSaved = window.__flareSaved || {}; for (const k in saved) if (!(k in window.__flareSaved)) window.__flareSaved[k] = saved[k]; }   // flare-restore.js puts these back
  return JSON.stringify(out);
})()
