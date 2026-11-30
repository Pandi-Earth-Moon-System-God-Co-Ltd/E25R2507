'use strict';
const {sandbox,vm}=require('./smoke-test');
const run=(name,code)=>{vm.runInContext(`(()=>{reset();panel=null;${code}})()`,sandbox);console.log('✓ '+name);};
run('篝火配方、实际放置与防重叠',`
  const rec=RECIPES.find(r=>r.out==='campfire');
  inv={wood:3,stone:4,fiber:1};inventoryOrder=Object.keys(inv);panel='craft';
  if(!quickCraftRecipe(rec)||inv.campfire!==1||inv.wood||inv.stone||inv.fiber)throw Error('合成');
  panel=null;trees=[];rocks=[];bushes=[];machines=[];farmPlots=[];ruins=[];placedBlocks=[];torches=[];
  let pos=null;
  for(let i=-3;i<=3&&!pos;i++)for(let j=-3;j<=3&&!pos;j++){const x=player.x+i*TILE,y=player.y+j*TILE;if(!isPlayerInWater(x,y)&&!blockedByPlacedBlock(x,y,5)&&Math.hypot(i,j)<3)pos={x,y};}
  if(!pos||!placeCampfire(pos.x,pos.y)||inv.campfire||torches.length!==1||torches[0].fuel!==180)throw Error('放置');
  addItem('campfire',1);if(placeCampfire(pos.x,pos.y)||inv.campfire!==1)throw Error('重叠');
`);
run('添柴、烤肉、烧水与燃尽',`
  const t={x:player.x,y:player.y,t:0,kind:'campfire',fuel:0};torches=[t];inv={wood:2,meat:1,dirtyWater:1};inventoryOrder=Object.keys(inv);
  if(interactCampfire(t,'meat')||inv.meat!==1)throw Error('熄火仍烹饪');
  if(!interactCampfire(t,'wood')||t.fuel!==150||inv.wood!==1)throw Error('添柴');
  if(!interactCampfire(t,'meat')||!interactCampfire(t,'dirtyWater')||inv.cooked!==1||inv.purifiedWater!==1||inv.meat||inv.dirtyWater||t.fuel!==120)throw Error('烹饪');
  G.weather='rain';updateTorches(20);if(t.fuel!==90)throw Error('雨天耗柴');
  updateTorches(100);if(fireLit(t)||nearLitCampfire(player.x,player.y))throw Error('燃尽');
`);
run('夜晚、潮湿与营地恢复',`
  G.dayTime=.7;G.darkness=getDarkness(.7);G.weather='rain';G.weatherTime=90;enemies=[];torches=[];player.hp=50;player.wetness=.7;player.bodyTemp=35;player.hunger=90;player.thirst=90;
  updatePlayer(.5);const wet=player.wetness,temp=player.bodyTemp,hp=player.hp;
  if(wet<=.7)throw Error('雨天未增加潮湿');
  torches=[{x:player.x,y:player.y,t:0,kind:'campfire',fuel:180}];
  updatePlayer(.5);if(player.wetness>=wet||player.bodyTemp<=temp||player.hp<=hp)throw Error('取暖恢复');
  if(getDarkness(.7)<=getDarkness(.2))throw Error('昼夜');
  drawStatusBars();drawLighting();
`);
run('篝火燃料和潮湿存档往返',`
  player.wetness=.42;torches=[{x:player.x,y:player.y,t:0,kind:'campfire',fuel:123}];
  if(!saveGame(true)||!loadGame())throw Error('存档');
  if(Math.abs(player.wetness-.42)>.001||!torches.some(t=>t.kind==='campfire'&&t.fuel===123))throw Error('存档值');
`);
run('普通夜晚与血月的刷怪压力区别',`
  G.day=12;G.dayTime=.7;G.darkness=.84;G.inCave=false;G.rules.enemyRate=1;G.tech=2;enemies=[];spawnTimer=0;
  const orig=spawnEnemy;try{spawnEnemy=()=>enemies.push({boss:false});for(let i=0;i<40;i++)updateSpawning(3);if(enemies.length!==12)throw Error('普通夜晚数量 '+enemies.length);G.bloodMoon=true;G.bloodMoonLevel=2;for(let i=0;i<40;i++)updateSpawning(3);if(enemies.length!==24)throw Error('血月数量 '+enemies.length);}finally{spawnEnemy=orig;}
`);
