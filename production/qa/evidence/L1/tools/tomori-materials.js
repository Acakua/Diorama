// L1: what Tomori's materials are and how their shader takes light. A shoot.mjs step: {file: 'tomori-materials.js'}. Reads only.
(() => { const D = __dao, out = { mats: [], frag: null }, seen = new Set();
  D.V.vrm.scene.traverse(o => { if (!o.isMesh) return; for (const m of Array.isArray(o.material) ? o.material : [o.material]) { if (seen.has(m.uuid)) continue; seen.add(m.uuid);
    const hex = c => c && c.getHexString ? '#' + c.getHexString() : null;
    out.mats.push({ mesh: o.name, name: m.name, type: m.type, outline: !!m.isOutline, color: hex(m.color), shade: hex(m.shadeColorFactor), shift: m.shadingShiftFactor, toony: m.shadingToonyFactor, gi: m.giEqualizationFactor,
      rim: hex(m.parametricRimColorFactor), emissive: hex(m.emissive), ei: m.emissiveIntensity, map: !!m.map, shadeMap: !!m.shadeMultiplyTexture, transparent: m.transparent, hook: !!m.userData.l1 });
    if (!out.frag && m.fragmentShader && /Face|Body|SKIN/i.test(m.name)) { const f = m.fragmentShader; out.frag = f.split('\n').map((l, i) => [i, l]).filter(([i, l]) => /irradiance|RE_Direct|RE_Indirect|shading|shadeColor|giEqualization|getShadow|lights_fragment|ambientLightColor|void main|gl_FragColor|linearstep|toony/i.test(l)).map(([i, l]) => i + ': ' + l.trim().slice(0, 190)); out.fragLen = f.split('\n').length; }
  } });
  return JSON.stringify(out); })()
