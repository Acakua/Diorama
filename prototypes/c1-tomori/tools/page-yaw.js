
// C1 round 4: from where the camera looks at Tomori, measured round her from her own front (degrees; 0 = from in front, 180 = from behind,
// positive = towards her left), and how high above the horizon. Also which copy of the outfit is drawn.
(() => { const D = window.__dao, AG = D.agent, c = D.underCamera.position, dx = c.x - AG.x, dz = c.z - AG.z;
  let yaw = (Math.atan2(dx, dz) - AG.heading) * 180 / Math.PI; yaw = ((yaw + 540) % 360) - 180;
  const far = !!(D.V.fit && D.V.fit.part.C1_Skirt_L1 && D.V.fit.part.C1_Skirt_L1.visible);
  return JSON.stringify({ yaw: Math.round(yaw), up: Math.round(Math.atan2(c.y - AG.y, Math.hypot(dx, dz)) * 180 / Math.PI), dist: +Math.hypot(dx, c.y - AG.y, dz).toFixed(1), cur: AG.cur, farCopy: far, calls: D.perf.stats.calls, tris: D.perf.stats.tris }); })()
