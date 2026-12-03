
(() => { const W = window.__dao.W, out = {}; for (const key in W) { const value = W[key]; if (typeof value === 'number' || typeof value === 'string') out[key] = value; } return JSON.stringify(out); })()
