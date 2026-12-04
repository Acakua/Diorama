// count the draws of every frame while the page runs by itself; for the frames with the most draws keep who drew (pass / owner / part) and what the island was doing
// ARGS.start: hook and reset; ARGS.read: the report. A frame ends when renderer.info is reset for the next one.
// kinds of frame: s = the shadow map was redrawn, e = something was drawn with a camera that is neither the view nor the sun (the sky being re-read for the lighting: refreshEnv)
(() => { const D = window.__dao, a = ARGS, R = D.dbg.renderer, cam = D.underCamera;
  if (a.start) {
    let scene = null; for (let p = D.anim.houseG; p; p = p.parent) scene = p;
    const S = window.__spike = { frames: 0, kinds: {}, top: {}, typical: null, cur: {}, shadow: 0, other: 0, floor: a.floor || 136 };
    if (!window.__spikeHooked) { window.__spikeHooked = true;
      const direct = R.renderBufferDirect;
      R.renderBufferDirect = function (camera, sc, geometry, material, object) { const S = window.__spike;
        let owner = '', part = ''; for (let p = object; p && p !== scene; p = p.parent) { if (!part && p.name) part = p.name; if (!owner && p.userData && p.userData.owner) owner = p.userData.owner; }
        const pass = camera === cam ? 'scene' : camera.isOrthographicCamera && sc === null ? 'shadow' : 'other'; if (pass === 'shadow') S.shadow++; if (pass === 'other') S.other++;
        const k = pass + ' / ' + (owner || object.type) + ' / ' + part + (object.isInstancedMesh ? ' [inst]' : object.isPoints ? ' [points]' : object.isSprite ? ' [sprite]' : '');
        S.cur[k] = (S.cur[k] || 0) + 1; return direct.apply(this, arguments); };
      const reset = R.info.reset;
      R.info.reset = function () { const S = window.__spike, calls = R.info.render.calls;
        if (calls) { S.frames++; const kind = (S.shadow ? 's' : '-') + (S.other > 3 ? 'e' : '-'), K = S.kinds[kind] || (S.kinds[kind] = { n: 0, sum: 0, max: 0, min: 1e9, hist: {} });
          K.n++; K.sum += calls; K.max = Math.max(K.max, calls); K.min = Math.min(K.min, calls); K.hist[calls] = (K.hist[calls] || 0) + 1;
          const ctx = () => ({ calls, kind, shadow: S.shadow, other: S.other, clock: document.getElementById('clock').textContent, day: D.W.day, line: document.getElementById('line').textContent.slice(0, 70), who: S.cur });
          if (kind === 's-' && (!S.typical || calls < S.typical.calls)) S.typical = ctx();
          if (calls >= S.floor) { const L = S.top[kind] || (S.top[kind] = []); L.push(ctx()); L.sort((x, y) => y.calls - x.calls); if (L.length > 6) L.length = 6; } }
        S.cur = {}; S.shadow = 0; S.other = 0; return reset.apply(this, arguments); }; }
    return 'hooked';
  }
  const S = window.__spike, base = S.typical ? S.typical.who : {};
  const diff = f => { const d = {}; for (const k of new Set([...Object.keys(f.who), ...Object.keys(base)])) { const n = (f.who[k] || 0) - (base[k] || 0); if (n) d[k] = n; } return d; };
  const kinds = {}; for (const k in S.kinds) { const K = S.kinds[k]; kinds[k] = { n: K.n, mean: +(K.sum / K.n).toFixed(1), min: K.min, max: K.max, over150: Object.keys(K.hist).filter(c => +c > 150).reduce((s, c) => s + K.hist[c], 0), hist: K.hist }; }
  const top = {}; for (const k in S.top) top[k] = S.top[k].map(f => ({ ...f, who: undefined, more: diff(f) }));
  return JSON.stringify({ frames: S.frames, kinds, typical: S.typical && { ...S.typical, who: a.who ? S.typical.who : undefined }, top }); })()
