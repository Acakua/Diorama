
(() => { const art = window.__dao.anim.pathArt; return JSON.stringify(art.stones.map(m => ({name: m.name, count: m.count, visible: m.visible,
  colours: Array.from(m.geometry.attributes.color.array).slice(0, 12).map(v => +v.toFixed(2)), vertices: m.geometry.attributes.position.count,
  vertexColors: m.material.vertexColors, scale: m.instanceMatrix ? Array.from(m.instanceMatrix.array).slice(0, 16).map(v => +v.toFixed(3)) : null}))); })()
