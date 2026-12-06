
(async()=>{const D=__dao,A=ARGS,R=D.dbg.renderer,gl=R.getContext(),W_=gl.drawingBufferWidth,H_=gl.drawingBufferHeight,rows=12,px=new Uint8Array(W_*4);
 const frac=()=>{let black=0;for(let r=0;r<rows;r++){const y=Math.floor((r+.5)*H_/rows);gl.readPixels(0,y,W_,1,gl.RGBA,gl.UNSIGNED_BYTE,px);for(let x=0;x<W_;x+=4)if(px[x*4]+px[x*4+1]+px[x*4+2]<4)black++}return black/(rows*W_/4)};
 let seq=[];const s0=R.setRenderTarget.bind(R);R.setRenderTarget=function(t,...r){if(t&&!seq.includes(t))seq.push(t);return s0(t,...r)};
 if(A.pre)(0,eval)(A.pre);
 let f=0,bad=false;for(;f<A.frames;f++){seq=[];D.bench(1);if(frac()>.2){bad=true;break}if(f%50==0)await new Promise(r=>setTimeout(r,0))}
 R.setRenderTarget=s0;
 const out={found:bad,frame:f,act:D.agent.cur,walking:D.agent.walking,chain:[]};
 if(!bad)return JSON.stringify(out);
 for(const t of seq){const w=t.width,h=t.height,o={size:[w,h],samples:t.samples,type:t.texture.type,fmt:t.texture.format,depthTex:!!t.depthTexture};
   if(t.texture.type===1016||t.texture.type===1015){try{const u=new Uint16Array(w*h*4);R.readRenderTargetPixels(t,0,0,w,h,u);const buf=new Float32Array(u.length);for(let i=0;i<u.length;i++){const v=u[i],e=(v>>10)&31,m=v&1023,s=v>>15?-1:1;buf[i]=e===31?(m?NaN:s*Infinity):e===0?s*m*5.960464477539063e-8:s*(1+m/1024)*Math.pow(2,e-15)}let n=0,inf=0,x0=1e9,x1=-1,y0=1e9,y1=-1,big=0,neg=0;
     for(let i=0;i<buf.length;i+=4){const v=buf[i]+buf[i+1]+buf[i+2];if(!Number.isFinite(v)){if(Number.isNaN(v))n++;else inf++;const p=i/4,x=p%w,y=h-1-Math.floor(p/w);if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}else{if(v>big)big=v;if(buf[i]<0||buf[i+1]<0||buf[i+2]<0)neg++}}
     Object.assign(o,{nan:n,inf,neg,box:x1>=0?[x0,y0,x1,y1]:null,big:+big.toFixed(1)})}catch(e){o.err=String(e).slice(0,80)}}
   out.chain.push(o)}
 window.__seq=seq;
 return JSON.stringify(out)})()
