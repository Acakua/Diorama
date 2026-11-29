// V0 data spec: paste this object verbatim into dao-coi-nuoc.html (see production/briefs/V0a-grow-logic.md).
// Source of truth for the values: production/plans/visual-progression.md §3–§5.
// Each tier: lv = island level needed, cost = {coins, wood, cry}, fx = ONE effect key, line = the effect as the player reads it.
// `today` = the tier that matches the scene as it was before this feature; old saves start there for free.
// `at` = [x, z] world position the camera glides to (y is read from the terrain); `deep` looks at the underside.
const GROW={
  levels:[0,8,22,40,62,90,122,160,205,255],
  /** effect kinds, in the order the "Đảo đang giúp" summary lists them */
  kinds:{yield:'Sản lượng',room:'Kho và chỗ',trade:'Giá và khách',kitchen:'Bếp',guard:'Phòng thủ'},
  /** effect key -> kind and how the summary shows a total v */
  keys:{
    'wood.cap':{k:'room',t:v=>'Kho củi +'+v+' khúc'},
    'wood.rate':{k:'yield',t:v=>'Chẻ củi nhanh hơn '+Math.round(v*100)+'%'},
    'wood.morning':{k:'yield',t:v=>'+'+v+' củi mỗi sáng'},
    'stock.rate':{k:'yield',t:v=>'Bí lớn nhanh hơn '+Math.round(v*100)+'%'},
    'fish.rate':{k:'yield',t:v=>'Cá cắn câu nhanh hơn '+Math.round(v*100)+'%'},
    'eggs.morning':{k:'yield',t:v=>'+'+v+' trứng mỗi sáng'},
    'potion.batch':{k:'yield',t:v=>'Mỗi mẻ thuốc thêm '+v+' chai'},
    'potion.rate':{k:'yield',t:v=>'Nấu thuốc được thêm '+Math.round(v*100)+'%'},
    'potion.morning':{k:'yield',t:v=>'+'+v+' chai thuốc mỗi sáng'},
    'order.slots':{k:'room',t:v=>'+'+v+' chỗ đơn hạc giấy'},
    'order.days':{k:'room',t:v=>'Đơn chờ thêm '+v+' ngày'},
    'order.daily':{k:'trade',t:v=>'Mỗi sáng thêm '+v+' đơn hạc giấy'},
    'order.kinds':{k:'trade',t:v=>'Mở '+(2*v)+' bạn hàng mới'},
    'order.pay':{k:'trade',t:v=>'Đơn hạc giấy trả thêm '+Math.round(v*100)+'%'},
    'market.room':{k:'trade',t:v=>'Thuyền chợ nhận thêm '+v+' món mỗi ngày'},
    'price.stock':{k:'trade',t:v=>'Bí bán thêm '+v+' xu'},
    'price.fish':{k:'trade',t:v=>'Cá bán thêm '+v+' xu'},
    'price.tea':{k:'trade',t:v=>'Trà sương bán thêm '+v+' xu'},
    'price.dish':{k:'trade',t:v=>'Món ăn bán thêm '+v+' xu'},
    'cook.speed':{k:'kitchen',t:v=>'Nấu nhanh hơn '+Math.round(v*100)+'%'},
    'cook.slots':{k:'kitchen',t:v=>'+'+v+' chỗ trong hàng nấu'},
    'ward.hp':{k:'guard',t:v=>'Vòm dày thêm '+Math.round(v*100)+'%'},
    'tower.dmg':{k:'guard',t:v=>'Tháp bắn mạnh thêm '+Math.round(v*100)+'%'},
    'tower.range':{k:'guard',t:v=>'Tháp bắn xa thêm '+v},
    'charm.rate':{k:'guard',t:v=>'Bùa bắn nhanh hơn '+Math.round(v*100)+'%'},
    'night.cry':{k:'guard',t:v=>'+'+Math.round(v*100)+'% tinh thể mỗi đêm'},
    'wraith.slow':{k:'guard',t:v=>'Ma sương leo chậm hơn '+Math.round(v*100)+'%'}
  },
  zones:{
    house:{name:'Nhà',at:[.8,-3.6],today:3,tiers:[
      {lv:1,name:'Vá mái',cost:{coins:15,wood:6},fx:{'order.slots':1}},
      {lv:3,name:'Mái hiên',cost:{coins:45,wood:12},fx:{'order.pay':.1}},
      {lv:5,name:'Tháp tầng hai',cost:{coins:140,wood:15},fx:{'potion.batch':1}},
      {lv:7,name:'Chái thảo dược',cost:{coins:180,wood:20},fx:{'cook.slots':1}},
      {lv:10,name:'Nhà phù thủy',cost:{coins:260,wood:25,cry:30},fx:{'ward.hp':.15}}]},
    wheel:{name:'Cối nước',at:[-3.1,-2.3],today:1,tiers:[
      {lv:2,name:'Guồng quay lại',cost:{coins:20,wood:5},fx:{'cook.speed':.2}},
      {lv:5,name:'Máng dẫn nước',cost:{coins:70,wood:12},fx:{'stock.rate':.2}},
      {lv:8,name:'Kè đá, đèn suối',cost:{coins:150,wood:10},fx:{'fish.rate':.15}},
      {lv:10,name:'Guồng thứ hai',cost:{coins:220,wood:25},fx:{'night.cry':.1}}]},
    garden:{name:'Vườn',at:[8.0,1.2],today:3,tiers:[
      {lv:1,name:'Dựng lại vườn',cost:{coins:20,wood:5},fx:{'stock.rate':.2}},
      {lv:3,name:'Phân bón phép',cost:{coins:120},fx:{'stock.rate':.4}},
      {lv:5,name:'Vườn trăng',cost:{coins:90,wood:6},fx:{'potion.morning':1}},
      {lv:8,name:'Cổng vòm hoa',cost:{coins:160,wood:10},fx:{'price.stock':3}}]},
    wood:{name:'Kho củi',at:[7.2,-3.3],today:1,tiers:[
      {lv:1,name:'Xếp đống củi',cost:{coins:10},fx:{'wood.cap':6}},
      {lv:3,name:'Giá củi thứ hai',cost:{coins:50},fx:{'wood.cap':6}},
      {lv:6,name:'Xe cút kít, rìu phép',cost:{coins:110,cry:10},fx:{'wood.rate':.3}}]},
    coop:{name:'Chuồng gà',at:[5.8,3.6],today:1,tiers:[
      {lv:1,name:'Chuồng gỗ',cost:{coins:25,wood:8},fx:{'eggs.morning':1}},
      {lv:4,name:'Ổ rơm êm',cost:{coins:80},fx:{'eggs.morning':1}},
      {lv:7,name:'Sân gà',cost:{coins:130,wood:15},fx:{'eggs.morning':1}}]},
    dock:{name:'Bến câu',at:[3.9,5.5],today:1,tiers:[
      {lv:2,name:'Cầu tàu ngắn',cost:{coins:20,wood:8},fx:{'fish.rate':.2}},
      {lv:4,name:'Cần câu bạc',cost:{coins:100},fx:{'fish.rate':.3}},
      {lv:7,name:'Ghế câu, koi vàng',cost:{coins:120},fx:{'price.fish':1}},
      {lv:9,name:'Nhà thuyền',cost:{coins:200,wood:25},fx:{'order.slots':1}}]},
    bridge:{name:'Cầu',at:[-2.4,.55],today:2,tiers:[
      {lv:3,name:'Cầu ván',cost:{coins:15,wood:8},fx:{'order.kinds':1}},
      {lv:6,name:'Tay vịn sơn đỏ',cost:{coins:60,wood:8},fx:{'order.pay':.1}},
      {lv:9,name:'Cầu có mái',cost:{coins:150,wood:15},fx:{'wraith.slow':.1}}]},
    paths:{name:'Lối đi và đèn',at:[1.9,1.4],today:3,tiers:[
      {lv:2,name:'Đá kê bước',cost:{coins:15},fx:{'tower.dmg':.1}},
      {lv:5,name:'Đường đá cuội',cost:{coins:70,cry:10},fx:{'ward.hp':.1}},
      {lv:8,name:'Lối khắp đảo',cost:{coins:140,cry:20},fx:{'tower.dmg':.1}},
      {lv:10,name:'Viền hoa, giỏ hoa',cost:{coins:180},fx:{'night.cry':.1}}]},
    mill:{name:'Cối xay gió',at:[7.1,7.6],today:1,tiers:[
      {lv:4,name:'Vá cánh',cost:{coins:50,wood:10},fx:{'market.room':5}},
      {lv:7,name:'Xay bột',cost:{coins:110},fx:{'price.dish':2}},
      {lv:10,name:'Cờ và hoa',cost:{coins:170},fx:{'market.room':5}}]},
    meadow:{name:'Đồng cỏ',at:[-2.5,6.75],today:4,tiers:[
      {lv:2,name:'Cắt cỏ, trồng cây non',cost:{coins:10},fx:{'wood.morning':2}},
      {lv:5,name:'Xích đu',cost:{coins:45,wood:4},fx:{'stock.rate':.1}},
      {lv:7,name:'Bàn trà',cost:{coins:70,wood:6},fx:{'price.tea':5}},
      {lv:9,name:'Cây lớn, picnic',cost:{coins:100},fx:{'wood.morning':3}}]},
    stones:{name:'Vòng đá',at:[-7.9,-.6],today:3,tiers:[
      {lv:4,name:'Dựng đá',cost:{coins:30,cry:10},fx:{'charm.rate':.1}},
      {lv:6,name:'Đủ bảy đá, sàn đài',cost:{coins:80,cry:20},fx:{'night.cry':.1}},
      {lv:9,name:'Kính viễn vọng',cost:{coins:130},fx:{'tower.range':2}}]},
    yard:{name:'Sân trước cửa',at:[1.8,.9],today:2,tiers:[
      {lv:3,name:'Dây phơi, chậu thảo mộc',cost:{coins:20},fx:{'potion.rate':.2}},
      {lv:6,name:'Ấm trà, chuông gió',cost:{coins:60},fx:{'order.daily':1}}]},
    deep:{name:'Gầm đảo',at:[0,0],deep:true,today:3,tiers:[
      {lv:4,name:'Đánh thức tinh thể',cost:{cry:40},fx:{'ward.hp':.1}},
      {lv:6,name:'Tim đá',cost:{cry:80},fx:{'tower.dmg':.15}},
      {lv:8,name:'Gầm đảo nở',cost:{cry:150},fx:{'ward.hp':.15}}]}
  },
  /** island pals: one arrives with each new island level */
  pals:[
    {lv:2,id:'sparrows',name:'Sẻ gió',fx:{'order.days':1}},
    {lv:3,id:'morphos',name:'Bướm hình thái trăng',fx:{'potion.rate':.1}},
    {lv:4,id:'salamander',name:'Kỳ nhông lò sưởi',fx:{'cook.speed':.1}},
    {lv:5,id:'nimbus',name:'Nimbus',fx:{'stock.rate':.1}},
    {lv:6,id:'mosslings',name:'Rêu tinh',fx:{'wood.morning':1}},
    {lv:7,id:'owl',name:'Cú tháp',fx:{'tower.range':1}},
    {lv:8,id:'moths',name:'Bướm đêm trăng',fx:{'wraith.slow':.05}},
    {lv:9,id:'dragon',name:'Rồng con',fx:{'ward.hp':.1}},
    {lv:10,id:'festival',name:'Lễ hội đảo',fx:{'market.room':5}}]
};
