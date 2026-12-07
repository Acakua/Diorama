// M1: how many fragments the scene pass shades, per pixel of the picture, in the order the renderer draws them (overdraw).
// A shoot.mjs step: {file: 'overdraw.js', args: {level, order: 'page' | 'asis' , owners: bool}}.
// Every opaque mesh is drawn once more into a float target with a counting material (it adds 1 where a fragment passes the depth test, and writes depth), in the
// renderer's own order for the real materials (three.js sorts opaque draws by renderOrder, then material id, then depth); cut-out materials keep their map and alpha
// test. Vertex sway (grass, crowns) is not reproduced: the count is a close estimate, not the GPU's own. Transparent draws are left out (they are few and blended).
// order 'asis' uses whatever sort the page has set on the renderer; 'page' = three's default as described. Reads only; the scene is put back as it was.
(async () => { const THREE = await import('three'), D = __dao, A = ARGS || {}, R = D.dbg.renderer, cam = D.underCamera; let scene = D.P.root; while (scene.parent) scene = scene.parent;
  if (A.level) D.perf.setQ(A.level); D.perf.drive(1e-6); for (let i = 0; i < 14; i++) D.bench(1);
  const s = D.perf.stats, size = R.getDrawingBufferSize(new THREE.Vector2()), pr = Math.sqrt((s.Q.mp ? Math.min(1, s.Q.mp * 1e6 / (size.x * size.y)) : 1)) , W = Math.round(size.x * Math.min(s.Q.scale, pr)), H = Math.round(size.y * Math.min(s.Q.scale, pr));
  const rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.FloatType, format: THREE.RGBAFormat, depthBuffer: true, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter });
  const made = new Map(), swapped = [], hidden = [];
  const counter = m => { if (!made.has(m)) { const c = new THREE.MeshBasicMaterial({ color: 0xffffff, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendEquation: THREE.AddEquation, side: m.side, map: m.alphaTest > 0 ? (m.map || null) : null, alphaTest: m.alphaTest > 0 && m.map ? m.alphaTest : 0, fog: false, toneMapped: false });
      c.userData.oid = m.id; made.set(m, c); } return made.get(m); };
  scene.traverseVisible(o => { if (o.isSprite || o.isPoints || o.isLine) { hidden.push(o); return; } if (!o.isMesh || !o.material) return; const ms = Array.isArray(o.material) ? o.material : [o.material];
    if (ms.some(m => m.transparent || !m.visible || m.colorWrite === false)) { hidden.push(o); return; } swapped.push([o, o.material, o.castShadow]); o.material = Array.isArray(o.material) ? ms.map(counter) : counter(ms[0]); });
  for (const o of hidden) o.visible = false;
  const pageSort = (a, b) => a.groupOrder !== b.groupOrder ? a.groupOrder - b.groupOrder : a.renderOrder !== b.renderOrder ? a.renderOrder - b.renderOrder : a.material.userData.oid !== b.material.userData.oid ? a.material.userData.oid - b.material.userData.oid : a.z !== b.z ? a.z - b.z : a.id - b.id;
  const sorts = { page: pageSort, front: (a, b) => a.z !== b.z ? a.z - b.z : a.id - b.id }; if (D.perf.opaqueSort) sorts.asis = (a, b) => D.perf.opaqueSort(a, b, m => m.userData.oid);
  const px = new Float32Array(W * H * 4), auto = R.shadowMap.autoUpdate, bg = scene.background, env = scene.environment; R.shadowMap.autoUpdate = false; scene.background = null;
  const count = sort => { R.setOpaqueSort(sort); R.setRenderTarget(rt); R.setClearColor(0, 0); R.clear(); R.render(scene, cam); R.readRenderTargetPixels(rt, 0, 0, W, H, px); let sum = 0, cover = 0, max = 0; for (let i = 0; i < px.length; i += 4) { const v = px[i]; sum += v; if (v > 0) cover++; if (v > max) max = v; } return { perPixel: +(sum / (W * H)).toFixed(3), perCoveredPixel: +(sum / Math.max(1, cover)).toFixed(3), covered: +(cover / (W * H)).toFixed(3), most: max }; };
  const out = { level: s.level, target: [W, H], draws: swapped.length, orders: {} };
  for (const k of (A.orders || ['page'])) if (sorts[k]) out.orders[k] = count(sorts[k]);
  if (A.owners) { const key = A.orders && A.orders[0] || 'page', groups = new Map(); for (const [o] of swapped) { let ow = ''; for (let p = o; p && !ow; p = p.parent) ow = p.userData.owner || ''; if (!groups.has(ow)) groups.set(ow, []); groups.get(ow).push(o); }
    out.owners = {}; for (const [k, list] of groups) { const keep = list.map(o => o.material.color ? null : null); const mats = new Set(); for (const o of list) for (const m of (Array.isArray(o.material) ? o.material : [o.material])) mats.add(m);
      // only this owner's fragments are counted: every other counting material keeps writing depth but no colour
      for (const c of made.values()) c.colorWrite = mats.has(c); out.owners[k] = count(sorts[key]).perPixel; } for (const c of made.values()) c.colorWrite = true; }
  for (const [o, m, c] of swapped) o.material = m; for (const o of hidden) o.visible = true; R.shadowMap.autoUpdate = auto; scene.background = bg; R.setOpaqueSort(D.perf.opaqueSort ? (a, b) => D.perf.opaqueSort(a, b) : null); R.setRenderTarget(null); rt.dispose(); for (const c of made.values()) c.dispose();
  D.bench(2); D.perf.drive(0);
  return JSON.stringify(out); })()
