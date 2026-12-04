(()=>{const D=window.__dao,U=D.dbg.U,out=[];D.W.wxWant='clear';
for(let i=0;i<=2400;i++){const h=Math.min(23.999,i*0.01);D.setHour(h);const z=U.zen.value,o=U.hor.value,s=U.sunC.value,d=U.sunD.value,m=U.moonD.value;
out.push([h,z.r,z.g,z.b,o.r,o.g,o.b,s.r,s.g,s.b,d.x,d.y,d.z,m.x,m.y,m.z,U.night.value].map(v=>+v.toFixed(5)))}
return JSON.stringify(out)})()