(() => {
  const D = window.__dao, C = D.crit, GA = D.growArt;
  GA.hooks.pals(10);
  C.owlOn = true;
  if (C.owl) { C.owl.o.visible = true; if (C.owl.perch) C.owl.perch.visible = true; }
  return 1;
})()