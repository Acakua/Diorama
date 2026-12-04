(()=>{const D=window.__dao,island=D.crit.koi[0].g.parent,scene=island.parent;let air=null;scene.traverse(o=>{if(o.name=='air')air=o});
if(!air)return 'no air';const g=air.geometry,P=g.attributes.aPos.array,B=g.attributes.aBox.array,C=g.attributes.aCol.array,out={count:g.instanceCount,rows:[]};
for(let i=383;i<445;i++)out.rows.push([i,+P[i*3].toFixed(2),+P[i*3+1].toFixed(2),+P[i*3+2].toFixed(2),+B[i*4].toFixed(3),+B[i*4+3],+C[i*4].toFixed(2),+C[i*4+1].toFixed(2),+C[i*4+2].toFixed(2),+C[i*4+3].toFixed(3)]);
return JSON.stringify(out)})()