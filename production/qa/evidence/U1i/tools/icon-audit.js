// U1i icon audit: U1's, measuring the icons as the real page carries them (window.__dao.FARM_ICON and farmIcon copied into the module).
(() => {
  const host = document.createElement('div');
  host.style.cssText = 'position:fixed;left:0;top:0;width:240px;height:240px;visibility:hidden';
  document.body.appendChild(host);
  const out = [];
  const farmIcon = window.__dao.farmIcon;
  for (const item of Object.keys(window.__dao.FARM_ICON).map(name => ({ name }))) {
    host.innerHTML = farmIcon(item.name, '');
    const svg = host.firstChild;
    svg.style.cssText = 'width:240px;height:240px';
    let x0 = 99, y0 = 99, x1 = -99, y1 = -99;
    for (const path of svg.querySelectorAll('.ln path, .so path')) {
      const box = path.getBBox();
      const m = path.getCTM(), s = svg.getCTM();
      // corners through the path's own transform (the hammer is turned), back into icon units
      for (const [px, py] of [[box.x, box.y], [box.x + box.width, box.y], [box.x, box.y + box.height], [box.x + box.width, box.y + box.height]]) {
        const pt = new DOMPoint(px, py).matrixTransform(s.inverse().multiply(m));
        x0 = Math.min(x0, pt.x); y0 = Math.min(y0, pt.y); x1 = Math.max(x1, pt.x); y1 = Math.max(y1, pt.y);
      }
    }
    const inner1 = svg.querySelectorAll('.ln path.in:not(.d2)').length;
    const inner2 = svg.querySelectorAll('.ln path.d2').length;
    const outer = svg.querySelectorAll('.ln path:not(.in):not(.d2)').length;
    const solidIn = svg.querySelectorAll('.so path.in:not(.d2)').length;
    out.push([item.name, +x0.toFixed(2), +y0.toFixed(2), +x1.toFixed(2), +y1.toFixed(2), outer, inner1, inner2, solidIn]);
  }
  host.remove();
  return JSON.stringify(out);
})()