(()=>{const D=window.__dao,r=v=>+v.toFixed(5);return JSON.stringify({koi:D.crit.koi.map(k=>[r(k.ph),r(k.a),r(k.b),r(k.sp)]),
floaters:D.anim.floaters.slice(0,6).map(f=>[r(f.a),r(f.r),r(f.y),r(f.sp)]),clouds:D.anim.clouds.map(c=>[r(c.sp),r(c.r)]),
flies:D.anim.fireflies.items.slice(0,5).map(f=>[r(f.x),r(f.z),r(f.ph)]),leaves:D.anim.fallLeaves.items.slice(0,5).map(l=>[r(l.ph),r(l.v)]),
birds:(D.anim.birds||[]).slice(0,4).map(b=>[r(b.sp||0),r(b.rad||0),r(b.ph||0)]),hens:D.hens.slice(0,3).map(h=>Object.values(h).filter(v=>typeof v=='number').slice(0,4).map(r))})})()