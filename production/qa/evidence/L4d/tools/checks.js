(() => { const G = window.__dao.growArt, out = {};
  for (const k of ['pathCheck', 'farmPathCheck', 'waterPathCheck', 'campPathCheck', 'sitePathCheck', 'v3bPathCheck', 'meadowPathCheck', 'marksPathCheck']) { try { out[k] = G[k] ? G[k]() : 'none'; } catch (e) { out[k] = 'error ' + e.message; } }
  out.log = (window.__log || []).slice(-8); return JSON.stringify(out); })()