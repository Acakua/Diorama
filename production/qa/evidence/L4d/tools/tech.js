
(() => { const D = window.__dao, scene = D.deep.cards.im.parent, R = D.dbg.renderer, lights = [], mats = new Map(), protoOBC = scene.constructor.prototype.onBeforeRender;
  scene.traverse(o => { if (o.isLight) lights.push({ type: o.type, i: +o.intensity.toFixed(2), vis: o.visible, cast: !!o.castShadow, dist: o.distance || 0 });
    const ms = o.material ? (Array.isArray(o.material) ? o.material : [o.material]) : []; let vis = true; for (let p = o; p; p = p.parent) if (!p.visible) vis = false;
    for (const m of ms) { if (!m) continue; const e = mats.get(m.uuid) || { m, n: 0, nv: 0 }; e.n++; if (vis) e.nv++; mats.set(m.uuid, e); } });
  const defaultOBC = new (D.deep.bowl ? D.deep.bowl.material.constructor : Object)().onBeforeCompile;
  const agg = {}; for (const { m, n, nv } of mats.values()) { const custom = m.onBeforeCompile && String(m.onBeforeCompile).length > 30;
    const f = [m.type.replace('Material', ''), m.map ? 'map' : '', m.bumpMap ? 'bump' : '', m.normalMap ? 'normal' : '', m.vertexColors ? 'vc' : '', m.transparent ? 'transp' : '', m.alphaTest ? 'atest' : '', custom ? 'patched' : '',
      m.sheen ? 'sheen' : '', m.clearcoat ? 'clearcoat' : '', m.transmission ? 'transmission' : '', m.side === 2 ? 'double' : '', m.emissiveIntensity > 0 && m.emissive && m.emissive.getHex() ? 'emissive' : ''].filter(Boolean).join(' ');
    const a = agg[f] || (agg[f] = { mats: 0, objs: 0, vis: 0 }); a.mats++; a.objs += n; a.vis += nv; }
  const progs = {}; for (const p of R.info.programs) { const k = p.name || p.type || '?'; progs[k] = (progs[k] || 0) + 1; }
  return JSON.stringify({ lights, agg, progs, nProgs: R.info.programs.length, mem: R.info.memory, shadow: { type: R.shadowMap.type, auto: R.shadowMap.autoUpdate }, pr: R.getPixelRatio(), size: [R.domElement.width, R.domElement.height],
    caps: { maxTex: R.capabilities.maxTextureSize, aniso: R.capabilities.getMaxAnisotropy(), float: R.capabilities.isWebGL2 } }); })()
