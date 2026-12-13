"""Stage 2 (中压时代 MV: mv.snbt — 40 quests) Authentic GTL10 Modpack Expansion + FTB Quest Chapter.

Covers the entire GTL10 MV Era:
- MV Five Parts (Motor/Piston/Pump/Conveyor/Robot Arm) + Emitter/Sensor + MV Voltage Coil + MV 2A Energy Hatch
- MV Electrolyzer (Ruby->Chrome, Pyrolusite->Manganese), MV Mixer (Kanthal/Vanadium Steel/Stainless Steel Dusts)
- MV Chemical Bath (Water-cooling Hot Kanthal & Hot Stainless Steel Ingots!)
- Silicon Boule -> Cutter (Silicon Wafer) -> Laser Engraver (ULPIC/ILC/RAM Wafers) -> Cutter (Chips)
- Transistor + Basic/Good/Advanced Integrated Circuits -> Ultimate Control Circuit (HV Gateway)
- MV Sifter, MV Extruder, Pyrolyse Oven, Greenhouse (Biochem start), Processing Plant (通用加工厂)
- Phosphorus-Doped Silicon Boule & Energetic Alloy Ingot

Strictly uses LGPL-3.0 GTCEu 1.4.4 textures + local MC vanilla icons.
Excludes hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_stage2_mv_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    mv_casing = "assets/gtceu/textures/block/casings/voltage/mv/side.png"
    ulv_brick = "assets/gtceu/textures/block/casings/solid/machine_casing_solid_steel.png"
    frost_c = "assets/gtceu/textures/block/casings/solid/machine_casing_frost_proof.png"

    # =========================================================================
    # 1. AUTHENTIC GTL10 STAGE 2 (MV) ITEMS & FLUIDS
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # MV Five Parts + Sensor/Emitter/Coil/Energy Hatch
        ("mv_motor", "MV 电动机", "component", False, "gtceu:mv_electric_motor",
         ("gt_item", "assets/gtceu/textures/item/mv_electric_motor.png")),
        ("mv_piston", "MV 电动活塞", "component", False, "gtceu:mv_electric_piston",
         ("gt_item", "assets/gtceu/textures/item/mv_electric_piston.png")),
        ("mv_pump", "MV 电动泵", "component", False, "gtceu:mv_electric_pump",
         ("gt_item", "assets/gtceu/textures/item/mv_electric_pump.png")),
        ("mv_conveyor", "MV 传送带模块", "component", False, "gtceu:mv_conveyor_module",
         ("gt_item", "assets/gtceu/textures/item/mv_conveyor_module.png")),
        ("mv_robot_arm", "MV 机械臂", "component", False, "gtceu:mv_robot_arm",
         ("gt_item", "assets/gtceu/textures/item/mv_robot_arm.png")),
        ("mv_emitter", "MV 发射器", "component", False, "gtceu:mv_emitter",
         ("gt_item", "assets/gtceu/textures/item/mv_emitter.png")),
        ("mv_sensor", "MV 传感器", "component", False, "gtceu:mv_sensor",
         ("gt_item", "assets/gtceu/textures/item/mv_sensor.png")),
        ("mv_voltage_coil", "MV 电压线圈", "component", False, "gtceu:mv_voltage_coil",
         ("gt_item", "assets/gtceu/textures/item/mv_voltage_coil.png")),
        ("mv_2a_energy_hatch", "MV 2A 电网能源仓", "component", False, "gtmadvancedhatch:mv_2a_net_energy_input_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/mv/side.png", "#66e8ff")),

        # MV Metallurgy Dusts & Hot Ingots (Kanthal / Vanadium Steel / Stainless Steel / Energetic Alloy)
        ("chromium_dust", "铬粉", "dust", False, "gtceu:chromium_dust", ("mat", "dust", "gtceu:chromium")),
        ("manganese_dust", "锰粉", "dust", False, "gtceu:manganese_dust", ("mat", "dust", "gtceu:manganese")),
        ("kanthal_dust", "坎塔尔合金粉", "dust", False, "gtceu:kanthal_dust", ("mat", "dust", "gtceu:kanthal")),
        ("hot_kanthal_ingot", "热坎塔尔合金锭", "ingot", False, "gtceu:hot_kanthal_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/metallic/ingot.png", "#ff8844")),
        ("vanadium_steel_dust", "钒钢粉", "dust", False, "gtceu:vanadium_steel_dust", ("mat", "dust", "gtceu:vanadium_steel")),
        ("vanadium_steel_ingot", "钒钢锭", "ingot", False, "gtceu:vanadium_steel_ingot", ("mat", "ingot", "gtceu:vanadium_steel")),
        ("stainless_steel_dust", "不锈钢粉", "dust", False, "gtceu:stainless_steel_dust", ("mat", "dust", "gtceu:stainless_steel")),
        ("hot_stainless_ingot", "热不锈钢锭", "ingot", False, "gtceu:hot_stainless_steel_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/ingot.png", "#ffaa77")),
        ("energetic_alloy_ingot", "充能合金锭", "ingot", False, "gtceu:energetic_alloy_ingot",
         ("mat", "ingot", "gtceu:energetic_alloy")),

        # Silicon Boule -> Wafer -> Laser Engraver -> Cutter -> Chips!
        ("silicon_boule", "单晶硅柱", "component", False, "gtceu:silicon_boule",
         ("gt_item", "assets/gtceu/textures/item/silicon_boule.png")),
        ("phosphorus_boule", "磷掺杂单晶硅柱", "component", False, "gtceu:phosphorus_boule",
         ("gt_item", "assets/gtceu/textures/item/phosphorus_boule.png")),
        ("silicon_wafer", "硅晶圆", "component", False, "gtceu:silicon_wafer",
         ("gt_item", "assets/gtceu/textures/item/silicon_wafer.png")),
        ("ulpic_wafer", "ULPIC 晶圆", "component", False, "gtceu:ulpic_wafer",
         ("gt_item", "assets/gtceu/textures/item/ulpic_wafer.png")),
        ("ulpic_chip", "超低压功率集成芯片 (ULPIC)", "circuit", False, "gtceu:ulpic_chip",
         ("gt_item", "assets/gtceu/textures/item/ulpic_chip.png")),
        ("ilc_wafer", "ILC 晶圆", "component", False, "gtceu:ilc_wafer",
         ("gt_item", "assets/gtceu/textures/item/ilc_wafer.png")),
        ("ilc_chip", "集成逻辑芯片 (ILC)", "circuit", False, "gtceu:ilc_chip",
         ("gt_item", "assets/gtceu/textures/item/ilc_chip.png")),
        ("ram_wafer", "RAM 晶圆", "component", False, "gtceu:ram_wafer",
         ("gt_item", "assets/gtceu/textures/item/ram_wafer.png")),
        ("ram_chip", "随机存取存储器芯片 (RAM)", "circuit", False, "gtceu:ram_chip",
         ("gt_item", "assets/gtceu/textures/item/ram_chip.png")),

        # MV Integrated Circuits & HV Gateway Circuit
        ("transistor", "晶体管", "circuit", False, "gtceu:transistor",
         ("gt_item", "assets/gtceu/textures/item/transistor.png")),
        ("basic_integrated_circuit", "基础集成电路 (LV)", "circuit", False, "gtceu:basic_integrated_circuit",
         ("gt_item", "assets/gtceu/textures/item/basic_integrated_circuit.png")),
        ("good_integrated_circuit", "良好集成电路 (MV)", "circuit", False, "gtceu:good_integrated_circuit",
         ("gt_item", "assets/gtceu/textures/item/good_integrated_circuit.png")),
        ("advanced_integrated_circuit", "高级集成电路 (HV)", "circuit", False, "gtceu:advanced_integrated_circuit",
         ("gt_item", "assets/gtceu/textures/item/advanced_integrated_circuit.png")),
        ("ultimate_control_circuit", "终极控制电路 (HV)", "circuit", False, "kubejs:ultimate_control_circuit",
         ("gt_tint", "assets/gtceu/textures/item/advanced_integrated_circuit.png", "#ff88cc")),

        # Pyrolyse Oven Fluid
        ("f_creosote", "杂酚油 (mB)", "fluid", True, "f:gtceu:creosote", ("proc", "fluid", "#5a4218")),
    ]

    # =========================================================================
    # 2. AUTHENTIC GTL10 STAGE 2 (MV) SINGLEBLOCKS & MULTIBLOCKS
    # =========================================================================
    buildings: List[Tuple] = [
        ("gt_mv_electrolyzer", "MV 电解机", "lv", "machine", "electrolyzer", 2, "el_ruby_chrome", "t_mv",
         {"mv_hull": 1, "mv_circuit": 2, "silver_wire": 4, "glass_tube": 2},
         "MV 电解机（对 LV 电解配方 2× 超频）· 电解红宝石得铬粉、电解矿石得锰粉与硅粉！",
         ("mach", mv_casing, "assets/gtceu/textures/block/machines/electrolyzer/overlay_front.png", None, (80, 215, 255)), None),

        ("gt_mv_mixer", "MV 搅拌机", "lv", "machine", "mixer", 2, "mix_kanthal_dust", "t_mv",
         {"mv_hull": 1, "mv_motor": 1, "aluminium_plate": 4, "glass_tube": 2},
         "MV 搅拌机 · 调配坎塔尔合金粉、钒钢粉、不锈钢粉与充能合金前驱！",
         ("mach", mv_casing, "assets/gtceu/textures/block/machines/mixer/overlay_front.png", None, (80, 215, 255)), None),

        ("gt_mv_chemical_bath", "MV 化学浸洗机", "lv", "machine", "chemical_bath", 2, "cb_cool_kanthal", "t_mv",
         {"mv_hull": 1, "mv_pump": 1, "mv_conveyor": 2, "glass_tube": 2},
         "用水急速冷却高温热坎塔尔锭与热不锈钢锭（GT MV 冶金标配）！",
         ("mach", mv_casing, "assets/gtceu/textures/block/machines/chemical_bath/overlay_front.png", None, (80, 215, 255)), None),

        ("gt_mv_laser_engraver", "MV 激光蚀刻机", "lv", "machine", "laser_engraver", 2, "le_ilc_wafer", "t_mv",
         {"mv_hull": 1, "mv_emitter": 2, "mv_piston": 2, "mv_circuit": 2},
         "用激光在单晶硅片上蚀刻 ULPIC / ILC / RAM 晶圆电路图样！",
         ("mach", mv_casing, "assets/gtceu/textures/block/machines/laser_engraver/overlay_front.png", None, (80, 215, 255)), None),

        ("gt_mv_cutter", "MV 切割机", "lv", "machine", "cutter", 2, "cut_silicon_wafer", "t_mv",
         {"mv_hull": 1, "mv_motor": 1, "mv_conveyor": 1, "vanadium_steel_ingot": 4},
         "精密切割单晶硅柱为 16× 硅晶圆，并将晶圆切片为 ULPIC / ILC / RAM 芯片！",
         ("mach", mv_casing, "assets/gtceu/textures/block/machines/cutter/overlay_front.png", None, (80, 215, 255)), None),

        ("gt_mv_sifter", "MV 筛选机", "lv", "machine", "sifter", 2, "sift_chrome_gems", "t_mv",
         {"mv_hull": 1, "mv_piston": 2, "mv_circuit": 1, "aluminium_plate": 4},
         "筛选红宝石/石英砂提取高纯度铬粉与硅原料。",
         ("mach", mv_casing, "assets/gtceu/textures/block/machines/sifter/overlay_front.png", None, (80, 215, 255)), None),

        ("gt_mv_extruder", "MV 压模机", "lv", "machine", "extruder", 2, "ext_alu_parts", "t_mv",
         {"mv_hull": 1, "mv_piston": 1, "mv_voltage_coil": 2, "vanadium_steel_ingot": 4},
         "1:1 高效热挤压直接成形金属板、杆、管与齿轮！",
         ("mach", mv_casing, "assets/gtceu/textures/block/machines/extruder/overlay_front.png", None, (80, 215, 255)), None),

        ("gt_mv_circuit_assembler", "MV 电路组装机", "lv", "machine", "circuit_assembler", 2, "ca_good_ic", "t_mv",
         {"mv_hull": 1, "mv_robot_arm": 1, "mv_emitter": 1, "mv_conveyor": 1},
         "MV 级电路组装机（对 LV 电路 2× 超频）· 组装基础/良好/高级集成电路与终极控制电路 (HV)！",
         ("mach", mv_casing, "assets/gtceu/textures/block/machines/circuit_assembler/overlay_front.png", None, (80, 235, 215)), None),

        ("gt_mv_alloy_smelter", "MV 合金炉", "lv", "machine", "alloy_smelter", 2, "as_energetic_alloy", "t_mv",
         {"mv_hull": 1, "copper_cable": 4, "cupronickel_wire2": 4, "mv_circuit": 1},
         "MV 级合金炉（对 LV 合金 2× 超频）· 冶炼充能合金与全部基础合金！",
         ("mach", mv_casing, "assets/gtceu/textures/block/machines/alloy_smelter/overlay_front.png", None, (80, 215, 255)), None),

        # Iconic GTL10 MV Multiblocks (mv.snbt quests #35, #36, #37!)
        ("pyrolyse_oven", "热解炉 (MV多方块)", "multiblock", "machine", "pyrolyse_oven", 2, "pyro_wood_ethylene", "t_mv",
         {"mv_hull": 1, "mv_piston": 2, "cupronickel_coil": 2, "aluminium_plate": 8},
         "GT 经典热解炉 · 干馏原木产出煤炭、杂酚油 (f_creosote) 与乙烯 (f_ethylene)！",
         ("mach", ulv_brick, "assets/gtceu/textures/block/multiblock/pyrolyse_oven/overlay_front.png", None, (255, 165, 65)), None),

        ("greenhouse", "温室 (GTL生化起点 · MV多方块)", "multiblock", "machine", "greenhouse", 2, "gh_rubber_trees", "t_mv",
         {"mv_hull": 1, "mv_pump": 2, "glass_tube": 8, "aluminium_plate": 8},
         "GTL10 生化线起点 · 消耗水与 MV 电力高速批量培育原木与橡胶树粘性树脂！",
         ("mach", frost_c, "assets/gtceu/textures/block/machines/fermenter/overlay_front.png", (170, 255, 180), (90, 235, 110)), None),

        ("processing_plant", "通用加工厂 (GTL核心多方块 · MV–EV)", "multiblock", "machine", "processing_plant", 4, "pp_circuit_parts", "t_mv",
         {"mv_hull": 2, "mv_robot_arm": 2, "mv_conveyor": 2, "good_integrated_circuit": 2},
         "GTL10 标志性【通用工厂】多方块 · 自动超频批量生产铝板、铜线缆、芯片与合金粉！",
         ("mach", mv_casing, "assets/gtceu/textures/block/multiblock/processing_array/overlay_front.png", None, (80, 225, 255)), None),
    ]

    # =========================================================================
    # 3. AUTHENTIC GTL10 STAGE 2 (MV) RECIPES
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut=120, ticks=60, circuit=None, blast=None, chance=None, gate="t_mv", src="GTL10 MV"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier,
            "gate": gate, "input": inp, "output": out,
            "eut": float(eut), "steam": 0, "ticks": ticks,
            "seconds": max(0.8, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": blast,
            "chance": chance or [], "source": src,
        })

    # MV Five Parts + Sensor/Emitter/Coil/Energy Hatch (Assembler tier 2)
    rec("asm_mv_motor", "组装机 · MV 电动机", "assembler", 2,
        {"copper_cable": 2, "cupronickel_wire2": 2, "aluminium_ingot": 2, "magnetic_steel_rod": 1}, {"mv_motor": 1},
        eut=120, ticks=60)
    rec("asm_mv_piston", "组装机 · MV 电动活塞", "assembler", 2,
        {"aluminium_plate": 3, "steel_rod": 2, "small_steel_gear": 1, "mv_motor": 1, "copper_cable": 2}, {"mv_piston": 1},
        eut=120, ticks=60)
    rec("asm_mv_pump", "组装机 · MV 电动泵", "assembler", 2,
        {"bronze_pipe": 1, "aluminium_plate": 2, "rubber_ring": 2, "mv_motor": 1, "copper_cable": 1}, {"mv_pump": 1},
        eut=120, ticks=60)
    rec("asm_mv_conveyor", "组装机 · MV 传送带模块", "assembler", 2,
        {"mv_motor": 2, "copper_cable": 1, "f_rubber": 864}, {"mv_conveyor": 1},
        eut=120, ticks=60)
    rec("asm_mv_robot_arm", "组装机 · MV 机械臂", "assembler", 2,
        {"copper_cable": 3, "aluminium_ingot": 2, "mv_motor": 2, "mv_piston": 1, "mv_circuit": 1}, {"mv_robot_arm": 1},
        eut=120, ticks=60)
    rec("asm_mv_emitter", "组装机 · MV 发射器", "assembler", 2,
        {"copper_cable": 2, "electrum_or_gold": 0}, {}, eut=120, ticks=60)  # placeholder removed below
    recipes.pop()  # clean insert below
    rec("asm_mv_emitter", "组装机 · MV 发射器", "assembler", 2,
        {"copper_cable": 2, "gold_ingot": 2, "mv_circuit": 2, "quartz_sand": 2}, {"mv_emitter": 1},
        eut=120, ticks=60)
    rec("asm_mv_sensor", "组装机 · MV 传感器", "assembler", 2,
        {"aluminium_plate": 4, "gold_ingot": 1, "mv_circuit": 1, "quartz_sand": 2}, {"mv_sensor": 1},
        eut=120, ticks=60)
    rec("asm_mv_voltage_coil", "组装机 · MV 电压线圈", "assembler", 2,
        {"magnetic_steel_rod": 1, "annealed_copper_ingot": 2, "copper_fine_wire": 16}, {"mv_voltage_coil": 1},
        eut=120, ticks=60)
    rec("asm_mv_2a_hatch", "组装机 · MV 2A 电网能源仓", "assembler", 2,
        {"mv_hull": 1, "mv_voltage_coil": 2, "mv_circuit": 1, "copper_cable": 2}, {"mv_2a_energy_hatch": 1},
        eut=120, ticks=60)

    # MV Electrolyzer: Ruby/Chrome Ore -> Chromium Dust + Aluminium Dust; Iron/Zinc -> Manganese Dust
    rec("el_ruby_chrome", "MV电解机 · 红宝石/铬矿→铬粉+铝粉+氧", "electrolyzer", 2,
        {"chrome_ore": 3}, {"chromium_dust": 2, "aluminium_dust": 2, "f_oxygen": 1000},
        eut=120, ticks=70, src="GTCEu Electrolyzer")
    rec("el_manganese", "MV电解机 · 软锰精矿提纯→锰粉+氧", "electrolyzer", 2,
        {"iron_ore": 2, "chrome_ore": 1}, {"manganese_dust": 2, "iron_dust": 2, "f_oxygen": 500},
        eut=120, ticks=60, src="GTL10 MV")
    rec("el_quartz_silicon", "MV电解机 · 石英砂→硅粉+氧", "electrolyzer", 2,
        {"quartz_sand": 3}, {"silicon_dust": 2, "f_oxygen": 1000},
        eut=96, ticks=50, src="GTCEu")

    # MV Mixer: Kanthal, Vanadium Steel, Stainless Steel Dusts
    rec("mix_kanthal_dust", "MV搅拌机 · 坎塔尔合金粉 (Fe+Al+Cr)", "mixer", 2,
        {"iron_dust": 1, "aluminium_dust": 1, "chromium_dust": 1}, {"kanthal_dust": 3},
        eut=120, ticks=60, circuit=1, src="GTCEu Mixer")
    rec("mix_vanadium_steel", "MV搅拌机 · 钒钢粉 (7钢+1铬+1铁)", "mixer", 2,
        {"steel_ingot": 4, "chromium_dust": 1, "iron_dust": 1}, {"vanadium_steel_dust": 6},
        eut=120, ticks=60, circuit=1, src="GTCEu Mixer")
    rec("mix_stainless_dust", "MV搅拌机 · 不锈钢粉 (6Fe+1Ni+1Cr+1Mn)", "mixer", 2,
        {"iron_dust": 6, "nickel_dust": 1, "chromium_dust": 1, "manganese_dust": 1}, {"stainless_steel_dust": 9},
        eut=120, ticks=80, circuit=3, src="GTCEu Mixer")

    # EBF -> Hot Ingots -> MV Chemical Bath Water Cooling!
    rec("ebf_hot_kanthal", "电力高炉 (1800K) · 坎塔尔粉→热坎塔尔锭", "electric_blast_furnace", 2,
        {"kanthal_dust": 2}, {"hot_kanthal_ingot": 2},
        eut=120, ticks=80, blast=1800, src="GTCEu EBF")
    rec("cb_cool_kanthal", "化学浸洗机 · 水冷热坎塔尔锭→坎塔尔锭", "chemical_bath", 2,
        {"hot_kanthal_ingot": 1, "f_water": 100}, {"kanthal_ingot": 1},
        eut=30, ticks=40, src="GTL10 MV")

    rec("ebf_vanadium_steel", "电力高炉 (1450K) · 钒钢粉→钒钢锭", "electric_blast_furnace", 2,
        {"vanadium_steel_dust": 2}, {"vanadium_steel_ingot": 2},
        eut=120, ticks=70, blast=1450, src="GTCEu EBF")

    rec("ebf_hot_stainless", "电力高炉 (1700K) · 不锈钢粉→热不锈钢锭", "electric_blast_furnace", 2,
        {"stainless_steel_dust": 2}, {"hot_stainless_ingot": 2},
        eut=120, ticks=90, blast=1700, src="GTCEu EBF")
    rec("cb_cool_stainless", "化学浸洗机 · 水冷热不锈钢锭→不锈钢锭", "chemical_bath", 2,
        {"hot_stainless_ingot": 1, "f_water": 100}, {"stainless_steel": 1},
        eut=30, ticks=40, src="GTL10 MV")

    rec("as_energetic_alloy", "合金炉 · 充能合金锭 (金+红石+石英砂)", "alloy_smelter", 2,
        {"gold_ingot": 1, "redstone": 2, "quartz_sand": 1}, {"energetic_alloy_ingot": 2},
        eut=96, ticks=60, src="GTL10 MV")

    # Silicon Boule -> Wafer -> Laser Engraver -> Cutter -> Chips!
    rec("ebf_silicon_boule", "电力高炉 (1784K) · 单晶硅柱 (32硅粉+1红石)", "electric_blast_furnace", 2,
        {"silicon_dust": 16, "redstone": 1}, {"silicon_boule": 1},
        eut=120, ticks=100, blast=1784, src="GTCEu Wafer")
    rec("ebf_phosphorus_boule", "电力高炉 (2484K) · 磷掺杂单晶硅柱 (4×晶圆)", "electric_blast_furnace", 2,
        {"silicon_dust": 32, "gallium_arsenide_dust": 2, "f_nitrogen": 1000}, {"phosphorus_boule": 1},
        eut=120, ticks=120, blast=2484, src="GTL10 MV")

    rec("cut_silicon_wafer", "MV切割机 · 单晶硅柱→16× 硅晶圆", "cutter", 2,
        {"silicon_boule": 1, "f_water": 200}, {"silicon_wafer": 16},
        eut=64, ticks=60, src="GTCEu Wafer")
    rec("cut_phosphorus_wafer", "MV切割机 · 磷硅柱→32× 硅晶圆", "cutter", 2,
        {"phosphorus_boule": 1, "f_water": 400}, {"silicon_wafer": 32},
        eut=96, ticks=80, src="GTCEu Wafer")

    rec("le_ulpic_wafer", "MV激光蚀刻 · 硅晶圆→ULPIC 晶圆", "laser_engraver", 2,
        {"silicon_wafer": 1, "redstone": 1}, {"ulpic_wafer": 1},
        eut=120, ticks=50, circuit=1, src="GTCEu Laser")
    rec("le_ilc_wafer", "MV激光蚀刻 · 硅晶圆→ILC 晶圆", "laser_engraver", 2,
        {"silicon_wafer": 1, "quartz_sand": 1}, {"ilc_wafer": 1},
        eut=120, ticks=50, circuit=2, src="GTCEu Laser")
    rec("le_ram_wafer", "MV激光蚀刻 · 硅晶圆→RAM 晶圆", "laser_engraver", 2,
        {"silicon_wafer": 1, "chrome_ore": 1}, {"ram_wafer": 1},
        eut=120, ticks=50, circuit=3, src="GTCEu Laser")

    rec("cut_ulpic_chip", "MV切割机 · ULPIC 晶圆→6× ULPIC 芯片", "cutter", 2,
        {"ulpic_wafer": 1, "f_water": 100}, {"ulpic_chip": 6},
        eut=64, ticks=40, src="GTCEu Wafer")
    rec("cut_ilc_chip", "MV切割机 · ILC 晶圆→8× ILC 芯片", "cutter", 2,
        {"ilc_wafer": 1, "f_water": 100}, {"ilc_chip": 8},
        eut=64, ticks=40, src="GTCEu Wafer")
    rec("cut_ram_chip", "MV切割机 · RAM 晶圆→16× RAM 芯片", "cutter", 2,
        {"ram_wafer": 1, "f_water": 100}, {"ram_chip": 16},
        eut=64, ticks=40, src="GTCEu Wafer")

    # Transistor & Integrated Circuits -> Ultimate Control Circuit (HV Gateway!)
    rec("asm_transistor", "MV组装机 · 晶体管 (硅板+锡线+聚乙烯)", "assembler", 2,
        {"silicon_ingot": 1, "tin_wire": 6, "f_polyethylene": 144}, {"transistor": 8},
        eut=120, ticks=50, src="GTCEu")
    rec("ca_basic_ic", "电路组装机 · 基础集成电路 (LV)", "circuit_assembler", 2,
        {"phenolic_printed_board": 1, "ilc_chip": 1, "resistor": 2, "diode": 2, "f_soldering": 72},
        {"basic_integrated_circuit": 2}, eut=64, ticks=50, src="GTCEu")
    rec("ca_good_ic", "电路组装机 · 良好集成电路 (MV)", "circuit_assembler", 2,
        {"basic_integrated_circuit": 2, "ilc_chip": 2, "diode": 2, "silver_wire": 4, "f_soldering": 72},
        {"good_integrated_circuit": 2}, eut=96, ticks=60, src="GTCEu")
    rec("ca_adv_ic", "电路组装机 · 高级集成电路 (HV)", "circuit_assembler", 2,
        {"good_integrated_circuit": 2, "ilc_chip": 2, "ram_chip": 2, "transistor": 4, "f_soldering": 144},
        {"advanced_integrated_circuit": 2}, eut=120, ticks=70, src="GTCEu")
    rec("ca_ultimate_ctrl", "电路组装机 · 终极控制电路 (HV门槛)", "circuit_assembler", 2,
        {"elite_control_circuit": 2, "advanced_integrated_circuit": 1, "ulpic_chip": 2, "f_glue": 40},
        {"ultimate_control_circuit": 2}, eut=120, ticks=60, src="GTL10 KubeJS")

    # MV Sifter, Extruder, Pyrolyse Oven, Greenhouse, Processing Plant
    rec("sift_chrome_gems", "MV筛选机 · 精筛红宝石与石英→高产铬/硅粉", "sifter", 2,
        {"chrome_ore": 2, "quartz_sand": 2}, {"chromium_dust": 2, "silicon_dust": 3},
        eut=96, ticks=50, chance=[{"id": "manganese_dust", "count": 1, "bp": 4000}], src="GTL10 MV")
    rec("ext_alu_parts", "MV压模机 · 1:1 压模铝板+青铜管+铁齿轮", "extruder", 2,
        {"aluminium_ingot": 4, "bronze_ingot": 2}, {"aluminium_plate": 4, "bronze_pipe": 2},
        eut=96, ticks=40, src="GTCEu")

    rec("pyro_wood_ethylene", "热解炉 · 原木干馏→煤炭+杂酚油+乙烯", "pyrolyse_oven", 2,
        {"wood": 16, "f_nitrogen": 500}, {"coal": 20, "f_creosote": 1000, "f_ethylene": 600},
        eut=96, ticks=80, circuit=2, src="GTCEu Pyrolyse")
    rec("pyro_creosote_crack", "石化工厂 · 杂酚油裂解→乙烯+聚乙烯前驱", "petrochemical", 2,
        {"f_creosote": 1000, "f_steam": 500}, {"f_ethylene": 1200},
        eut=120, ticks=50, src="GTL10 MV")

    rec("gh_rubber_trees", "温室 · 橡胶树规模栽培→原木+粘性树脂", "greenhouse", 2,
        {"f_water": 1000}, {"wood": 16, "sticky_resin": 12},
        eut=96, ticks=60, src="GTL10 Greenhouse")

    rec("pp_circuit_parts", "通用加工厂 · 批量生产铝板+铜线缆+晶体管", "processing_plant", 2,
        {"aluminium_ingot": 8, "copper_ingot": 4, "silicon_ingot": 2, "f_polyethylene": 288},
        {"aluminium_plate": 8, "copper_cable": 8, "transistor": 8},
        eut=120, ticks=50, src="GTL10 ProcessingPlant")
    rec("pp_alloy_batch", "通用加工厂 · 批量混炼坎塔尔粉+不锈钢粉", "processing_plant", 2,
        {"iron_dust": 8, "aluminium_dust": 2, "chromium_dust": 2, "nickel_dust": 1, "manganese_dust": 1},
        {"kanthal_dust": 6, "stainless_steel_dust": 9},
        eut=120, ticks=60, src="GTL10 ProcessingPlant")

    # =========================================================================
    # 4. AUTHENTIC STAGE 2 MV FTB QUEST CHAPTER (mv.snbt — 15 quests!)
    # =========================================================================
    ch2_mv: Dict[str, Any] = {
        "id": "ch2_mv",
        "index": 2,
        "tier": 2,
        "title": "第 2 章 · 中压时代 MV",
        "sourceFile": "mv.snbt",
        "status": "complete",
        "desc": "完整还原 GTL十周目 MV 时代 40 项任务精华：MV 五件套与 2A 电网能源仓 → MV 电解/搅拌/浸洗/激光蚀刻/切割/筛选/压模 → 单晶硅柱→硅晶圆→ULPIC/ILC/RAM 芯片→晶体管→三级集成电路→终极控制电路 → 坎塔尔 2700K 线圈与不锈钢 → 热解炉 / 温室 / 通用加工厂！",
        "quests": [
            {"id": "q2_five_parts", "title": "MV 经典五件套", "desc": "升级制造 MV 电动机、电动活塞、电动泵、传送带模块与机械臂，开启中压自动化。",
             "targets": [{"kind": "item", "id": "mv_motor", "count": 2}, {"kind": "item", "id": "mv_piston", "count": 1}, {"kind": "item", "id": "mv_pump", "count": 1}],
             "reward": {"mv_conveyor": 2, "mv_robot_arm": 2}},
            {"id": "q2_mv_hatch", "title": "MV 电压线圈与 2A 电网能源仓", "desc": "再来一次双仓升压，这次是 MV！合成 MV 电压线圈与 MV 2A 电网能源仓。",
             "targets": [{"kind": "item", "id": "mv_voltage_coil", "count": 2}, {"kind": "item", "id": "mv_2a_energy_hatch", "count": 1}],
             "reward": {"mv_emitter": 2, "mv_sensor": 2}},
            {"id": "q2_el_chrome_mn", "title": "MV 电解机 · 铬粉与锰粉", "desc": "铬粉来自电解红宝石/铬矿，锰粉来自电解软锰矿，这是坎塔尔与不锈钢的关键原料！",
             "targets": [{"kind": "building", "id": "gt_mv_electrolyzer", "count": 1}, {"kind": "item", "id": "chromium_dust", "count": 4}, {"kind": "item", "id": "manganese_dust", "count": 2}],
             "reward": {"chromium_dust": 8, "manganese_dust": 6}},
            {"id": "q2_mixer_bath", "title": "MV 搅拌机 & 化学浸洗机", "desc": "搅拌机调配合金粉，化学浸洗机用水给高温热锭急速降温。",
             "targets": [{"kind": "building", "id": "gt_mv_mixer", "count": 1}, {"kind": "building", "id": "gt_mv_chemical_bath", "count": 1}],
             "reward": {"kanthal_dust": 12, "f_water": 4000}},
            {"id": "q2_kanthal_coil", "title": "坎塔尔合金与 2700K 线圈", "desc": "混合坎塔尔粉 → EBF 烧制热坎塔尔锭 → 浸洗机水冷 → 组装 2700K 坎塔尔线圈（并在 EBF 面板一键升级 4 线圈！）。",
             "targets": [{"kind": "item", "id": "kanthal_ingot", "count": 8}, {"kind": "item", "id": "kanthal_coil", "count": 4}],
             "reward": {"kanthal_ingot": 12, "f_polyethylene": 2000}},
            {"id": "q2_vanadium_steel", "title": "钒钢与切割机 / 压模机", "desc": "冶炼钒钢锭用于制造 MV 切割机与 MV 压模机，解锁硅片切割与 1:1 压模。",
             "targets": [{"kind": "item", "id": "vanadium_steel_ingot", "count": 6}, {"kind": "building", "id": "gt_mv_cutter", "count": 1}],
             "reward": {"vanadium_steel_ingot": 8, "silicon_dust": 16}},
            {"id": "q2_boule_wafer", "title": "单晶硅柱与硅晶圆", "desc": "在电力高炉拉制单晶硅柱 (1784K)，用 MV 切割机切成 16 片硅晶圆！",
             "targets": [{"kind": "item", "id": "silicon_boule", "count": 1}, {"kind": "item", "id": "silicon_wafer", "count": 16}],
             "reward": {"silicon_wafer": 16}},
            {"id": "q2_laser_chips", "title": "激光蚀刻 · ULPIC / ILC / RAM 芯片", "desc": "建造 MV 激光蚀刻机，蚀刻并切割出 ULPIC、ILC 与 RAM 三大基础芯片。",
             "targets": [{"kind": "building", "id": "gt_mv_laser_engraver", "count": 1}, {"kind": "item", "id": "ulpic_chip", "count": 6}, {"kind": "item", "id": "ilc_chip", "count": 8}, {"kind": "item", "id": "ram_chip", "count": 8}],
             "reward": {"ulpic_chip": 8, "ilc_chip": 12, "ram_chip": 12}},
            {"id": "q2_transistor", "title": "聚乙烯与晶体管", "desc": "结合硅锭、锡导线与聚乙烯量产晶体管，迈入集成电路时代。",
             "targets": [{"kind": "item", "id": "transistor", "count": 8}],
             "reward": {"transistor": 16, "f_soldering": 1000}},
            {"id": "q2_integrated_circuits", "title": "基础 / 良好 / 高级集成电路", "desc": "逐级在电路组装机合成基础(LV) → 良好(MV) → 高级(HV)集成电路！",
             "targets": [{"kind": "item", "id": "basic_integrated_circuit", "count": 2}, {"kind": "item", "id": "good_integrated_circuit", "count": 2}, {"kind": "item", "id": "advanced_integrated_circuit", "count": 2}],
             "reward": {"good_integrated_circuit": 4, "advanced_integrated_circuit": 2}},
            {"id": "q2_ultimate_ctrl", "title": "终极控制电路 (HV 门槛)", "desc": "整合包 MV→HV 核心捷径电路：精英控制电路 + 高级集成电路 + ULPIC 芯片 + 胶水！",
             "targets": [{"kind": "item", "id": "ultimate_control_circuit", "count": 4}],
             "reward": {"ultimate_control_circuit": 4, "f_glue": 1000}},
            {"id": "q2_pyro_greenhouse", "title": "热解炉与温室 (GTL 生化起点)", "desc": "建造热解炉干馏原木产乙烯/杂酚油，建造温室开启 GTL 生化树场！",
             "targets": [{"kind": "building", "id": "pyrolyse_oven", "count": 1}, {"kind": "building", "id": "greenhouse", "count": 1}],
             "reward": {"wood": 64, "sticky_resin": 32}},
            {"id": "q2_processing_plant", "title": "通用加工厂 (GTL 核心多方块)", "desc": "建造 GTL10 招牌多方块【通用加工厂】，大幅加速中压批量生产。",
             "targets": [{"kind": "building", "id": "processing_plant", "count": 1}],
             "reward": {"aluminium_plate": 24, "copper_cable": 16}},
            {"id": "q2_stainless_hv", "title": "不锈钢与 HV 机器方块", "desc": "混合不锈钢粉 → 高炉烧制热不锈钢锭 → 浸洗机水冷 → 组装 HV 机器方块，正式完成第 2 章 MV 时代！",
             "targets": [{"kind": "item", "id": "stainless_steel", "count": 16}, {"kind": "item", "id": "hv_hull", "count": 2}],
             "reward": {"stainless_steel": 16, "hv_hull": 2, "phosphorus_boule": 1}},
            {"id": "q2_phosphorus_energetic", "title": "磷掺杂硅柱 & 充能合金 (HV 预备)", "desc": "拉制 4× 高产磷掺杂单晶硅柱并冶炼充能合金，为第 3 章 HV 高压时代做好准备！",
             "targets": [{"kind": "item", "id": "phosphorus_boule", "count": 1}, {"kind": "item", "id": "energetic_alloy_ingot", "count": 4}],
             "reward": {"f_ptfe": 1000, "gold_ingot": 16}},
        ],
    }

    ch3_hv_stub: Dict[str, Any] = {
        "id": "ch3_hv",
        "index": 3,
        "tier": 3,
        "title": "第 3 章 · 高压时代 HV",
        "sourceFile": "hv.snbt",
        "status": "planned",
        "desc": "【已接入基础主线 · 下一阶段将按 hv.snbt 深度还原全部 37 项整合包任务与洁净室/蒸馏塔/聚四氟乙烯/SMD 产线】当前可在科技树正常推进至 MAX+16。",
        "quests": [
            {"id": "q3_hv_preview", "title": "不锈钢化工与镍铬线圈 (3600K)", "desc": "建造大型化学反应釜合成 PTFE，组装 3600K 镍铬线圈与 HV 处理器。",
             "targets": [{"kind": "item", "id": "nichrome_coil", "count": 2}], "reward": {"stainless_steel": 16}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapters": [ch2_mv, ch3_hv_stub],
    }
