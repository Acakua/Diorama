(() => { const D = window.__dao, out = []; let scene = D.anim.grass; while (scene.parent) scene = scene.parent;
  scene.traverse(o => { if (o.isMesh && o.material && o.material.uniforms && o.material.uniforms.uIce) { const p = o.geometry.attributes.position; o.updateWorldMatrix(true, false);
    const pick = (x, z) => { let best = 1e9, y = null; for (let i = 0; i < p.count; i++) { const d = Math.hypot(p.getX(i) + o.matrixWorld.elements[12] - x, p.getZ(i) + o.matrixWorld.elements[14] - z); if (d < best) { best = d; y = p.getY(i) + o.matrixWorld.elements[13]; } } return [+y.toFixed(3), +best.toFixed(2)]; };
    out.push({ pond: pick(3.6, 6.2), boathouse: pick(2.0, 7.4), bridge: pick(-2.4, 0.55), dockEnd: pick(3.85, 5.5), mill: pick(8.4, 9.0) }); } });
  const P = D.P, box = {}; 
  return JSON.stringify({ out, agentY: D.agent && D.agent.y }); })()