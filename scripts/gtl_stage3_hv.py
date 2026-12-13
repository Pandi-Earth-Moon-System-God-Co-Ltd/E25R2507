"""Stage 3 (高压时代 HV: hv.snbt — 37 quests) Authentic GTL10 Modpack Expansion + FTB Quest Chapter.

Covers the entire GTL10 HV Era:
- HV Five Parts + Blaze Powder & Ender Eye (Vanilla MC Icons!) -> HV Emitter & Sensor + HV 2A Energy Hatch
- Cleaning Maintenance Hatch (超净维护仓) & Configurable Maintenance Hatch (可配置维护仓)
- Plastic Circuit Board + Full SMD Five-Piece Set (Resistor/Capacitor/Diode/Inductor/Transistor)
- LPIC Wafer -> HV Cutter -> LPIC Chip
- Micro Processor -> Assembly (EV) -> Supercomputer (IV) -> Mainframe (LuV) + Ultima Control Circuit (EV Gateway)
- Distillation Tower (Liquid Air -> Argon/Helium/O2/N2), Oil Cracker, Desulfurizer (脱硫塔), Fishing Ground (渔场)
- Vacuum Freezer Hot Ingot Cooling (Nichrome 3600K & Titanium Chloride -> Titanium Dust -> Hot Titanium -> Titanium Ingot!)

Strictly uses LGPL-3.0 GTCEu 1.4.4 textures + local MC vanilla icons.
Excludes hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_stage3_hv_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    hv_casing = "assets/gtceu/textures/block/casings/voltage/hv/side.png"
    stainless_c = "assets/gtceu/textures/block/casings/solid/machine_casing_clean_stainless_steel.png"
    plascrete_c = "assets/gtceu/textures/block/casings/cleanroom/plascrete.png"

    # =========================================================================
    # 1. AUTHENTIC GTL10 STAGE 3 (HV) ITEMS & FLUIDS
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # Vanilla MC Classic Icons used in HV (hv.snbt quests #6, #7!)
        ("blaze_powder", "烈焰粉", "raw", False, "minecraft:blaze_powder",
         ("mc", "assets/minecraft/textures/item/blaze_powder.png")),
        ("ender_eye", "末影之眼", "component", False, "minecraft:ender_eye",
         ("mc", "assets/minecraft/textures/item/ender_eye.png")),

        # HV Five Parts + Emitter/Sensor/2A Energy Hatch
        ("hv_motor", "HV 电动机", "component", False, "gtceu:hv_electric_motor",
         ("gt_item", "assets/gtceu/textures/item/hv_electric_motor.png")),
        ("hv_piston", "HV 电动活塞", "component", False, "gtceu:hv_electric_piston",
         ("gt_item", "assets/gtceu/textures/item/hv_electric_piston.png")),
        ("hv_pump", "HV 电动泵", "component", False, "gtceu:hv_electric_pump",
         ("gt_item", "assets/gtceu/textures/item/hv_electric_pump.png")),
        ("hv_conveyor", "HV 传送带模块", "component", False, "gtceu:hv_conveyor_module",
         ("gt_item", "assets/gtceu/textures/item/hv_conveyor_module.png")),
        ("hv_robot_arm", "HV 机械臂", "component", False, "gtceu:hv_robot_arm",
         ("gt_item", "assets/gtceu/textures/item/hv_robot_arm.png")),
        ("hv_emitter", "HV 发射器", "component", False, "gtceu:hv_emitter",
         ("gt_item", "assets/gtceu/textures/item/hv_emitter.png")),
        ("hv_sensor", "HV 传感器", "component", False, "gtceu:hv_sensor",
         ("gt_item", "assets/gtceu/textures/item/hv_sensor.png")),
        ("hv_2a_energy_hatch", "HV 2A 电网能源仓", "component", False, "gtmadvancedhatch:hv_2a_net_energy_input_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/hv/side.png", "#ffd855")),

        # Cleanroom & Configurable Maintenance Hatches (hv.snbt quests #13, #36, #37!)
        ("cleaning_maintenance_hatch", "超净维护仓", "component", False, "gtceu:cleaning_maintenance_hatch",
         ("gt_item", "assets/gtceu/textures/block/casings/cleanroom/filter_casing.png")),
        ("configurable_maintenance_hatch", "可配置维护仓 (1t超频)", "component", False, "gtceu:configurable_maintenance_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/cleanroom/filter_casing.png", "#88e6ff")),

        # Plastic Circuit Boards & Full SMD Five-Piece Set (hv.snbt quests #14, #15, #26!)
        ("plastic_board", "塑料电路基板", "circuit", False, "gtceu:plastic_circuit_board",
         ("gt_item", "assets/gtceu/textures/item/plastic_circuit_board.png")),
        ("plastic_printed_board", "塑料印刷电路板", "circuit", False, "gtceu:plastic_printed_circuit_board",
         ("gt_item", "assets/gtceu/textures/item/plastic_printed_circuit_board.png")),
        ("smd_resistor", "贴片电阻 (SMD)", "circuit", False, "gtceu:smd_resistor",
         ("gt_item", "assets/gtceu/textures/item/smd_resistor.png")),
        ("smd_capacitor", "贴片电容 (SMD)", "circuit", False, "gtceu:smd_capacitor",
         ("gt_item", "assets/gtceu/textures/item/smd_capacitor.png")),
        ("smd_diode", "贴片二极管 (SMD)", "circuit", False, "gtceu:smd_diode",
         ("gt_item", "assets/gtceu/textures/item/smd_diode.png")),
        ("smd_inductor", "贴片电感 (SMD)", "circuit", False, "gtceu:smd_inductor",
         ("gt_item", "assets/gtceu/textures/item/smd_inductor.png")),
        ("smd_transistor", "贴片晶体管 (SMD)", "circuit", False, "gtceu:smd_transistor",
         ("gt_item", "assets/gtceu/textures/item/smd_transistor.png")),

        # LPIC Wafer & Chip (hv.snbt quests #23, #24!)
        ("lpic_wafer", "LPIC 晶圆", "component", False, "gtceu:lpic_wafer",
         ("gt_item", "assets/gtceu/textures/item/lpic_wafer.png")),
        ("lpic_chip", "低压功率集成芯片 (LPIC)", "circuit", False, "gtceu:lpic_chip",
         ("gt_item", "assets/gtceu/textures/item/lpic_chip.png")),

        # Micro Processor Series (EV / IV / LuV) + Ultima Control Circuit (hv.snbt quests #3, #10..#12!)
        ("micro_processor_assembly", "微型处理器集群 (EV)", "circuit", False, "gtceu:micro_processor_assembly",
         ("gt_item", "assets/gtceu/textures/item/micro_processor_assembly.png")),
        ("micro_processor_computer", "微型处理器超级计算机 (IV)", "circuit", False, "gtceu:micro_processor_computer",
         ("gt_item", "assets/gtceu/textures/item/micro_processor_computer.png")),
        ("micro_processor_mainframe", "微型处理器主机 (LuV)", "circuit", False, "gtceu:micro_processor_mainframe",
         ("gt_item", "assets/gtceu/textures/item/micro_processor_mainframe.png")),
        ("ultima_control_circuit", "终极进阶控制电路 (EV)", "circuit", False, "kubejs:ultima_control_circuit",
         ("gt_tint", "assets/gtceu/textures/item/micro_processor_assembly.png", "#c078ff")),

        # Liquid Air Distillation, PTFE Solid, Nichrome & Titanium Chloride Chain!
        ("f_liquid_air", "液态空气 (mB)", "fluid", True, "f:gtceu:liquid_air", ("proc", "fluid", "#8cd8ff")),
        ("f_argon", "氩气 (mB)", "fluid", True, "f:gtceu:argon", ("proc", "gas", "#66ff99")),
        ("f_helium", "氦气 (mB)", "fluid", True, "f:gtceu:helium", ("proc", "gas", "#fff288")),
        ("ptfe_ingot", "聚四氟乙烯 (PTFE) 锭", "ingot", False, "gtceu:polytetrafluoroethylene_ingot",
         ("mat", "ingot", "gtceu:polytetrafluoroethylene")),
        ("hot_nichrome_ingot", "热镍铬合金锭", "ingot", False, "gtceu:hot_nichrome_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/metallic/ingot.png", "#ff9977")),
        ("rutile_dust", "金红石粉", "dust", False, "gtceu:rutile_dust", ("mat", "dust", "gtceu:rutile")),
        ("f_ticl4", "四氯化钛 (mB)", "fluid", True, "f:gtceu:titanium_tetrachloride", ("proc", "fluid", "#e8c4ec")),
        ("titanium_dust", "钛粉", "dust", False, "gtceu:titanium_dust", ("mat", "dust", "gtceu:titanium")),
        ("hot_titanium_ingot", "热钛锭", "ingot", False, "gtceu:hot_titanium_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/ingot.png", "#ff77cc")),
    ]

    # =========================================================================
    # 2. AUTHENTIC GTL10 STAGE 3 (HV) SINGLEBLOCKS & MULTIBLOCKS
    # =========================================================================
    buildings: List[Tuple] = [
        # HV Singleblocks
        ("gt_hv_circuit_assembler", "HV 电路组装机", "lv", "machine", "circuit_assembler", 3, "ca_micro_proc", "t_hv",
         {"hv_hull": 1, "hv_robot_arm": 1, "hv_emitter": 1, "hv_conveyor": 1},
         "HV 级电路组装机（对 LV/MV 电路自动超频）· 制造微型处理器四件套与终极进阶控制电路！",
         ("mach", hv_casing, "assets/gtceu/textures/block/machines/circuit_assembler/overlay_front.png", None, (255, 200, 60)), None),

        ("gt_hv_cutter", "HV 切割机", "lv", "machine", "cutter", 3, "cut_lpic_chip", "t_hv",
         {"hv_hull": 1, "hv_motor": 1, "hv_conveyor": 1, "stainless_steel": 4},
         "HV 精密超净切割机 · 切割 LPIC 晶圆与磷掺杂单晶硅柱！",
         ("mach", hv_casing, "assets/gtceu/textures/block/machines/cutter/overlay_front.png", None, (255, 200, 60)), None),

        ("gt_hv_laser_engraver", "HV 激光蚀刻机", "lv", "machine", "laser_engraver", 3, "le_lpic_wafer", "t_hv",
         {"hv_hull": 1, "hv_emitter": 2, "hv_piston": 2, "hv_circuit": 2},
         "HV 级激光蚀刻机 · 蚀刻 LPIC 功率晶圆与高产晶圆！",
         ("mach", hv_casing, "assets/gtceu/textures/block/machines/laser_engraver/overlay_front.png", None, (255, 200, 60)), None),

        ("gt_hv_macerator", "HV 研磨机 (3副产槽)", "lv", "machine", "macerator", 3, "mc_rutile", "t_hv",
         {"hv_hull": 1, "hv_piston": 1, "hv_motor": 2, "stainless_steel": 4},
         "高压研磨机（4× 超频研磨 LV 矿石）· 粉碎金红石矿提取金红石粉并高产副产物！",
         ("mach", hv_casing, "assets/gtceu/textures/block/machines/macerator/overlay_front.png", None, (255, 200, 60)), None),

        ("gt_hv_chemical_bath", "HV 化学浸洗机", "lv", "machine", "chemical_bath", 3, "cb_ender_eye", "t_hv",
         {"hv_hull": 1, "hv_pump": 1, "hv_conveyor": 2, "ptfe_ingot": 4},
         "高压浸洗机 · 制造末影之眼、塑料电路板酸蚀与高纯材料浸洗！",
         ("mach", hv_casing, "assets/gtceu/textures/block/machines/chemical_bath/overlay_front.png", None, (255, 200, 60)), None),

        # Iconic GTL10 HV Multiblocks (hv.snbt quests #16, #17, #34!)
        ("distillation_tower", "蒸馏塔 (HV–EV多方块)", "multiblock", "machine", "distillation_tower", 4, "dt_liquid_air", "t_hv",
         {"hv_hull": 1, "stainless_steel": 12, "hv_pump": 2, "hv_circuit": 2},
         "GT 标志性分馏多方块 · 深冷分馏液态空气得氩气/氦气/氧气/氮气，并高效分馏原油！",
         ("mach", stainless_c, "assets/gtceu/textures/block/multiblock/distillation_tower/overlay_front.png", None, (255, 200, 60)), None),

        ("cracker", "石油裂化机 (HV多方块)", "multiblock", "machine", "cracker", 3, "crk_oil_ethylene", "t_hv",
         {"hv_hull": 1, "cupronickel_coil": 2, "hv_pump": 2, "stainless_steel": 8},
         "高温蒸汽裂化原油与杂酚油 · 大规模量产乙烯与氢气，为 PTFE 与环氧树脂供料！",
         ("mach", stainless_c, "assets/gtceu/textures/block/multiblock/cracking_unit/overlay_front.png", None, (255, 165, 55)), None),

        ("desulfurizer", "脱硫塔 (GTL特色多方块 · HV)", "multiblock", "machine", "desulfurizer", 3, "desulf_crude", "t_hv",
         {"hv_hull": 1, "kanthal_coil": 2, "stainless_steel": 8, "hv_circuit": 2},
         "GTL10 特色跨配方并行多方块（需坎塔尔线圈）· 原油深度脱硫直出高纯乙烯与大量硫粉！",
         ("mach", stainless_c, "assets/gtceu/textures/block/multiblock/evaporation_plant/overlay_front.png", (255, 235, 160), (255, 220, 60)), None),

        ("fishing_ground", "渔场 (GTL特色多方块 · HV)", "multiblock", "machine", "fishing_ground", 3, "fg_catch", "t_hv",
         {"hv_hull": 1, "hv_pump": 2, "stainless_steel": 8, "hv_sensor": 1},
         "GTL10 特色多方块渔场 · 通入水与 HV 电力自动捕捞产末影之眼、石英与生物质！",
         ("mach", plascrete_c, "assets/gtceu/textures/block/machines/pump/overlay_front.png", (140, 220, 255), (70, 195, 255)), None),
    ]

    # =========================================================================
    # 3. AUTHENTIC GTL10 STAGE 3 (HV) RECIPES
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut=480, ticks=60, circuit=None, blast=None, chance=None, gate="t_hv", src="GTL10 HV"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier,
            "gate": gate, "input": inp, "output": out,
            "eut": float(eut), "steam": 0, "ticks": ticks,
            "seconds": max(0.8, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": blast,
            "chance": chance or [], "source": src,
        })

    # Blaze Powder & Ender Eye (Slaughterhouse + Chemical Bath + Fishing Ground!)
    rec("sh_blaze_ender", "屠宰场 · 烈焰粉+末影之眼产线", "slaughterhouse", 1,
        {"f_water": 400}, {"blaze_powder": 6, "ender_eye": 2, "sticky_resin": 4},
        eut=30, ticks=60, gate="t_hv", src="GTL10 HV")
    rec("cb_ender_eye", "HV浸洗机 · 烈焰粉+石英→末影之眼", "chemical_bath", 3,
        {"blaze_powder": 2, "quartz_sand": 2, "f_oxygen": 200}, {"ender_eye": 2},
        eut=240, ticks=50)
    rec("fg_catch", "渔场 · 自动化捕捞→末影之眼+烈焰粉+石英", "fishing_ground", 3,
        {"f_water": 1000}, {"ender_eye": 2, "blaze_powder": 4, "quartz_sand": 6, "sticky_resin": 6},
        eut=256, ticks=60, src="GTL10 FishingGround")

    # HV Five Parts + Emitter/Sensor/2A Hatch + Cleanroom Hatches
    rec("asm_hv_motor", "HV组装机 · HV 电动机", "assembler", 3,
        {"gold_wire": 4, "silver_wire": 4, "stainless_steel": 2, "magnetic_steel_rod": 2}, {"hv_motor": 1},
        eut=480, ticks=60)
    rec("asm_hv_piston", "HV组装机 · HV 电动活塞", "assembler", 3,
        {"stainless_steel": 4, "small_steel_gear": 2, "hv_motor": 1, "gold_wire": 2}, {"hv_piston": 1},
        eut=480, ticks=60)
    rec("asm_hv_pump", "HV组装机 · HV 电动泵", "assembler", 3,
        {"stainless_steel": 3, "rubber_ring": 2, "hv_motor": 1, "gold_wire": 2}, {"hv_pump": 1},
        eut=480, ticks=60)
    rec("asm_hv_conveyor", "HV组装机 · HV 传送带模块", "assembler", 3,
        {"hv_motor": 2, "gold_wire": 2, "f_rubber": 864}, {"hv_conveyor": 1},
        eut=480, ticks=60)
    rec("asm_hv_robot_arm", "HV组装机 · HV 机械臂", "assembler", 3,
        {"gold_wire": 3, "stainless_steel": 2, "hv_motor": 2, "hv_piston": 1, "hv_circuit": 1}, {"hv_robot_arm": 1},
        eut=480, ticks=60)
    rec("asm_hv_emitter", "HV组装机 · HV 发射器 (铬+末影之眼)", "assembler", 3,
        {"chrome_ingot": 4, "gold_wire": 2, "ender_eye": 1, "mv_circuit": 2}, {"hv_emitter": 1},
        eut=480, ticks=60)
    rec("asm_hv_sensor", "HV组装机 · HV 传感器 (不锈钢+末影之眼)", "assembler", 3,
        {"stainless_steel": 4, "chrome_ingot": 1, "ender_eye": 1, "mv_circuit": 1}, {"hv_sensor": 1},
        eut=480, ticks=60)
    rec("asm_hv_2a_hatch", "HV组装机 · HV 2A 电网能源仓", "assembler", 3,
        {"hv_hull": 1, "mv_voltage_coil": 2, "hv_circuit": 2, "gold_wire": 4}, {"hv_2a_energy_hatch": 1},
        eut=480, ticks=60)
    rec("asm_clean_hatch", "HV组装机 · 超净维护仓 (超净间环境)", "assembler", 3,
        {"hv_hull": 1, "hv_circuit": 2, "ptfe_ingot": 4, "hv_motor": 1}, {"cleaning_maintenance_hatch": 1},
        eut=480, ticks=70, src="GTL10 Cleanroom")
    rec("asm_config_hatch", "HV组装机 · 可配置维护仓 (1t超频)", "assembler", 3,
        {"cleaning_maintenance_hatch": 1, "hv_circuit": 2, "energetic_alloy_ingot": 4}, {"configurable_maintenance_hatch": 1},
        eut=480, ticks=70, src="GTL10 HV")

    # Plastic Circuit Board & Full SMD Five-Piece Set
    rec("lcr_ptfe_ingot", "大化反 · 液态 PTFE 固化→PTFE 锭", "chemical_reactor", 3,
        {"f_ptfe": 144}, {"ptfe_ingot": 1},
        eut=120, ticks=30, circuit=1)
    rec("lcr_plastic_board", "大化反 · 塑料电路基板 (PE+铜箔+硫酸)", "chemical_reactor", 3,
        {"f_polyethylene": 288, "copper_foil": 4, "f_sulfuric_acid": 250}, {"plastic_board": 2},
        eut=240, ticks=50)
    rec("lcr_plastic_printed", "大化反 · 塑料印刷电路板", "chemical_reactor", 3,
        {"plastic_board": 1, "copper_foil": 4, "f_chlorine": 250}, {"plastic_printed_board": 1},
        eut=240, ticks=50)

    rec("asm_smd_resistor", "HV组装机 · 贴片电阻 (SMD)", "assembler", 3,
        {"coal_dust": 1, "silver_wire": 4, "f_polyethylene": 288}, {"smd_resistor": 16}, eut=384, ticks=50)
    rec("asm_smd_capacitor", "HV组装机 · 贴片电容 (SMD)", "assembler", 3,
        {"aluminium_plate": 1, "bronze_foil": 2, "f_polyethylene": 288}, {"smd_capacitor": 16}, eut=384, ticks=50)
    rec("asm_smd_diode", "HV组装机 · 贴片二极管 (SMD)", "assembler", 3,
        {"gallium_arsenide_dust": 1, "annealed_copper_ingot": 1, "f_polyethylene": 288}, {"smd_diode": 16}, eut=384, ticks=50)
    rec("asm_smd_inductor", "HV组装机 · 贴片电感 (SMD)", "assembler", 3,
        {"nickel_ingot": 1, "copper_fine_wire": 4, "f_polyethylene": 288}, {"smd_inductor": 16}, eut=384, ticks=50)
    rec("asm_smd_transistor", "HV组装机 · 贴片晶体管 (SMD)", "assembler", 3,
        {"silicon_ingot": 1, "tin_wire": 6, "f_polyethylene": 288}, {"smd_transistor": 16}, eut=384, ticks=50)

    # LPIC Wafer & Chip + Micro Processor 四件套 + Ultima Control Circuit!
    rec("le_lpic_wafer", "HV激光蚀刻 · 硅晶圆→LPIC 功率晶圆", "laser_engraver", 3,
        {"silicon_wafer": 1, "blaze_powder": 1}, {"lpic_wafer": 1}, eut=480, ticks=50, circuit=4)
    rec("cut_lpic_chip", "HV切割机 · LPIC 晶圆→4× LPIC 芯片", "cutter", 3,
        {"lpic_wafer": 1, "f_water": 200}, {"lpic_chip": 4}, eut=256, ticks=50)

    rec("ca_micro_proc", "HV电路组装 · 微型处理器 (HV · SMD配方)", "circuit_assembler", 3,
        {"plastic_printed_board": 1, "ilc_chip": 2, "smd_resistor": 2, "smd_capacitor": 2, "smd_transistor": 2, "f_soldering": 72},
        {"hv_circuit": 2}, eut=480, ticks=50, src="GTCEu Micro")
    rec("ca_micro_asm", "HV电路组装 · 微型处理器集群 (EV)", "circuit_assembler", 3,
        {"plastic_printed_board": 1, "hv_circuit": 2, "smd_inductor": 4, "smd_capacitor": 8, "ram_chip": 4, "f_soldering": 144},
        {"micro_processor_assembly": 2}, eut=480, ticks=60, src="GTCEu Micro")
    rec("ca_micro_comp", "HV电路组装 · 微型处理器超级计算机 (IV)", "circuit_assembler", 3,
        {"plastic_printed_board": 2, "micro_processor_assembly": 2, "ram_chip": 8, "lpic_chip": 2, "f_soldering": 288},
        {"micro_processor_computer": 2}, eut=480, ticks=80, src="GTCEu Micro")
    rec("ca_micro_mainframe", "HV电路组装 · 微型处理器主机 (LuV)", "circuit_assembler", 3,
        {"aluminium_plate": 4, "micro_processor_computer": 2, "smd_diode": 8, "smd_inductor": 8, "f_soldering": 576},
        {"micro_processor_mainframe": 1}, eut=480, ticks=100, src="GTCEu Micro")
    rec("ca_ultima_ctrl", "HV电路组装 · 终极进阶控制电路 (EV门槛)", "circuit_assembler", 3,
        {"ultimate_control_circuit": 2, "micro_processor_assembly": 1, "lpic_chip": 2, "f_glue": 40},
        {"ultima_control_circuit": 2}, eut=480, ticks=60, src="GTL10 KubeJS")

    # Liquid Air + Distillation Tower + Cracker + Desulfurizer
    rec("vf_liquid_air", "真空冷冻机 · 空气深冷→液态空气", "vacuum_freezer", 3,
        {"f_air": 4000}, {"f_liquid_air": 4000}, eut=480, ticks=40, src="GTCEu Cryo")
    rec("dt_liquid_air", "蒸馏塔 · 液态空气分馏→氮+氧+氩+氦", "distillation_tower", 3,
        {"f_liquid_air": 4000}, {"f_nitrogen": 2800, "f_oxygen": 900, "f_argon": 200, "f_helium": 100},
        eut=480, ticks=60, src="GTCEu Distillation")
    rec("dt_crude_oil", "蒸馏塔 · 原油分馏→乙烯+杂酚油+硫粉", "distillation_tower", 3,
        {"f_crude_oil": 2000}, {"f_ethylene": 1600, "f_creosote": 600, "sulfur_dust": 2},
        eut=384, ticks=50, src="GTCEu Distillation")
    rec("crk_oil_ethylene", "石油裂化机 · 蒸汽裂化原油→3000mB 乙烯", "cracker", 3,
        {"f_crude_oil": 2000, "f_steam": 1000}, {"f_ethylene": 3000, "f_hydrogen": 500},
        eut=480, ticks=50, src="GTCEu Cracker")
    rec("desulf_crude", "脱硫塔 · 原油加氢脱硫→乙烯+4× 硫粉", "desulfurizer", 3,
        {"f_crude_oil": 2000, "f_hydrogen": 500}, {"f_ethylene": 2400, "sulfur_dust": 4},
        eut=384, ticks=40, src="GTL10 Desulfurizer")

    # Vacuum Freezer Nichrome (3600K) & Authentic Rutile -> TiCl4 -> Titanium Chain!
    rec("ebf_hot_nichrome", "电力高炉 (2700K) · 镍+铬→热镍铬合金锭", "electric_blast_furnace", 3,
        {"nickel_ingot": 4, "chrome_ingot": 1, "f_argon": 100}, {"hot_nichrome_ingot": 5},
        eut=480, ticks=70, blast=2700, src="GTCEu EBF")
    rec("vf_cool_nichrome", "真空冷冻机 · 冷却热镍铬锭→镍铬合金锭", "vacuum_freezer", 3,
        {"hot_nichrome_ingot": 2}, {"nichrome_ingot": 2},
        eut=120, ticks=40, src="GTCEu Freezer")

    rec("mc_rutile", "HV研磨机 · 金红石矿→2× 金红石粉", "macerator", 3,
        {"rutile_ore": 1}, {"rutile_dust": 2},
        eut=120, ticks=40, chance=[{"id": "iron_dust", "count": 1, "bp": 2500}], src="GTCEu")
    rec("lcr_ticl4", "大化反 · 金红石粉+氯+煤粉→四氯化钛 (TiCl4)", "chemical_reactor", 3,
        {"rutile_dust": 1, "f_chlorine": 1000, "coal_dust": 2}, {"f_ticl4": 1000},
        eut=480, ticks=60, src="GTCEu TitaniumLine")
    rec("ebf_titanium_dust", "电力高炉 (2141K) · 四氯化钛还原→钛粉+热钛锭", "electric_blast_furnace", 3,
        {"f_ticl4": 1000, "naoh_dust": 2, "f_argon": 100}, {"titanium_dust": 1, "hot_titanium_ingot": 2},
        eut=480, ticks=80, blast=2141, src="GTCEu TitaniumLine")
    rec("vf_cool_titanium", "真空冷冻机 · 冷却热钛锭→钛锭", "vacuum_freezer", 3,
        {"hot_titanium_ingot": 2}, {"titanium_ingot": 2},
        eut=120, ticks=40, src="GTCEu Freezer")

    # =========================================================================
    # 4. AUTHENTIC STAGE 3 HV FTB QUEST CHAPTER (hv.snbt — 15 quests!)
    # =========================================================================
    ch3_hv: Dict[str, Any] = {
        "id": "ch3_hv",
        "index": 3,
        "tier": 3,
        "title": "第 3 章 · 高压时代 HV",
        "sourceFile": "hv.snbt",
        "status": "complete",
        "desc": "完整还原 GTL十周目 HV 时代 37 项任务精华：烈焰粉/末影之眼与 HV 传感器/发射器 → 真空冷冻机与液态空气蒸馏（氩/氦保护气）→ 蒸馏塔/石油裂化机/脱硫塔/渔场 → PTFE 锭与 3600K 镍铬线圈 → 超净维护仓与可配置维护仓 → 塑料基板 + 全套 SMD 贴片 + LPIC 芯片 → 微型处理器四件套 & 终极进阶控制电路 → 金红石氯化炼钛 → EV 机器方块！",
        "quests": [
            {"id": "q3_blaze_ender", "title": "烈焰粉、末影之眼与 HV 发射/传感器", "desc": "由屠宰场或渔场获取烈焰粉与末影之眼，组装 HV 发射器、传感器与 2A 电网能源仓。",
             "targets": [{"kind": "item", "id": "ender_eye", "count": 2}, {"kind": "item", "id": "hv_emitter", "count": 1}, {"kind": "item", "id": "hv_sensor", "count": 1}],
             "reward": {"blaze_powder": 16, "ender_eye": 4}},
            {"id": "q3_hv_parts", "title": "HV 五件套与 2A 电网能源仓", "desc": "升级全套高压部件并制作 HV 2A 电网能源仓，准备给 EBF 再度升压！",
             "targets": [{"kind": "item", "id": "hv_motor", "count": 2}, {"kind": "item", "id": "hv_pump", "count": 1}, {"kind": "item", "id": "hv_2a_energy_hatch", "count": 1}],
             "reward": {"hv_piston": 2, "hv_conveyor": 2, "hv_robot_arm": 1}},
            {"id": "q3_lcr_ptfe", "title": "大型化学反应釜 (LCR) 与 PTFE 锭", "desc": "建造无损超频大化反，合成聚四氟乙烯 (PTFE) 流体并固化为 PTFE 锭。",
             "targets": [{"kind": "building", "id": "large_chemical_reactor", "count": 1}, {"kind": "item", "id": "ptfe_ingot", "count": 4}],
             "reward": {"ptfe_ingot": 8, "f_ptfe": 1000}},
            {"id": "q3_cleanroom", "title": "超净维护仓 & 可配置维护仓", "desc": "解决 HV 运行环境要求！合成超净维护仓与可配置维护仓（1t 超频核心）。",
             "targets": [{"kind": "item", "id": "cleaning_maintenance_hatch", "count": 1}, {"kind": "item", "id": "configurable_maintenance_hatch", "count": 1}],
             "reward": {"stainless_steel": 16}},
            {"id": "q3_cryo_air", "title": "真空冷冻机与液态空气蒸馏", "desc": "用真空冷冻机深冷空气得液态空气，在蒸馏塔分馏出高炉保护气——氩气与氦气！",
             "targets": [{"kind": "building", "id": "vacuum_freezer", "count": 1}, {"kind": "building", "id": "distillation_tower", "count": 1}, {"kind": "item", "id": "f_argon", "count": 200}],
             "reward": {"f_argon": 1000, "f_helium": 500}},
            {"id": "q3_petro_desulf", "title": "石化联合产线 · 裂化机与脱硫塔", "desc": "建造石油裂化机与 GTL 特色脱硫塔，源源不断产出乙烯与硫粉。",
             "targets": [{"kind": "building", "id": "cracker", "count": 1}, {"kind": "building", "id": "desulfurizer", "count": 1}],
             "reward": {"f_crude_oil": 8000, "f_ethylene": 4000}},
            {"id": "q3_fishing", "title": "GTL 特色多方块 · 渔场", "desc": "别忘了造渔场！通电供水即可稳定捕捞末影之眼、烈焰粉与生物资源。",
             "targets": [{"kind": "building", "id": "fishing_ground", "count": 1}],
             "reward": {"ender_eye": 6, "quartz_sand": 24}},
            {"id": "q3_plastic_smd", "title": "塑料印刷电路板 & SMD 贴片五件套", "desc": "在大化反制塑料基板，在 HV 组装机批量生产贴片电阻/电容/二极管/电感/晶体管！",
             "targets": [{"kind": "item", "id": "plastic_printed_board", "count": 2}, {"kind": "item", "id": "smd_resistor", "count": 8}, {"kind": "item", "id": "smd_transistor", "count": 8}, {"kind": "item", "id": "smd_capacitor", "count": 8}],
             "reward": {"smd_diode": 16, "smd_inductor": 16}},
            {"id": "q3_lpic", "title": "HV 激光蚀刻 & 切割 · LPIC 芯片", "desc": "蚀刻 LPIC 晶圆并用 HV 切割机切出低压功率集成芯片 (LPIC)。",
             "targets": [{"kind": "building", "id": "gt_hv_cutter", "count": 1}, {"kind": "item", "id": "lpic_chip", "count": 4}],
             "reward": {"lpic_chip": 8}},
            {"id": "q3_micro_chain", "title": "微型处理器四件套 (HV→LuV 主机)", "desc": "在 HV 电路组装机依次合成微型处理器(HV) → 集群(EV) → 超算(IV) → 主机(LuV)！",
             "targets": [{"kind": "item", "id": "hv_circuit", "count": 2}, {"kind": "item", "id": "micro_processor_assembly", "count": 2}, {"kind": "item", "id": "micro_processor_computer", "count": 1}],
             "reward": {"micro_processor_assembly": 2, "f_soldering": 1000}},
            {"id": "q3_ultima_ctrl", "title": "终极进阶控制电路 (控制电路收官)", "desc": "控制电路系列的最终形态：终极控制电路 + 微型处理器集群 + LPIC 芯片 + 胶水！",
             "targets": [{"kind": "item", "id": "ultima_control_circuit", "count": 2}],
             "reward": {"ultima_control_circuit": 4, "micro_processor_mainframe": 1}},
            {"id": "q3_nichrome_coil", "title": "镍铬合金与 3600K 线圈", "desc": "通氩气烧制热镍铬锭 → 真空冷冻机冷却 → 组装 3600K 镍铬线圈（并在 EBF 一键升级！）。",
             "targets": [{"kind": "item", "id": "nichrome_ingot", "count": 8}, {"kind": "item", "id": "nichrome_coil", "count": 4}],
             "reward": {"nichrome_ingot": 12}},
            {"id": "q3_titanium_line", "title": "真实氯化钛链 · 金红石→TiCl4→钛锭", "desc": "HV 研磨金红石矿 → 大化反氯化制四氯化钛 → 高炉还原得热钛锭 → 真空冷冻机冷却成钛锭！",
             "targets": [{"kind": "item", "id": "rutile_dust", "count": 4}, {"kind": "item", "id": "f_ticl4", "count": 1000}, {"kind": "item", "id": "titanium_ingot", "count": 8}],
             "reward": {"titanium_ingot": 12, "f_epoxy": 1000}},
            {"id": "q3_ev_hull", "title": "EV 机器方块 (迈入超高压时代!)", "desc": "用钛锭与环氧树脂组装 EV 机器方块，正式完成第 3 章 HV 高压时代！",
             "targets": [{"kind": "item", "id": "ev_hull", "count": 2}],
             "reward": {"ev_hull": 2, "titanium_ingot": 8}},
        ],
    }

    ch4_ev_stub: Dict[str, Any] = {
        "id": "ch4_ev",
        "index": 4,
        "tier": 4,
        "title": "第 4 章 · 超高压时代 EV",
        "sourceFile": "ev.snbt",
        "status": "planned",
        "desc": "【已接入基础主线 · 下一阶段将按 ev.snbt 深度还原全部 35 项整合包任务与纳米电路/环氧树脂/铂处理/钨钢/RTM 线圈产线】当前可在科技树正常推进至 MAX+16。",
        "quests": [
            {"id": "q4_ev_preview", "title": "纳米处理器与 RTM 线圈 (4500K)", "desc": "量产环氧树脂与钛合金，组装 4500K RTM 线圈与 EV 纳米处理器。",
             "targets": [{"kind": "item", "id": "rtm_coil", "count": 2}], "reward": {"titanium_ingot": 16}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapters": [ch3_hv, ch4_ev_stub],
    }
