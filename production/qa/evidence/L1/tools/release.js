// L1: let the island run again after stage.js held it (the time slider is let go, the live frames come back).
(() => { document.getElementById('scrub').dispatchEvent(new Event('change')); __dao.perf.drive(0); return 1; })()
