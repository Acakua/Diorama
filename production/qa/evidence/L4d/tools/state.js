(() => {
  const D = window.__dao;
  const errors = (window.__errors || []).slice(-6);
  return JSON.stringify({ errors, log: (window.__log || []).slice(-6) });
})()