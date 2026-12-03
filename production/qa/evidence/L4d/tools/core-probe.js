
(() => { const L = window.__dao.anim.leaves, out = []; for (let v = 0; v < 3; v++) { const g = L.all[v].inst.geometry, ix = g.index.array, r = g.drawRange; let firstLeaf = -1;
    for (let t = r.start; t < r.start + r.count; t += 3) if (ix[t] >= 42) { firstLeaf = (t - r.start) / 3; break; }
    let coreAfter = 0; for (let t = r.start + firstLeaf * 3; t < r.start + r.count; t += 3) if (ix[t] < 42) coreAfter++;
    out.push({ start: r.start, count: r.count, firstLeafTri: firstLeaf, coreTrisAfterFirstLeaf: coreAfter }); } return JSON.stringify(out); })()
