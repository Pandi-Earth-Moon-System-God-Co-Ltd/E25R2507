'use strict';

const VILLAGE_TRADES=[
  {kind:'buy',id:'bandage',count:1,price:5},
  {kind:'buy',id:'emptyBottle',count:1,price:2},
  {kind:'buy',id:'carrotSeed',count:2,price:4},
  {kind:'buy',id:'purifiedWater',count:1,price:6},
  {kind:'sell',id:'berry',count:1,price:2},
  {kind:'sell',id:'wood',count:5,price:3},
  {kind:'sell',id:'copperIngot',count:1,price:8},
  {kind:'sell',id:'silverIngot',count:1,price:12},
  {kind:'sell',id:'goldIngot',count:1,price:18},
];

function villageName(){
  const names=['翡翠谷镇','晨曦镇','鹿鸣溪镇','银松镇','风铃镇','橡木集市'];
  return names[Math.abs(Number(G.worldSeed)||0)%names.length];
}
// Houses face one of the two 3-tile-wide streets. Mesh front is local +Z.
const VILLAGE_RADIUS=10, VILLAGE_STREET_HALF=1.5, VILLAGE_HOUSE_HALF=1.65;
function villageCenter(){
  const o=G&&G.villageOrigin;if(!o)return null;
  const snap=v=>(Math.floor(v/TILE)+.5)*TILE;
  if(!G.mapId)return {x:snap(o.x),y:snap(o.y)};
  return {x:snap(clamp(o.x,11*TILE,(MAP_W-12)*TILE)),y:snap(clamp(o.y,11*TILE,CAVE_LINE-12*TILE))};
}
function villageStreetAt(x,y){
  const o=villageCenter();if(!o)return false;
  const dx=Math.abs(x-o.x)/TILE,dy=Math.abs(y-o.y)/TILE;
  return (dx<VILLAGE_STREET_HALF&&dy<=VILLAGE_RADIUS)||(dy<VILLAGE_STREET_HALF&&dx<=VILLAGE_RADIUS);
}
function villageGradedAt(x,y){
  const o=villageCenter();return !!(o&&Math.abs(x-o.x)<=VILLAGE_RADIUS*TILE&&Math.abs(y-o.y)<=VILLAGE_RADIUS*TILE);
}
function villageHouseContains(h,x,y,r=0){
  return Math.abs(h.x-x)<TILE*VILLAGE_HOUSE_HALF+r&&Math.abs(h.y-y)<TILE*VILLAGE_HOUSE_HALF+r;
}
function villageHouseBlocked(x,y,r=0){
  return !!(G&&G.worldLayer==='surface'&&villageHouses.some(h=>villageHouseContains(h,x,y,r)));
}
function villageProtected(x,y){
  const center=villageCenter();
  return villageGradedAt(x,y)||!!(center&&Math.hypot(x-center.x,y-center.y)<=10*TILE)||villageHouses.some(h=>Math.hypot(x-h.x,y-h.y)<=10*TILE);
}
function pruneVillageClutter(){
  if(!G||G.worldLayer!=='surface')return;
  for(const list of [trees,rocks,bushes])for(let i=list.length-1;i>=0;i--){
    const o=list[i];if(villageProtected(o.x,o.y))list.splice(i,1);
  }
}
function generateVillage(){
  villagers=[];villageHouses=[];
  if(!G.villageOrigin)G.villageOrigin={x:(Math.floor(player.x/TILE)+.5)*TILE,y:(Math.floor(player.y/TILE)+.5)*TILE};
  const {x:cx,y:cy}=villageCenter();
  // Each quadrant has a pair of lots, one facing the N/S street, one the E/W street.
  const layout=[
    [-4,-7,1,0,'艾琳','农夫'],[-7,-4,0,1,'罗恩','采集商'],
    [4,-7,-1,0,'米娅','村庄商人'],[7,-4,0,1,'莱恩','铁匠'],
    [-4,7,1,0,'莉莉','园丁'],[-7,4,0,-1,'诺亚','守卫'],
    [4,7,-1,0,'菲奥娜','旅店老板'],[7,4,0,-1,'卢卡','木匠'],
  ];
  const objects=G.worldLayer==='surface'?[...placedBlocks,...machines,...farmPlots,...torches,...caveEntrances,...chests,...ruins]:[];
  for(const [key,state] of Object.entries(G.chunkStates||{}))if(key.startsWith('surface:'))for(const type of ['placedBlocks','machines','farmPlots','torches','caveEntrances','chests','ruins'])if(Array.isArray(state[type]))objects.push(...state[type]);
  for(let i=0;i<layout.length;i++){
    const [dx,dy,fx,fy,name,job]=layout[i],x=cx+dx*TILE,y=cy+dy*TILE;
    const h={x,y,type:i,fx,fy,yaw:Math.atan2(-fx,fy)};
    // Do not overwrite user-built structures or special map water tiles.
    const conflicts=objects.some(o=>villageHouseContains(h,o.x,o.y,TILE*.5));
    if(conflicts)continue;
    if(G.mapId){let dry=true;for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++){
      const t=getWorldTerrainIndex(Math.floor(x/TILE)+a,Math.floor(y/TILE)+b,'surface');if(t===4||t<0)dry=false;
    }if(!dry)continue;}
    villageHouses.push(h);
    villagers.push({id:'village-'+i,x:x+fx*TILE*2.35-fy*TILE*.65,y:y+fy*TILE*2.35+fx*TILE*.65,name,job,role:i%3});
  }
  pruneVillageClutter();
}

function drawVillageHouse(house,x,y){
  // 2.5D fallback uses the same cardinal front as the 3D mesh.
  const wall='#d7c79b',shade='#b6a17a',roof=['#a65c3e','#695747','#9b6339'][house.type%3];
  const pt=(dx,dy,h=0)=>[x+(dx-dy)*ISO_X*TILE,y+(dx+dy)*ISO_Y*TILE-h];
  const poly=(points,color)=>{ctx.beginPath();ctx.moveTo(...points[0]);for(const p of points.slice(1))ctx.lineTo(...p);ctx.closePath();ctx.fillStyle=color;ctx.fill();};
  const a=1.3,h=28,fx=house.fx??0,fy=house.fy??1;
  const face=(ax,ay,bx,by,col)=>poly([pt(ax,ay),pt(bx,by),pt(bx,by,h),pt(ax,ay,h)],col);
  face(-a,a,a,a,wall);face(a,-a,a,a,shade);
  // Visible walls get doors only when their outward normal matches the house orientation.
  if(fx===1||fy===1){const sx=fy===1?1:0,sy=fx===1?1:0;const dx=fx*a,dy=fy*a;
    poly([pt(dx-sx*.30,dy-sy*.30),pt(dx+sx*.30,dy+sy*.30),pt(dx+sx*.30,dy+sy*.30,15),pt(dx-sx*.30,dy-sy*.30,15)],'#63432e');}
  const r=1.48;
  poly([pt(-r,-r,h),pt(r,-r,h),pt(r,r,h),pt(-r,r,h)],roof);
  poly([pt(-r,-r,h),pt(r,-r,h),pt(r,0,h+13),pt(-r,0,h+13)],'#bb8054');
  poly([pt(-r,0,h+13),pt(r,0,h+13),pt(r,r,h),pt(-r,r,h)],roof);
}

function drawVillager(villager,x,y){
  const idle=Math.sin(G.time*2+villager.x*.03)*.3;
  R(x-6,y-1,12,3,'rgba(0,0,0,0.25)');
  R(x-4,y-8+idle,3,7,'#485a45');R(x+1,y-8-idle,3,7,'#485a45');
  R(x-5,y-18,10,11,villager.job==='村庄商人'?'#477a78':'#67834e');
  R(x-4,y-26,8,8,'#d4a579');
  R(x-5,y-28,10,4,'#76563a');
  R(x-3,y-23,1,1,'#342b26');R(x+2,y-23,1,1,'#342b26');
  if(villager.job==='村庄商人'){
    R(x-6,y-30,12,3,'#c79b55');R(x-3,y-33,6,4,'#e4c27a');
  }
}

function openVillageTrade(villager){
  selectedVillager=villager;
  clearInput();
  panel='trade';
  if(document.pointerLockElement===canvas&&document.exitPointerLock)document.exitPointerLock();
}

function completeVillageTrade(trade){
  if(!selectedVillager||panel!=='trade')return;
  if(trade.kind==='buy'){
    if((inv.coin||0)<trade.price){showToast('金币不足：需要 '+trade.price+' 枚','#ffc080');return;}
    takeItem('coin',trade.price);
    addItem(trade.id,trade.count);
    showToast('购买 '+ITEMS[trade.id].name+' ×'+trade.count,'#a8efaa');
  }else{
    if((inv[trade.id]||0)<trade.count){showToast('没有足够的 '+ITEMS[trade.id].name+' 可出售','#ffc080');return;}
    takeItem(trade.id,trade.count);
    addItem('coin',trade.price);
    showToast('出售 '+ITEMS[trade.id].name+'，获得 '+trade.price+' 枚金币','#f3d28b');
  }
  saveGame();
}

function drawTradePanel(){
  uiButtons=[];
  drawMcBackdrop(0.64);
  const name=selectedVillager?villageName()+' · '+selectedVillager.name+' · '+selectedVillager.job:villageName()+' · 交易';
  uiPanel(54,18,372,200,{title:name+'  ·  金币 '+(inv.coin||0),accent:PAL.gold});
  txt('购买 · 花金币换物品',70,40,{size:6,bold:true,color:'#555555'});
  txt('出售 · 物品换金币',254,40,{size:6,bold:true,color:'#555555'});
  const buys=VILLAGE_TRADES.filter(trade=>trade.kind==='buy');
  const sells=VILLAGE_TRADES.filter(trade=>trade.kind==='sell');
  const drawTradeRow=(trade,x,y,action,kind)=>{
    const item=ITEMS[trade.id];
    if(!item)return;
    uiPanel(x,y,168,26,{fill:'#b9b9b9'});
    drawItemIcon(ctx,trade.id,x+6,y+5,16);
    txt(item.name+' ×'+trade.count,x+28,y+4,{size:6,bold:true,color:'#3f3f3f'});
    txt((trade.kind==='buy'?'-':'+')+trade.price+' 金',x+28,y+14,{size:6,bold:true,
      color:trade.kind==='buy'?'#8a3a2a':'#2f6b2f'});
    uiButton(x+128,y+5,34,16,action,{kind,size:6});
    uiButtons.push({x:x+128,y:y+5,w:34,h:16,fn:()=>completeVillageTrade(trade)});
  };
  buys.forEach((trade,index)=>drawTradeRow(trade,66,52+index*30,'买','green'));
  sells.forEach((trade,index)=>drawTradeRow(trade,246,52+index*30,'换','gold'));
  txt('右键村民交易 · Esc 关闭',W/2,232,{size:6,bold:true,color:'#e7e7e7',align:'center'});
}
