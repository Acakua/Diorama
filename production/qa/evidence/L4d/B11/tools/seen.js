// can a thing be seen from outside? It is drawn flat magenta for a moment and the magenta pixels of the finished frame are counted, from ARGS.n sides at ARGS.rings of [distance, height]
// ARGS.what: 'ember' (the hearth's embers). The count with the thing hidden is the picture's own magenta (there should be none).
(() => { const D = window.__dao, a = ARGS, R = D.dbg.renderer, gl = R.getContext(), W = D.world, w = gl.drawingBufferWidth, h = gl.drawingBufferHeight, o = D.anim.ember, keep = o.material, par = o.parent;
  const flat = new keep.constructor(); flat.color.set('#000000'); flat.emissive.set('#ff00ff'); flat.emissiveIntensity = 40; flat.roughness = 1;
  const count = () => { D.bench(2); const px = new Uint8Array(w * h * 4); gl.readPixels(0, 0, w, h, gl.RGBA, gl.UNSIGNED_BYTE, px); let n = 0; for (let i = 0; i < px.length; i += 4) if (px[i] > 150 && px[i + 2] > 150 && px[i + 1] < px[i] * .55) n++; return n; };
  const t = [W.H.x, W.H.y + 1.2, W.H.z], out = []; if (a.h !== undefined) D.setHour(a.h); D.perf.drive(1e-6); D.toggleRoof(!!a.roof); D.settle(5);
  for (const [d, up] of a.rings) for (let i = 0; i < a.n; i++) { const an = i / a.n * 6.2832; D.setView([t[0] + Math.cos(an) * d, t[1] + up, t[2] + Math.sin(an) * d], t);
    o.material = flat; o.visible = true; const on = count(); o.visible = false; const off = count(); o.visible = true; o.material = keep; out.push(on + '/' + off); }
  D.toggleRoof(false); D.settle(5); D.perf.drive(0);
  return JSON.stringify({ parent: par.name, inner: D.anim.ember.parent.name, roofUp: !!a.roof, 'magenta with/without': out.join(' ') }); })()
