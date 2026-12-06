
// U1i round 2: the black frame. Tomori waters the garden, rain starts, she walks to shelter under her rain shield. Each frame is drawn by the game's
// own frame function; the scene target is read back for NaN texels and the canvas for black. Observations only.
(async()=>{const D=__dao,A=ARGS,R=D.dbg.renderer,gl=R.getContext(),W_=gl.drawingBufferWidth,H_=gl.drawingBufferHeight,rows=12,px=new Uint8Array(W_*4);
 const frac=()=>{let black=0;for(let r=0;r<rows;r++){const y=Math.floor((r+.5)*H_/rows);gl.readPixels(0,y,W_,1,gl.RGBA,gl.UNSIGNED_BYTE,px);for(let x=0;x<W_;x+=4)if(px[x*4]+px[x*4+1]+px[x*4+2]<4)black++}return black/(rows*W_/4)};
 let rt=null;const s0=R.setRenderTarget.bind(R);R.setRenderTarget=function(t,...r){if(t&&!rt&&t.depthTexture)rt=t;return s0(t,...r)};
 D.perf.setQ(A.q||'high');D.W.wxWant='';for(let i=0;i<6;i++){D.bench(50);await new Promise(r=>setTimeout(r,0))}
 D.setHour(8.2);D.settle(40);D.bench(5);
 const out={q:D.perf.stats.level,buf:[W_,H_],start:{act:D.agent.cur,inside:D.agent.inside,at:[D.agent.x,D.agent.z].map(v=>+v.toFixed(2))},frames:A.frames,nanFrames:0,nanTexels:0,blackFrames:0,worstBlack:0,firstBlack:-1,lastBlack:-1,outside:0};
 D.W.wxWant='rain';let u=null;
 for(let f=0;f<A.frames;f++){D.bench(1);const b=frac();if(b>.02){out.blackFrames++;if(out.firstBlack<0)out.firstBlack=f;out.lastBlack=f}if(b>out.worstBlack)out.worstBlack=+b.toFixed(3);
   if(!D.agent.inside)out.outside++;
   if(rt){const w=rt.width,h=rt.height;u=u||new Uint16Array(w*h*4);R.readRenderTargetPixels(rt,0,0,w,h,u);R.setRenderTarget(null);let n=0;for(let i=0;i<u.length;i+=4){if(((u[i]>>10)&31)===31||((u[i+1]>>10)&31)===31||((u[i+2]>>10)&31)===31)n++}if(n){out.nanFrames++;out.nanTexels+=n}}
   if(f%25==0)await new Promise(r=>setTimeout(r,0))}
 R.setRenderTarget=s0;out.rt=rt&&[rt.width,rt.height,rt.samples];out.end={act:D.agent.cur,inside:D.agent.inside};D.W.wxWant='';
 return JSON.stringify(out)})()
