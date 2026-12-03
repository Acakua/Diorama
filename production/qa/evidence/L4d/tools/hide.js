
(() => { if (!document.getElementById('pt-hide')) { const s = document.createElement('style'); s.id = 'pt-hide'; s.textContent = 'body>*:not(canvas){visibility:hidden!important}'; document.head.appendChild(s); } return 1; })()
