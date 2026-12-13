"""Stage 0 (蒸汽时代 ULV: 77F8039ACE718C6C.snbt) & Stage 1 (低压时代 LV: lv.snbt)
Authentic GTL10 Modpack Expansion + FTB Quests Chapter Data.

Strictly uses LGPL-3.0 GTCEu 1.4.4 textures + local MC vanilla textures.
Excludes hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_stage0_stage1_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    bronze_casing = "assets/gtceu/textures/block/casings/steam/bronze/side.png"
    firebox_bronze = "assets/gtceu/textures/block/casings/firebox/machine_casing_firebox_bronze.png"
    lv_casing = "assets/gtceu/textures/block/casings/voltage/lv/side.png"
    steel_casing = "assets/gtceu/textures/block/casings/solid/machine_casing_solid_steel.png"

    # =========================================================================
    # 1. AUTHENTIC GTL10 STAGE 0 (ULV) & STAGE 1 (LV) ITEMS & FLUIDS
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # Stage 0: ULV Steam Era (77F8039ACE718C6C.snbt)
        ("precision_steam_mechanism", "精密蒸汽构件", "component", False, "kubejs:precision_steam_mechanism",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/metallic/gear.png", "#e69a38")),
        ("lv_muffler_hatch", "LV 消声仓", "component", False, "gtceu:lv_muffler_hatch",
         ("gt_item", "assets/gtceu/textures/block/overlay/machine/overlay_muffler.png")),
        ("basic_control_circuit", "基础控制电路 (ULV)", "circuit", False, "kubejs:basic_control_circuit",
         ("gt_item", "assets/gtceu/textures/item/microchip_processor.png")),
        ("advanced_control_circuit", "高级控制电路 (LV)", "circuit", False, "kubejs:advanced_control_circuit",
         ("gt_item", "assets/gtceu/textures/item/basic_integrated_circuit.png")),

        # Stage 1: LV Era (lv.snbt)
        ("tin_alloy_ingot", "锡铁合金锭", "ingot", False, "gtceu:tin_alloy_ingot", ("mat", "ingot", "gtceu:tin_alloy")),
        ("f_tin_alloy", "液态锡铁合金 (mB)", "fluid", True, "f:gtceu:tin_alloy", ("proc", "fluid", mcol("gtceu:tin_alloy", "#94a6b8"))),
        ("bronze_foil", "青铜箔", "part", False, "gtceu:bronze_foil", ("mat", "foil", "gtceu:bronze")),
        ("annealed_copper_ingot", "退火铜锭", "ingot", False, "gtceu:annealed_copper_ingot", ("mat", "ingot", "gtceu:annealed_copper")),
        ("magnetic_steel_rod", "磁化钢杆", "part", False, "gtceu:magnetic_steel_rod", ("mat", "rod", "gtceu:magnetic_steel")),
        ("lv_voltage_coil", "LV 电压线圈", "component", False, "gtceu:lv_voltage_coil",
         ("gt_item", "assets/gtceu/textures/item/lv_voltage_coil.png")),
        ("lv_2a_energy_hatch", "LV 2A 电网能源仓", "component", False, "gtmadvancedhatch:lv_2a_net_energy_input_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/lv/side.png", "#ffdf66")),
        ("silver_ingot", "银锭", "ingot", False, "gtceu:silver_ingot", ("mat", "ingot", "gtceu:silver")),
        ("silver_wire", "1x 银导线", "wire", False, "gtceu:silver_single_wire", ("proc", "wire", mcol("gtceu:silver", "#e4eef8"))),
        ("f_glass", "液态玻璃 (mB)", "fluid", True, "f:gtceu:glass", ("proc", "fluid", "#d8f0ff")),
        ("gallium_arsenide_dust", "砷化镓粉", "dust", False, "gtceu:gallium_arsenide_dust", ("mat", "dust", "gtceu:gallium_arsenide")),
        ("diode", "二极管", "circuit", False, "gtceu:diode", ("gt_item", "assets/gtceu/textures/item/diode.png")),
        ("phenolic_board", "酚醛电路基板", "circuit", False, "gtceu:phenolic_circuit_board",
         ("gt_item", "assets/gtceu/textures/item/phenolic_circuit_board.png")),
        ("phenolic_printed_board", "酚醛印刷电路板", "circuit", False, "gtceu:phenolic_printed_circuit_board",
         ("gt_item", "assets/gtceu/textures/item/phenolic_printed_circuit_board.png")),
        ("elite_control_circuit", "精英控制电路 (MV)", "circuit", False, "kubejs:elite_control_circuit",
         ("gt_item", "assets/gtceu/textures/item/integrated_circuit.png")),
        ("aluminium_plate", "铝板", "part", False, "gtceu:aluminium_plate", ("mat", "plate", "gtceu:aluminium")),
        ("manganese_phosphide_ingot", "磷化锰超导锭", "ingot", False, "gtceu:manganese_phosphide_ingot",
         ("mat", "ingot", "gtceu:manganese_phosphide")),
        ("lv_field_generator", "LV 力场发生器", "component", False, "gtceu:lv_field_generator",
         ("gt_item", "assets/gtceu/textures/item/lv_field_generator.png")),
    ]

    # =========================================================================
    # 2. AUTHENTIC GTL10 STAGE 0 & STAGE 1 MACHINES & MULTIBLOCKS
    # =========================================================================
    # (id, name, group, kind, recipeType, maxTier, defaultRecipe, gate, cost, desc, tex_spec, gen_or_extra)
    buildings: List[Tuple] = [
        # --- Stage 0: ULV Large Steam Multiblocks (77F8039ACE718C6C.snbt) ---
        ("bronze_large_boiler", "大型青铜锅炉 (ULV多方块)", "power", "boiler", "", 0, "", "steam",
         {"bronze_plate": 16, "firebrick": 12, "bronze_pipe": 6},
         "GTL 蒸汽时代主力多方块锅炉 · 消耗煤炭 + 水稳定产出 960 mB/s 蒸汽（普通锅炉的 4 倍）！",
         ("mach", firebox_bronze, "assets/gtceu/textures/block/multiblock/generator/large_bronze_boiler/overlay_front.png", None, (255, 145, 55)),
         {"boiler_steam": 960}),

        ("primitive_void_ore", "原始虚空采矿机 (ULV多方块)", "ulv", "machine", "primitive_void_ore", 0, "pvo_base_ores", "steam",
         {"bronze_plate": 12, "iron_gear": 4, "bronze_pipe": 4},
         "GTL10 特色前期多方块 · 通入蒸汽直接从虚空采集基础矿石、石英砂、粘性树脂与银矿！",
         ("mach", bronze_casing, "assets/gtceu/textures/block/multiblock/bedrock_ore_miner/overlay_front.png", None, (125, 225, 120)),
         None),

        ("steam_pressor", "蒸汽压机 (ULV多方块)", "ulv", "machine", "steam_compressor", 1, "sc_precision_mech", "steam",
         {"bronze_plate": 12, "bronze_gear": 4, "wrought_iron_plate": 4},
         "GTL 蒸汽压缩多方块 · 2× 超频执行全部蒸汽压缩与精密蒸汽构件加工。",
         ("mach", bronze_casing, "assets/gtceu/textures/block/multiblock/gcym/large_material_press/overlay_front.png", None, (240, 175, 75)),
         None),

        ("steam_piston_hammer", "蒸汽活塞锻锤 (ULV多方块)", "ulv", "machine", "steam_forge_hammer", 1, "sfh_iron", "steam",
         {"bronze_plate": 12, "iron_ingot": 12, "bronze_gear": 4},
         "GTL 蒸汽锻压多方块 · 2× 超频锻压铁板/青铜板/锻铁板/钢板。",
         ("mach", bronze_casing, "assets/gtceu/textures/block/machines/forge_hammer/overlay_front.png", (255, 220, 175), (245, 165, 65)),
         None),

        ("steam_foundry", "蒸汽熔铸厂 (ULV多方块)", "ulv", "machine", "steam_alloy_smelter", 1, "sa_tin_alloy", "steam",
         {"bronze_plate": 12, "firebrick": 12, "bronze_gear": 4},
         "GTL 蒸汽合金多方块 · 2× 超频执行青铜/锡铁合金/红色合金/硫化橡胶冶炼。",
         ("mach", bronze_casing, "assets/gtceu/textures/block/multiblock/steam_oven/overlay_front.png", None, (255, 130, 60)),
         None),

        ("large_steam_centrifuge", "大型蒸汽离心机 (ULV多方块)", "ulv", "machine", "steam_centrifuge", 0, "lsc_glue", "steam",
         {"bronze_plate": 12, "precision_steam_mechanism": 2, "lv_muffler_hatch": 1},
         "GTL10 蒸汽时代核心多方块 · 需精密蒸汽构件与消声仓，可离心粘性树脂直出胶水 (f_glue) 与生橡胶！",
         ("mach", bronze_casing, "assets/gtceu/textures/block/multiblock/gcym/large_centrifuge/overlay_front.png", None, (245, 200, 80)),
         None),

        ("large_steam_circuit_assembler", "大型蒸汽电路组装机 (ULV多方块)", "ulv", "machine", "steam_circuit_assembler", 0, "lsca_basic_ctrl", "steam",
         {"bronze_plate": 12, "precision_steam_mechanism": 2, "red_alloy_ingot": 4},
         "GTL10 特色蒸汽多方块 · 用胶水 + 钢板/红石量产基础控制电路 (ULV) 与高级控制电路 (LV)！",
         ("mach", bronze_casing, "assets/gtceu/textures/block/multiblock/gcym/large_circuit_assembler/overlay_front.png", None, (110, 230, 150)),
         None),

        # --- Stage 1: LV Era Machines & Multiblocks (lv.snbt) ---
        ("gt_lv_arc_furnace", "LV 电弧炉", "lv", "machine", "arc_furnace", 1, "arc_annealed_copper", "lv_electric",
         {"lv_hull": 1, "tin_cable": 4, "steel_plate": 4, "lv_circuit": 2},
         "消耗氧气将铜锭电弧退火为退火铜锭，或将铁锭高速转化为锻铁锭！",
         ("mach", lv_casing, "assets/gtceu/textures/block/machines/arc_furnace/overlay_front.png", None, (95, 195, 255)),
         None),

        ("gt_lv_mixer", "LV 搅拌机", "lv", "machine", "mixer", 1, "mix_gaas", "lv_electric",
         {"lv_hull": 1, "lv_motor": 1, "tin_rotor": 1, "glass_tube": 2},
         "混合砷化镓粉、白铜粉、锡铁合金等关键 LV 电子与超导原料。",
         ("mach", lv_casing, "assets/gtceu/textures/block/machines/mixer/overlay_front.png", None, (95, 195, 255)),
         None),

        ("gt_lv_circuit_assembler", "LV 电路组装机", "lv", "machine", "circuit_assembler", 1, "ca_mv_circuit", "lv_electric",
         {"lv_hull": 1, "lv_robot_arm": 1, "lv_emitter": 1, "lv_conveyor": 1},
         "专精电路板量产 · 组装基础/高级/精英控制电路、基础电子电路与 MV 良好电子电路！",
         ("mach", lv_casing, "assets/gtceu/textures/block/machines/circuit_assembler/overlay_front.png", None, (105, 235, 175)),
         None),

        ("gt_lv_lightning_processor", "LV 闪电处理器 (128 EU/t)", "power", "generator", "", 2, "", "lv_electric",
         {"lv_hull": 1, "lv_emitter": 1, "lv_sensor": 1, "lv_voltage_coil": 2},
         "GTL10 LV 特色雷电能源机 · 消耗少许红石粉激发高压放电，稳定输出 128 EU/t (4A LV)！",
         ("mach", lv_casing, "assets/gtceu/textures/block/machines/world_accelerator/overlay_front.png", (180, 230, 255), (120, 240, 255)),
         {"eu_per_tick": 128, "tier": 2, "fuel": {"redstone": 1}}),

        ("gt_slaughterhouse", "屠宰场 (LV多方块)", "multiblock", "machine", "slaughterhouse", 1, "sh_bio_resin", "lv_ebf",
         {"lv_hull": 2, "lv_field_generator": 1, "steel_plate": 8, "lv_circuit": 2},
         "GTL10 标志性 LV 多方块（需 LV 力场发生器）· 消耗 LV 电力稳定产出粘性树脂、胶水与煤炭！",
         ("mach", steel_casing, "assets/gtceu/textures/block/multiblock/steam_grinder/overlay_front.png", (255, 190, 190), (255, 95, 95)),
         None),
    ]

    # =========================================================================
    # 3. AUTHENTIC GTL10 STAGE 0 & STAGE 1 RECIPES
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut=0, ticks=60, steam=0, circuit=None, blast=None, chance=None, gate="steam", src="GTL10"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier,
            "gate": gate, "input": inp, "output": out,
            "eut": float(eut), "steam": steam, "ticks": ticks,
            "seconds": max(0.8, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": blast,
            "chance": chance or [], "source": src,
        })

    # Stage 0: ULV Steam Multiblock Recipes (exact GTL10 progression!)
    rec("sc_precision_mech", "蒸汽压缩 · 精密蒸汽构件", "steam_compressor", 0,
        {"bronze_plate": 4, "bronze_gear": 2, "iron_rod": 2}, {"precision_steam_mechanism": 2},
        steam=160, ticks=60, gate="steam", src="GTL10 ULV")
    rec("sc_rubber_plate", "蒸汽压缩 · 橡胶锭→橡胶板", "steam_compressor", 0,
        {"rubber_bar": 2}, {"rubber_plate": 1},
        steam=100, ticks=40, gate="steam", src="GTL10 ULV")
    rec("sc_tin_cable_ulv", "蒸汽包胶 · 锡锭+橡胶板→1x 锡线缆", "steam_compressor", 0,
        {"tin_ingot": 1, "rubber_plate": 1}, {"tin_cable": 2},
        steam=120, ticks=50, gate="steam", src="GTL10 ULV")
    rec("sc_lv_hull_ulv", "蒸汽组装 · 首批 LV 机器方块", "steam_compressor", 0,
        {"steel_plate": 8, "tin_cable": 2, "wrought_iron_plate": 2}, {"lv_hull": 1},
        steam=200, ticks=80, gate="ulv_steel", src="GTL10 ULV")
    rec("sc_lv_muffler", "蒸汽组装 · LV 消声仓", "steam_compressor", 0,
        {"lv_hull": 1, "bronze_pipe": 2}, {"lv_muffler_hatch": 1},
        steam=140, ticks=50, gate="ulv_steel", src="GTL10 ULV")

    rec("sa_tin_alloy", "蒸汽合金 · 锡铁合金锭 (1Sn+1Fe)", "steam_alloy_smelter", 0,
        {"tin_ingot": 1, "iron_ingot": 1}, {"tin_alloy_ingot": 2},
        steam=140, ticks=60, gate="steam", src="GTCEu")

    # Primitive Void Ore Miner (ULV Steam)
    rec("pvo_base_ores", "原始虚空采矿 · 铁/铜/锡/煤矿", "primitive_void_ore", 0,
        {"f_water": 200}, {"iron_ore": 4, "copper_ore": 4, "tin_ore": 2, "coal": 4},
        steam=240, ticks=80, gate="steam", src="GTL10 PrimitiveVoidOre")
    rec("pvo_bio_rare", "原始虚空采矿 · 树脂/红石/石英砂/黏土", "primitive_void_ore", 0,
        {"f_water": 200}, {"sticky_resin": 4, "redstone": 6, "quartz_sand": 4, "clay": 4},
        steam=240, ticks=80, gate="steam", src="GTL10 PrimitiveVoidOre")
    rec("pvo_silver_nickel", "原始虚空采矿 · 镍/锌/岩盐/银锭", "primitive_void_ore", 0,
        {"f_water": 200}, {"nickel_ore": 2, "zinc_ore": 2, "salt_ore": 2, "silver_ingot": 2},
        steam=260, ticks=90, gate="steam", src="GTL10 PrimitiveVoidOre")

    # Large Steam Centrifuge (ULV Glue!)
    rec("lsc_glue", "大型蒸汽离心 · 粘性树脂→生胶+200mB 胶水", "steam_centrifuge", 0,
        {"sticky_resin": 2}, {"raw_rubber_dust": 6, "f_glue": 200},
        steam=160, ticks=60, gate="steam", src="GTL10 ULV")
    rec("lsc_clay_dust", "大型蒸汽离心 · 黏土粉提纯", "steam_centrifuge", 0,
        {"clay": 4}, {"clay_dust": 4, "quartz_sand": 2},
        steam=120, ticks=50, gate="steam", src="GTL10 ULV")

    # Large Steam Circuit Assembler (Exact GTL10 KubeJS control circuits!)
    rec("lsca_basic_ctrl", "蒸汽电路组装 · 基础控制电路 (ULV)", "steam_circuit_assembler", 0,
        {"steel_plate": 1, "redstone": 1, "f_glue": 20}, {"basic_control_circuit": 2},
        steam=120, ticks=40, gate="ulv_steel", src="GTL10 KubeJS")
    rec("lsca_adv_ctrl", "蒸汽电路组装 · 高级控制电路 (LV)", "steam_circuit_assembler", 0,
        {"basic_control_circuit": 1, "iron_plate": 1, "red_alloy_ingot": 1, "f_glue": 20}, {"advanced_control_circuit": 2},
        steam=160, ticks=50, gate="ulv_steel", src="GTL10 KubeJS")

    # Stage 1: LV Era Authentic GTL10 Recipes (lv.snbt!)
    rec("arc_annealed_copper", "电弧炉 · 铜锭+氧→退火铜锭", "arc_furnace", 1,
        {"copper_ingot": 1, "f_oxygen": 63}, {"annealed_copper_ingot": 1},
        eut=30, ticks=40, gate="lv_electric", src="GTCEu ArcFurnace")
    rec("arc_wrought_iron", "电弧炉 · 铁锭+氧→锻铁锭 (高速)", "arc_furnace", 1,
        {"iron_ingot": 1, "f_oxygen": 56}, {"wrought_iron_ingot": 1},
        eut=30, ticks=30, gate="lv_electric", src="GTCEu ArcFurnace")

    rec("pol_steel", "磁化机 · 钢杆→磁化钢杆", "polarizer", 1,
        {"steel_rod": 1}, {"magnetic_steel_rod": 1},
        eut=16, ticks=40, gate="lv_electric", src="GTCEu")

    rec("bd_bronze_foil", "卷板机 · 青铜板→4× 青铜箔", "bender", 1,
        {"bronze_plate": 1}, {"bronze_foil": 4},
        eut=24, ticks=40, circuit=1, gate="lv_electric", src="GTCEu")
    rec("bd_aluminium_plate", "卷板机 · 铝锭→铝板 (1:1)", "bender", 1,
        {"aluminium_ingot": 1}, {"aluminium_plate": 1},
        eut=24, ticks=40, circuit=1, gate="lv_ebf", src="GTCEu")

    rec("wm_silver", "线材轧机 · 1x 银导线 (1:2)", "wiremill", 1,
        {"silver_ingot": 1}, {"silver_wire": 2},
        eut=7, ticks=40, circuit=1, gate="lv_electric", src="GTCEu")

    rec("as_tin_alloy", "合金炉 · 锡铁合金锭 (1Sn+1Fe)", "alloy_smelter", 1,
        {"tin_ingot": 1, "iron_ingot": 1}, {"tin_alloy_ingot": 2},
        eut=16, ticks=40, gate="lv_electric", src="GTCEu")
    rec("ex_tin_alloy", "提取机 · 锡铁合金→144mB 液态锡铁合金", "extractor", 1,
        {"tin_alloy_ingot": 1}, {"f_tin_alloy": 144},
        eut=30, ticks=40, gate="lv_electric", src="GTL10 LV")
    rec("ex_glass", "提取机 · 玻璃粉→144mB 液态玻璃", "extractor", 1,
        {"glass_dust": 1}, {"f_glass": 144},
        eut=30, ticks=40, gate="lv_electric", src="GTL10 LV")

    rec("mix_gaas", "搅拌机 · 砷化镓粉 (红石+锌+石英砂)", "mixer", 1,
        {"redstone": 2, "zinc_dust": 1, "quartz_sand": 1}, {"gallium_arsenide_dust": 2},
        eut=16, ticks=50, gate="lv_electric", src="GTL10 LV")
    rec("mix_silver_refine", "搅拌机 · 铅+铜矿→银锭精炼", "mixer", 1,
        {"lead_dust": 2, "copper_dust": 2}, {"silver_ingot": 2},
        eut=16, ticks=50, gate="lv_electric", src="GTL10 LV")

    rec("asm_lv_voltage_coil", "组装机 · LV 电压线圈", "assembler", 1,
        {"magnetic_steel_rod": 1, "copper_fine_wire": 16}, {"lv_voltage_coil": 1},
        eut=30, ticks=60, gate="lv_electric", src="GTCEu")
    rec("asm_lv_2a_hatch", "组装机 · LV 2A 电网能源仓", "assembler", 1,
        {"lv_hull": 1, "lv_voltage_coil": 2, "advanced_control_circuit": 1, "tin_cable": 2}, {"lv_2a_energy_hatch": 1},
        eut=30, ticks=60, gate="lv_electric", src="GTL10 LV")
    rec("asm_phenolic_board", "组装机 · 酚醛电路基板", "assembler", 1,
        {"wood_dust": 2, "f_glue": 100}, {"phenolic_board": 2},
        eut=16, ticks=50, gate="lv_electric", src="GTCEu")
    rec("asm_phenolic_printed", "组装机 · 酚醛印刷电路板", "assembler", 1,
        {"phenolic_board": 1, "silver_wire": 4, "f_sulfuric_acid": 100}, {"phenolic_printed_board": 1},
        eut=16, ticks=60, gate="lv_chem", src="GTCEu")
    rec("asm_diode", "组装机 · 二极管 (退火铜+砷化镓+液态玻璃)", "assembler", 1,
        {"annealed_copper_ingot": 1, "gallium_arsenide_dust": 1, "f_glass": 144}, {"diode": 4},
        eut=30, ticks=60, gate="lv_electric", src="GTCEu")
    rec("asm_lv_field_gen", "组装机 · LV 力场发生器", "assembler", 1,
        {"manganese_phosphide_ingot": 4, "lv_emitter": 2, "lv_circuit": 2, "glass_tube": 2}, {"lv_field_generator": 1},
        eut=30, ticks=80, gate="lv_ebf", src="GTCEu")

    # EBF LV Superconductor (manganese_phosphide)
    rec("ebf_mn_phosphide", "电力高炉 (1200K) · 磷化锰超导锭", "electric_blast_furnace", 1,
        {"iron_dust": 2, "redstone": 2, "coal_dust": 1}, {"manganese_phosphide_ingot": 2},
        eut=120, ticks=80, blast=1200, gate="lv_ebf", src="GTL10 LV")

    # LV Circuit Assembler recipes (Real GTL10 KubeJS + GTCEu)
    rec("ca_basic_ctrl", "电路组装机 · 基础控制电路 (ULV)", "circuit_assembler", 1,
        {"steel_plate": 1, "redstone": 1, "f_glue": 20}, {"basic_control_circuit": 2},
        eut=7, ticks=30, gate="lv_electric", src="GTL10 KubeJS")
    rec("ca_adv_ctrl", "电路组装机 · 高级控制电路 (LV)", "circuit_assembler", 1,
        {"basic_control_circuit": 1, "iron_plate": 1, "red_alloy_ingot": 1, "f_glue": 20}, {"advanced_control_circuit": 2},
        eut=16, ticks=30, gate="lv_electric", src="GTL10 KubeJS")
    rec("ca_lv_circuit", "电路组装机 · LV 基础电子电路 (高速)", "circuit_assembler", 1,
        {"resin_board": 1, "resistor": 2, "vacuum_tube": 2, "red_alloy_wire": 2, "f_soldering": 72}, {"lv_circuit": 2},
        eut=16, ticks=50, gate="lv_electric", src="GTCEu")
    rec("ca_mv_circuit", "电路组装机 · MV 良好电子电路 (酚醛+二极管)", "circuit_assembler", 1,
        {"phenolic_printed_board": 1, "lv_circuit": 2, "diode": 2, "copper_wire": 2, "f_soldering": 72}, {"mv_circuit": 2},
        eut=30, ticks=60, gate="lv_chem", src="GTL10 LV")
    rec("ca_elite_ctrl", "电路组装机 · 精英控制电路 (MV)", "circuit_assembler", 1,
        {"advanced_control_circuit": 2, "wrought_iron_plate": 1, "mv_circuit": 1, "f_glue": 20}, {"elite_control_circuit": 2},
        eut=30, ticks=50, gate="lv_chem", src="GTL10 KubeJS")

    # GTL10 LV Chemical Reactor Polyethylene early unlock (lv.snbt quest #41!)
    rec("cr_pe_lv", "反应釜 · 乙烯聚合→液态聚乙烯 (LV)", "chemical_reactor", 1,
        {"f_ethylene": 144, "f_oxygen": 100}, {"f_polyethylene": 144},
        eut=30, ticks=60, gate="lv_chem", src="GTL10 LV")

    # Slaughterhouse Multiblock (lv.snbt quest #40!)
    rec("sh_bio_resin", "屠宰场 · 生物质/粘性树脂/胶水产线", "slaughterhouse", 1,
        {"f_water": 200}, {"sticky_resin": 6, "coal": 4, "f_glue": 200},
        eut=30, ticks=60, gate="lv_ebf", src="GTL10 Slaughterhouse")

    # =========================================================================
    # 4. AUTHENTIC GTL10 FTB QUEST CHAPTERS (Stage-by-Stage Progression!)
    # =========================================================================
    chapters: List[Dict[str, Any]] = [
        {
            "id": "ch0_ulv",
            "index": 0,
            "tier": 0,
            "title": "第 0 章 · 青铜启蒙与蒸汽时代 ULV",
            "sourceFile": "77F8039ACE718C6C.snbt",
            "status": "complete",
            "desc": "先从原始冶炼出发：用基础熔炉炼出铜锭、锡锭并合成首批青铜锭；随后解锁蒸汽科技、搭建取水泵与燃煤锅炉，正式迈入 GTL 青铜蒸汽多方块时代！",
            "quests": [
                {"id": "q0_smelt_basics", "title": "阶段 1 · 原始冶炼（铜锭与锡锭）", "desc": "建造 1 台基础熔炉，连接铜矿脉、锡矿脉与煤矿脉，为炼制青铜备齐 12 铜锭与 4 锡锭。",
                 "targets": [{"kind": "building", "id": "stone_furnace", "count": 1}, {"kind": "item", "id": "copper_ingot", "count": 12}, {"kind": "item", "id": "tin_ingot", "count": 4}],
                 "reward": {"iron_ingot": 12, "coal": 24}},
                {"id": "q0_bronze", "title": "阶段 2 · 首要目标：首批青铜锭", "desc": "在基础熔炉中切换【土法熔炼青铜锭】配方（3 铜锭 + 1 锡锭 + 煤炭），炼出 8 块青铜锭。这是解锁蒸汽科技的敲门砖！",
                 "targets": [{"kind": "item", "id": "bronze_ingot", "count": 8}], "reward": {"bronze_ingot": 8, "bronze_plate": 12, "bronze_pipe": 6, "coal": 16}},
                {"id": "q0_boiler", "title": "阶段 3 · 迈入蒸汽时代：取水泵与燃煤锅炉", "desc": "在科技树 (T) 消耗青铜锭解锁【蒸汽动力与青铜机器】后，部署取水泵与青铜燃煤锅炉并接通水源与煤炭，产出 240 mB/s 蒸汽！",
                 "targets": [{"kind": "building", "id": "water_pump", "count": 1}, {"kind": "building", "id": "coal_boiler", "count": 1}], "reward": {"bronze_pipe": 6, "bronze_plate": 8, "firebrick": 8}},
                {"id": "q0_large_boiler", "title": "大型青铜锅炉 (多方块)", "desc": "整合包蒸汽主力：4 倍产汽量（960 mB/s），轻松带起整片蒸汽多方块集群。",
                 "targets": [{"kind": "building", "id": "bronze_large_boiler", "count": 1}], "reward": {"coal": 48, "firebrick": 12}},
                {"id": "q0_void_ore", "title": "原始虚空采矿机", "desc": "GTL10 特色前期多方块：通入蒸汽与水即可源源不断虚空产出基础矿石、树脂与银锭。",
                 "targets": [{"kind": "building", "id": "primitive_void_ore", "count": 1}], "reward": {"sticky_resin": 16, "iron_ore": 16}},
                {"id": "q0_steam_multis", "title": "蒸汽多方块三件套 (压机/锻锤/熔铸厂)", "desc": "升级建造蒸汽压机、蒸汽活塞锻锤或蒸汽熔铸厂，享受 2× 批量蒸汽加工。",
                 "targets": [{"kind": "building", "id": "steam_pressor", "count": 1}], "reward": {"bronze_plate": 12, "wrought_iron_plate": 8}},
                {"id": "q0_rubber_plate", "title": "你的第一片橡胶板", "desc": "提取粘性树脂→硫化橡胶锭→用蒸汽压缩机/压机压出橡胶板。",
                 "targets": [{"kind": "item", "id": "rubber_plate", "count": 4}], "reward": {"raw_rubber_dust": 12, "sulfur_dust": 4}},
                {"id": "q0_tin_cable", "title": "1x 锡线缆", "desc": "用橡胶板包裹锡导线制成首批 1x 锡线缆，为 LV 机器方块做准备。",
                 "targets": [{"kind": "item", "id": "tin_cable", "count": 4}], "reward": {"tin_ingot": 12, "copper_ingot": 12}},
                {"id": "q0_steel", "title": "你的第一块钢锭", "desc": "建造土高炉冶炼锻铁与钢锭，跨过蒸汽时代最重要的金属门槛。",
                 "targets": [{"kind": "item", "id": "steel_ingot", "count": 8}], "reward": {"steel_ingot": 8, "steel_plate": 6}},
                {"id": "q0_lv_hull", "title": "LV 机器方块与消声仓", "desc": "压制首批 LV 机器方块并组装 LV 消声仓（大型蒸汽离心机必需件）。",
                 "targets": [{"kind": "item", "id": "lv_hull", "count": 1}, {"kind": "item", "id": "lv_muffler_hatch", "count": 1}], "reward": {"bronze_gear": 4, "iron_rod": 8}},
                {"id": "q0_mech", "title": "精密蒸汽构件", "desc": "GTL10 核心过渡组件：用于建造大型蒸汽离心机与大型蒸汽电路组装机。",
                 "targets": [{"kind": "item", "id": "precision_steam_mechanism", "count": 2}], "reward": {"precision_steam_mechanism": 2}},
                {"id": "q0_centrifuge", "title": "大型蒸汽离心机与胶水", "desc": "建造大型蒸汽离心机，从粘性树脂离心出关键流体——胶水 (f_glue)！",
                 "targets": [{"kind": "building", "id": "large_steam_centrifuge", "count": 1}, {"kind": "item", "id": "f_glue", "count": 200}], "reward": {"sticky_resin": 16, "f_glue": 400}},
                {"id": "q0_circuit_asm", "title": "大型蒸汽电路组装机", "desc": "通入蒸汽与胶水，开启 GTL10 特色控制电路量产线。",
                 "targets": [{"kind": "building", "id": "large_steam_circuit_assembler", "count": 1}], "reward": {"red_alloy_ingot": 8, "steel_plate": 8}},
                {"id": "q0_basic_ctrl", "title": "基础控制电路 (ULV电路)", "desc": "用钢板 + 红石 + 20mB 胶水合成基础控制电路。",
                 "targets": [{"kind": "item", "id": "basic_control_circuit", "count": 4}], "reward": {"basic_control_circuit": 4}},
                {"id": "q0_adv_ctrl", "title": "高级控制电路 (LV门槛)", "desc": "用基础控制电路 + 铁板 + 红色合金 + 胶水合成高级控制电路，正式踏入 LV 低压时代！",
                 "targets": [{"kind": "item", "id": "advanced_control_circuit", "count": 4}], "reward": {"ulv_hull": 2, "lv_hull": 2, "steel_ingot": 12}},
            ],
        },
        {
            "id": "ch1_lv",
            "index": 1,
            "tier": 1,
            "title": "第 1 章 · 低压时代 LV",
            "sourceFile": "lv.snbt",
            "status": "complete",
            "desc": "完整还原 GTL十周目 LV 时代任务线：LV 五件套 → 9 大单机 + 电弧炉/搅拌机/电路组装机/闪电处理器 → 退火铜 & 磁化钢杆 & LV 2A 能源仓 → 白铜导线+青铜箔+液态锡铁合金→白铜线圈 → 电力高炉 EBF → 磷化锰 & 力场发生器 & 屠宰场 → 电解铝→铝板→MV 机器方块 → 酚醛基板+银导线+砷化镓+液态玻璃→二极管→良好电子电路 & 精英控制电路！",
            "quests": [
                {"id": "q1_five_parts", "title": "LV 五件套", "desc": "制造 LV 电动机、电动活塞、电动泵、传送带模块与机械臂，解锁全套 LV 单方块。",
                 "targets": [{"kind": "item", "id": "lv_motor", "count": 2}, {"kind": "item", "id": "lv_piston", "count": 1}, {"kind": "item", "id": "lv_pump", "count": 1}],
                 "reward": {"lv_conveyor": 2, "lv_robot_arm": 2}},
                {"id": "q1_core_machs", "title": "LV 核心加工线 (轧机/卷板/车床/组装)", "desc": "部署线材轧机、卷板机与组装机，实现 1:1 压板与自动化包胶线缆。",
                 "targets": [{"kind": "building", "id": "gt_lv_wiremill", "count": 1}, {"kind": "building", "id": "gt_lv_bender", "count": 1}, {"kind": "building", "id": "gt_lv_assembler", "count": 1}],
                 "reward": {"steel_plate": 16, "copper_ingot": 16}},
                {"id": "q1_arc_pol", "title": "电弧炉退火铜 & 磁化钢杆", "desc": "在 LV 电弧炉用氧气产出退火铜锭，在磁化机制作磁化钢杆。",
                 "targets": [{"kind": "item", "id": "annealed_copper_ingot", "count": 4}, {"kind": "item", "id": "magnetic_steel_rod", "count": 2}],
                 "reward": {"copper_fine_wire": 32}},
                {"id": "q1_energy_hatch", "title": "LV 电压线圈与 LV 2A 电网能源仓", "desc": "用磁化钢杆与细铜导线制作 LV 电压线圈，并组装电力高炉所需的 LV 2A 电网能源仓。",
                 "targets": [{"kind": "item", "id": "lv_voltage_coil", "count": 2}, {"kind": "item", "id": "lv_2a_energy_hatch", "count": 1}],
                 "reward": {"invar_ingot": 12}},
                {"id": "q1_lightning", "title": "LV 闪电处理器 (128 EU/t)", "desc": "GTL10 LV 特色雷电发电机：用发射器、传感器与电压线圈造出 4A LV 高能供电！",
                 "targets": [{"kind": "building", "id": "gt_lv_lightning_processor", "count": 1}],
                 "reward": {"redstone": 64, "tin_cable": 12}},
                {"id": "q1_coil_mats", "title": "白铜线圈三原料 (导线/青铜箔/液态锡铁)", "desc": "轧制 2x 白铜导线、卷压青铜箔、并在提取机熔融液态锡铁合金 (f_tin_alloy)。",
                 "targets": [{"kind": "item", "id": "cupronickel_wire2", "count": 8}, {"kind": "item", "id": "bronze_foil", "count": 8}, {"kind": "item", "id": "f_tin_alloy", "count": 144}],
                 "reward": {"cupronickel_ingot": 8, "tin_alloy_ingot": 8}},
                {"id": "q1_cupronickel_coil", "title": "白铜线圈方块 (1800K)", "desc": "在组装机合成首批白铜线圈方块，准备装配电力高炉！",
                 "targets": [{"kind": "item", "id": "cupronickel_coil", "count": 4}],
                 "reward": {"lv_casing": 6, "lv_hull": 2}},
                {"id": "q1_ebf", "title": "电力高炉 (EBF)", "desc": "放置并装配 9 格白铜线圈电力高炉，解锁 1800K 工业高温冶金！",
                 "targets": [{"kind": "building", "id": "gt_lv_ebf", "count": 1}],
                 "reward": {"clay_dust": 26, "f_oxygen": 2000}},
                {"id": "q1_slaughter", "title": "磷化锰、LV 力场发生器与屠宰场", "desc": "高炉炼制磷化锰超导锭→组装 LV 力场发生器→建造 GTL10 特色多方块屠宰场！",
                 "targets": [{"kind": "item", "id": "lv_field_generator", "count": 1}, {"kind": "building", "id": "gt_slaughterhouse", "count": 1}],
                 "reward": {"sticky_resin": 32, "f_glue": 1000}},
                {"id": "q1_aluminium", "title": "电解黏土→铝粉→铝锭→铝板", "desc": "用电解机分解黏土粉得铝粉，经 1700K 电力高炉熔炼为铝锭并卷压铝板！",
                 "targets": [{"kind": "item", "id": "aluminium_ingot", "count": 8}, {"kind": "item", "id": "aluminium_plate", "count": 8}],
                 "reward": {"aluminium_ingot": 8, "silicon_dust": 8}},
                {"id": "q1_mv_hull", "title": "MV 机器方块", "desc": "用 8 块铝板 + 2 根 1x 铜线缆组装 MV 机器方块，打开中压时代大门！",
                 "targets": [{"kind": "item", "id": "mv_hull", "count": 2}],
                 "reward": {"mv_hull": 2, "copper_cable": 8}},
                {"id": "q1_diode", "title": "酚醛印刷电路板与二极管", "desc": "混合砷化镓粉 + 提取液态玻璃合成二极管，配合银导线压制酚醛印刷电路板。",
                 "targets": [{"kind": "item", "id": "phenolic_printed_board", "count": 2}, {"kind": "item", "id": "diode", "count": 4}],
                 "reward": {"silver_ingot": 8, "f_soldering": 576}},
                {"id": "q1_mv_circuit", "title": "良好电子电路 & 精英控制电路 (MV门槛)", "desc": "在电路组装机合成良好电子电路 (MV) 与精英控制电路，正式完成第 1 章 LV 时代！",
                 "targets": [{"kind": "item", "id": "mv_circuit", "count": 2}, {"kind": "item", "id": "elite_control_circuit", "count": 2}],
                 "reward": {"mv_circuit": 4, "f_crude_oil": 4000}},
            ],
        },
        {
            "id": "ch2_mv",
            "index": 2,
            "tier": 2,
            "title": "第 2 章 · 中压时代 MV",
            "sourceFile": "mv.snbt",
            "status": "planned",
            "desc": "【已接入基础主线 · 下一阶段将按 mv.snbt 深度还原全部 41 项整合包任务与产线】当前可在科技树正常推进至 MAX+16。",
            "quests": [
                {"id": "q2_mv_preview", "title": "石化裂解与坎塔尔线圈 (2700K)", "desc": "搭建石化工厂产聚乙烯，高炉冶炼坎塔尔合金并升级 2700K 线圈。",
                 "targets": [{"kind": "item", "id": "kanthal_coil", "count": 2}], "reward": {"aluminium_ingot": 16}},
            ],
        },
    ]

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapters": chapters,
    }
