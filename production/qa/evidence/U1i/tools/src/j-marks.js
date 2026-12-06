/* ---------- signs on the island (U1): wooden boards that follow a 3D point ---------- */
// Every sign (a workplace's basket, a shard, a chipped tower, a guest) is one button in #pins. Each frame its point is projected and the button is
// moved with `translate` only. A sign stands over its point with its tip on it; near an edge, under Nao's slip or the night banner, or where
// it would cover another sign, it stands beside the point instead (data-side). A guest still outside the view is a badge at the edge.
const Signs={list:[],live:[],says:[],
  add(p,icon,click,kind=''){const b=document.createElement('button');b.className='sign'+(kind?' '+kind:'');b.hidden=true;
    b.innerHTML=kind=='guest'?farmIcon(icon,'s24')+'<span class="txt"><span class="nm"></span><span class="tm"></span></span>':farmIcon(icon,'s22')+'<b></b><span class="full" hidden></span><span class="tm" hidden></span>';
    b.onclick=click;$('pins').append(b);
    const m={p,b,kind,n:b.querySelector(kind=='guest'?'.nm':'b'),f:b.querySelector('.full'),t:b.querySelector('.tm'),x:0,y:0,w:0,h:0,side:'',away:'',tr:'',dirty:true};this.list.push(m);return m},
  /** Turns sign m on or off and sets its number (or name), its short tag, an amber badge («đầy», «chín») and what a screen reader hears. */
  set(m,on,num='',tag='',label='',full='',held=false){if(m.b.hidden===on){m.b.hidden=!on;m.dirty=true}if(!on)return;const t=String(num);
    if(m.n.textContent!==t){m.n.textContent=t;m.dirty=true}
    if(m.t.textContent!==tag){m.t.textContent=tag;if(m.kind!='guest')m.t.hidden=!tag;m.dirty=true}
    if(m.f&&m.f.textContent!==full){m.f.textContent=full;m.f.hidden=!full;m.dirty=true}
    if(m.b.classList.contains('held')!==held){m.b.classList.toggle('held',held);m.dirty=true}
    if(m.b.getAttribute('aria-label')!==label){m.b.setAttribute('aria-label',label);m.b.title=label}},
  box(m,side,o){const x=m.x,y=m.y,w=m.w,h=m.h;
    if(side=='right'){o[0]=x+11;o[1]=y-h/2;o[2]=x+11+w;o[3]=y+h/2}else if(side=='left'){o[0]=x-11-w;o[1]=y-h/2;o[2]=x-11;o[3]=y+h/2}else{o[0]=x-w/2;o[1]=y-9-h;o[2]=x+w/2;o[3]=y-9}return o},
  /** Every frame. Layout is read only for a sign whose words changed and, a few times a second, for the papers a sign must keep off. */
  place(){const L=this.live,W_=innerWidth,H_=innerHeight,edge=W_<=700?12:8,bx=this.bx||(this.bx=[0,0,0,0]),keep=this.keep||(this.keep=[]);L.length=0;
    const now=performance.now();
    if(!(now-this.keepAt<250)){this.keepAt=now;keep.length=0;const fixed=this.fixed||(this.fixed=[$('slip'),$('dawn'),$('nightHud'),$('notice'),$('status'),document.querySelector('#hud .tools'),$('clock'),$('line'),document.querySelector('.speed')]);   // papers and glass a sign never sits under, and the strip that belongs to the clock and Tomori's line
      for(const e of fixed){if(e&&!e.hidden){const r=e.getBoundingClientRect();if(r.width)keep.push([r.left-6,r.top-6,r.right+6,r.bottom+6])}}}
    for(const m of this.list){if(m.b.hidden)continue;pickA.copy(m.p);pickA.y+=island.position.y;pickA.project(camera);
      const behind=pickA.z>1,x=(pickA.x*.5+.5)*W_,y=(-pickA.y*.5+.5)*H_;let away='';
      if(m.kind=='guest'){if(behind||x<28||y<40||y>H_-40)away=behind?(pickA.x>0?'left':'right'):'left';else if(x>W_-28)away='right'}   // behind the camera the projection is mirrored
      else if(behind||Math.abs(pickA.x)>1.1||Math.abs(pickA.y)>1.1){if(m.b.style.visibility!=='hidden')m.b.style.visibility='hidden';continue}
      if(m.b.style.visibility)m.b.style.visibility='';
      if(m.away!==away){m.away=away;m.b.classList.toggle('away',!!away);if(away)m.b.dataset.away=away;else delete m.b.dataset.away;m.dirty=true}
      if(m.dirty){m.dirty=false;m.w=m.b.offsetWidth;m.h=m.b.offsetHeight}
      if(away){m.x=away=='left'?12:W_-12;m.y=clamp(behind?H_*.5:y,96,H_-96);m.side='';this.move(m);continue}
      m.x=x;m.y=y;L.push(m)}
    L.sort((a,b)=>a.y-b.y);
    const cut=(o,q)=>o[0]<q[2]+4&&o[2]>q[0]-4&&o[1]<q[3]+4&&o[3]>q[1]-4,
      kept=o=>{for(const k of keep)if(o[0]<k[2]&&o[2]>k[0]&&o[1]<k[3]&&o[3]>k[1])return true;return false},
      hit=(i,o,skip=-1)=>{if(kept(o))return true;for(let j=0;j<i;j++)if(j!==skip&&cut(o,L[j].bb))return true;return false},
      out=o=>o[0]<edge||o[2]>W_-edge||o[1]<edge,b2=this.b2||(this.b2=[0,0,0,0]);
    for(let i=0;i<L.length;i++){const m=L[i],bb=m.bb||(m.bb=[0,0,0,0]);
      // keep the side it had while that side still works, so a turning island does not make a sign hop back and forth
      const order=m.side=='right'?['right','','left']:m.side=='left'?['left','','right']:['','right','left'];let side=null;
      for(const s of order){this.box(m,s,bx);if(!out(bx)&&!hit(i,bx)){side=s;break}}
      if(side===null){   // every side is taken: ask the one sign in the way to stand on another of its sides
        ask:for(const s of order){this.box(m,s,bx);if(out(bx)||kept(bx))continue;let j=-1,n=0;for(let q=0;q<i;q++)if(cut(bx,L[q].bb)){j=q;n++}if(n!==1)continue;
          const o=L[j];for(const alt of['','right','left']){if(alt===o.side)continue;this.box(o,alt,b2);if(out(b2)||cut(b2,bx)||hit(i,b2,j))continue;
            o.side=alt;this.box(o,alt,o.bb);this.move(o);side=s;break ask}}}
      if(side===null){   // still none: stay over the point, slide inside the edges, and step down a little at a time past whatever is in the way
        side='';this.box(m,'',bx);const dx=bx[0]<edge?edge-bx[0]:bx[2]>W_-edge?W_-edge-bx[2]:0;m.x+=dx;if(bx[1]<edge)m.y+=edge-bx[1];
        for(let n=0;n<28;n++){this.box(m,'',bx);if(!hit(i,bx))break;const k=keep.find(k=>bx[0]<k[2]&&bx[2]>k[0]&&bx[1]<k[3]&&bx[3]>k[1]);m.y=k?k[3]+m.h+10:m.y+8}}   // under a paper: straight to its lower edge
      m.side=side;this.box(m,side,bb);this.move(m)}
    this.placeSays(W_,H_)},
  move(m){if(m.b.dataset.side!==m.side){if(m.side)m.b.dataset.side=m.side;else delete m.b.dataset.side}
    const tr=m.x.toFixed(1)+'px '+m.y.toFixed(1)+'px';if(tr!==m.tr){m.tr=tr;m.b.style.translate=tr}},
  /** The answer to a press stands on the sign that was pressed: a small solid paper at island point p for a few seconds, never text drifting over the leaves. */
  say(p,html,sec=3.2){let q=this.says.find(s=>s.p===p);
    if(!q){const el=document.createElement('div');el.className='paper notice at';el.setAttribute('role','status');$('pins').append(el);q={p,el,w:0,h:0};this.says.push(q)}
    q.el.innerHTML=html;q.el.hidden=false;q.till=performance.now()+sec*1000;q.w=q.el.offsetWidth;q.h=q.el.offsetHeight;this.placeSays(innerWidth,innerHeight);return q},
  placeSays(W_,H_){const now=performance.now();for(const q of this.says){if(q.el.hidden)continue;if(now>q.till){q.el.hidden=true;continue}
      pickA.copy(q.p);pickA.y+=island.position.y;pickA.project(camera);
      // it slides rather than leave the view, and steps below Nao's slip rather than cover it
      let x=clamp((pickA.x*.5+.5)*W_,12+q.w/2,Math.max(12+q.w/2,W_-12-q.w/2)),y=clamp((-pickA.y*.5+.5)*H_,q.h+76,H_-40);
      for(const k of this.keep||[])if(x-q.w/2<k[2]&&x+q.w/2>k[0]&&y-64-q.h<k[3]&&y-64>k[1])y=k[3]+q.h+70;
      q.el.style.translate=x.toFixed(1)+'px '+y.toFixed(1)+'px'}},
  clear(){for(const q of this.says)q.el.hidden=true}
};
addEventListener('resize',()=>{for(const m of Signs.list)m.dirty=true;Signs.keepAt=0});   // a phone's signs are taller: measure them again
/* ---------- marks beyond the workplaces (I2, I3) ---------- */
// Things on the island that one click picks up, mends or opens: shards at the rim, a chipped tower, a guest. They are signs like the workplaces'.
const Marks={syncT:0,
  /** Every frame, once the camera is set: what moves in the scene, the state a few times a second, then every sign. */
  frame(dt){Dawn.frame(dt);Guest.frame(dt);this.syncT-=dt;if(this.syncT<=0){this.syncT=.2;Dawn.sync();Guest.sync();Slip.render()}Signs.place()},
  add(p,icon,click,kind){return Signs.add(p,icon,click,kind)},
  show(m,on,num='',tag='',label=''){Signs.set(m,on,num,tag,label)},
  /** The answer to a press, on the thing that was pressed. */
  pop(p,text){Signs.say(p,farmIcon(/tinh thể/.test(text)?'crystal':/xu/.test(text)?'coin':'check','s22'+(/tinh thể|xu/.test(text)?'':' mono'))+'<b class="num">'+UI.esc(text)+'</b>')}};