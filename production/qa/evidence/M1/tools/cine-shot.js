// M1: every composed shot of «Góc phim» for what Tomori is doing now, as the page would cut to it. A shoot.mjs step: {file: 'cine-shot.js', args: {i, mode}}.
// Sets the i-th shot of the list for the mode (stand, walk, air, inside) if the page rates it good, holds the island still, and says how it was rated. Reads and sets the view only.
(() => { const D = __dao, C = D.cam, A = ARGS, AG = D.agent, mode = A.mode || (AG.inside ? 'inside' : AG.walking ? 'walk' : 'stand'), L = C.SHOTS[mode], S = L[A.i];
  if (!S) return JSON.stringify({ none: 1 }); C.map(); C.phase = 0; C.done = true;
  const v = (mode === 'inside' || mode === 'air') ? 4 : C.rate(C.place(S, AG.heading, C.p)); const cam = D.underCamera;
  D.setView(C.place(S, AG.heading, C.p).toArray(), C.aim(S, C.q).toArray()); D.perf.drive(1e-6); for (let i = 0; i < 3; i++) D.bench(1);
  return JSON.stringify({ mode, shot: S[0], a: +S[1].toFixed(2), d: S[2], rate: +v.toFixed(2), cur: AG.cur, walking: !!AG.walking, inside: !!AG.inside }); })()
