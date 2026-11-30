/* 远征导航：营地标记、返回方向与轻量性能监测。无需额外素材。 */
'use strict';
let showPerformanceHud = false;
function navigationText(zh,en,ja){
  return gameLanguage==='en'?en:gameLanguage==='ja'?ja:zh;
}
function validCampMarker(marker, game){
  return !!(marker && typeof marker === 'object' && !Array.isArray(marker) &&
    Number.isFinite(marker.x) && Number.isFinite(marker.y) &&
    Math.abs(marker.x) <= 1e9 && Math.abs(marker.y) <= 1e9 &&
    (marker.layer === 'surface' || marker.layer === 'cave') &&
    marker.worldSeed === game.worldSeed &&
    (marker.mapId || null) === (game.mapId || null) &&
    (!game.mapId || (marker.x >= 0 && marker.x <= WORLD_W && marker.y >= 0 && marker.y <= WORLD_H)));
}
function currentCampMarker(){
  return G && validCampMarker(G.campMarker, G) ? G.campMarker : null;
}
function setCampMarker(){
  if(!G || !player || G.gameOver || panel) return false;
  G.campMarker = {
    x: Math.round(player.x), y: Math.round(player.y),
    layer:G.worldLayer || 'surface', worldSeed:G.worldSeed, mapId:G.mapId || null
  };
  showMap = true;
  showToast(navigationText('已标记营地 · Alt+M 清除','Camp marked · Alt+M to remove','キャンプを登録 · Alt+Mで削除'),'#a5efb2');
  return true;
}
function clearCampMarker(){
  if(!G || !currentCampMarker() || panel || G.gameOver) return false;
  G.campMarker=null;
  showToast(navigationText('营地标记已清除','Camp marker cleared','キャンプ標識を削除しました'),'#a8e0ff');
  return true;
}
function campNavigationInfo(){
  const camp=currentCampMarker();
  if(!camp || !player)return null;
  if(camp.layer !== G.worldLayer)return {camp, otherLayer:true, distance:null};
  const dx=camp.x-player.x, dy=camp.y-player.y;
  return {camp, otherLayer:false, dx, dy, distance:Math.round(Math.hypot(dx,dy)/TILE),
    angle:Math.atan2(dy,dx)};
}
function drawCampNavigation(){
  if(panel || !G || G.gameOver)return;
  const info=campNavigationInfo();
  if(!info)return;
  const bx=5, by=86, bw=133, bh=25;
  R(bx,by,bw,bh,'rgba(7,14,19,0.8)');
  R(bx,by,bw,1,'rgba(248,217,133,0.55)');
  txt(navigationText('营地导航','Camp navigation','キャンプ案内'),bx+6,by+4,{size:7,bold:true,color:'#ffe29e'});
  if(info.otherLayer){
    const location=info.camp.layer==='cave'?navigationText('洞穴','cave','洞窟'):navigationText('地表','surface','地上');
    txt(navigationText('目标位于','Marker in ','標識：')+location, bx+6,by+14,{size:6,bold:true,color:'#c6d5cc'});
    return;
  }
  // 方向按世界地图的上下左右显示，不受 3D 镜头旋转影响。
  const i=(Math.round(info.angle/Math.PI*4)+8)%8;
  const direction=gameLanguage==='en'?['E','SE','S','SW','W','NW','N','NE'][i]:
    gameLanguage==='ja'?['東','南東','南','南西','西','北西','北','北東'][i]:
    ['东','东南','南','西南','西','西北','北','东北'][i];
  const label=info.distance<=2?navigationText('已抵达营地','At camp','キャンプに到着'):
    navigationText('向'+direction+' · 约 '+info.distance+' 格',direction+' · '+info.distance+' tiles',direction+' · '+info.distance+' マス');
  txt(label,bx+6,by+14,{size:6,bold:true,color:'#c6e8df'});
}
function drawDungeonNavigation(){
  if(panel||!G||!player||G.gameOver)return;
  let line='';if(G.inCave)line=navigationText('出口 / F9 紧急撤离','Exit / F9 emergency exit','出口 / F9 緊急脱出');
  else{const e=nearestDungeonEntrance();if(!e)return;const dx=e.x-player.x,dy=e.y-player.y,d=Math.round(Math.hypot(dx,dy)/TILE);const i=(Math.round(Math.atan2(dy,dx)/Math.PI*4)+8)%8;
  const dirs=gameLanguage==='en'?['E','SE','S','SW','W','NW','N','NE']:gameLanguage==='ja'?['東','南東','南','南西','西','北西','北','北東']:['东','东南','南','西南','西','西北','北','东北'];
  line=Math.hypot(dx,dy)<=TILE*4?navigationText('F 进入地牢','F Enter dungeon','F ダンジョンへ'):navigationText('地牢 '+dirs[i]+' · '+d+' 格','Dungeon '+dirs[i]+' · '+d+' tiles','地下 '+dirs[i]+' · '+d+' マス');}
  const w=Math.max(85,ctx.measureText(line).width+12);R(W/2-w/2,42,w,12,'rgba(24,19,12,.82)');txt(line,W/2,45,{size:6,bold:true,color:'#ffd188',align:'center'});
}
function drawPerformanceMonitor(){
  if(!showPerformanceHud || panel || !G || G.gameOver)return;
  const stats=window.Pixel3D&&typeof Pixel3D.stats==='function'?Pixel3D.stats():{};
  const mode=window.Pixel3D&&Pixel3D.active()?'3D':'2.5D';
  const chunks=Number.isFinite(stats.chunks)?stats.chunks:0;
  const cubes=Number.isFinite(stats.cubes)?stats.cubes:0;
  const draws=Number.isFinite(stats.draws)?stats.draws:0;
  const x=5,y=116,w=150,h=34;
  R(x,y,w,h,'rgba(7,13,19,0.82)');
  R(x,y,w,1,'rgba(154,202,255,0.6)');
  txt(navigationText('监测 ','Monitor ','監視 ')+mode+' · FPS '+Math.round(fpsSmooth),x+6,y+4,{size:7,bold:true,color:fpsSmooth<25?'#ffb0a0':'#c2eece'});
  txt(navigationText('区块 ','Chunks ','チャンク ')+chunks+' · '+navigationText('方块 ','Cubes ','ブロック ')+cubes+' · '+navigationText('绘制 ','Draws ','描画 ')+draws,x+6,y+15,{size:6,bold:true,color:'#bed4dd'});
  txt(navigationText('F7 隐藏 · 坐标 ','F7 hide · Pos ','F7 非表示 · 座標 ')+Math.floor(player.x/TILE)+','+Math.floor(player.y/TILE),x+6,y+24,{size:6,bold:true,color:'#bed4dd'});
}
