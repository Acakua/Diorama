// C1i: what is drawn along the dock where Tomori sits: for points along the deck's axis (s = distance past N.dockEnd) the first drawn thing under a ray from above,
// its height over the page's deck top (furn.dockY + 0.02 = 0.70, plus the island's bob) and its name. Used to learn where the drawn deck really ends.
(async () => {
  const THREE = await import('three');
  const D = window.__dao, W = D.world, a = W.N.dbank, b = W.N.dockEnd, dl = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / dl, uz = (b[1] - a[1]) / dl;
  let top = D.P.root; while (top.parent) top = top.parent;
  let island = null; top.traverse(o => { if (o.name === 'path ribbon') island = o.parent; });
  const bob = island.position.y, deckTop = .70 + bob, ray = new THREE.Raycaster(); ray.camera = D.underCamera;
  const under = o => { for (let p = o; p; p = p.parent) if (p === D.P.root) return true; return false; };
  const vis = o => { for (let p = o; p; p = p.parent) if (!p.visible) return false; return true; };
  top.updateMatrixWorld(true);
  const rows = [];
  for (const lat of ARGS.lat || [0]) for (let s = ARGS.from; s <= ARGS.to + 1e-6; s += ARGS.step) {
    const x = b[0] + ux * s + uz * lat, z = b[1] + uz * s - ux * lat;
    ray.set(new THREE.Vector3(x, deckTop + .25, z), new THREE.Vector3(0, -1, 0)); ray.far = .6;
    const hits = ray.intersectObject(island, true).filter(h => h.object.isMesh && !under(h.object) && vis(h.object) && !h.object.isInstancedMesh && !/water|pond|grass|flower|mist|haze/i.test(h.object.name + (h.object.userData.owner || '')));
    rows.push([+s.toFixed(3), lat, hits.length ? +(hits[0].point.y - deckTop).toFixed(3) : null, hits.length ? (hits[0].object.name || hits[0].object.userData.owner || 'mesh').slice(0, 22) : '-']);
  }
  return JSON.stringify({ bob: +bob.toFixed(3), tier: D.grow.tier('dock'), rows });
})()
