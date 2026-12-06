// C1i experiment only (used on stage/page-before.html while choosing the numbers): put a trial glare into the last pass at run time.
// ARGS: {glsl: the statements that replace the old glare lines, r0, r1: radii of the island's air}. The page itself was edited afterwards; this file is kept as the record.
(() => {
  const D = window.__dao, a = ARGS, q = D.dbg.post.final, m = q.material, u = m.uniforms, cam = D.underCamera, V3 = cam.position.constructor;
  const OLD = "c*=exposure*1.08;vec2 sp=(vUv-sunUv)*vec2(asp,1.);float sr=length(sp),ra=atan(sp.y,sp.x);if(shN>.5&&dot(flareC,vec3(1.))>.01)c+=flareC*texture2D(tSh,vUv).r*.34;c+=flareC*(exp(-sr*1.9)*.85*(1.+.28*sin(ra*11.+1.)*sin(ra*5.-time*.03))+exp(-sr*8.)*1.1);c=aces(c);";
  if (!window.__fs0) { window.__fs0 = m.fragmentShader; window.__vs0 = m.vertexShader; }
  if (!window.__fs0.includes(OLD)) return 'old glare lines not found';
  for (const k of ['camR', 'camU', 'camF', 'camC']) u[k] = u[k] || { value: new V3() };
  u.tD = { value: D.dbg.post.depth }; u.flareFg = u.flareFg || { value: 1 }; u.shFg = u.shFg || { value: 1 };
  m.vertexShader = 'varying vec2 vUv;varying vec3 vRay;uniform vec3 camR,camU,camF;void main(){vUv=uv;vRay=camF+position.x*camR+position.y*camU;gl_Position=vec4(position.xy,0.,1.);}';
  m.fragmentShader = window.__fs0.replace('uniform vec3 flareC;', 'uniform vec3 flareC,camC;uniform sampler2D tD;uniform float flareFg,shFg;varying vec3 vRay;').replace(OLD, a.glsl);
  m.needsUpdate = true;
  cam.updateMatrixWorld();
  const e = cam.matrixWorld.elements, tf = Math.tan(cam.fov * Math.PI / 360), ta = tf * cam.aspect;
  u.camR.value.set(e[0] * ta, e[1] * ta, e[2] * ta); u.camU.value.set(e[4] * tf, e[5] * tf, e[6] * tf); u.camF.value.set(-e[8], -e[9], -e[10]);
  u.camC.value.set(e[12], e[13] + 4, e[14]);
  return 'ok';
})()
