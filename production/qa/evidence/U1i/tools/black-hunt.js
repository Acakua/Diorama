
(async()=>{const D=__dao,A=ARGS,gl=D.dbg.renderer.getContext(),W_=gl.drawingBufferWidth,H_=gl.drawingBufferHeight,rows=12,px=new Uint8Array(W_*4);
 let worst=0,n=0,first=-1,last=-1,box=null;const acts={};
 if(A.pre)(0,eval)(A.pre);
 for(let f=0;f<A.frames;f++){if(A.each)(0,eval)(A.each);D.bench(1);let black=0,minx=1e9,maxx=-1,miny=1e9,maxy=-1;
   for(let r=0;r<rows;r++){const y=Math.floor((r+.5)*H_/rows);gl.readPixels(0,y,W_,1,gl.RGBA,gl.UNSIGNED_BYTE,px);
     for(let x=0;x<W_;x+=4){if(px[x*4]+px[x*4+1]+px[x*4+2]<4){black++;if(x<minx)minx=x;if(x>maxx)maxx=x;if(y<miny)miny=y;if(y>maxy)maxy=y}}}
   const frac=black/(rows*W_/4);acts[D.agent.cur]=(acts[D.agent.cur]||0)+1;if(frac>worst){worst=frac;box=[minx,miny,maxx,maxy]}
   if(frac>.02){n++;if(first<0)first=f;last=f}
   if(f%50==0)await new Promise(r=>setTimeout(r,0))}
 return JSON.stringify({buf:[W_,H_],frames:A.frames,worst:+worst.toFixed(4),black:n,first,last,box,acts,q:D.perf.stats.level})})()
