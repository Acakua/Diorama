// M1: is the picture the same? The scene pass is drawn twice from one and the same state of the island (nothing steps between the two draws) into a float target,
// once each way, and the two are compared value by value (linear light, before any post-processing). A shoot.mjs step: {file: 'identity.js', args: {level}}.
//   lights: the five point lights in the lighting (as before M1) against taken out of it (as M1 does while all five are dark).
//   sky:    the sky drawn first over the whole picture without a depth test (as before M1) against drawn last at the far plane.
// Reads only; every setting is put back.
(async () => { const THREE = await import('three'), D = __dao, A = ARGS || {}, R = D.dbg.renderer, cam = D.underCamera, L = D.lean; let scene = D.P.root; while (scene.parent) scene = scene.parent;
  if (A.level) D.perf.setQ(A.level); const sleep = ms => new Promise(r => setTimeout(r, ms)); for (let i = 0; i < 200 && !(L.ready && !L.q.length); i++) await sleep(100);
  D.perf.drive(1e-6); for (let i = 0; i < 6; i++) D.bench(1);
  const W = 960, H = 540, rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.FloatType, depthBuffer: true }), a = new Float32Array(W * H * 4), b = new Float32Array(W * H * 4), auto = R.shadowMap.autoUpdate; R.shadowMap.autoUpdate = false;
  const draw = px => { R.setRenderTarget(rt); R.setClearColor(0, 1); R.clear(); R.render(scene, cam); R.readRenderTargetPixels(rt, 0, 0, W, H, px); };
  const diff = () => { let max = 0, n = 0, sum = 0, big = 0; for (let i = 0; i < a.length; i++) { if ((i & 3) === 3) continue; const d = Math.abs(a[i] - b[i]); sum += d; if (d > max) max = d; if (d > 0) n++; if (d > 1 / 255) big++; } return { maxAbs: +max.toFixed(6), meanAbs: +(sum / (W * H * 3)).toExponential(2), valuesThatDiffer: n, valuesOver1in255: big, values: W * H * 3 }; };
  const out = { level: D.perf.stats.level, hour: document.getElementById('clock').textContent, target: [W, H], intensities: L.pl.map(l => +l.intensity.toFixed(4)) };
  // lights
  const vis = L.pl.map(l => l.visible); for (const l of L.pl) l.visible = true; draw(a); draw(a); for (const l of L.pl) l.visible = false; draw(b); draw(b); out.lights = diff(); L.pl.forEach((l, i) => { l.visible = vis[i]; });
  // sky
  let sky = null; scene.traverse(o => { if (o.isMesh && o.renderOrder === 1e3 && o.material.isShaderMaterial) sky = o; });
  if (sky) { const late = sky.material, early = new THREE.ShaderMaterial({ side: late.side, depthWrite: false, depthTest: false, uniforms: late.uniforms, vertexShader: late.vertexShader.replace('gl_Position.z=gl_Position.w;', ''), fragmentShader: late.fragmentShader });
    draw(a); draw(a); sky.material = early; sky.renderOrder = -10; draw(b); draw(b); out.sky = diff(); sky.material = late; sky.renderOrder = 1e3; early.dispose(); }
  // the same draw twice, as a check of the method (must be zero)
  draw(a); draw(b); out.sameTwice = diff();
  R.shadowMap.autoUpdate = auto; R.setRenderTarget(null); rt.dispose(); D.bench(2); D.perf.drive(0);
  return JSON.stringify(out); })()
