/* ══════════════════════════════════════════════════════════
   启动
   ══════════════════════════════════════════════════════════ */
restoreModDefinitions();
try{
  const savedLanguage=localStorage.getItem('pixel-survival-language');
  if(savedLanguage==='zh-CN'||savedLanguage==='en'||savedLanguage==='ja')gameLanguage=savedLanguage;
}catch(error){
  console.error('[Pixel Survival] 无法读取语言设置',error);
}
updateDocumentLanguage();
// 保险启动：game.html?safe=1 强制 2.5D、流畅画质，避开无法初始化的 WebGL。
// 不修改存档；用户可在设置中切回 3D。
if (typeof location!=='undefined' && typeof URLSearchParams!=='undefined' && new URLSearchParams(location.search).has('safe')){
  try{PixelGfx.set({engine:'2d',resolution:1,viewDistance:14,particles:0.4,shadows:false,lighting:false});}
  catch(error){console.warn('[Pixel Survival] 安全画质回退失败',error);}
}
reset();
titleMenuHasSave=loadGame();
panel='title';
resize();
requestAnimationFrame(loop);
