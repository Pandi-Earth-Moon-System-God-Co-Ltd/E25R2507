'use strict';

/* ══════════════════════════════════════════════════════════
   玩家行为
   ══════════════════════════════════════════════════════════ */
/* 《我的世界》式交互：点方块/生物的任意部位都算命中，不用精准瞄准脚下 */
function aimEntity(entity, wx, wy, radius, height){
  if (!entity) return false;
  const reach = Math.hypot(entity.x - player.x, entity.y - player.y);
  if (reach > TILE * 5) return false;
  const r = radius || TILE;
  const h = height || 0;
  for (let i = -3; i <= 3; i++){
    // 从脚下到头顶向上取样，身形高的目标也能点中身体
    if (Math.hypot(entity.x - wx, entity.y - (wy - i * h * 0.22)) <= r) return true;
  }
  return false;
}

function useSelectedItem(){
  const id = hotbar[selectedHotbar];
  const it = ITEMS[id];
  const target=screenToWorld(mouse.x,mouse.y),{x:wx,y:wy}=target;
  const fp=!!(window.Pixel3D&&Pixel3D.firstPerson());
  const matches=(entity,x,y,r,h)=>fp?target.entity===entity&&Math.hypot(entity.x-player.x,entity.y-player.y)<=TILE*5:aimEntity(entity,x,y,r,h);
  if(fp&&villageHouses.includes(target.entity)){showToast('村舍 · 请与屋外的村民交易','#d8e0a0');return;}
  const fire=torches.find(t=>t.kind==='campfire'&&matches(t,wx,wy,TILE*.65,TILE*.8));
  if(fire){interactCampfire(fire,id);return;}
  const villager=G.worldLayer==='surface'
    ?villagers.find(entry=>matches(entry,wx,wy,TILE*1.1,TILE*2.2)):null;
  if(villager){openVillageTrade(villager);return;}
  const water=findRiverWaterAt(wx,wy);
  if(water){
    if(!(inv.emptyBottle>0)){showToast('需要空瓶才能从河流装水','#ffc080');return;}
    takeItem('emptyBottle',1);
    addItem('dirtyWater',1);
    showToast('已装入瓶装河水 · 可饮用或放入熔炉烧开','#a8e0ff');
    spawnParticles(water.x,water.y-3,'#83c7dc',5);
    return;
  }
  const animal=animals.find(entry=>matches(entry,wx,wy,TILE*1.0,TILE*1.4));
  if(animal){
    const wantsTame=keys['ShiftLeft']||keys['ShiftRight'];
    if(animal.age<1){showToast('幼年动物还太小，先让它长大','#d8e0a0');return;}
    if(!['berry','wheat','carrot'].includes(id)||!(inv[id]>0)){
      showToast('手持浆果或作物喂养；按住 Shift 可驯服','#d8e0a0');return;
    }
    if(wantsTame&&pets.length>=MAX_PETS){showToast('最多只能携带 '+MAX_PETS+' 只宠物','#ffb080');return;}
    takeItem(id,1);
    if(wantsTame){tameAnimal(animal);return;}
    animal.love=45;
    animal.breedCooldown=Math.max(0,animal.breedCooldown||0);
    spawnParticles(animal.x,animal.y-8,'#ffc7df',7);
    showToast('动物进入繁殖状态；按住 Shift 喂食可驯服','#ffc7df');
    if(window.PixelSurvivalAudio)PixelSurvivalAudio.play('feed',id);
    return;
  }
  const pet=pets.find(entry=>matches(entry,wx,wy,TILE*1.0,TILE*1.2));
  if(pet){
    pet.mode='follow';
    showToast('宠物会持续跟随并协助战斗','#d8e0a0');
    return;
  }
  const gate=placedBlocks.find(block=>block.type==='worldGate'&&matches(block,wx,wy,TILE*1.2,TILE*1.6));
  if(gate){activateWorldGate(gate);return;}
  const caveMouth = caveEntrances.find(entry => matches(entry, wx, wy, TILE*1.4, TILE*1.4));
  if (caveMouth){ tryUseCaveEntrance(); return; }
  const machine = machines.find(m => matches(m,wx,wy,TILE*1.15,TILE*2));
  if (machine){
    if(window.PixelSurvivalAudio)PixelSurvivalAudio.play('craft');
    panel='machine'; selectedMachine=machine; machinePanelTab='input'; machinePanelPage=0; clearInput();
    if(document.pointerLockElement===canvas&&document.exitPointerLock)document.exitPointerLock();
    return; }
  const ruin=ruins.find(r=>!r.opened&&matches(r,wx,wy,TILE*1.8,TILE*2));
  if(ruin){openRuin(ruin);return;}
  const tx=Math.floor(wx/FARM_TILE)*FARM_TILE+FARM_TILE/2, ty=Math.floor(wy/FARM_TILE)*FARM_TILE+FARM_TILE/2;
  const targetPlot=farmPlots.find(p=>p.x===tx&&p.y===ty);
  if(targetPlot&&targetPlot.crop&&targetPlot.growth>=1){farmAction(id&&ITEMS[id]&&ITEMS[id].kind==='seed'?id:null);return;}
  if (!it || !(inv[id] > 0)){ farmAction(null); return; }
  if (it.kind === 'food') useFood(id);
  else if (it.kind === 'seed') farmAction(id);
  else if (id === 'torch') placeTorch();
  else if (id === 'campfire') placeCampfire(wx,wy);
  else if (it.hoe) farmAction(id);
  else if (it.kind === 'placeable' && id !== 'torch') placeBlock(id);
}

function eatBest(){
  if (player.hp < player.maxHp * 0.55 && (inv.bandage || 0) > 0){ useFood('bandage'); return; }
  for (const id of ['cooked','bread','carrot','berry','meat']){
    if ((inv[id] || 0) > 0){ useFood(id); return; }
  }
  showToast('没有食物了！', '#ff8080');
}

function useFood(id){
  if (G.gameOver || panel || !(inv[id] > 0)) return;
  const it = ITEMS[id];
  if (it.medicine){
    if (G.medicineCd>0){ showToast('药剂冷却中', '#ffc080'); return; }
    if (it.heal && player.hp>=player.maxHp){ showToast('生命已满，无需用药', '#a8e0ff'); return; }
    if (it.effect && G.effects[it.effect]>0){ showToast('同类增益仍在持续', '#a8e0ff'); return; }
    G.medicineCd=1;
    if(it.effect) G.effects[it.effect]=it.duration;
  }
  inv[id]--;
  if (inv[id] <= 0){
    delete inv[id];
    inventoryOrder = inventoryOrder.filter(itemId => itemId !== id);
    clearHotbarItem(id);
  }
  if(it.bottleReturn)addItem('emptyBottle',1);
  player.hunger = clamp(player.hunger + (it.hunger || 0), 0, player.maxHunger);
  player.thirst = clamp(player.thirst + (it.hydration || 0), 0, player.maxThirst);
  player.hp     = clamp(player.hp + (it.heal || 0), 0, player.maxHp);
  const parts = [];
  if(it.effect) parts.push(it.desc);
  if (it.hunger > 0) parts.push('+' + it.hunger + ' 饱食');
  if (it.hydration > 0) parts.push('+' + it.hydration + ' 水分');
  if (it.heal > 0)   parts.push('+' + it.heal + ' 生命');
  if (it.heal < 0)   parts.push(it.heal + ' 生命');
  showToast(it.name + '  ' + parts.join('  '), it.heal < 0 ? '#ff9090' : '#a8ffa8');
  if(window.PixelSurvivalAudio)PixelSurvivalAudio.play('eat',id);
  spawnParticles(player.x, player.y - 12, '#a0e0a0', 5);
  recalcEquipment();
}

function fireLit(t){return t.kind!=='campfire'||(t.fuel||0)>0;}
function nearLitCampfire(x,y,r=64){return torches.some(t=>t.kind==='campfire'&&fireLit(t)&&Math.hypot(t.x-x,t.y-y)<r);}
function placeCampfire(wx,wy){
  const x=Math.floor(wx/TILE)*TILE+TILE/2,y=Math.floor(wy/TILE)*TILE+TILE/2;
  if(Math.hypot(x-player.x,y-player.y)>TILE*4||isPlayerInWater(x,y)||isDungeonBlocked(x,y)||
     blockedByPlacedBlock(x,y,5)||torches.some(t=>Math.hypot(t.x-x,t.y-y)<TILE)||
     [...trees,...rocks,...farmPlots,...machines,...ruins,...bushes].some(t=>Math.hypot(t.x-x,t.y-y)<TILE*.75)){
    showToast('请选择附近干燥空地放置篝火','#ffc080');return false;
  }
  if(!takeItem('campfire',1))return false;
  torches.push({x,y,t:0,kind:'campfire',fuel:180});
  showToast('篝火点燃 · 手持木头右键添柴','#ffce80');return true;
}
function interactCampfire(fire,id){
  if(id==='wood'&&(inv.wood||0)>0){
    if(fire.fuel>450){showToast('篝火柴火充足','#ffce80');return false;}
    takeItem('wood',1);fire.fuel=Math.min(600,(fire.fuel||0)+150);
    showToast('已添柴 · 剩余 '+Math.ceil(fire.fuel)+' 秒','#ffce80');return true;
  }
  const output={meat:'cooked',dirtyWater:'purifiedWater',water:'purifiedWater'}[id];
  if(output&&(inv[id]||0)>0){
    if((fire.fuel||0)<15){showToast('柴火不足，先添柴','#ffc080');return false;}
    takeItem(id,1);fire.fuel-=15;addItem(output,1);showToast('篝火制成：'+ITEMS[output].name,'#ffce80');return true;
  }
  showToast(fireLit(fire)?'篝火剩余 '+Math.ceil(fire.fuel)+' 秒 · 附近停留可休息':'篝火已熄灭 · 手持木头右键重新点燃','#ffce80');return false;
}
function placeTorch(){
  if (!(inv.torch > 0)){ showToast('没有火把', '#ff8080'); return; }
  inv.torch--;
  if (inv.torch <= 0){
    delete inv.torch;
    inventoryOrder = inventoryOrder.filter(itemId => itemId !== 'torch');
    clearHotbarItem('torch');
  }
  torches.push({ x: player.x, y: player.y, t: 0 });
  spawnParticles(player.x, player.y - 8, '#ffb030', 8);
  showToast('火把已放置', '#ffd080');
  recalcEquipment();
}

function placeBlock(id){
  if (window.PixelSurvivalAudio) PixelSurvivalAudio.play('build');
  if (!(inv[id] > 0)){
    showToast('没有可放置的方块', '#ff8080');
    return;
  }
  const {x:wx,y:wy}=screenToWorld(mouse.x,mouse.y);
  const bx = Math.floor(wx / TILE) * TILE + TILE / 2;
  const by = Math.floor(wy / TILE) * TILE + TILE / 2;
  if (Math.hypot(bx - player.x, by - player.y) > TILE * 4){
    showToast('太远了，靠近一点再建造', '#ffb060');
    return;
  }
  if (torches.some(t=>t.kind==='campfire'&&t.x===bx&&t.y===by)||villageHouseBlocked(bx,by,TILE/2)||isDungeonBlocked(bx,by) || Math.hypot(bx - player.x, by - player.y) < 14 ||
      placedBlocks.some(b => b.x === bx && b.y === by) ||
      machines.some(m => m.x === bx && m.y === by) ||
      belts.some(b => b.x === bx && b.y === by) ||
      ruins.some(r => Math.hypot(r.x-bx,r.y-by)<12) ||
      farmPlots.some(p => p.x === bx && p.y === by) ||
      trees.some(o => Math.hypot(o.x - bx, o.y - by) < o.r + 6) ||
      rocks.some(o => Math.hypot(o.x - bx, o.y - by) < o.r + 6) ||
      enemies.some(o => Math.hypot(o.x - bx, o.y - by) < o.r + 6)){
    showToast('这里放不下方块', '#ffb060');
    return;
  }
  if (ITEMS[id].machineType){
    const type = MACHINE_TYPES[ITEMS[id].machineType];
    if (!type){ showToast('机器定义无效，无法放置', '#ff8080'); return; }
    const dx=bx-player.x,dy=by-player.y;
    machines.push({x:bx,y:by,type:ITEMS[id].machineType,hp:12,input:{},fuel:0,output:{},power:0,progress:0,activeRecipe:null,
      dir:Math.abs(dx)>=Math.abs(dy)?(dx>=0?0:2):(dy>=0?1:3)});
  } else {
    const properties=getStudioBlockProperties(id);
    const hardness=properties?properties.hardness:null;
    placedBlocks.push({ x:bx, y:by, type:id, hp:hardness|| (id === 'stoneBlock' ? 8 : 4), r:7 });
  }
  inv[id]--;
  if (inv[id] <= 0){
    delete inv[id];
    inventoryOrder = inventoryOrder.filter(itemId => itemId !== id);
    clearHotbarItem(id);
  }
  spawnParticles(bx, by - 4, ITEMS[id].color, 6);
  recalcEquipment();
}

function farmAction(seedId){
  const {x:wx,y:wy}=screenToWorld(mouse.x,mouse.y);
  const x = Math.floor(wx / FARM_TILE) * FARM_TILE + FARM_TILE/2;
  const y = Math.floor(wy / FARM_TILE) * FARM_TILE + FARM_TILE/2;
  if(villageHouseBlocked(x,y,FARM_TILE/2)){showToast('村舍范围内不能耕作','#ffb080');return;}
  if (Math.hypot(x-player.x,y-player.y) > FARM_TILE*4){ showToast('耕地/播种距离太远', '#ffb080'); return; }
  const heldId = seedId || null;
  const heldItem = heldId ? ITEMS[heldId] : null;
  let plot = farmPlots.find(p=>p.x===x && p.y===y);
  // 空耕地再点一次（手上没有种子）→ 铲除，避免放下去删不掉
  if (plot && !plot.crop && (!seedId || !ITEMS[seedId] || ITEMS[seedId].kind!=='seed' || !(inv[seedId] > 0))){
    farmPlots.splice(farmPlots.indexOf(plot), 1);
    spawnParticles(x, y, '#9a7545', 4);
    showToast('已铲除耕地', '#d8c28a');
    return;
  }
  if (!plot){
    // 必须手持锄头才能开垦，避免空手误触
    if (!(heldItem && heldItem.hoe)){
      showToast('需要锄头才能开垦土地（木板2 + 木棍3 制作）', '#ffc080');
      return;
    }
    if (placedBlocks.some(b=>b.x===x&&b.y===y) || machines.some(m=>m.x===x&&m.y===y) || belts.some(b=>b.x===x&&b.y===y) || trees.some(o=>Math.hypot(o.x-x,o.y-y)<o.r+3) || rocks.some(o=>Math.hypot(o.x-x,o.y-y)<o.r+3)) { showToast('这里无法耕作', '#ffb080'); return; }
    farmPlots.push({x,y,crop:null,growth:0,moisture:0.6});
    spawnParticles(x,y-2,'#9a7545',5); showToast('已开垦土地，再右键种子播种', '#d8c28a'); return;
  }
  if (plot.crop && plot.growth >= 1){
    const crop = plot.crop, cropDef = CROPS[crop];
    if (!cropDef){ showToast('作物定义不可用，无法收获', '#ff8080'); return; }
    const output = cropDef.output;
    const yieldCount=Math.ceil(cropDef.yield*(G.weather==='harvest'?1.5:getSeasonIndex()===2?1.15:1));
    addItem(output, yieldCount);
    const harvestSeed = cropDef.seedItem;
    const returnedSeed=G.farmTech>=3 && Math.random()<(FARM_TECH[2].seedReturnChance||0);
    addItem(harvestSeed,1+(returnedSeed?1:0));
    plot.crop=null; plot.growth=0; spawnParticles(x,y-5,cropDef.color,8);
    showToast('收获 '+ITEMS[output].name+' ×'+yieldCount+' · 种子 +'+(returnedSeed?2:1), '#a8efaa'); return;
  }
  if (plot.crop){ showToast('作物还没成熟 · '+Math.floor(plot.growth*100)+'%', '#d8e0a0'); return; }
  if (!seedId || !(inv[seedId]>0)){ showToast('先选择种子再右键播种', '#ffb080'); return; }
  const cropId = ITEMS[seedId].crop, cropDef = CROPS[cropId];
  if (!cropDef){ showToast('该种子没有有效作物定义', '#ff8080'); return; }
  takeItem(seedId,1); plot.crop=cropId; plot.growth=0;
  spawnParticles(x,y-4,'#9acb70',5); showToast('播种成功：'+cropDef.name, '#a8efaa');
}
function updateFarming(dt){
  const reductions=FARM_TECH.slice(0,G.farmTech||0).reduce((total,tech)=>total+(tech.growthReduction||0),0);
  const durationMultiplier=Math.max(0.45,1-reductions);
  const season=getSeasonIndex();
  if(SEASONS[season].crop===0||G.weather==='drought')return;
  
  const weatherGrowth=G.weather==='rain'?1.5:G.weather==='harvest'?1.25:1;
  for(const plot of farmPlots){
    const crop=CROPS[plot.crop];
    if(!crop||plot.growth>=1)continue;
    const daylight=G.dayTime>0.22&&G.dayTime<0.82?1:0.35;
    const nearbyWater=!!findRiverTileNear(plot.x,plot.y,TILE*5);
    plot.moisture=clamp((plot.moisture||0)+dt*((G.weather==='rain'?0.12:nearbyWater?0.025:-0.006)),0,1);
    const moisture=plot.moisture<0.18?0.35:0.65+plot.moisture*0.35;
    if(Math.random()<dt*0.18)
      plot.growth=Math.min(1,plot.growth+daylight*moisture*SEASONS[season].crop*
        weatherGrowth/(crop.growthSeconds*durationMultiplier*0.18));
  }
}
function machineCapacityAllows(stock, contents){
  return Object.entries(contents).every(([id,count]) => (stock[id]||0)+count<=99);
}
function machineRecipeFor(machine){
  const type=MACHINE_TYPES[machine.type];
  return type && type.recipes.find(recipe=>recipe.id===machine.activeRecipe);
}
function machineRecipeOptions(machine){
  const type=MACHINE_TYPES[machine.type];
  if(!type || !Array.isArray(type.recipes))return [];
  const preferred=type.recipes.find(recipe=>recipe.id===machine.recipeFilter);
  return preferred?[preferred]:type.recipes;
}
function machineCanStart(machine, recipe){
  const type=MACHINE_TYPES[machine.type];
  if(!type || !recipe || !machineVoltageOk(machine.type) ||
     !Object.entries(recipe.input).every(([id,count])=>(machine.input[id]||0)>=count) ||
     !machineCapacityAllows(machine.output,recipe.output))return false;
  return type.fuelPerCraft>0 && machine.fuel>=type.fuelPerCraft;
}
function updateMachines(dt){
  for(const machine of machines){
    const type=MACHINE_TYPES[machine.type];
    if(!type)continue;
    machine.power=0;
    if(machine.activeRecipe===null){
      const recipe=machineRecipeOptions(machine).find(r=>machineCanStart(machine,r));
      if(!recipe)continue;
      for(const [id,count] of Object.entries(recipe.input)){
        machine.input[id]-=count;
        if(machine.input[id]===0)delete machine.input[id];
      }
      machine.fuel-=type.fuelPerCraft;
      machine.activeRecipe=recipe.id;machine.progress=0;
    }
    const recipe=machineRecipeFor(machine);
    if(!recipe){machine.activeRecipe=null;machine.progress=0;continue;}
    machine.progress=Math.min(recipe.duration,machine.progress+dt);
    if(machine.progress>=recipe.duration&&machineCapacityAllows(machine.output,recipe.output)){
      for(const [id,count] of Object.entries(recipe.output))machine.output[id]=(machine.output[id]||0)+count;
      machine.activeRecipe=null;machine.progress=0;
      if(window.PixelSurvivalModAPI)PixelSurvivalModAPI.emit('machineCrafted',{machine:machine.type,recipe:recipe.id,x:machine.x,y:machine.y,output:{...recipe.output}});
      showToast(recipe.name+' 完成','#a8efaa');
    }
  }
}
function machineBulkAmount(){
  return keys.ShiftLeft||keys.ShiftRight?99:1;
}
function transferMachineInput(machine,id,amount=1){
  const type=MACHINE_TYPES[machine.type];
  const permitted=type&&type.recipes.some(recipe=>Object.prototype.hasOwnProperty.call(recipe.input,id));
  if(!permitted){showToast('此机器不接受 '+((ITEMS[id]||{}).name||id),'#ffb080');return false;}
  const move=Math.min(Math.max(1,amount),inv[id]||0,99-(machine.input[id]||0));
  if(move<=0){showToast('背包缺材料或机器输入已满','#ffb080');return false;}
  if(!takeItem(id,move))return false;
  machine.input[id]=(machine.input[id]||0)+move;
  showToast('投入 '+ITEMS[id].name+' ×'+move,'#a8e0ff');
  return true;
}
function returnMachineInput(machine,id,amount=1){
  const move=Math.min(Math.max(1,amount),machine.input[id]||0);
  if(move<=0)return false;
  machine.input[id]-=move;
  if(machine.input[id]===0)delete machine.input[id];
  addItem(id,move);
  showToast('取回 '+((ITEMS[id]||{}).name||id)+' ×'+move,'#a8e0ff');
  return true;
}
function transferMachineFuel(machine,amount=1){
  const type=MACHINE_TYPES[machine.type];
  if(!type || !(type.generator==='fuel'||type.fuelPerCraft>0)){
    showToast('该工作站不需要燃料','#ffb080');return false;
  }
  const id=type.fuelItem;
  const move=Math.min(Math.max(1,amount),inv[id]||0,99-(machine.fuel||0));
  if(move<=0){showToast('背包没有燃料或机器燃料已满','#ffb080');return false;}
  if(!takeItem(id,move))return false;
  machine.fuel=(machine.fuel||0)+move;
  showToast('投入燃料 '+ITEMS[id].name+' ×'+move,'#a8e0ff');
  return true;
}
function returnMachineFuel(machine,amount=1){
  const type=MACHINE_TYPES[machine.type];
  const move=Math.min(Math.max(1,amount),machine.fuel||0);
  if(!move||!type||!ITEMS[type.fuelItem])return false;
  machine.fuel-=move;
  addItem(type.fuelItem,move);
  showToast('取回燃料 '+ITEMS[type.fuelItem].name+' ×'+move,'#a8e0ff');
  return true;
}
function collectMachineOutput(machine,id){
  const count=machine.output[id]||0;
  if(!count)return false;
  addItem(id,count);delete machine.output[id];
  showToast('取出 '+((ITEMS[id]||{}).name||id)+' ×'+count,'#a8e0ff');
  return true;
}
function machineStatus(machine,type){
  if(machine.activeRecipe!==null){
    const active=machineRecipeFor(machine);
    return active?(!machineCapacityAllows(machine.output,active.output)
      ?'产物缓存已满 · 先取出产物'
      :'正在加工 '+active.name+' · '+Math.round(machine.progress/active.duration*100)+'%'):'机器配方已失效';
  }
  const options=machineRecipeOptions(machine);
  if(!options.length)return '无加工配方';
  const ready=options.find(recipe=>Object.entries(recipe.input).every(([id,count])=>(machine.input[id]||0)>=count));
  if(!ready){
    const nearest=options.map(recipe=>({recipe,missing:Object.entries(recipe.input).reduce((total,[id,count])=>total+Math.max(0,count-(machine.input[id]||0)),0)}))
      .sort((a,b)=>a.missing-b.missing)[0].recipe;
    const missing=Object.entries(nearest.input).filter(([id,count])=>(machine.input[id]||0)<count)
      .map(([id,count])=>((ITEMS[id]||{}).name||id)+' '+(machine.input[id]||0)+'/'+count);
    return '缺材料：'+missing.slice(0,2).join('、');
  }
  if(!machineCapacityAllows(machine.output,ready.output))return '产物缓存已满 · 先取出产物';
  if(machine.fuel<type.fuelPerCraft)return '缺燃料 · 投入 '+ITEMS[type.fuelItem].name;
  return '待机 · 即将开始 '+ready.name;
}
/* 2.9.2 机器槽与背包拖放：所有进出物品均通过单一库存计数模型，避免复制或丢失。 */
function machineSlotInteraction(slot,right,shift){
  const machine=selectedMachine, type=machine&&MACHINE_TYPES[machine.type];
  if(panel!=='machine'||!type)return false;
  const isFuel=slot.kind==='machine-fuel';
  const isOutput=slot.kind==='machine-output';
  const id=isFuel?type.fuelItem:slot.id;
  if(!ITEMS[id])return false;
  const count=isFuel?(machine.fuel||0):isOutput?(machine.output[id]||0):(machine.input[id]||0);
  if(shift && !craftHeld){
    if(!count)return false;
    if(isFuel)return returnMachineFuel(machine,99);
    if(isOutput)return collectMachineOutput(machine,id);
    return returnMachineInput(machine,id,99);
  }
  if(craftHeld){
    if(isOutput){
      // 产物槽只能取出，禁止将背包里的材料塞到产物缓存。
      showToast('产物槽只允许取出物品','#ffb080');
      return false;
    }
    if(craftHeld.id!==id){
      showToast('不匹配的材料：需要 '+((ITEMS[id]||{}).name||id),'#ffb080');
      return false;
    }
    if(isFuel && !(type.generator==='fuel'||type.fuelPerCraft>0)){
      showToast('该工作站不需要燃料','#ffb080');return false;
    }
    if(!isFuel && !type.recipes.some(recipe=>Object.prototype.hasOwnProperty.call(recipe.input,id))){
      showToast('该机器不接受这种材料','#ffb080');return false;
    }
    const move=Math.min(right?1:craftHeld.count,99-count);
    if(move<=0){showToast('机器槽已满','#ffb080');return false;}
    if(isFuel)machine.fuel=count+move;
    else machine.input[id]=count+move;
    craftHeld.count-=move;
    if(craftHeld.count===0)craftHeld=null;
    showToast('投入 '+((ITEMS[id]||{}).name||id)+' ×'+move,'#a8e0ff');
    return true;
  }
  if(count<=0)return false;
  const move=Math.min(right?Math.ceil(count/2):count,MAX_STACK);
  if(isFuel)machine.fuel=count-move;
  else{
    const stock=isOutput?machine.output:machine.input;
    stock[id]=count-move;
    if(stock[id]===0)delete stock[id];
  }
  setHeld(id,move);
  return true;
}

function drawMachinePanel(){
  const machine=selectedMachine, type=machine&&MACHINE_TYPES[machine.type];
  if(!machine||!type){returnHeldToInventory();panel=null;selectedMachine=null;return;}
  const ui=type.ui||{};
  const paper=ui.background||PAL.paper,accent=ui.accent||PAL.wood,textColor=ui.text||'#5b4a32';
  hoverCraftItem=null;
  uiButtons=[];
  drawMcBackdrop(0.62);
  // 左边设备，右边玩家背包：同一界面可直接拖动材料，无需先退出机器。
  const x=22,y=14,w=436,h=240;
  uiPanel(x-3,y-3,w+6,h+6,{});
  uiPanel(x,y,w,h,{title:ui.title||type.name,fill:paper,wood:accent,woodMid:accent,
    accent,accentLight:accent,accentDark:accent});
  txt('ESC 关闭',x+w-9,y+10,{size:7,bold:true,color:textColor,align:'right'});
  txt('状态：'+machineStatus(machine,type),x+12,y+30,{size:7,bold:true,color:textColor});
  R(x+258,y+44,1,h-53,PAL.creamShade);
  const isFuelPowered=type.generator==='fuel'||type.fuelPerCraft>0;
  const inputIds=[...new Set([...type.recipes.flatMap(recipe=>Object.keys(recipe.input)),...Object.keys(machine.input)])];
  const expectedOutputs=type.harvester?Object.values(CROPS).flatMap(crop=>[crop.output,crop.seedItem]):[];
  const outputIds=[...new Set([...type.recipes.flatMap(recipe=>Object.keys(recipe.output)),...expectedOutputs,...Object.keys(machine.output)])];
  const tabY=y+45,tabX=x+12,tabW=72,tabH=14;
  const tabs=[['input','原料'],['output','产物']];
  if(type.recipes.length)tabs.push(['recipe','配方']);
  for(let n=0;n<tabs.length;n++){
    const [id,label]=tabs[n],bx=tabX+n*(tabW+4);
    uiButton(bx,tabY,tabW,tabH,label+(id==='input'?' '+inputIds.length:id==='output'?' '+outputIds.length:''),
      {kind:machinePanelTab===id?(id==='output'?'blue':'green'):'wood'});
    uiButtons.push({x:bx,y:tabY,w:tabW,h:tabH,fn:()=>{machinePanelTab=id;machinePanelPage=0;}});
  }
  const bx=x+12,by=y+67,colW=114,stepX=120;
  if(machinePanelTab==='recipe' && type.recipes.length){
    const auto=machine.recipeFilter==null;
    uiButton(bx,by,114,14,auto?'✓ 自动配方':'自动配方',{kind:auto?'green':'wood'});
    uiButtons.push({x:bx,y:by,w:114,h:14,fn:()=>{machine.recipeFilter=null;machinePanelPage=0;showToast('已恢复自动选择配方','#a8e0ff');}});
    const count=Math.max(1,Math.ceil(type.recipes.length/10));
    machinePanelPage=clamp(machinePanelPage,0,count-1);
    const recipes=type.recipes.slice(machinePanelPage*10,machinePanelPage*10+10);
    for(let i=0;i<recipes.length;i++){
      const recipe=recipes[i],column=Math.floor(i/5),row=i%5;
      const cx=bx+column*stepX,cy=by+20+row*18;
      const chosen=machine.recipeFilter===recipe.id;
      uiButton(cx,cy,colW,16,(chosen?'✓ ':'')+recipe.name+' '+(recipe.energy||0)+'E / '+recipe.duration+'s',{kind:chosen?'green':'wood'});
      uiButtons.push({x:cx,y:cy,w:colW,h:16,fn:()=>{
        machine.recipeFilter=recipe.id;
        showToast('目标配方：'+recipe.name+' · 原料 '+Object.entries(recipe.input)
          .map(([id,n])=>((ITEMS[id]||{}).name||id)+'×'+n).join('、'),'#a8e0ff');
      }});
    }
    if(count>1){
      uiButton(bx+168,by,24,14,'‹',{kind:'wood'});
      uiButtons.push({x:bx+168,y:by,w:24,h:14,fn:()=>machinePanelPage=Math.max(0,machinePanelPage-1)});
      uiButton(bx+200,by,24,14,'›',{kind:'wood'});
      uiButtons.push({x:bx+200,y:by,w:24,h:14,fn:()=>machinePanelPage=Math.min(count-1,machinePanelPage+1)});
    }
  } else {
    const isOutput=machinePanelTab==='output',ids=isOutput?outputIds:inputIds;
    const count=Math.max(1,Math.ceil(ids.length/10));
    machinePanelPage=clamp(machinePanelPage,0,count-1);
    const shown=ids.slice(machinePanelPage*10,machinePanelPage*10+10);
    for(let i=0;i<shown.length;i++){
      const id=shown[i],column=Math.floor(i/5),row=i%5;
      const cellX=bx+column*stepX,cellY=by+row*19;
      const name=((ITEMS[id]||{}).name||id);
      const amount=isOutput?machine.output[id]||0:machine.input[id]||0;
      uiPanel(cellX,cellY,colW,18,{fill:paper,woodMid:accent});
      uiSlot(cellX+1,cellY+1,16,{});
      drawSlotItem(id,amount,cellX+1,cellY+1,16);
      uiButtons.push({x:cellX+1,y:cellY+1,w:16,h:16,slot:{kind:isOutput?'machine-output':'machine-input',id}});
      if(slotHover(cellX+1,cellY+1,16)){
        paintSlotHover(cellX+1,cellY+1,16);
        hoverCraftItem={id,count:amount};
      }
      txt(name.slice(0,5)+' '+amount,cellX+20,cellY+5,{size:6,bold:true,color:textColor});
      if(isOutput){
        uiButton(cellX+colW-29,cellY+2,27,14,'取出',{kind:amount>0?'blue':'wood'});
        uiButtons.push({x:cellX+colW-29,y:cellY+2,w:27,h:14,fn:()=>collectMachineOutput(machine,id)});
      }else{
        uiButton(cellX+colW-49,cellY+2,22,14,'+1',{kind:'green'});
        uiButtons.push({x:cellX+colW-49,y:cellY+2,w:22,h:14,
          fn:()=>transferMachineInput(machine,id,machineBulkAmount())});
        uiButton(cellX+colW-25,cellY+2,23,14,'-1',{kind:amount>0?'blue':'wood'});
        uiButtons.push({x:cellX+colW-25,y:cellY+2,w:23,h:14,
          fn:()=>returnMachineInput(machine,id,machineBulkAmount())});
      }
    }
    if(!shown.length)txt(isOutput?'暂无产物':'这台机器无需输入原料',bx+110,by+20,
      {size:7,bold:true,color:textColor,align:'center'});
    if(count>1){
      uiButton(bx+166,by+100,24,14,'‹',{kind:'wood'});
      uiButtons.push({x:bx+166,y:by+100,w:24,h:14,fn:()=>machinePanelPage=Math.max(0,machinePanelPage-1)});
      uiButton(bx+198,by+100,24,14,'›',{kind:'wood'});
      uiButtons.push({x:bx+198,y:by+100,w:24,h:14,fn:()=>machinePanelPage=Math.min(count-1,machinePanelPage+1)});
    }
  }
  const fx=bx,fy=y+181;
  if(isFuelPowered || (machine.fuel||0)>0){
    const fuelId=type.fuelItem;
    txt('燃料',fx,fy-10,{size:7,bold:true,color:textColor});
    uiSlot(fx,fy,16,{});
    if(fuelId){
      drawSlotItem(fuelId,machine.fuel||0,fx,fy,16);
      uiButtons.push({x:fx,y:fy,w:16,h:16,slot:{kind:'machine-fuel'}});
      if(slotHover(fx,fy,16)){paintSlotHover(fx,fy,16);hoverCraftItem={id:fuelId,count:machine.fuel||0};}
    }
    if(isFuelPowered){
      uiButton(fx+22,fy,64,16,'燃料 +1',{kind:'gold'});
      uiButtons.push({x:fx+22,y:fy,w:64,h:16,fn:()=>transferMachineFuel(machine,machineBulkAmount())});
    }else{
      txt('旧版本误放的燃料：点击取回',fx+20,fy+4,{size:6,color:textColor});
    }
  }
  if(type.itemRouter){
    const labels=['东','南','西','北'],rx=bx+159,ry=y+181;
    uiButton(rx,ry,68,16,'转向 '+labels[machine.dir||0],{kind:'green'});
    uiButtons.push({x:rx,y:ry,w:68,h:16,fn:()=>{machine.dir=((machine.dir||0)+1)%4;machine.progress=0;}});
  }
  const active=machineRecipeFor(machine);
  if(active){
    R(bx,y+h-26,226,5,'#17201d');
    R(bx+1,y+h-25,Math.round(224*machine.progress/active.duration),3,'#d7a45e');
  }
  // 玩家背包与快捷栏: 3×9 + 1×9, 可拖动/点击/Shift 快速转移。
  const bagX=x+264,bagY=y+75;
  txt('玩家背包',bagX,tabY+2,{size:7,bold:true,color:textColor});
  for(let row=0;row<3;row++)for(let col=0;col<9;col++)
    uiSlot(bagX+col*18,bagY+row*18,16,{});
  drawBagSlots(bagX,bagY,3,9,18);
  const hotbarY=y+145;
  txt('快捷栏',bagX,hotbarY-10,{size:7,bold:true,color:textColor});
  for(let col=0;col<9;col++)uiSlot(bagX+col*18,hotbarY,16,{});
  drawHotbarRow(bagX,hotbarY,18);
  uiButton(bagX,y+181,19,14,'‹',{kind:'wood'});
  uiButtons.push({x:bagX,y:y+181,w:19,h:14,fn:()=>inventoryPage=Math.max(0,inventoryPage-1)});
  txt('背包 '+(inventoryPage+1)+'/'+BAG_SLOT_PAGES,bagX+79,y+185,{size:7,color:textColor,align:'center'});
  uiButton(bagX+143,y+181,19,14,'›',{kind:'wood'});
  uiButtons.push({x:bagX+143,y:y+181,w:19,h:14,fn:()=>inventoryPage=Math.min(BAG_SLOT_PAGES-1,inventoryPage+1)});
  txt('拖动背包物品 → 左边槽位',bagX,y+204,{size:6,bold:true,color:textColor});
  txt('Shift 点击物品：快速批量转移',bagX,y+215,{size:6,color:textColor});
  txt('燃料加工 · 手动取出产物 · 右键半组',bx,y+h-10,{size:6,bold:true,color:textColor});
  drawHeldStack();
}
function drawFarmPlot(p, sx, sy){
  ctx.save();
  ctx.beginPath();
  ctx.moveTo(sx,sy-4);
  ctx.lineTo(sx+9,sy);
  ctx.lineTo(sx,sy+4);
  ctx.lineTo(sx-9,sy);
  ctx.closePath();
  ctx.fillStyle='#765032';
  ctx.fill();

  ctx.beginPath();
  ctx.moveTo(sx,sy-2);
  ctx.lineTo(sx+5,sy);
  ctx.lineTo(sx,sy+2);
  ctx.lineTo(sx-5,sy);
  ctx.closePath();
  ctx.fillStyle='#9a7047';
  ctx.fill();
  ctx.beginPath();
  ctx.moveTo(sx-5,sy-2);
  ctx.lineTo(sx+5,sy+2);
  ctx.moveTo(sx-5,sy+2);
  ctx.lineTo(sx+5,sy-2);
  ctx.strokeStyle='#543b2a';
  ctx.lineWidth=1;
  ctx.stroke();
  ctx.restore();
  if(!p.crop)return;
  const stage=p.growth<0.34?1:p.growth<0.68?2:3;
  R(sx-1,sy-5,2,5,'#477a39');
  if(stage>=2){R(sx-4,sy-5,4,2,'#4c9847');R(sx+1,sy-7,4,2,'#62a64b');}
  if(stage>=3){
    const color=(CROPS[p.crop]||{}).color||'#9acb70';
    R(sx-2,sy-3,4,4,color);R(sx-4,sy-6,3,2,'#73b64d');R(sx+1,sy-7,3,2,'#62a64b');
  }
}

function nearCraftingTable(){
  return placedBlocks.some(block => block.type === 'craftingTable' &&
    Math.hypot(block.x - player.x, block.y - player.y) < TILE * 2.8);
}

function craftRecipe(idx){
  const rec = RECIPES[idx];
  const it = ITEMS[rec.out];

  if (G.tech < rec.tier){
    showToast('需要 ' + TECH_LEVELS[rec.tier].name + ' · 按 T 查看进阶', '#ffc080');
    return;
  }

  if (rec.table && !nearCraftingTable()){
    showToast('需要靠近工作台：先合成工作台（木板×4）并右键放置', '#ffb080');
    shake = 2;
    return;
  }

  // 允许制作多件工具和护甲，支持备用装备、批量制造与生存建造。

  for (const k in rec.need){
    if ((inv[k] || 0) < rec.need[k]){
      showToast('材料不足：' + ITEMS[k].name + ' ' + (inv[k]||0) + '/' + rec.need[k], '#ff7070');
      shake = 2;
      return;
    }
  }
  for (const k in rec.need) takeItem(k, rec.need[k]);
  addItem(rec.out, rec.count || 1);
  if (rec.out === 'woodSword') G.tutorialSword = true;
  if (rec.out === 'torch') G.tutorialTorch = true;
  showToast('制作成功：' + it.name + ((rec.count || 1) > 1 ? ' ×' + rec.count : ''), '#7dffb0');
  if(window.PixelSurvivalAudio)PixelSurvivalAudio.play('craft',rec.out);
  if(window.PixelSurvivalModAPI) PixelSurvivalModAPI.emit('crafted',{id:rec.out,count:rec.count||1});
  spawnParticles(player.x, player.y - 14, '#7dffb0', 10);
}

function technologyRequirement(level){
  const tech = TECH_LEVELS[level];
  if (!tech) return { available:false, missing:['全部科技已研究'] };
  const missing = [];
  if (G.day < tech.day) missing.push('第 ' + tech.day + ' 天（当前第 ' + G.day + ' 天）');
  if (G.kills < tech.kills) missing.push('击败怪物 ' + G.kills + '/' + tech.kills);
  for (const id in tech.cost){
    if ((inv[id] || 0) < tech.cost[id]){
      missing.push(ITEMS[id].name + ' ' + (inv[id] || 0) + '/' + tech.cost[id]);
    }
  }
  return { available:missing.length === 0, missing };
}

function upgradeTechnology(){
  const nextLevel = G.tech + 1;
  const tech = TECH_LEVELS[nextLevel];
  if (!tech){
    showToast('已达到最高进阶等级', '#a8fff0');
    return;
  }
  const requirement = technologyRequirement(nextLevel);
  if (!requirement.available){
    showToast('进阶条件未满足：' + requirement.missing[0], '#ffb080');
    return;
  }
  for (const id in tech.cost) takeItem(id, tech.cost[id]);
  G.tech = nextLevel;
  showToast('生存进阶：' + tech.name, '#9fffe0');
  spawnParticles(player.x, player.y - 14, '#72d9d0', 18);
}

function doAttack(){
  if(panel || G.gameOver) return;
  const p = player;
  if(p.weapon && ITEMS[p.weapon].firearm && !p.toolId){ shootGun(); return; }
  if (p.atkCd > 0 || p.stamina < 6) return;
  p.combo = p.comboWindow>0 ? p.combo%3+1 : 1;
  p.comboWindow = 0.85;
  p.attackAngle = Math.atan2(p.aimY,p.aimX);
  const attackDamage = Math.round(p.damage*(p.combo===3?1.5:1));
  p.atkCd = p.atkSpeed;
  p.swing = ATTACK_ANIM_DURATION;
  p.stamina = Math.max(0, p.stamina - 6);

  const ax = p.aimX, ay = p.aimY;
  const gatherRange = p.toolId ? 17 : (p.weapon ? ITEMS[p.weapon].range : 15);
  const hx = p.x + ax * gatherRange;
  const hy = (p.y - 10) + ay * gatherRange;
  const hitR = 15;
  const meleeReach = TILE * 3;

  let hitAny = false;
  let hitEnemy = false;
  const aimAngle = Math.atan2(ay, ax);

  for (let i = enemies.length - 1; i >= 0; i--){
    const e = enemies[i];
    const dx = e.x - p.x, dy = (e.y - 9) - (p.y - 10);
    const d = Math.hypot(dx, dy);
    const angle = Math.atan2(dy, dx);
    const angleDiff = Math.atan2(Math.sin(angle - aimAngle), Math.cos(angle - aimAngle));
    // 命中判定按「身体」算：整个身形都在判定里，不是只打某个点
    const bodyReach = (e.height || e.r * 2 || 14) * 0.55;
    if (d - bodyReach <= meleeReach && Math.abs(angleDiff) < 1.25){
      e.hp -= attackDamage;
      e.hitFlash = 0.16;
      const kx = e.x - p.x, ky = e.y - p.y;
      const kl = Math.hypot(kx, ky) || 1;
      e.x += kx/kl * 11;
      e.y += ky/kl * 11;
      spawnParticles(e.x, e.y - 9, '#d84848', 8);
      spawnText(e.x, e.y - 22, '-' + attackDamage, p.combo===3?'#ffb56a':'#ffdd55');
      hitAny = true;
      hitEnemy = true;
      if (e.hp <= 0){
        if (e.type === 'bloodKnight' && !e.deathBlast){
          e.deathBlast = true;
          if (Math.hypot(e.x - player.x, e.y - player.y) < 92) hurtPlayer(e.damage * 1.5);
          for (let k = 0; k < 20; k++) spawnParticles(e.x + rnd(-26, 26), e.y - 9 + rnd(-26, 26), '#ff6b7a', 1);
          showToast('血月骑士倒下 · 临死血爆！', '#ff8b8b');
          if (window.PixelSurvivalAudio) PixelSurvivalAudio.play('hurt');
        }
        killEnemy(e, i);
      }
    }
  }

  for(let i=animals.length-1;i>=0;i--){
    const animal=animals[i];
    if(pets.includes(animal))continue;   // 已驯服的宠物不受伤
    const dx=animal.x-p.x,dy=animal.y-p.y,d=Math.hypot(dx,dy);
    const angleDiff=Math.atan2(Math.sin(Math.atan2(dy,dx)-aimAngle),Math.cos(Math.atan2(dy,dx)-aimAngle));
    if(d-9>meleeReach||Math.abs(angleDiff)>=0.9)continue;
    animal.hp=(animal.hp||3)-attackDamage;
    spawnParticles(animal.x,animal.y-6,'#d7cba2',5);
    if(animal.hp<=0){
      for(let count=0;count<(animal.type==='chicken'?1:2);count++)dropPickup(animal.x,animal.y-5,'meat');
      if(animal.type==='chicken'&&Math.random()<0.45)dropPickup(animal.x,animal.y-7,'fiber');
      animals.splice(i,1);
      showToast('获得生肉 · 注意野生动物需要繁殖才能恢复','#e6c6a0');
    }
    hitAny=true;
    break;
  }

  if (hitResource(trees,  hx, hy, hitR, 'wood'))  hitAny = true;
  if (hitResource(rocks,  hx, hy, hitR, 'stone', p.miningPower)) hitAny = true;
  if (hitResource(bushes, hx, hy, hitR, 'fiber')) hitAny = true;
  if (hitPlacedBlock(hx, hy, hitR, p.miningPower)) hitAny = true;

  if (hitAny) shake = Math.max(shake, hitEnemy ? 3 : 1.5);

  spawnParticles(hx + rnd(-6,6), hy + rnd(-6,6), 'rgba(255,255,255,0.55)', 2);
  if(window.PixelSurvivalAudio)PixelSurvivalAudio.play('attack',p.weapon||p.toolId||'');
}

function hitResource(list, hx, hy, hitR, type, miningPower){
  for (let i = list.length - 1; i >= 0; i--){
    const o = list[i];
    const cy = o.y - (type === 'wood' ? 10 : type === 'stone' ? 7 : 5);
    if (Math.hypot(o.x - hx, cy - hy) < hitR + o.r){
      if (type === 'stone' && o.ore && miningPower < 1){
        if (o.ore) showToast('需要镐子才能开采矿脉', '#ffd080');
        return false;
      }
      o.hp -= type === 'stone' ? Math.max(1, miningPower) : 1;
      o.shake = 0.15;
      const oreItem = o.ore ? ITEMS[o.ore] : null;
      const hitColor = oreItem ? oreItem.color :
        type === 'wood' ? '#8a5a30' : type === 'stone' ? '#9a9aa6' : '#6a9a40';
      spawnParticles(o.x, cy, hitColor, 4);
      if (oreItem) spawnText(o.x, cy - 8, o.hp + '耐久', oreItem.color);

      if (o.hp <= 0){
        if (type === 'wood'){
          const n = rndi(2, 4);
          for (let k=0;k<n;k++) dropPickup(o.x, o.y-6, 'wood');
          if (Math.random() < 0.35) dropPickup(o.x, o.y-6, 'fiber');
        } else if (type === 'stone' && o.ore){
          const count = o.ore === 'crystal' ? 1 : rndi(2, 4);
          for (let k=0;k<count;k++) dropPickup(o.x, o.y-4, o.ore);
          dropPickup(o.x, o.y-4, 'stone');
        } else if (type === 'stone'){
          const n = rndi(2, 3);
          for (let k=0;k<n;k++) dropPickup(o.x, o.y-4, 'stone');
          // 石笋有机会额外掉落天然矿石。
          if (o.spike && Math.random() < 0.6)dropPickup(o.x,o.y-4,'ironOre');
        } else {
          const n = rndi(1, 2);
          for (let k=0;k<n;k++) dropPickup(o.x, o.y-4, 'fiber');
          if (Math.random() < 0.75) dropPickup(o.x, o.y-4, 'berry');
        }
        list.splice(i, 1);
      }
      return true;
    }
  }
  return false;
}

function hitPlacedBlock(hx, hy, hitR, miningPower){
  const coldFire=torches.findIndex(t=>t.kind==='campfire'&&!fireLit(t)&&Math.hypot(t.x-hx,t.y-hy)<hitR+5);
  if(coldFire>=0){const t=torches.splice(coldFire,1)[0];dropPickup(t.x,t.y,'stone');dropPickup(t.x,t.y,'stone');return true;}
  for(let i=machines.length-1;i>=0;i--){
    const machine=machines[i];
    if(Math.hypot(machine.x-hx,machine.y-hy)>hitR+7)continue;
    machine.hp-=Math.max(1,miningPower);
    spawnParticles(machine.x,machine.y,ITEMS[MACHINE_TYPES[machine.type].blockItem].color,4);
    if(machine.hp>0)return true;
    const blockItem=MACHINE_TYPES[machine.type].blockItem;
    dropPickup(machine.x,machine.y,blockItem);
    for(const [id,count] of Object.entries(machine.input))for(let n=0;n<count;n++)dropPickup(machine.x,machine.y-3,id);
    const activeRecipe=machineRecipeFor(machine);
    if(activeRecipe)for(const [id,count] of Object.entries(activeRecipe.input))for(let n=0;n<count;n++)dropPickup(machine.x,machine.y-3,id);
    for(let n=0;n<machine.fuel;n++)dropPickup(machine.x,machine.y-3,MACHINE_TYPES[machine.type].fuelItem);
    for(const [id,count] of Object.entries(machine.output))for(let n=0;n<count;n++)dropPickup(machine.x,machine.y-3,id);
    machines.splice(i,1);
    if(selectedMachine===machine){selectedMachine=null;panel=null;}
    showToast('工作站已拆除，库存已掉落回收','#c8e0ff');
    return true;
  }
  for (let i = placedBlocks.length - 1; i >= 0; i--){
    const block = placedBlocks[i];
    if (Math.hypot(block.x - hx, block.y - hy) > hitR + block.r) continue;
    block.hp -= Math.max(1, miningPower);
    spawnParticles(block.x, block.y, ITEMS[block.type].color, 4);
    if (block.hp <= 0){
      const properties=getStudioBlockProperties(block.type);
      const drop=properties&&ITEMS[properties.drop]?properties.drop:block.type;
      dropPickup(block.x, block.y, drop);
      placedBlocks.splice(i, 1);
      showToast('方块已回收', '#c8e0ff');
    }
    return true;
  }
  return false;
}

function killEnemy(e, idx){
  enemies.splice(idx, 1);
  G.kills++;
  comboCount = comboT > 0 ? comboCount + 1 : 1; comboT = 4;
  if (comboCount >= 3) gainExperience(Math.min(10, Math.floor(comboCount / 2)));
  if (comboCount >= 5 && comboCount % 5 === 0){
    dropPickup(e.x-6,e.y-6,'arrow'); dropPickup(e.x+6,e.y-6,'arrow');
    showToast('连杀 ×'+comboCount+'！获得额外箭矢', '#ffd060');
  }
  if (Math.random() < 0.12) dropPickup(e.x,e.y-4,'arrow');
  if (e.boss){
    G.bossKills=(G.bossKills||0)+1; gainExperience(200);
    for(let i=0;i<3;i++){dropPickup(e.x,e.y-8,'bloodCore');dropPickup(e.x,e.y-8,'largePotion');}
    for(let i=0;i<4;i++) dropPickup(e.x,e.y-8,'crystal');
    for(let i=0;i<8;i++) dropPickup(e.x,e.y-8,'arrow');
    shake=10; showToast('巨像守卫被击败！','#ffe070'); spawnText(e.x,e.y-40,'巨像陨落！','#ffe070');
  }
  if (e.elite){
    G.eliteKills=(G.eliteKills||0)+1;
    gainExperience(40);
    dropPickup(e.x,e.y-6,'crystal'); dropPickup(e.x,e.y-6,'copperOre'); dropPickup(e.x,e.y-6,'copperOre');
    dropPickup(e.x,e.y-6,'arrow'); dropPickup(e.x,e.y-6,'largePotion');
    spawnText(e.x, e.y-32, '精英击败！', '#ffe070');
    showToast('精英怪倒下，掉落稀有战利品！', '#ffe070');
  }
  gainExperience(e.type === 'bloodKnight' ? 50 : e.type === 'brute' ? 20 : 10);
  if (Math.random() < 0.14) dropPickup(e.x,e.y-4,'smallPotion');
  if (e.type === 'bloodKnight') dropPickup(e.x,e.y-4,'largePotion');
  const deathColor = e.type === 'bloodKnight' ? '#fa688a' : e.type === 'spitter' ? '#a9e77a' : '#4a6b3a';
  spawnParticles(e.x, e.y-9, deathColor, e.type === 'bloodKnight' ? 22 : 12);
  spawnParticles(e.x, e.y-9, '#8a2a2a', 7);
  dropPickup(e.x, e.y-4, 'meat');
  if (Math.random() < 0.5) dropPickup(e.x, e.y-4, 'fiber');
  if (Math.random() < 0.22) dropPickup(e.x, e.y-4, 'berry');
  if (e.type === 'bloodKnight'){
    dropPickup(e.x, e.y-8, 'bloodCore');
    dropPickup(e.x, e.y-8, 'bloodCore');
    spawnText(e.x, e.y-25, '骑士陨落！', '#ff7890');
  } else {
    spawnText(e.x, e.y-20, '击杀!', '#ffd060');
  }
  if(e.type==='caveWarden'){
    dropPickup(e.x,e.y-5,'relicShard');dropPickup(e.x,e.y-5,'ironOre');
    spawnText(e.x,e.y-34,'遗迹守卫','#dbb978');
  }
  if(e.annualBoss){
    G.annualBossDefeated=true;
    for(let i=0;i<4;i++)dropPickup(e.x+rnd(-8,8),e.y-8,'relicShard');
    showToast('年度巨像已陨落！遗迹碎片可用于建造世界之门','#d9c8ff');
  }
  if(e.finalBoss){
    G.victory=true;
    G.gameOver=true;
    G.overT=0;
    panel=null;
    showToast('世界核心已恢复！你完成了远征。','#d9c8ff');
    saveGame();
  }
}

function hurtPlayer(dmg){
  if (player.invuln > 0 || G.gameOver ||
      (devModeEnabled && (devInvincible || devMaintainFullStatus))) return;
  const real = dmg * (1 - player.armor) * (1-G.growth.ranks.guard*0.04) * (G.wardTime>0?0.5:1);
  player.hp -= real;
  player.invuln = 0.55;
  player.hurtFlash = 0.4;
  if (window.PixelSurvivalAudio) PixelSurvivalAudio.play('hurt');
  shake = 5;
  spawnParticles(player.x, player.y-10, '#d04040', 6);
  spawnText(player.x, player.y-24, '-' + Math.round(real), '#ff5555');
  if (player.hp <= 0){ player.hp = 0; gameOver(); }
}

function gameOver(){
  if (G.gameOver) return;
  G.gameOver = true;
  G.overT = 0;
  saveGame();
  shake = 9;
  panel = null;
}

/* ══════════════════════════════════════════════════════════
   拾取物 / 粒子 / 文字
   ══════════════════════════════════════════════════════════ */
function dropPickup(x, y, type){
  pickups.push({
    x, y, type, t: 0, life: 26,
    vx: rnd(-40, 40), vy: rnd(-55, -15),
  });
}

function spawnParticles(x, y, color, n){
  if(window.PixelGfx)n=PixelGfx.scaleParticles(n);
  for (let i=0;i<n;i++){
    const life=rnd(0.3,0.75);
    particles.push({
      x, y,
      vx: rnd(-80, 80), vy: rnd(-130, -30),
      life, max:life,
      color, size: Math.random() < 0.12 ? 3 : Math.random() < 0.5 ? 1 : 2,
    });
  }
}

function spawnText(x, y, text, color){
  texts.push({ x, y, text, color, life: 0.95, max: 0.95 });
}
