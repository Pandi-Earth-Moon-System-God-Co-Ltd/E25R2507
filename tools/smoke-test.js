'use strict';
/* eslint-disable no-console */
/*
 * 无浏览器冒烟测试：用最小 DOM / Canvas 桩加载全部游戏脚本，
 * 依次绘制标题、HUD、各个面板与第一人称渲染分支，捕获运行时异常。
 *
 *   node tools/smoke-test.js
 */
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ROOT = path.resolve(__dirname, '..');

/* ── Canvas 2D 桩 ─────────────────────────────── */
function makeContext(canvas) {
  const state = {
    canvas,
    font: '',
    fillStyle: '#000',
    strokeStyle: '#000',
    textAlign: 'left',
    textBaseline: 'top',
    lineWidth: 1,
    globalAlpha: 1,
    globalCompositeOperation: 'source-over',
    imageSmoothingEnabled: false,
    imageDrawCalls: [],
  };
  const gradient = { addColorStop() {} };
  const real = {
    measureText(text) { return { width: String(text).length * 4.5 }; },
    createRadialGradient() { return gradient; },
    createLinearGradient() { return gradient; },
    createPattern() { return {}; },
    getImageData(x, y, w, h) { return { data: new Uint8ClampedArray(Math.max(1, w * h * 4)), width: w, height: h }; },
    putImageData() {},
    drawImage(...args) { state.imageDrawCalls.push(args); },
    setTransform() {},
    getContextAttributes() { return {}; },
  };
  return new Proxy(state, {
    get(target, prop) {
      if (prop in real) return real[prop];
      if (prop in target) return target[prop];
      if (prop === 'then') return undefined;
      return () => {};
    },
    set(target, prop, value) { target[prop] = value; return true; },
  });
}

function makeCanvas(width = 480, height = 270) {
  const canvas = {
    width,
    height,
    style: {},
    nodeType: 1,
    tagName: 'CANVAS',
    getContext(type) {
      if (type === '2d') return (canvas._ctx || (canvas._ctx = makeContext(canvas)));
      return null; // WebGL 不可用 → 引擎退回 2.5D，测试不依赖 GL
    },
    getBoundingClientRect() { return { left: 0, top: 0, width: 960, height: 540 }; },
    addEventListener() {},
    removeEventListener() {},
    appendChild() {},
    requestPointerLock() {},
  };
  return canvas;
}

function makeElement(tag = 'div') {
  const el = {
    tagName: String(tag).toUpperCase(),
    nodeType: 1,
    className: '',
    style: {},
    dataset: {},
    children: [],
    textContent: '',
    innerHTML: '',
    files: [],
    value: '',
    hidden: false,
    _attrs: {},
    append(...nodes) { el.children.push(...nodes); },
    appendChild(node) { el.children.push(node); return node; },
    replaceChildren() { el.children.length = 0; },
    remove() {},
    addEventListener() {},
    removeEventListener() {},
    setAttribute(name, value) { el._attrs[name] = value; },
    getAttribute(name) { return el._attrs[name]; },
    removeAttribute(name) { delete el._attrs[name]; },
    querySelector(selector) { return findElement(el, selector); },
    querySelectorAll() { return []; },
    closest(selector) { return null; },
    focus() {},
    click() {},
    insertBefore(node) { el.children.push(node); },
    getBoundingClientRect() { return { left: 0, top: 0, width: 100, height: 20 }; },
  };
  if (tag === 'canvas') Object.assign(el, makeCanvas(64, 64));
  return el;
}

function walkElements(root, visit) {
  for (const child of root.children) {
    if (!child || typeof child !== 'object') continue;
    if (visit(child)) return true;
    if (child.children && walkElements(child, visit)) return true;
  }
  return false;
}

function findElement(root, selector) {
  let found = null;
  const nameMatch = /^\[name=["']?([^"'\]]+)["']?\]$/.exec(selector);
  walkElements(root, (node) => {
    if (nameMatch && node.name === nameMatch[1]) { found = node; return true; }
    if (selector.startsWith('.') && String(node.className || '').split(/\s+/).includes(selector.slice(1))) { found = node; return true; }
    if (/^[a-z0-9]+$/i.test(selector) && String(node.tagName).toLowerCase() === selector.toLowerCase()) { found = node; return true; }
    return false;
  });
  return found;
}

/* ── 全局环境 ─────────────────────────────────── */
const gameCanvas = makeCanvas(480, 270);
const elements = { game: gameCanvas, 'save-file-input': makeElement('input'), 'studio-file-input': makeElement('input'), 'game-studio': makeElement('div') };

class FakeImage {
  constructor() {
    this.complete = true;
    this.naturalWidth = 16;
    this.naturalHeight = 16;
    this.width = 16;
    this.height = 16;
    this._src = '';
  }
  set src(value) { this._src = value; }
  get src() { return this._src; }
  decode() { return Promise.resolve(); }
  addEventListener() {}
}

const storage = new Map();
const localStorage = {
  getItem(key) { return storage.has(String(key)) ? storage.get(String(key)) : null; },
  setItem(key, value) { storage.set(String(key), String(value)); },
  removeItem(key) { storage.delete(String(key)); },
  clear() { storage.clear(); },
  get length() { return storage.size; },
};

const errors = [];
const sandbox = {
  console: {
    log: (...args) => console.log(...args),
    warn: (...args) => console.warn('[warn]', ...args),
    error: (...args) => { errors.push(args.map(String).join(' ')); console.error('[error]', ...args); },
    info: () => {},
  },
  document: {
    getElementById(id) { return elements[id] || (elements[id] = makeElement('div')); },
    createElement(tag) { return makeElement(tag); },
    createTextNode(text) { return { textContent: text }; },
    addEventListener() {},
    removeEventListener() {},
    body: makeElement('body'),
    hidden: false,
    pointerLockElement: null,
    exitPointerLock() {},
    querySelector() { return null; },
    querySelectorAll() { return []; },
  },
  window: null,
  localStorage,
  performance: { now: () => Date.now() },
  requestAnimationFrame() { return 1; },
  cancelAnimationFrame() {},
  Image: FakeImage,
  Audio: class { constructor(src){ this.src=src; this.volume=0; this.paused=true; } play(){ return Promise.resolve(); } pause(){} cloneNode(){ return new this.constructor(this.src); } },
  Blob: class { constructor(parts) { this.parts = parts; } },
  URL: { createObjectURL: () => 'blob:test', revokeObjectURL() {} },
  FileReader: class { readAsDataURL() {} },
  navigator: { language: 'zh-CN', userAgent: 'node' },
  setTimeout, clearTimeout, setInterval, clearInterval,
  Math, Date, JSON, Object, Array, String, Number, Boolean, RegExp, Error, TypeError, Map, Set, WeakMap, Promise,
  Uint8Array, Uint16Array, Uint32Array, Int8Array, Int16Array, Int32Array, Float32Array, Float64Array, Uint8ClampedArray,
  ArrayBuffer, DataView, parseInt, parseFloat, isNaN, isFinite, encodeURIComponent, decodeURIComponent, escape, unescape,
};
sandbox.window = sandbox;
sandbox.globalThis = sandbox;
sandbox.self = sandbox;
sandbox.addEventListener = () => {};
sandbox.removeEventListener = () => {};
sandbox.innerWidth = 960;
sandbox.innerHeight = 540;
sandbox.devicePixelRatio = 1;
sandbox.AudioContext = undefined;
sandbox.webkitAudioContext = undefined;
sandbox.document.documentElement = makeElement('html');
sandbox.document.body = makeElement('body');
sandbox.document.addEventListener = () => {};
sandbox.document.removeEventListener = () => {};
vm.createContext(sandbox);

const scripts = [
  'js/core.js', 'js/theme.js', 'js/mc-textures.js', 'js/localization-ja.js', 'js/graphics.js',
  'js/world.js', 'js/input.js', 'js/player.js', 'js/pets.js', 'js/update.js', 'js/sprites.js',
  'js/item-icons.js', 'assets/sprites/item-manifest.js', 'assets/kenney/manifest.js', 'assets/external/manifest.js', 'js/kenney-mesh-renderer.js', 'js/render3d.js', 'js/render.js', 'js/hud.js', 'js/navigation.js', 'js/tooltip.js',
  'js/crafting.js', 'js/panels.js', 'js/guns.js', 'js/skills.js', 'js/village.js', 'js/growth.js',
  'js/save.js', 'js/loop.js', 'js/mod-api.js', 'js/studio.js', 'js/editor.js', 'js/title-screen.js', 'mods/sample-effects.js', 'js/mc-sounds.js', 'assets/music/ambient.js',
  'js/settings-panel.js', 'assets/animations/world-effects.js', 'js/startup.js',
];

let loaded = 0;
for (const rel of scripts) {
  const code = fs.readFileSync(path.join(ROOT, rel), 'utf8');
  try {
    vm.runInContext(code, sandbox, { filename: rel });
    loaded++;
  } catch (error) {
    errors.push(`${rel}: ${error.stack}`);
    console.error(`✗ ${rel}\n${error.stack}`);
  }
}
console.log(`已加载 ${loaded}/${scripts.length} 个脚本`);

/* ── 场景检查 ─────────────────────────────────── */
vm.runInContext(`
  window.__t = {
    get G(){ return G; },
    get player(){ return player; },
    get inv(){ return inv; },
    get mouse(){ return mouse; },
    get panel(){ return panel; },
    set panel(v){ panel = v; },
    get uiButtons(){ return uiButtons; },
    get ITEMS(){ return ITEMS; },
    get RECIPES(){ return RECIPES; },
    get CRAFT_GRIDS(){ return CRAFT_GRIDS; },
    get ctx2d(){ return ctx; },
    get craftHeld(){ return craftHeld; },
    set craftHeld(v){ craftHeld = v; },
    get hoverCraftItem(){ return hoverCraftItem; },
    set hoverCraftItem(v){ hoverCraftItem = v; },
    get hoverSlot(){ return hoverSlot; },
    set hoverSlot(v){ hoverSlot = v; },
    get STUDIO_MODULES(){ return STUDIO_MODULES; },
    set studioTab(v){ studioTab = v; },
    get selectedMachine(){ return selectedMachine; },
    set selectedMachine(v){ selectedMachine = v; },
    get selectedVillager(){ return selectedVillager; },
    set selectedVillager(v){ selectedVillager = v; },
    set nearCraftingTable(v){ nearCraftingTable = v; },
    get craftGrid(){ return craftGrid; },
    get autoFillRecipe(){ return autoFillRecipe; },
    get matchCraftRecipe(){ return matchCraftRecipe; },
    get takeCraftOutput(){ return takeCraftOutput; },
    get returnCraftingItems(){ return returnCraftingItems; },
    get resetCraftingState(){ return resetCraftingState; },
    get handlePanelClick(){ return handlePanelClick; },
    get drawTooltip(){ return drawTooltip; },
    get drawItemIcon(){ return drawItemIcon; },
    get renderGameStudio(){ return renderGameStudio; },
    get MCTextures(){ return window.MCTextures; },
    get Pixel3D(){ return window.Pixel3D; },
    get PixelGfx(){ return window.PixelGfx; },
  };
`, sandbox);
const T = sandbox.__t;
const ctx = sandbox;
function run(label, fn) {
  try {
    fn();
  } catch (error) {
    errors.push(`${label}: ${error.stack}`);
    console.error(`✗ ${label}\n${error.stack}`);
  }
}

run('reset + 首帧', () => {
  ctx.reset();
  ctx.panel = 'title';
  ctx.render();
});

const panels = ['title', 'pause', 'inventory', 'craft', 'tech', 'character', 'saves', 'growth', 'skills', 'ach', 'guide', 'settings', 'machine', 'trade'];
for (const name of panels) {
  run(`面板 ${name}`, () => {
    if (name === 'machine') {
      T.panel = 'machine';
      T.selectedMachine = { type: 'copperFurnace', x: 100, y: 100, input: { copperOre: 3 }, output: { copperIngot: 1 }, fuel: 2, progress: 1, power: 0, dir: 0, activeRecipe: null, hp: 100 };
    } else if (name === 'trade') {
      T.panel = 'trade';
      T.selectedVillager = { name: '阿禾', job: '农夫' };
    } else {
      T.panel = name;
    }
    T.mouse.x = 240;
    T.mouse.y = 135;
    for (let frame = 0; frame < 3; frame++) ctx.render();
  });
}

run('人物外观：所有面部细节均可绘制', () => {
  const previous = T.player.appearance.faceDetail;
  T.panel = 'character';
  try {
    const count = vm.runInContext('PLAYER_CUSTOMIZATION.faceDetail.length', sandbox);
    for (let faceDetail = 0; faceDetail < count; faceDetail++) {
      T.player.appearance.faceDetail = faceDetail;
      ctx.render();
    }
  } finally {
    T.player.appearance.faceDetail = previous;
  }
});

run('纯生存：工业定义与配方已移除，传统熔炉正常加工', () => {
  vm.runInContext(`(() => {
    reset();panel=null;
    if(TECH_LEVELS.length!==3 || Object.keys(MACHINE_TYPES).join()!=='copperFurnace')throw new Error('工业科技线或设备仍存在');
    const removed='powerGenerator solarPanel conveyorBelt powerWire ecoGarden crusher automaticHarvester logisticsRouter steamBoiler steamForge arcFurnace electrolyzer centrifuge highCompressor assembler mixer chemicalReactor washer transformer batteryBuffer bender wiremill miner copperDust ironDust stoneDust tinOre leadOre tinDust leadDust silverDust goldDust tinIngot leadIngot bronzeIngot steelIngot ironPlate copperPlate copperWire goldWire circuitBoard pistol shotgun ammo'.split(' ');
    for(const id of removed)if(ITEMS[id])throw new Error('退役物品仍存在：'+id);
    for(const r of RECIPES)if(!ITEMS[r.out]||!TECH_LEVELS[r.tier]||Object.keys(r.need).some(id=>!ITEMS[id]))throw new Error('配方引用失效：'+r.out);
    for(const recipe of MACHINE_TYPES.copperFurnace.recipes){
      const m={type:'copperFurnace',x:0,y:0,hp:12,input:{...recipe.input},output:{},fuel:1,power:0,progress:0,activeRecipe:null,recipeFilter:recipe.id,dir:0};
      machines=[m];updateMachines(recipe.duration);
      if(m.fuel!==0||Object.keys(m.input).length||m.activeRecipe!==null||Object.entries(recipe.output).some(([id,n])=>m.output[id]!==n))throw new Error('熔炉配方失败：'+recipe.id);
      m.input={...recipe.input};updateMachines(recipe.duration);
      if(m.activeRecipe!==null||Object.keys(m.input).length===0)throw new Error('无燃料仍加工');
    }
    reset();panel=null;
    if(!saveGame(true))throw new Error('新存档失败');
    const old=JSON.parse(localStorage.getItem(SAVE_KEY));old.G.tech=5;old.G.pollution=900;old.inv.powerGenerator=2;old.inv.berry=7;
    old.G.chunkStates['surface:0,0']={machines:[{type:'powerGenerator'}],belts:[{x:8,y:8}],placedBlocks:[{type:'powerWire'}],pickups:[{type:'ammo'}],rocks:[{ore:'tinOre',x:8,y:8}]};
    const converted=prepareSaveData(old), chunk=converted.G.chunkStates['surface:0,0'];
    if(converted.G.tech!==2||converted.G.pollution!==0||converted.inv.powerGenerator||converted.inv.berry!==7||chunk.machines.length||chunk.belts.length||chunk.placedBlocks.length||chunk.pickups.length||chunk.rocks[0].ore!=='ironOre')throw new Error('旧存档清理失败');
    reset();panel=null;
  })()`,sandbox);
});

run('合成：每个配方都能自动摆放并匹配', () => {
  T.panel = 'craft';
  T.G.tech = vm.runInContext('TECH_LEVELS.length - 1', sandbox);
  T.nearCraftingTable = () => true;
  const recipes = T.RECIPES.slice();
  for (const rec of recipes) {
    if (!rec.out || !T.ITEMS[rec.out]) continue;
    for (const id of Object.keys(rec.need)) if (!(T.inv[id] > 0)) T.inv[id] = 64;
    T.inv[rec.out] = 0;
    if (!T.autoFillRecipe(rec)) continue;
    const match = T.matchCraftRecipe('table');
    if (!match) throw new Error('自动摆放后无法匹配配方：' + rec.out);
    T.takeCraftOutput('table', false);
    if ((T.inv[rec.out] || 0) <= 0) throw new Error('配方未能产出：' + rec.out);
    T.returnCraftingItems();
  }
});

run('合成：2×2 背包格', () => {
  T.panel = 'inventory';
  T.inv.wood = 10;
  T.craftGrid('inv').cells[0] = { id: 'wood', count: 1 };
  if (!T.matchCraftRecipe('inv')) throw new Error('2×2 无法识别木板配方');
  T.returnCraftingItems();
});

run('点击所有槽位（背包 + 合成）', () => {
  T.panel = 'inventory';
  T.inv.wood = 8; T.inv.plank = 8; T.inv.berry = 5; T.inv.woodHelmet = 1;
  ctx.render();
  for (const button of T.uiButtons.slice()) {
    if (!button.slot) continue;
    T.handlePanelClick(button.x + 1, button.y + 1, 0, false);
    T.handlePanelClick(button.x + 1, button.y + 1, 2, false);
  }
  T.returnCraftingItems();
  T.panel = 'craft';
  T.nearCraftingTable = () => true;
  ctx.render();
  for (const button of T.uiButtons.slice()) {
    if (!button.slot) continue;
    T.handlePanelClick(button.x + 1, button.y + 1, 0, false);
  }
  T.returnCraftingItems();
});

run('第一人称视角切换（无 WebGL 时自动回退第三人称）', () => {
  T.panel = null;
  if (T.Pixel3D.active()) throw new Error('测试桩不应有 WebGL');
  T.PixelGfx.set({ view: 'first' });
  if (T.PixelGfx.get().view !== 'third') throw new Error('无 3D 时应回退第三人称');
  T.Pixel3D.setViewMode('first');
  if (T.Pixel3D.viewMode() !== 'first') throw new Error('setViewMode 未生效');
  if (T.Pixel3D.firstPerson()) throw new Error('无 3D 时 firstPerson 应为 false');
  T.Pixel3D.look(20, -10);
  const look = T.Pixel3D.lookState();
  if (!Number.isFinite(look.yaw) || !Number.isFinite(look.pitch)) throw new Error('视角状态无效');
  T.Pixel3D.setViewMode('third');
  if (T.Pixel3D.viewMode() !== 'third') throw new Error('第三人称未生效');
});

run('第一人称怪物按透视缩放', () => {
  const heights = vm.runInContext(`(() => {
    const original = {
      active: Pixel3D.active,
      firstPerson: Pixel3D.firstPerson,
      project: Pixel3D.project,
      mobSprite: MCTextures.mobSprite,
      spritesOK: window.MOB_SPRITES_OK,
      enemies,
      x: player.x,
      y: player.y
    };
    const image = { complete:true, naturalWidth:16 };
    try {
      Pixel3D.active = () => true;
      Pixel3D.firstPerson = () => true;
      Pixel3D.project = (x, y, height) => ({
        x:240, y:200 - (height === undefined ? 10 : height) * window.__projectionScale,
        visible:true
      });
      MCTextures.mobSprite = () => image;
      enemies = [{ x:player.x, y:player.y, type:'zombie' }];
      window.__projectionScale = 0.5;
      ctx.imageDrawCalls.length = 0;
      drawMobSprites();
      const farHeight = ctx.imageDrawCalls[0][4];
      window.__projectionScale = 2;
      ctx.imageDrawCalls.length = 0;
      drawMobSprites();
      const nearHeight = ctx.imageDrawCalls[0][4];
      return { farHeight, nearHeight };
    } finally {
      Pixel3D.active = original.active;
      Pixel3D.firstPerson = original.firstPerson;
      Pixel3D.project = original.project;
      MCTextures.mobSprite = original.mobSprite;
      window.MOB_SPRITES_OK = original.spritesOK;
      enemies = original.enemies;
      player.x = original.x;
      player.y = original.y;
      delete window.__projectionScale;
    }
  })()`, sandbox);
  if (!(heights.nearHeight > heights.farHeight * 3.9))
    throw new Error('近处怪物没有按相机透视显著变大：' + JSON.stringify(heights));
});

run('存档往返（含合成格物品）', () => {
  T.panel = 'craft';
  T.inv.wood = 5;
  T.craftGrid('table').cells[0] = { id: 'wood', count: 3 };
  const before = T.inv.wood;
  if (!ctx.saveGame(true)) throw new Error('保存失败');
  if (!ctx.hasSavedGame(0)) throw new Error('存档不存在');
  T.resetCraftingState();
  if (!ctx.loadGame(0)) throw new Error('读档失败');
  if ((T.inv.wood || 0) < before) throw new Error('合成格里的物品没有写进存档');
});

run('地下房间与走廊：边界连通、种子稳定、碰撞', () => {
  vm.runInContext(`(() => {
    reset(); G.worldLayer='cave'; G.inCave=true;
    for(let cy=-3;cy<=3;cy++)for(let cx=-3;cx<=3;cx++){
      const x=cx*CHUNK_TILES,y=cy*CHUNK_TILES;
      if(getWorldTerrainIndex(x+8,y+8,'cave')!==3)throw new Error('房间中心非地面');
      for(let k=0;k<16;k++){
        if(dungeonWallAt(x+k,y+8)||dungeonWallAt(x+8,y+k))throw new Error('走廊断开');
      }
      if(!dungeonWallAt(x,y))throw new Error('房间没有岩壁');
      if(!isDungeonBlocked((x+.5)*TILE,(y+.5)*TILE,3))throw new Error('岩壁未阻挡');
      const safe=dungeonSafePosition((x+.5)*TILE,(y+.5)*TILE);
      if(isDungeonBlocked(safe.x,safe.y,5))throw new Error('安全点位于岩壁');
    }
    reset();
  })()`, sandbox);
});

run('物品图标 / 提示框', () => {
  for (const id of Object.keys(T.ITEMS)) {
    if (!T.MCTextures.itemIcon(id) && !T.ITEMS[id].icon) throw new Error('缺少图标：' + id);
    T.drawItemIcon(T.ctx2d, id, 0, 0, 16);
  }
  T.panel = 'inventory';
  T.hoverCraftItem = { id: 'woodSword', count: 1 };
  T.drawTooltip();
  T.hoverCraftItem = null;
  T.panel = null;
  T.hoverSlot = 0;
  T.drawTooltip();
});

run('创作工坊：每个模块都能保存', () => {
  T.panel = null;
  const result = vm.runInContext(`(() => {
    const tabs = ['items','blocks','machines','skills','maps','blueprints'];
    const out = [];
    for (const tab of tabs){
      GameEditor.state.tab = tab;
      GameEditor.state.editing = null;
      GameEditor.state.draft = {};
      renderGameStudio();
      GameEditor.state.draft.id = 'studio:smoke_' + tab;
      GameEditor.state.draft.name = '冒烟 ' + tab;
      GameEditor.save();
      out.push(tab + '=' + (GameEditor.state.error || 'ok'));
    }
    return out;
  })()`, sandbox);
  for (const line of result){
    if (!line.endsWith('=ok')) throw new Error('保存失败：' + line);
  }
  const checks = vm.runInContext(`({
    item: !!modDefinitions.items['studio:smoke_items'],
    block: !!modDefinitions.blocks['studio:smoke_blocks'],
    machine: !!modDefinitions.machines['studio:smoke_machines'],
    skill: SKILLS.some(skill => skill.id === 'studio:smoke_skills'),
    map: !!modDefinitions.maps['studio:smoke_maps'],
    blueprint: modDefinitions.studioBlueprints.some(b => b.id === 'studio:smoke_blueprints')
  })`, sandbox);
  for (const [key, value] of Object.entries(checks)) if (!value) throw new Error('内容没有写入内容库：' + key);
  vm.runInContext("GameEditor.state.tab='media'; renderGameStudio(); GameEditor.state.tab='character'; renderGameStudio(); GameEditor.state.tab='mods'; renderGameStudio();", sandbox);
});

/* ── 修复项回归测试 ──────────────────────────── */
run('回归：编辑器撤销历史初始化', () => {
  if (!Array.isArray(T.STUDIO_MODULES) || !Array.isArray(vm.runInContext('GameEditor.state.history', sandbox)))
    throw new Error('编辑器撤销栈未初始化');
});

run('回归：30 FPS 限制下逻辑时间不减半', () => {
  const measured = vm.runInContext(`(() => {
    const oldPanel=panel, oldTime=G.time;
    const oldCap=PixelGfx.get().fpsCap;
    panel='pause'; G.time=0;
    PixelGfx.set({fpsCap:30});
    lastTime=0; lastRendered=0;
    for(let frame=1;frame<=60;frame++) loop(frame*1000/60);
    const result=G.time;
    PixelGfx.set({fpsCap:oldCap});
    panel=oldPanel;G.time=oldTime;
    return result;
  })()`, sandbox);
  if (measured < 0.94 || measured > 1.01) throw new Error('一秒只推进 '+measured+' 秒');
});

run('回归：洞穴存档不修改即时状态、重新启动时自动安全撤离', () => {
  const result=vm.runInContext(`(() => {
    reset();
    const start={x:player.x,y:player.y};
    G.caveReturn=start;
    G.worldLayer='cave';G.inCave=true;
    player.x=314;player.y=2256;
    if(!saveGame(true))throw new Error('洞穴中保存失败');
    const afterSave={x:player.x,y:player.y,layer:G.worldLayer};
    const stored=JSON.parse(localStorage.getItem(SAVE_KEY));
    if(!loadGame())throw new Error('洞穴读档失败');
    return {afterSave,stored:{x:stored.player.x,y:stored.player.y,layer:stored.G.worldLayer},
      afterLoad:{x:player.x,y:player.y,layer:G.worldLayer,inCave:G.inCave},start,
      recovered:G.lastCaveRecovery,returnAgain:returnToSurface()};
  })()`,sandbox);
  for(const state of [result.afterSave,result.stored]){
    if(state.x!==314||state.y!==2256||state.layer!=='cave')
      throw new Error('洞穴保存时修改了原位置：'+JSON.stringify(result));
  }
  if(result.afterLoad.layer!=='surface'||result.afterLoad.inCave||
     result.afterLoad.x!==result.start.x||result.afterLoad.y!==result.start.y||
     !result.recovered||result.returnAgain)
    throw new Error('故障洞穴存档未安全恢复：'+JSON.stringify(result));
});

run('回归：MOD 覆盖模式与事务回滚', () => {
  sandbox.confirm=()=>true;
  const result = vm.runInContext(`(() => {
    const empty=()=>({items:{},blocks:{},machines:{},recipes:[],machineRecipes:[],
      studioBlueprints:[],crops:{},techs:[],maps:{},textures:{},assets:{},skillNodes:[]});
    const id='studio:regression_overwrite';
    if(!ITEMS[id])PixelSurvivalModAPI.registerItem(id,{name:'旧定义',kind:'material'});
    const replacement=empty();
    replacement.items[id]={name:'新版定义',kind:'material'};
    if(!studioImportPackage(replacement,undefined,'overwrite'))throw new Error('覆盖被取消');
    const replaceOK=ITEMS[id].name==='新版定义';
    const previousStorage=localStorage.getItem(MOD_DEFS_KEY);
    const invalid=empty();
    invalid.items['studio:regression_partial']={name:'绝不能残留',kind:'material'};
    invalid.recipes.push({out:'studio:missing_recipe_output',need:{wood:1}});
    let failed=false;
    try{studioImportPackage(invalid,undefined,'overwrite');}
    catch(error){failed=true;}
    return {replaceOK,failed,hasPartial:!!ITEMS['studio:regression_partial'],
      storageUnchanged:previousStorage===localStorage.getItem(MOD_DEFS_KEY)};
  })()`, sandbox);
  if (!result.replaceOK||!result.failed||result.hasPartial||!result.storageUnchanged)
    throw new Error('导入未正确覆盖或回滚：'+JSON.stringify(result));
});

run('回归：分辨率设置不会超过画布上限', () => {
  T.PixelGfx.set({resolution:8});
  if (T.PixelGfx.get().resolution !== 4)throw new Error('超限分辨率未收敛');
  T.PixelGfx.set({resolution:2});
});

/* ── 2.9.0: 新功能回归 ─────────────────────── */
run('2.9.0：营地标记、方向距离和旧存档兼容', () => {
  const result=vm.runInContext(`(() => {
    reset(); panel=null;
    if(currentCampMarker()!==null)throw new Error('新世界标记没有清空');
    player.x=160;player.y=320;
    if(!setCampMarker())throw new Error('无法设置营地');
    const old={...G.campMarker};
    if(!showMap)throw new Error('设置后没有打开小地图');
    player.x=320;player.y=320;
    const info=campNavigationInfo();
    if(!info || info.distance!==10 || Math.abs(info.angle-Math.PI)>0.001)
      throw new Error('返程导航距离或方向不对');
    drawCampNavigation();drawPerformanceMonitor();
    if(!saveGame(true))throw new Error('营地存档失败');
    G.campMarker=null;
    if(!loadGame())throw new Error('营地存档读取失败');
    const loaded=G.campMarker;
    if(!loaded || loaded.x!==old.x || loaded.y!==old.y)throw new Error('营地没有随存档恢复');
    panel=null; if(!clearCampMarker())throw new Error('营地无法清除');
    const legacy=JSON.parse(localStorage.getItem(SAVE_KEY));
    delete legacy.G.campMarker;
    const prepared=prepareSaveData(legacy);
    if(prepared.G.campMarker!==null)throw new Error('旧存档缺省标记异常');
    const broken=JSON.parse(localStorage.getItem(SAVE_KEY));
    broken.G.campMarker.x=Infinity;
    if(prepareSaveData(broken).G.campMarker!==null)throw new Error('无效标记未清理');
    return true;
  })()`, sandbox);
  if(!result)throw new Error('导航测试未完成');
});

run('2.9.0：Shift+M / Alt+M、F7 快捷键', () => {
  const result=vm.runInContext(`(() => {
    reset();panel=null;
    keys.ShiftLeft=true;onKeyPress('KeyM');keys.ShiftLeft=false;
    if(!currentCampMarker())throw new Error('Shift+M 没有设置营地');
    keys.AltLeft=true;onKeyPress('KeyM');keys.AltLeft=false;
    if(currentCampMarker())throw new Error('Alt+M 没有清除营地');
    const before=showPerformanceHud;onKeyPress('F7');
    if(showPerformanceHud===before)throw new Error('F7 未切换监测');
    drawPerformanceMonitor();onKeyPress('F7');
    if(showPerformanceHud!==before)throw new Error('F7 未关闭监测');
    return true;
  })()`,sandbox);
  if(!result)throw new Error('快捷键测试未完成');
});

run('2.9.0：历史自动存档回滚、取消恢复及坏数据保护', () => {
  sandbox.confirm=()=>true;
  const result=vm.runInContext(`(() => {
    localStorage.removeItem(SAVE_KEY);
    localStorage.removeItem(AUTO_BACKUP_KEY);
    reset();G.day=2;
    if(!saveGame())throw new Error('初始自动档未保存');
    if(hasAutoBackup())throw new Error('首份存档不该有历史快照');
    G.day=3;
    if(!saveGame())throw new Error('第 2 份自动档未保存');
    if(!hasAutoBackup())throw new Error('未保留上一份自动存档');
    const before=JSON.parse(localStorage.getItem(AUTO_BACKUP_KEY));
    if(before.G.day!==2)throw new Error('上一份快照的天数错误');
    G.day=4;saveGame();
    if(JSON.parse(localStorage.getItem(AUTO_BACKUP_KEY)).G.day!==2)
      throw new Error('备份在短时间内重复轮转');
    const original=localStorage.getItem(SAVE_KEY);
    window.confirm=()=>false;
    if(restoreAutoBackup())throw new Error('取消恢复没有生效');
    if(localStorage.getItem(SAVE_KEY)!==original)throw new Error('取消恢复却改写了自动存档');
    window.confirm=()=>true;
    if(!restoreAutoBackup())throw new Error('历史快照恢复失败');
    if(!loadGame() || G.day!==2)throw new Error('恢复后的游戏天数不对');
    const backup=localStorage.getItem(AUTO_BACKUP_KEY);
    localStorage.setItem(AUTO_BACKUP_KEY,'{invalid');
    const logger=console.error;
    console.error=()=>{}; // 预期恢复失败不应计为测试运行错误
    try{if(restoreAutoBackup())throw new Error('损坏的历史快照被恢复');}
    finally{console.error=logger;}
    localStorage.setItem(AUTO_BACKUP_KEY,backup);
    return true;
  })()`,sandbox);
  if(!result)throw new Error('自动存档回滚测试未完成');
});

run('3.0：地下矿物和道具在救援后留在洞穴区块状态中', () => {
  const result=vm.runInContext(`(() => {
    reset();G.worldLayer='cave';G.inCave=true;G.caveReturn={x:5,y:6};
    const mark={x:320,y:2560,type:'copperOre',hp:10};
    rocks.push(mark);
    if(!saveGame(true)||!loadGame())throw new Error('洞穴存档往返失败');
    const key=worldChunkKeyAt(mark.x,mark.y,'cave');
    const bucket=G.chunkStates&&G.chunkStates[key];
    return {world:G.worldLayer,stored:!!(bucket&&bucket.rocks&&bucket.rocks.some(o=>o.type===mark.type)),
      inventorySafe:player.x===5&&player.y===6};
  })()`,sandbox);
  if(result.world!=='surface'||!result.stored||!result.inventorySafe)
    throw new Error('洞穴数据救援丢失：'+JSON.stringify(result));
});

run('3.0：一键合成确实消耗材料并生产成品', () => {
  const result=vm.runInContext(`(() => {
    reset();panel='craft';
    const rec=RECIPES.find(r=>r.out==='plank');
    if(!rec)throw new Error('找不到木板配方');
    inv={wood:3};inventoryOrder=['wood'];
    const success=quickCraftRecipe(rec);
    return {success,wood:inv.wood||0,plank:inv.plank||0};
  })()`,sandbox);
  if(!result.success||result.wood!==2||result.plank!==4)
    throw new Error('一键制作物品数量错误：'+JSON.stringify(result));
});

run('3.0：真实采样优先、原生合成搜索与 WebGL 部位贴图已接入', () => {
  const sound=fs.readFileSync(path.join(ROOT,'assets/music/ambient.js'),'utf8');
  const craft=fs.readFileSync(path.join(ROOT,'js/crafting.js'),'utf8');
  const gl=fs.readFileSync(path.join(ROOT,'js/render3d.js'),'utf8');
  const html=fs.readFileSync(path.join(ROOT,'game.html'),'utf8');
  if(sound.indexOf('if(playSample(name,contentId))return')>sound.indexOf('if(MC_SFX[name])'))
    throw new Error('已有声音采样未设置为第一优先');
  if(!craft.includes('function recipeSearchFocus')||!html.includes('recipe-search-native'))
    throw new Error('合成搜索未使用原生输入框');
  if(!gl.includes('MCTextures.mobSprite')||!gl.includes('const ATLAS_GRID = 8'))
    throw new Error('3D 怪物分部位贴图接线未完成');
});

run('纯生存：所有默认技能无需材料，保留等级、前置与经验限制', () => {
  vm.runInContext(`(() => {
    reset(); panel=null;
    if(SKILLS.some(s=>Object.keys(s.itemCost||{}).length))throw new Error('默认技能仍消耗材料');
    G.unlockedSkills=[]; G.skillSlots=[null,null,null,null];
    inv={wood:9}; inventoryOrder=['wood'];
    G.growth.level=1; G.skillXP=1000;
    unlockSkill('dash'); if(G.unlockedSkills.length)throw new Error('等级限制失效');
    G.growth.level=7; unlockSkill('nova'); if(G.unlockedSkills.length)throw new Error('前置限制失效');
    G.skillXP=0; unlockSkill('spin'); if(G.unlockedSkills.length)throw new Error('经验限制失效');
    G.skillXP=1000;
    for(const id of ['spin','dash','wave','ward','nova']){
      const skill=SKILLS.find(s=>s.id===id), before=G.skillXP;
      unlockSkill(id);
      if(!G.unlockedSkills.includes(id)||G.skillXP!==before-skill.xpCost)throw new Error('技能解锁失败：'+id);
    }
    if(inv.wood!==9||Object.keys(inv).length!==1)throw new Error('解锁修改了背包');
    drawSkillTreePanel();
    if(!saveGame(true)||!loadGame()||G.unlockedSkills.length!==5)throw new Error('技能存档失败');
  })()`, sandbox);
});

/* ── 汇总 ─────────────────────────────────────── */
if (errors.length) {
  console.error(`\n${errors.length} 个问题：`);
  for (const error of errors) console.error(' - ' + String(error).split('\n')[0]);
  process.exit(1);
}
console.log('✓ 冒烟测试通过：脚本加载、面板绘制、合成、存档、视角切换、Game Studio 均无异常');

module.exports = { sandbox, vm };
