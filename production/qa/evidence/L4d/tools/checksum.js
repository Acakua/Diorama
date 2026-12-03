
(() => { const D = window.__dao, a = D.anim, sum = arr => { let s = 0; for (let i = 0; i < arr.length; i += 7) s = (s * 31 + Math.round(arr[i] * 1000)) % 1000000007; return s; };
  const out = { grass: a.grass ? [a.grass.count, sum(a.grass.instanceMatrix.array)] : null, flowers: a.flowers ? [a.flowers.count, sum(a.flowers.instanceMatrix.array)] : null,
    crowns: a.leaves.all.slice(0, 3).map(A => [A.inst.count, sum(A.m0)]), cards: sum(a.leafShell.instanceMatrix.array), meadow: JSON.stringify(a.meadowPieces).length,
    rngNext: null };
  return JSON.stringify(out); })()
