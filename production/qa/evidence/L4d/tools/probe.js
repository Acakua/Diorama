(()=>{const D=window.__dao,A=D.anim;const out={keys:Object.keys(D).slice(0,60)};
try{out.chimneyTop=A.chimneyTop.toArray().map(v=>+v.toFixed(2));out.high=A.chimneyHigh.toArray().map(v=>+v.toFixed(2));out.low=A.chimneyLow.toArray().map(v=>+v.toFixed(2))}catch(e){out.err=String(e)}
return JSON.stringify(out)})()