(() => {
  const D = window.__dao;
  const Dp = D.deep;
  const out = { heartP: Dp.heartP, haloS: Dp.haloS, deepKeys: Object.keys(Dp) };
  if (Dp.heart) {
    Dp.heart.updateWorldMatrix(true, true);
    out.heartWorld = Dp.heart.matrixWorld.elements.slice(12, 15).map(v => +v.toFixed(2));
    out.heartScale = Dp.heart.scale.toArray();
  }
  const bowl = Dp.bowl;
  if (bowl && bowl.geometry) {
    bowl.geometry.computeBoundingBox();
    const box = bowl.geometry.boundingBox;
    out.bowl = [box.min.toArray().map(v => +v.toFixed(2)), box.max.toArray().map(v => +v.toFixed(2))];
    out.bowlPos = bowl.position.toArray();
  }
  const cam = D.camera;
  if (cam) {
    out.cam = [cam.position.toArray().map(v => +v.toFixed(2)), cam.fov];
  }
  return JSON.stringify(out);
})()