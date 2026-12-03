(() => {
      const D = window.__dao;
      const Dp = D.deep;
      return JSON.stringify({
        rock: !!Dp.rock,
        oldKept: Array.isArray(Dp.old) ? Dp.old.length : Dp.old,
        bowlName: Dp.bowl && Dp.bowl.name,
        bowlInScene: !!(Dp.bowl && Dp.bowl.parent),
        errors: (window.__errors || []).slice(-5),
        log: (window.__log || []).slice(-5)
      });
    })()