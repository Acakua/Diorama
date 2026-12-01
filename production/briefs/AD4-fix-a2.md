# AD4-fix-a2: shorter, calmer grass around the work areas

The art review `production/art/AD4-review.md` (items 5, 9, 10): tall, high-contrast grass crowds the camp, garden,
coop and dock. Edit only `dao-coi-nuoc.html` in this folder, only inside `function buildGrass(){`. Make exactly this
change, nothing else.

In the grass placement loop, find this exact text:

    o.position.set(x,hAt(x,z)-.01,z);o.rotation.set(0,rand(6.28),0);o.scale.set(rand(.85,1.3),h,rand(.85,1.3));

Replace it with:

    const near=Math.min(rectD(x,z,GARDEN),Math.hypot(x-CAMP.fx,z-CAMP.fz)-1.2,Math.hypot(x-CAMP.tx,z-CAMP.tz)-1.4,Math.hypot(x-COOP[0],z-COOP[1])-1.1,Math.hypot(x-HENS[0],z-HENS[1])-1.45,Math.hypot(x-DECK[0],z-DECK[1])-1.3,Math.hypot(x-CHOP[0],z-CHOP[1])-1),work=.58+.42*sstep(0,1.8,near);o.position.set(x,hAt(x,z)-.01,z);o.rotation.set(0,rand(6.28),0);o.scale.set(rand(.85,1.3),h*work,rand(.85,1.3));

Then, a few characters later in the same loop, find this exact text:

    c.multiplyScalar(rand(.95,1.35));inst.setColorAt(n,c);

Replace it with:

    c.multiplyScalar(lerp(1.12,rand(.95,1.35),work));inst.setColorAt(n,c);

Then run `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` (it must print "0 failed") and `git diff --stat`.
Do not commit. End with a short report: STATUS, FILES CHANGED, VERIFIED.
