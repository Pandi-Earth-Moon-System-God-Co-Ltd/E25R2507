'use strict';
/* 真实的机台槽位/玩家背包坐标回归测试：不依赖浏览器；验证拖拽物品不复制、不丢失。 */
const { sandbox, vm } = require('./smoke-test.js');
let checks=0;
function check(name,expr){
  try{ if(!vm.runInContext(expr,sandbox,{filename:'machine-drag-regression.js'}))throw Error('未成功完成测试');
    console.log('✓ '+name);checks++;
  }catch(e){console.error('✗ '+name+'\n'+e.stack);process.exitCode=1;}
}
const prep=`reset();resetCraftingState();G.tech=2;
  selectedMachine={x:0,y:0,type:'copperFurnace',hp:12,input:{},output:{},fuel:0,power:0,progress:0,activeRecipe:null};
  machines=[selectedMachine];panel='machine';machinePanelTab='input';machinePanelPage=0;
  inv.meat=20;hotbar=Array(9).fill(null);bagSlots=Array(BAG_SLOTS).fill(null);syncBagSlots();drawMachinePanel();`;
check('机器面板确实有背包格、原料格、产物格、快捷栏',`(()=>{${prep}
  const bag=uiButtons.filter(b=>b.slot?.kind==='bag');
  const hot=uiButtons.filter(b=>b.slot?.kind==='hotbar');
  const input=uiButtons.filter(b=>b.slot?.kind==='machine-input');
  if(bag.length!==27||hot.length!==9||input.length===0)throw Error('槽位数量不足');
  if(!bag.some(b=>b.slot.id==='meat'))throw Error('玩家物品没有显示在机器的背包里');
  machinePanelTab='output';selectedMachine.output={cooked:3};drawMachinePanel();
  if(!uiButtons.some(b=>b.slot?.kind==='machine-output'&&b.slot.id==='cooked'))throw Error('无产物槽');
  return true;
})()`);
check('模拟从背包按下后拖进机器输入槽，右键拿取半组与放入单件',`(()=>{${prep}
  const bag=uiButtons.find(b=>b.slot?.kind==='bag'&&b.slot.id==='meat');
  const target=uiButtons.find(b=>b.slot?.kind==='machine-input'&&b.slot.id==='meat');
  handlePanelClick(bag.x+8,bag.y+8,0,false);
  if(!craftHeld||craftHeld.count!==20||inv.meat)throw Error('背包按下未拾取整组');
  craftReturnOrphans(); // 游戏每帧执行，此处不允许夺走鼠标物品
  if(!craftHeld)throw Error('机器面板持有物品被游戏循环误回收');
  const release=slotAt(target.x+8,target.y+8);
  clickItemSlot(release.slot,false,false);
  if(craftHeld||selectedMachine.input.meat!==20||inv.meat)throw Error('无法把物品放入原料格');
  handlePanelClick(target.x+8,target.y+8,2,false);
  if(!craftHeld||craftHeld.count!==10||selectedMachine.input.meat!==10)throw Error('右键没有拿取半组');
  handlePanelClick(target.x+8,target.y+8,2,false);
  if(!craftHeld||craftHeld.count!==9||selectedMachine.input.meat!==11)throw Error('右键没有投入单件');
  return true;
})()`);
check('投入无效材料不会消失，ESC 离开机器归还鼠标物品',`(()=>{${prep}
  setHeld('stone',7);
  const target=uiButtons.find(b=>b.slot?.kind==='machine-input');
  const before=craftHeld.count;
  handlePanelClick(target.x+8,target.y+8,0,false);
  if(craftHeld.count!==before||Object.keys(selectedMachine.input).length)throw Error('不兼容物品被机器吞掉');
  returnHeldToInventory();panel=null;selectedMachine=null;
  if(craftHeld||inv.stone!==7)throw Error('关闭机器未归还拿在鼠标上的物品');
  return true;
})()`);
check('产物只能取出到鼠标，拖入背包且不能塞回产物槽',`(()=>{${prep}
  selectedMachine.output={cooked:8}; machinePanelTab='output';drawMachinePanel();
  const out=uiButtons.find(b=>b.slot?.kind==='machine-output'&&b.slot.id==='cooked');
  const bag=uiButtons.find(b=>b.slot?.kind==='bag'&&!b.slot.id);
  handlePanelClick(out.x+8,out.y+8,0,false);
  if(!craftHeld||craftHeld.count!==8||selectedMachine.output.cooked)throw Error('无法取产物');
  clickItemSlot(bag.slot,false,false);
  if(craftHeld||inv.cooked!==8)throw Error('无法拖入玩家背包');
  setHeld('meat',4);
  const old=selectedMachine.output.cooked||0;
  handlePanelClick(out.x+8,out.y+8,0,false);
  if(craftHeld.count!==4||(selectedMachine.output.cooked||0)!==old)throw Error('产物槽允许错误投入');
  return true;
})()`);
check('熔炉燃料槽可拖放木柴，拒绝非燃料',`(()=>{${prep}
  setHeld('wood',9);drawMachinePanel();
  const slot=uiButtons.find(b=>b.slot?.kind==='machine-fuel');
  if(!slot)throw Error('熔炉没有燃料槽');
  handlePanelClick(slot.x+8,slot.y+8,0,false);
  if(selectedMachine.fuel!==9||craftHeld)throw Error('无法放入木柴');
  handlePanelClick(slot.x+8,slot.y+8,0,false);
  if(!craftHeld||craftHeld.count!==9||selectedMachine.fuel)throw Error('无法取回木柴');
  returnHeldToInventory();setHeld('stone',2);
  handlePanelClick(slot.x+8,slot.y+8,0,false);
  if(selectedMachine.fuel||!craftHeld||craftHeld.count!==2)throw Error('错误接受非燃料');
  return true;
})()`);
check('Shift 点击原料/产物/背包可以快速搬运，并且不超出 99',`(()=>{${prep}
  const bag=uiButtons.find(b=>b.slot?.kind==='bag'&&b.slot.id==='meat');
  handlePanelClick(bag.x+8,bag.y+8,0,true);
  if((selectedMachine.input.meat||0)!==20||inv.meat)throw Error('Shift 入料失败');
  drawMachinePanel();
  const input=uiButtons.find(b=>b.slot?.kind==='machine-input'&&b.slot.id==='meat');
  handlePanelClick(input.x+8,input.y+8,0,true);
  if(selectedMachine.input.meat||inv.meat!==20)throw Error('Shift 取回失败');
  selectedMachine.input.meat=98;inv.meat=8;drawMachinePanel();
  const newbag=uiButtons.find(b=>(b.slot?.kind==='bag'&&b.slot.id==='meat') || (b.slot?.kind==='hotbar'&&hotbar[b.slot.index]==='meat'));
  handlePanelClick(newbag.x+8,newbag.y+8,0,true);
  if(selectedMachine.input.meat!==99||inv.meat!==7)throw Error('Shift 输入溢出 99');
  return true;
})()`);
check('多种机器的输入槽均接受各自的配方材料',`(()=>{
  reset();resetCraftingState();G.tech=2;
  let total=0;
  for(const [id,type] of Object.entries(MACHINE_TYPES)){
    if(!type.recipes.length)continue;
    const needed=Object.keys(type.recipes[0].input);
    if(!needed.length)continue;
    const m={type:id,input:{},output:{},fuel:0,power:type.capacity||100,activeRecipe:null,progress:0};
    selectedMachine=m;panel='machine';machinePanelTab='input';machinePanelPage=0;
    drawMachinePanel();
    for(const material of needed){
      let slot=uiButtons.find(b=>b.slot?.kind==='machine-input'&&b.slot.id===material);
      if(!slot){
        // 配方多于一页时切到材料所在的那一页
        const all=[...new Set(type.recipes.flatMap(r=>Object.keys(r.input)))];
        machinePanelPage=Math.floor(all.indexOf(material)/10);drawMachinePanel();
        slot=uiButtons.find(b=>b.slot?.kind==='machine-input'&&b.slot.id===material);
      }
      if(!slot)throw Error(id+' 缺少 '+material+' 槽');
      setHeld(material,2);
      if(!machineSlotInteraction(slot.slot,false,false)||m.input[material]!==2||craftHeld)
        throw Error(id+' 无法投入 '+material);
    }
    total++;
  }
  if(total<1)throw Error('未覆盖传统熔炉');
  return true;
})()`);
console.log('熔炉拖拽回归：'+checks+'/7 项通过');
