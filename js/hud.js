'use strict';

/* ══════════════════════════════════════════════════════════
   准星
   ══════════════════════════════════════════════════════════ */
function drawCrosshair(){
  if (!mouse.active || panel) return;
  const firstPerson = !!(window.Pixel3D && typeof Pixel3D.firstPerson === 'function' && Pixel3D.firstPerson());
  const x = firstPerson ? W / 2 : mouse.x;
  const y = firstPerson ? H / 2 : mouse.y;
  const c = 'rgba(255,255,255,0.85)';
  if(firstPerson){R(x-6,y-1,4,3,'#202020');R(x+3,y-1,4,3,'#202020');R(x-1,y-6,3,4,'#202020');R(x-1,y+3,3,4,'#202020');R(x-5,y,3,1,c);R(x+3,y,3,1,c);R(x,y-5,1,3,c);R(x,y+3,1,3,c);R(x,y,1,1,c);return;}
  R(x-7, y, 5, 1, c);
  R(x+3, y, 5, 1, c);
  R(x, y-7, 1, 5, c);
  R(x, y+3, 1, 5, c);
  R(x, y, 1, 1, 'rgba(255,255,255,0.9)');
}
/* ══════════════════════════════════════════════════════════
   HUD：状态条
   ══════════════════════════════════════════════════════════ */
function drawBar(x, y, w, h, ratio, cDark, cLight, cTop){
  uiBar(x, y, w, h, ratio, { dark:cDark, light:cLight, top:cTop });
}

function drawStatusBars(){
  const p = player;
  // MC 风格：半透明深色条 + 白色描边
  R(4, 4, 108, 57, 'rgba(0,0,0,0.62)');
  R(5, 5, 106, 55, 'rgba(24,24,24,0.72)');
  R(5, 5, 106, 1, 'rgba(255,255,255,0.22)');
  const bx = 16, bw = 56;
  iconHeart(6, 6);
  uiBar(bx, 6, bw, 9, p.hp/p.maxHp, { dark:PAL.hpDark, light:PAL.hpLight, top:'#ffb0a0' });
  iconFood(6, 17);
  uiBar(bx, 17, bw, 9, p.hunger/p.maxHunger, { dark:PAL.hungerDark, light:PAL.hungerLight, top:'#ffd060' });
  R(8,29,2,2,'#83c7dc'); R(6,31,6,6,'#83c7dc'); R(8,32,2,4,'#d7f4ff');
  uiBar(bx, 28, bw, 8, p.thirst/p.maxThirst, { dark:'#315b70', light:'#57aecb', top:'#c7f5ff' });
  // 闪电（体力）
  R(9, 38, 2, 3, '#ffe066');
  R(7, 40, 4, 2, '#ffe066');
  R(7, 42, 2, 2, '#ffd23f');
  R(9, 44, 1, 1, '#ffd23f');
  uiBar(bx, 38, bw, 8, p.stamina/p.maxStamina, { dark:PAL.staDark, light:PAL.staLight, top:'#b8ecff' });
  R(7, 48, 1, 6, '#c7dad2');   // 管身
  R(10, 48, 1, 6, '#c7dad2');
  R(8, 48, 2, 6, '#2a3330');   // 管内
  R(8, 50, 2, 4, '#ea8170');   // 水银
  R(6, 53, 6, 4, '#c7dad2');   // 球泡
  R(7, 54, 4, 2, '#ea8170');   // 泡内水银
  uiBar(bx, 48, bw, 7, clamp((p.bodyTemp-30)/12,0,1),
    {dark:'#49666d',light:p.bodyTemp<34?'#86b7d2':'#70b78e',top:'#d8efd1'});

  const hpTxt = Math.ceil(p.hp)+'/'+p.maxHp;
  txt(hpTxt, 104, 7, { size:6, bold:true, color:'#ffd0d0', align:'right' });
  const huTxt = Math.round(p.hunger)+'%';
  txt(huTxt, 104, 18, { size:6, bold:true, color:'#fff0bd', align:'right' });
  const thTxt = Math.round(p.thirst)+'%';
  txt(thTxt, 104, 29, { size:6, bold:true, color:'#c8f5ff', align:'right' });
  const stTxt = Math.round(p.stamina)+'%';
  txt(stTxt, 104, 39, { size:6, bold:true, color:'#c8ffff', align:'right' });
  // 弓箭蓄力环：按住左键时在瞄准点出现
  if (p && p.chargeStart && typeof mouse !== 'undefined'){
    const weapon = ITEMS[p.weapon] || {};
    const need = (weapon.chargeTime || 1.1) * 1000;
    const ratio = Math.min(1, (performance.now() - p.chargeStart) / need);
    const cx = mouse.x, cy = mouse.y, radius = 15;
    ctx.save();
    ctx.lineWidth = 3;
    ctx.strokeStyle = 'rgba(0,0,0,0.55)';
    ctx.beginPath(); ctx.arc(cx, cy, radius, -Math.PI / 2, Math.PI * 1.5); ctx.stroke();
    ctx.strokeStyle = ratio >= 1 ? '#ffe066' : '#9fe4ff';
    ctx.beginPath(); ctx.arc(cx, cy, radius, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * ratio); ctx.stroke();
    if (ratio >= 1){
      ctx.fillStyle = '#ffe066';
      ctx.fillRect(cx - 1, cy - 1, 3, 3);
    }
    ctx.restore();
  }
  const status=nearLitCampfire(p.x,p.y)?'营火取暖':p.wetness>.35?'潮湿 '+Math.round(p.wetness*100)+'%':p.bodyTemp<34?'寒冷':p.hunger<25?'饥饿':p.thirst<25?'口渴':'';
  if(status){R(4,62,108,10,'rgba(0,0,0,0.72)');txt(status,8,64,{size:6,color:nearLitCampfire(p.x,p.y)?'#ffd080':'#aed9ff'});}
  const tempTxt=p.bodyTemp.toFixed(1)+'°';
  txt(tempTxt,103,48,{size:6,bold:true,color:p.bodyTemp<34?'#a8d7f0':p.bodyTemp>39?'#ffc18a':'#d8efd1',align:'right'});
}

function drawProgressHud(){
  const x = 118, y = 7;
  const title = '进阶 ' + (G.tech + 1) + ' · ' + TECH_LEVELS[G.tech].name;
  R(x - 3, y - 1, 106, 20, 'rgba(0,0,0,0.72)');
  R(x - 3, y - 1, 106, 1, 'rgba(255,255,255,0.2)');
  R(x - 3, y - 1, 2, 20, G.bloodMoon ? '#d85069' : '#9a8450');
  txt(localizeGameText(title), x, y + 1, { size:6, bold:true, color:'#e5d8a8' });
  const eventText = G.bloodMoon ? '血月来袭！'
    : G.day % 7 === 0 ? '血月今夜降临' : '血月倒计时 ' + (7 - (G.day % 7)) + ' 天';
  txt(localizeGameText(eventText), x, y + 10, { size:6, bold:true, color: G.bloodMoon ? '#ff8b9b' : '#c1d0bb' });
  if (panel !== 'tech' && panel !== 'pause' && !G.gameOver){
    uiButtons.push({ x:x - 3, y:y - 1, w:106, h:20, fn:() => { panel = 'tech'; } });
  }
  if (G.bloodMoon){
    R(W/2 - 25, 7, 50, 13, 'rgba(65,12,24,0.88)');
    txt('血月', W/2, 9, { size:8, bold:true, color:'#ff8792', align:'center' });
  }
}

/* ══════════════════════════════════════════════════════════
   HUD：装备
   ══════════════════════════════════════════════════════════ */
function drawEquipment(){
  const x = 7, y = 46;
  const wep = player.weapon;
  const arm = player.armorId;

  // 武器槽
  R(x, y, 12, 12, 'rgba(0,0,0,0.55)');
  if (wep) drawItemIcon(ctx, wep, x+1, y+1, 10);
  R(x, y, 12, 12, 'rgba(120,150,200,0.22)');

  // 护甲槽
  R(x+15, y, 12, 12, 'rgba(0,0,0,0.55)');
  if (arm) drawItemIcon(ctx, arm, x+16, y+1, 10);
  R(x+15, y, 12, 12, 'rgba(120,150,200,0.22)');

  // 名称
  txt(wep ? ITEMS[wep].name : '徒手', x+29, y+1, { size:7, bold:true, color: wep ? '#ffe0a0' : '#9aa0b0' });
  txt(arm ? ITEMS[arm].name : '无护甲', x+29, y+8, { size:7, bold:true, color: arm ? '#b0d0ff' : '#9aa0b0' });
}

/* ══════════════════════════════════════════════════════════
   HUD：小地图
   ══════════════════════════════════════════════════════════ */
function drawMinimap(){
  const MW = 78, MH = 78;
  const mx = W - MW - 7, my = 7;
  R(mx - 3, my - 3, MW + 6, MH + 6, 'rgba(0,0,0,0.72)');
  R(mx - 2, my - 2, MW + 4, MH + 4, '#373737');
  const mapPoint=(x,y)=>{
    if(G.mapId)return {x:mx+x/WORLD_W*MW,y:my+y/WORLD_H*MH};
    const tileSize=MW/31;
    return {x:mx+MW/2+(x-player.x)/TILE*tileSize,
      y:my+MH/2+(y-player.y)/TILE*tileSize};
  };
  if(G.mapId)ctx.drawImage(worldCv,0,0,WORLD_W,WORLD_H,mx,my,MW,MH);
  else{
    const centerX=Math.floor(player.x/TILE),centerY=Math.floor(player.y/TILE);
    const cell=MW/31;
    for(let ty=centerY-15;ty<=centerY+15;ty++)for(let tx=centerX-15;tx<=centerX+15;tx++){
      const terrain=MAP_TERRAIN[Math.max(0,getWorldTerrainIndex(tx,ty,G.worldLayer))];
      ctx.fillStyle=terrain.color;
      ctx.fillRect(mx+(tx-centerX+15)*cell,my+(ty-centerY+15)*cell,Math.ceil(cell),Math.ceil(cell));
    }
  }
  if (G.darkness > 0.08){
    ctx.fillStyle = 'rgba(8,14,48,' + (G.darkness * 0.72) + ')';
    ctx.fillRect(mx, my, MW, MH);
  }
  if(G.worldLayer==='surface')for(const house of villageHouses){
    const point=mapPoint(house.x,house.y);
    if(point.x>=mx+2&&point.x<=mx+MW-2&&point.y>=my+2&&point.y<=my+MH-2){R(point.x-2,point.y-2,4,4,'#e5c68a');R(point.x-1,point.y-1,2,2,'#935a35');}
  }
  const gates=G.inCave?(G.caveArrival?[G.caveArrival]:[]):caveEntrances;
  for(const gate of gates){const p=mapPoint(gate.x,gate.y);if(p.x>=mx+2&&p.x<=mx+MW-2&&p.y>=my+2&&p.y<=my+MH-2){R(p.x-3,p.y-3,7,7,'#291a0b');R(p.x-2,p.y-2,5,5,G.inCave?'#82ffbf':'#ffb54a');R(p.x-1,p.y-1,3,3,'#291a0b');}}
  for (const t of torches){
    const point=mapPoint(t.x,t.y);
    if(point.x>=mx&&point.x<=mx+MW&&point.y>=my&&point.y<=my+MH)
      R(point.x-1,point.y-1,2,2,fireLit(t)?'#ffb030':'#777777');
  }
  for (const e of enemies){
    const point=mapPoint(e.x,e.y);
    if(point.x>=mx&&point.x<=mx+MW&&point.y>=my&&point.y<=my+MH)
      R(point.x-1,point.y-1,2,2,e.type==='bloodKnight'?'#ff77a0':'#ff4040');
  }
  const camp=typeof currentCampMarker==='function'?currentCampMarker():null;
  if(camp && camp.layer === G.worldLayer){
    const markerPoint=mapPoint(camp.x,camp.y);
    if(markerPoint.x>=mx && markerPoint.x<=mx+MW && markerPoint.y>=my && markerPoint.y<=my+MH){
      R(markerPoint.x-3,markerPoint.y-3,7,7,'#17150c');
      R(markerPoint.x-2,markerPoint.y-2,5,5,'#ffe090');
      R(markerPoint.x,markerPoint.y-1,1,3,'#563c1d');
    }
  }
  const {x:px,y:py}=mapPoint(player.x,player.y);
  R(px-2, py-2, 5, 5, 'rgba(120,255,120,0.28)');
  R(px-1, py-1, 3, 3, '#60ff60');
  R(px, py, 1, 1, '#ffffff');
  R(mx, my + MH - 1, MW, 1, 'rgba(0,0,0,0.45)');
  R(mx + MW - 1, my, 1, MH, 'rgba(0,0,0,0.45)');
}

/* ══════════════════════════════════════════════════════════
   HUD：昼夜指示
   ══════════════════════════════════════════════════════════ */
function drawDayNight(){
  const cx = W - 22, cy = 100;
  const r = 9;

  R(cx - r - 1, cy - r - 1, r*2+2, r*2+2, 'rgba(0,0,0,0.78)');

  // 进度环
  ctx.strokeStyle = 'rgba(150,150,150,0.5)';
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.arc(cx, cy, r, 0, Math.PI * 2);
  ctx.stroke();

  // 太阳/月亮位置
  const ang = G.dayTime * Math.PI * 2 - Math.PI/2;
  const ox = cx + Math.cos(ang) * r;
  const oy = cy + Math.sin(ang) * r;

  const isNight = G.darkness > 0.3;
  if (isNight){
    R(ox-2, oy-2, 5, 5, G.bloodMoon ? '#ff6578' : '#dfe6ff');
    R(ox-1, oy-2, 4, 5, G.bloodMoon ? '#571c32' : '#101830');
  } else {
    R(ox-2, oy-2, 5, 5, '#ffd24a');
    R(ox-1, oy-1, 3, 3, '#fff0a0');
  }

  ctx.lineWidth = 1;
}

/* ══════════════════════════════════════════════════════════
   HUD：快捷栏（Minecraft 风格）
   ══════════════════════════════════════════════════════════ */
const SLOT = 20, SLOT_GAP = 0;

function hotbarLayout(){
  const n = HOTBAR_SIZE;
  const totalW = n * SLOT + (n - 1) * SLOT_GAP;
  const x0 = Math.round((W - totalW) / 2);
  const y0 = H - SLOT - 6;
  return { x0, y0, totalW, n };
}

function drawHotbar(){
  const { x0, y0, n } = hotbarLayout();
  hoverSlot = -1;
  const barW = n * SLOT + (n-1) * SLOT_GAP;
  // MC 快捷栏：深色半透明底 + 白色描边
  R(x0 - 2, y0 - 2, barW + 4, SLOT + 4, 'rgba(0,0,0,0.62)');
  R(x0 - 1, y0 - 1, barW + 2, SLOT + 2, 'rgba(26,26,26,0.62)');
  R(x0 - 1, y0 - 1, barW + 2, 1, 'rgba(255,255,255,0.18)');
  uiButtons.push({ x: x0 - 2, y: y0 - 2, w: barW + 4, h: SLOT + 4, fn: null });

  for (let i = 0; i < n; i++){
    const id = hotbar[i];
    const sx = x0 + i * (SLOT + SLOT_GAP);
    const sy = y0;
    const count = id ? inv[id] || 0 : 0;
    if (mouse.x >= sx && mouse.x <= sx + SLOT && mouse.y >= sy && mouse.y <= sy + SLOT) hoverSlot = i;
    const selected = selectedHotbar === i;
    R(sx + 1, sy + 1, SLOT - 2, SLOT - 2, 'rgba(0,0,0,0.16)');
    R(sx + 1, sy + 1, SLOT - 2, 1, 'rgba(0,0,0,0.42)');
    R(sx + 1, sy + 1, 1, SLOT - 2, 'rgba(0,0,0,0.42)');
    R(sx + 1, sy + SLOT - 2, SLOT - 2, 1, 'rgba(255,255,255,0.16)');
    R(sx + SLOT - 2, sy + 1, 1, SLOT - 2, 'rgba(255,255,255,0.16)');
    if (id && count > 0) drawItemIcon(ctx, id, sx + 2, sy + 2, 16);
    else if (id){ ctx.globalAlpha = 0.28; drawItemIcon(ctx, id, sx + 2, sy + 2, 16); ctx.globalAlpha = 1; }
    if (count > 0){
      countText(count > 64 ? 64 : count, sx + SLOT - 2, sy + SLOT - 2);
    }
    if (selected){
      R(sx, sy, SLOT, 1, '#e8c477');
      R(sx, sy + SLOT - 1, SLOT, 1, '#e8c477');
      R(sx, sy, 1, SLOT, '#e8c477');
      R(sx + SLOT - 1, sy, 1, SLOT, '#e8c477');
    }
    uiButtons.push({ x: sx, y: sy, w: SLOT, h: SLOT, fn: () => selectHotbar(i) });
  }
}

/* ══════════════════════════════════════════════════════════
   HUD：第一人称手持物品
   ══════════════════════════════════════════════════════════ */
function drawFirstPersonHand(){
  // No flat block arm when 3D meshes cannot render. Keep selected item visible.
  const id=hotbar[selectedHotbar];if(!id||!ITEMS[id]||!(inv[id]>0))return;
  const size=34*clamp(H/270,.75,1.6);
  ctx.save();ctx.globalAlpha=.9;drawItemIcon(ctx,id,W-size-10,H-size-32,size);ctx.restore();
}

/* ══════════════════════════════════════════════════════════
   背包：Minecraft 原版物品栏 GUI
   ══════════════════════════════════════════════════════════ */
const INVENTORY_PANEL = { x:152, y:52, w:176, h:166 };

function drawInventoryPanel(){
  hoverCraftItem = null;
  ctx.fillStyle = 'rgba(12,10,8,0.72)';
  ctx.fillRect(0, 0, W, H);

  const px = INVENTORY_PANEL.x, py = INVENTORY_PANEL.y, pw = INVENTORY_PANEL.w, ph = INVENTORY_PANEL.h;
  R(px-2,py-2,pw+4,ph+4,'#b99a60');R(px,py,pw,ph,'#24282b');txt('背包',px+8,py-12,{size:8,bold:true,color:'#f2d9a6'});R(px+26,py+8,50,64,'#15191c');for(let i=0;i<4;i++)uiSlot(px+8,py+8+i*18,16,{fill:'#44484a'});for(let i=0;i<27;i++)uiSlot(px+8+i%9*18,py+84+Math.floor(i/9)*18,16,{fill:'#44484a'});for(let i=0;i<HOTBAR_SIZE;i++)uiSlot(px+8+i*18,py+142,16,{fill:'#44484a',selected:i===selectedHotbar});for(let i=0;i<4;i++)uiSlot(px+98+i%2*18,py+18+Math.floor(i/2)*18,16,{fill:'#44484a'});uiSlot(px+154,py+28,16,{fill:'#44484a'});txt('×',px+pw-7,py-12,{size:9,color:'#f2d9a6'});uiButtons.push({x:px+pw-15,y:py-15,w:18,h:14,fn:()=>{returnHeldToInventory();panel=null;}});

  // 四个防具槽
  EQUIPMENT_ARMOR_SLOTS.forEach((slot, index) => {
    const x = px + 8, y = py + 8 + index * 18;
    const id = player.equipment && player.equipment[slot.id];
    uiButtons.push({ x, y, w:16, h:16, slot:{ kind:'armor', slotId:slot.id } });
    if (slotHover(x, y, 16)){
      paintSlotHover(x, y, 16);
      if (id) hoverCraftItem = { id, count:1 };
    }
    if (id) drawItemIcon(ctx, id, x, y, 16);
  });

  drawInventoryPlayerPreview(px + 26, py + 8, 50, 64);

  // 2×2 合成
  drawInventoryCraftGrid(px + 98, py + 18);

  // 背包 3×9 + 快捷栏
  const bag = drawBagSlots(px + 8, py + 84, 3, 9, 18);
  drawHotbarRow(px + 8, py + 142, 18);

  // 分页按钮
  if (bag.pages > 1){
    const pagerX = px + pw - 58, pagerY = py + 6;
    uiButton(pagerX, pagerY, 12, 9, '‹', { kind:'stone', size:7 });
    uiButtons.push({ x:pagerX, y:pagerY, w:12, h:9, fn:() => { inventoryPage = Math.max(0, inventoryPage - 1); } });
    uiButton(pagerX + 30, pagerY, 12, 9, '›', { kind:'stone', size:7 });
    uiButtons.push({ x:pagerX + 30, y:pagerY, w:12, h:9, fn:() => { inventoryPage = Math.min(bag.pages - 1, inventoryPage + 1); } });
    txt((inventoryPage + 1) + '/' + bag.pages, pagerX + 21, pagerY + 1,
      { size:6, bold:true, color:'#404040', align:'center' });
  }

  // 垃圾桶（窗口右侧）
  const trashX = px + pw + 10, trashY = py + ph - 28;
  txt('丢弃', trashX + 9, trashY - 10, { size:6, bold:true, color:'#e7e7e7', align:'center' });
  uiButtons.push({ x:trashX, y:trashY, w:18, h:18, slot:{ kind:'trash' } });
  uiSlot(trashX, trashY, 18, {});
  // 简易垃圾桶图标
  R(trashX + 4, trashY + 5, 10, 2, '#6b6b6b');
  R(trashX + 5, trashY + 8, 8, 7, '#6b6b6b');
  R(trashX + 7, trashY + 10, 1, 4, '#3f3f3f');
  R(trashX + 10, trashY + 10, 1, 4, '#3f3f3f');
  if (slotHover(trashX, trashY, 18)) paintSlotHover(trashX, trashY, 18);

  // 手中的物品
  drawHeldStack();
}

/* 背包里的角色预览（MC 原版会在这里显示玩家模型） */
function drawInventoryPlayerPreview(x,y,w,h){
  // A compact equipment summary, not the mismatched old pixel avatar.
  const id=hotbar[selectedHotbar];
  if(id&&ITEMS[id]&&inv[id]>0)drawItemIcon(ctx,id,x+w/2-13,y+8,26);
  else txt('—',x+w/2,y+16,{size:12,color:'#899397',align:'center'});
  iconHeart(x+5,y+39);
  uiBar(x+16,y+39,w-21,7,player.hp/player.maxHp,{dark:PAL.hpDark,light:PAL.hpLight,top:'#ffb0a0'});
  iconFood(x+5,y+51);
  uiBar(x+16,y+51,w-21,7,player.hunger/player.maxHunger,{dark:PAL.hungerDark,light:PAL.hungerLight,top:'#ffd060'});
}

/* ── 通用：鼠标上拿着的物品 ─────────────────── */
function drawHeldStack(){
  if (!craftHeld) return;
  const x = Math.round(mouse.x - 8), y = Math.round(mouse.y - 8);
  ctx.globalAlpha = 0.92;
  drawItemIcon(ctx, craftHeld.id, x, y, 16);
  if (craftHeld.count > 1){
    countText(craftHeld.count, x + 15, y + 15);
  }
  ctx.globalAlpha = 1;
}

/* ══════════════════════════════════════════════════════════
   HUD：提示条
   ══════════════════════════════════════════════════════════ */
function drawToast(){
  if (toast.t <= 0) return;
  const a = clamp(toast.t / 0.55, 0, 1);
  ctx.globalAlpha = a;
  setFont(9, true);
  ctx.textAlign = 'center';
  const tw = ctx.measureText(localizeGameText(toast.text)).width;
  const bw = tw + 18, bx = Math.round(W/2 - bw/2), by = 44;
  R(bx, by, bw, 18, 'rgba(0,0,0,0.72)');
  R(bx, by, bw, 1, 'rgba(255,255,255,0.22)');
  ctx.globalAlpha = a;
  txt(toast.text, W/2, by + 3, { size:9, bold:true, color: toast.color, align:'center' });
  ctx.globalAlpha = 1;
  ctx.textAlign = 'left';
}

/* ══════════════════════════════════════════════════════════
   HUD：底部操作提示
   ══════════════════════════════════════════════════════════ */
let hotbarNoticeUntil=0;
function drawHints(){
 if(panel||G.gameOver)return;
 if(performance.now()<hotbarNoticeUntil){
  const id=hotbar[selectedHotbar], item=id&&ITEMS[id]&&inv[id]>0?ITEMS[id]:null;
  const label=item?item.name:'空手';setFont(9,true);
  const w=Math.max(65,ctx.measureText(localizeGameText(label)).width+32),x=(W-w)/2;
  ctx.save();ctx.globalAlpha=clamp((hotbarNoticeUntil-performance.now())/350,0,1);
  R(x,4,w,17,'rgba(17,20,20,.86)');R(x,4,w,1,'#b99a60');
  if(item)drawItemIcon(ctx,id,x+4,6,12);
  txt(label,W/2+(item?6:0),8,{size:9,bold:true,color:'#f4e3bc',align:'center'});ctx.restore();
 }
 const buttons=[['E','背包',()=>{panel='inventory';clearInput();}],['J','帮助',()=>openGuidePanel(null)],['Esc','设置',()=>{panel='pause';clearInput();}]];
 buttons.forEach(([key,label,fn],i)=>{const x=i===0?7:W-74+(i-1)*34,y=H-23;R(x,y,30,17,'rgba(20,23,23,.85)');txt(key,x+15,y+2,{size:6,bold:true,color:'#e6c98f',align:'center'});txt(label,x+15,y+9,{size:5,color:'#eee',align:'center'});uiButtons.push({x,y,w:30,h:17,fn});});
}

function nearestWorldAction(){
  if(panel||G.gameOver)return null;
  let best=null;
  const consider=(object,text,run,range=3)=>{
    if(!object)return;
    const distance=Math.hypot(object.x-player.x,object.y-player.y);
    if(distance<=TILE*range&&(!best||distance<best.distance))best={object,text,run,distance};
  };
  if(G.inCave)consider(G.caveArrival,'返回地表',()=>returnToSurface(),4);
  else for(const entry of caveEntrances)consider(entry,'进入地牢',()=>tryUseCaveEntrance(),4);
  for(const machine of machines)consider(machine,'打开工作站',()=>{
    if(window.PixelSurvivalAudio)PixelSurvivalAudio.play('craft');
    panel='machine';selectedMachine=machine;machinePanelTab='input';machinePanelPage=0;clearInput();
    if(document.pointerLockElement===canvas&&document.exitPointerLock)document.exitPointerLock();
  });
  if(!G.inCave)for(const v of villagers)consider(v,'交易',()=>openVillageTrade(v));
  for(const r of ruins)if(!r.opened)consider(r,'探索遗迹',()=>openRuin(r));
  for(const b of placedBlocks)if(b.type==='worldGate')consider(b,'挑战核心',()=>activateWorldGate(b));
  for(const f of torches)if(f.kind==='campfire')consider(f,'篝火',()=>interactCampfire(f,hotbar[selectedHotbar]));
  const river=findRiverTileNear(player.x,player.y,TILE*3);
  if(river&&inv.emptyBottle>0)consider(river,'装水',()=>{if(takeItem('emptyBottle',1)){addItem('dirtyWater',1);showToast('已装入瓶装河水','#a8e0ff');}});
  return best;
}
function interactNearby(){const action=nearestWorldAction();if(!action)return false;action.run();return true;}
function drawWorldActionHint(){
  const action=nearestWorldAction();if(!action)return;
  const pos=worldToScreen(action.object.x,action.object.y);
  const sx=pos.visible!==false&&Number.isFinite(pos.x)?clamp(pos.x,42,W-42):W/2;
  const sy=pos.visible!==false&&Number.isFinite(pos.y)?clamp(pos.y-26,33,H-60):H*.65;
  setFont(7,true);const width=Math.max(32,ctx.measureText(localizeGameText(action.text)).width+24);
  const x=clamp(sx-width/2,8,W-width-8);
  R(x,sy,width,14,'rgba(14,18,19,.88)');R(x,sy,width,1,'#b99a60');
  R(x+2,sy+2,13,10,'#d8bd85');txt('F',x+8.5,sy+3,{size:7,bold:true,color:'#28241d',align:'center'});
  txt(action.text,x+18,sy+3,{size:7,bold:true,color:'#fff0bd'});
  uiButtons.push({x,y:sy,w:width,h:14,fn:interactNearby});
}
