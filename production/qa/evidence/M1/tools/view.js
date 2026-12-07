// M1: where the view is. A shoot.mjs step: {file: 'view.js', label}. Reads only.
// az: the side the camera is on round what it looks at (rad, 0 = +z), polar: 0 = straight down from above, 1.57 = level, 3.14 = straight up from below; dist: metres.
(() => { const v = __dao.cam.view(), dx = v.pos[0] - v.target[0], dy = v.pos[1] - v.target[1], dz = v.pos[2] - v.target[2], d = Math.hypot(dx, dy, dz);
  const A = __dao.agent, r = n => +n.toFixed(3);
  return JSON.stringify({ az: r(Math.atan2(dx, dz)), polar: r(Math.acos(dy / d)), dist: r(d), camY: r(v.pos[1]), target: v.target.map(r), toTomori: r(Math.hypot(v.target[0] - A.x, v.target[2] - A.z)),
    follow: v.follow, cine: v.cine, glide: v.glide, greet: v.greet, shot: v.shot,
    pressed: ['bAnchor', 'bCine', 'bFollow'].filter(id => document.getElementById(id).getAttribute('aria-pressed') === 'true') }); })()
