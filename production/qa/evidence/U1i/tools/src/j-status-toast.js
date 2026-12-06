const Status={ready:false,vals:null,osig:-1,sendable:0,dsig:'',
  init(){
    const res=$('stRes');this.nodes=Object.create(null);
    for(const c of res.querySelectorAll('[data-k]')){const k=c.dataset.k;this.nodes[k]=c.querySelector('b');this.nodes[k+'Gain']=c.querySelector('.gain');this.nodes[k+'Chip']=c}
    this.nodes.stNext=$('stNext');this.nodes.lv=$('stLv');this.nodes.lvB=this.nodes.lv.querySelector('b');
    const menu=$('menu'),help=$('help'),bMenu=$('bMenu'),bMore=$('bMore'),bHelp=$('bHelp');
    const closeMenu=ret=>{if(menu.hidden)return;menu.hidden=true;bMenu.setAttribute('aria-expanded','false');bMore.setAttribute('aria-expanded','false');UI.sheet();if(ret)(UI.narrow()?bMore:bMenu).focus()};
    const closeHelp=()=>{if(help.hidden)return;help.hidden=true;bHelp.setAttribute('aria-expanded','false');UI.sheet()};
    const openMenu=level=>{closeHelp();menu.dataset.level=level;menu.hidden=false;bMenu.setAttribute('aria-expanded','true');bMore.setAttribute('aria-expanded','true');UI.sheet()};
    const openHelp=()=>{closeMenu();help.hidden=false;bHelp.setAttribute('aria-expanded','true');UI.sheet()};
    this.closeMenu=closeMenu;this.closeHelp=closeHelp;
    bMenu.onclick=()=>{menu.hidden?openMenu('settings'):closeMenu()};
    bMore.onclick=()=>{menu.hidden?openMenu('first'):closeMenu()};   // on a phone «Thêm» is five named rows; every setting lives one step in
    bHelp.onclick=()=>{help.hidden?openHelp():closeHelp()};
    // a row that leads somewhere closes the menu; the two that move inside it, and the reset box, keep it open
    const stay=['mSettings','mBack','bReset','resetCancel','resetNext','resetGo','mAnchor','mCine','mFollow'];
    for(const b of menu.querySelectorAll('button'))if(!stay.includes(b.id))b.addEventListener('click',()=>closeMenu());
    $('mSettings').onclick=()=>{menu.dataset.level='settings'};$('mBack').onclick=()=>{menu.dataset.level='first'};
    $('mJournal').onclick=()=>$('bJournal').click();$('mHelp').onclick=()=>openHelp();
    for(const[m,b]of[['mAnchor','bAnchor'],['mCine','bCine'],['mFollow','bFollow']])$(m).onclick=()=>{$(b).click();this.views()};
    $('bHelpGuide').onclick=()=>{closeHelp();if($('ledger').hidden)$('bLedger').click();$('lGuide').hidden=false;$('lGuide').scrollIntoView({block:'start'})};
    addEventListener('pointerdown',e=>{if(!menu.hidden&&!menu.contains(e.target)&&!bMenu.contains(e.target)&&!bMore.contains(e.target))closeMenu();if(!help.hidden&&!help.contains(e.target)&&!bHelp.contains(e.target)&&!menu.contains(e.target))closeHelp()});
    addEventListener('keydown',e=>{if(e.key=='Escape'){document.body.classList.remove('revealing');if(Grow.ledgerAsideTimer){clearTimeout(Grow.ledgerAsideTimer);Grow.ledgerAsideTimer=null}if(!menu.hidden)closeMenu(true);if(!help.hidden)closeHelp()}});
    const sync=()=>{for(const id of['bSound','bRoof','bHat']){const b=$(id),v=b.getAttribute('aria-pressed')==='true'?'true':'false';if(b.getAttribute('aria-checked')!==v)b.setAttribute('aria-checked',v)}};
    sync();new MutationObserver(sync).observe(menu,{attributes:true,attributeFilter:['aria-pressed'],subtree:true});
    addEventListener('resize',()=>{UI.sheet();this.vals=null});
    this.ready=true;
  },
  /** The three views of «Thêm» mirror the three square buttons of the desk toolbar. */
  views(){for(const[m,b]of[['mAnchor','bAnchor'],['mCine','bCine'],['mFollow','bFollow']])setPressed($(m),$(b).getAttribute('aria-pressed')==='true')},
  gain(k,n){const el=this.nodes[k+'Gain'];if(!el)return;el.textContent='+'+n;el.classList.remove('on');void el.offsetWidth;el.classList.add('on')},
  /** The day line: season, weather and Tomori's mood, each with its picture. Drawn again only when the words change. */
  day(){const si=Math.max(0,Sea.cur),wx=Wx.label(),mood=moodLabel(),sig=W.day+'|'+si+'|'+wx+'|'+mood;if(sig===this.dsig)return;this.dsig=sig;
    const WI={'nắng':'sun','trời quang':hour>5.6&&hour<18.6?'sun':'moon','nhiều mây':'cloud','trời âm u':'cloud','mưa':'rain','giông':'storm','tuyết rơi':'snow','sương mù':'fog'};
    $('stDay').innerHTML=farmIcon(['spring','sun','autumn','snow'][si],'s18')+'<span>'+WEEK[(W.day-1)%7]+' · ngày '+W.day+' · mùa '+SEAW[si]+'</span><span class="sep"></span>'+farmIcon(WI[wx]||'cloud','s18')+'<span>'+wx+'</span><span class="sep mood"></span>'+farmIcon('heart','s16 mood')+'<span class="mood">'+mood+'</span>'},
  tick(){
    if(!this.ready)this.init();
    const c=Math.floor(W.coins||0),y=Math.floor(W.def.cry||0),wd=Math.floor(W.wood||0),wm=woodMax(),pk=Math.floor(W.stock||0),fi=Math.floor(W.fish||0),eg=Math.floor(W.eggs||0),po=Math.floor(W.potions||0);
    let osig=W.orders.length;
    for(const o of W.orders){osig=osig*31+o.id;for(const k in o.need)osig=osig*31+Orders.have(k)}
    const night=Def.on?2:W.def.calm?1:Dawn.quiet(),left=Box.waiting(),hz=left?null:Box.horizon(),hzT=hz?'Giỏ '+ING[hz.first.k]+' đầy sau '+span(hz.first.ms):'',p=this.vals,
      lv=W.grow.lv,need=lv>=GROW.levels.length?-1:Math.max(0,GROW.levels[lv]-Grow.points()),
      // while Nao's slip or the news is open they say what waits, and while a guest's card is open it gives the forecast itself: the line would say it twice
      quiet=(Slip.open||!$('dawn').hidden?2:0)+(Guest.open?1:0);
    if(p&&p[0]===c&&p[1]===y&&p[2]===wd&&p[3]===wm&&p[4]===pk&&p[5]===fi&&p[6]===eg&&p[7]===po&&p[8]===osig&&p[9]===night&&p[10]===left&&p[11]===lv&&p[12]===need&&p[13]===hzT&&p[14]===quiet)return;
    if(p){if(c>p[0])this.gain('coins',c-p[0]);if(y>p[1])this.gain('cry',y-p[1])}
    const n=this.nodes,num=(k,v,html)=>{const el=n[k];if(el.dataset.v!==String(html||v)){el.dataset.v=String(html||v);if(html)el.innerHTML=html;else el.textContent=v}
      const chip=n[k+'Chip'];if(chip&&chip.classList.contains('goods')&&chip.classList.contains('none')!==!v)chip.classList.toggle('none',!v)};   // an empty store dims its picture, never its figures
    num('coins',c);num('cry',y);num('wood',wd,wd+'<small>/'+wm+'</small>');num('stock',pk);num('fish',fi);num('eggs',eg);num('potions',po);
    const lvText='Cấp '+lv;if(n.lvB.textContent!==lvText)n.lvB.textContent=lvText;
    const lvTitle=lv>=GROW.levels.length?'Cấp đảo · cao nhất':'Cấp đảo · còn '+need+' điểm lên cấp '+(lv+1);
    if(n.lv.title!==lvTitle)n.lv.title=lvTitle;
    if(osig!==this.osig){let ready=0;for(const o of W.orders)if(Orders.can(o)==='')ready++;this.sendable=ready;this.osig=osig}
    let next=[];
    if(left)next.push(['basket',left+' chỗ chờ thu']);else if(hzT&&!(quiet&1))next.push(['basket',hzT]);
    next.push(['order',this.sendable?this.sendable+' đơn gửi được':W.orders.length?W.orders.length+' đơn đang chờ':'Chưa có đơn nào']);
    next.push([night===2?'ghost':'moon',night===2?'đang đêm':night===1?'đêm yên':night?String(night).replace(/^[\s·]+/,''):'ma sương tới lúc 21:00']);
    if(UI.narrow()&&next.length>2)next=[next[0],next[next.length-1]];   // a phone keeps the first thing to do and when night comes
    const hide=quiet>=2,html=hide?'':next.map(([i,t])=>'<span>'+farmIcon(i,'s16')+t+'</span>').join('');
    if(n.stNext.hidden!==hide)n.stNext.hidden=hide;
    if(n.stNext.dataset.v!==html){n.stNext.dataset.v=html;n.stNext.innerHTML=html}
    this.vals=[c,y,wd,wm,pk,fi,eg,po,osig,night,left,lv,need,hzT,quiet];
  }
};
/* One notice slip at the top centre, one at a time (U1). While a trade is open (a guest's card, a workplace's card, Nao's slip) only that
   trade answers: whatever else happens waits its turn here and is in the journal already. */
const Toast={
  q:[],cur:null,tm:0,held:[],holdTimer:0,ICON:{gold:'coin',violet:'crystal',info:'bell'},
  view:(()=>{const v=$('bView');if(!v)return()=>{};const set=q=>{v.setAttribute('aria-checked',q?'true':'false');v.setAttribute('aria-pressed',q?'true':'false');document.body.classList.toggle('viewMode',q);try{localStorage.setItem('dao-view',q?'1':'0')}catch(e){}};let q=false;try{q=localStorage.getItem('dao-view')==='1'}catch(e){}set(q);v.addEventListener('click',()=>set(v.getAttribute('aria-checked')!=='true'));return set})(),
  busy(){return Guest.open||!!Card.s||Slip.open||!$('dawn').hidden},
  show(t,kind='info',sec=4){if((this.cur&&this.cur.t===t)||this.q.some(m=>m.t===t))return;this.q.push({t,kind,sec});if(this.q.length>3)this.q.shift();this.next()},
  next(){if(this.cur||!this.q.length)return;clearTimeout(this.tm);if(this.busy()){this.tm=setTimeout(()=>this.next(),1500);return}
    const el=$('notice'),m=this.cur=this.q.shift();el.dataset.kind=m.kind;el.innerHTML=farmIcon(this.ICON[m.kind]||'bell','s18'+(m.kind=='info'?' mono':''))+'<span></span>';el.lastChild.textContent=m.t;el.hidden=false;
    this.tm=setTimeout(()=>{el.hidden=true;this.cur=null;this.next()},m.sec*1000)},
  hold(t,kind='info',sec=4){if(Def.on){if(this.held.length>=4)this.held.shift();this.held.push({t,kind,sec});return}this.show(t,kind,sec)},
  release(){if(!this.held.length||this.holdTimer)return;const next=()=>{if(!this.held.length){this.holdTimer=0;return}const q=this.held.shift();this.show(q.t,q.kind,q.sec);this.holdTimer=setTimeout(next,2500)};this.holdTimer=setTimeout(next,2500)}
};