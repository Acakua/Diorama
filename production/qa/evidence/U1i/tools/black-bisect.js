
(async()=>{const D=__dao,A=ARGS,R=D.dbg.renderer,gl=R.getContext(),W_=gl.drawingBufferWidth,H_=gl.drawingBufferHeight,rows=12,px=new Uint8Array(W_*4);
 let root=D.V.vrm.scene;while(root.parent)root=root.parent;const cam=D.underCamera;
 const frac=()=>{let black=0;for(let r=0;r<rows;r++){const y=Math.floor((r+.5)*H_/rows);gl.readPixels(0,y,W_,1,gl.RGBA,gl.UNSIGNED_BYTE,px);for(let x=0;x<W_;x+=4)if(px[x*4]+px[x*4+1]+px[x*4+2]<4)black++}return black/(rows*W_/4)};
 // learn the scene target's class and size from the game's own frame
 let rtScene=null;const r0=R.render.bind(R);R.render=function(s,c){if(s===root&&!rtScene)rtScene=R.getRenderTarget();return r0(s,c)};
 if(A.pre)(0,eval)(A.pre);
 let f=0,bad=false;for(;f<A.frames;f++){D.bench(1);if(frac()>.2){bad=true;break}if(f%50==0)await new Promise(r=>setTimeout(r,0))}
 R.render=r0;
 const out={found:bad,frame:f,act:D.agent.cur,walking:D.agent.walking,ag:[D.agent.x,D.agent.y,D.agent.z].map(v=>+(+v).toFixed(2)),rt:rtScene&&[rtScene.width,rtScene.height,rtScene.samples,rtScene.texture.type]};
 if(!bad||!rtScene)return JSON.stringify(out);
 const w=rtScene.width,h=rtScene.height,my=rtScene,u16=new Uint16Array(w*h*4),buf=new Float32Array(w*h*4);
 const count=()=>{cam.layers.enable(1);R.setRenderTarget(my);R.clear();r0(root,cam);R.readRenderTargetPixels(my,0,0,w,h,u16);R.setRenderTarget(null);for(let i=0;i<u16.length;i++){const v=u16[i],e=(v>>10)&31,m=v&1023,s=v>>15?-1:1;buf[i]=e===31?(m?NaN:s*Infinity):e===0?s*m*5.960464477539063e-8:s*(1+m/1024)*Math.pow(2,e-15)}
   let n=0,x0=1e9,x1=-1,y0=1e9,y1=-1,big=0;for(let i=0;i<buf.length;i+=4){const v=buf[i]+buf[i+1]+buf[i+2];if(!Number.isFinite(v)){n++;const p=i/4,x=p%w,y=h-1-Math.floor(p/w);if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}else if(v>big)big=v}
   return{n,box:n?[x0,y0,x1,y1]:null,big:+big.toFixed(1)}};
 out.base=count();out.base2=count();
 const desc=o=>{const p=o.getWorldPosition(new o.position.constructor());return{type:o.type,name:o.name,mat:o.material?(Array.isArray(o.material)?o.material.map(m=>m.type+':'+m.name).join(','):o.material.type+':'+o.material.name):'',pos:p.toArray().map(v=>+v.toFixed(2)),scale:o.scale.toArray().map(v=>+v.toFixed(3)),ro:o.renderOrder,kids:o.children.length,count:o.count}};
 const path=[];let node=root,guard=0;
 if(out.base.n)while(node&&guard++<14){let hit=null;const kids=node.children.filter(c=>c.visible);
   for(const c of kids){c.visible=false;const r=count();c.visible=true;if(r.n===0){hit=c;break}}
   if(!hit){out.stopAt=desc(node);out.kidsTried=kids.length;break}
   path.push(desc(hit));node=hit;if(!hit.children.length)break}
 out.path=path;const last=path.length?node:null;window.__bad=last;
 if(last&&last.material){const ms=Array.isArray(last.material)?last.material:[last.material];out.mats=ms.map(m=>({type:m.type,name:m.name,color:m.color&&m.color.toArray(),emissive:m.emissive&&m.emissive.toArray(),ei:m.emissiveIntensity,opacity:m.opacity,transparent:m.transparent,blending:m.blending,side:m.side,uniforms:m.uniforms?Object.fromEntries(Object.entries(m.uniforms).map(([k,u])=>[k,u.value&&u.value.isTexture?'tex':u.value&&u.value.toArray?u.value.toArray():(u.value!==null&&typeof u.value=='object')?'obj':u.value])):null}))}
 if(last&&last.geometry){const g=last.geometry;out.geo={draw:[g.drawRange.start,g.drawRange.count]};for(const k in g.attributes){const a=g.attributes[k].array;let nan=0;for(let i=0;i<a.length;i++)if(!Number.isFinite(a[i]))nan++;out.geo[k]={n:a.length,nan,size:g.attributes[k].itemSize}}}
 
 return JSON.stringify(out)})()
