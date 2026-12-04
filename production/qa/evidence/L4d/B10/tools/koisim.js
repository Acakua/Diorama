
// how close any two visible koi come, and how hard they turn: sample over real frames for ARGS seconds
(async () => { const D = window.__dao, K = D.crit.koi, secs = ARGS; let min = 9, under18 = 0, under26 = 0, n = 0, turn = 0, sharp = 0, moved = 0; const t0 = performance.now(), last = K.map(k => k.g.rotation.y), lp = K.map(k => [k.g.position.x, k.g.position.z]);
  while (performance.now() - t0 < secs * 1000) { await new Promise(r => requestAnimationFrame(r)); const V = K.filter(k => k.g.visible); n++;
    let m = 9; for (let i = 0; i < V.length; i++) for (let j = i + 1; j < V.length; j++) m = Math.min(m, Math.hypot(V[i].g.position.x - V[j].g.position.x, V[i].g.position.z - V[j].g.position.z));
    min = Math.min(min, m); if (m < .18) under18++; if (m < .26) under26++;
    K.forEach((k, i) => { let d = k.g.rotation.y - last[i]; d = Math.atan2(Math.sin(d), Math.cos(d)); turn += Math.abs(d); if (Math.abs(d) > .5) sharp++; last[i] = k.g.rotation.y; moved += Math.hypot(k.g.position.x - lp[i][0], k.g.position.z - lp[i][1]); lp[i] = [k.g.position.x, k.g.position.z]; }); }
  return JSON.stringify({ frames: n, closest: +min.toFixed(3), under018: +(under18 / n * 100).toFixed(1) + '%', under026: +(under26 / n * 100).toFixed(1) + '%', turnPerUnit: +(turn / moved).toFixed(2), sharpTurns: sharp }); })()
