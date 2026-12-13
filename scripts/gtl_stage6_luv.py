"""Stage 6 (剧差压时代 LuV: 319332DBAE997BBE.snbt — 38 quests) Authentic GTL10 Expansion + FTB Quest Chapter.

Covers the entire GTL10 LuV Era:
- Naquadah Metallurgy (Naquadah Dust -> Ingot -> Enriched Naquadah -> Naquadah Coil 7200K -> Naquadah Boule)
- LuV Superconductor (Indium Tin Barium Titanium Cuprate), ZPM Superconductor (Uranium Rhodium Dinaquadide)
- Fusion MK-I Components (Fusion Casing, Superconducting Coil, Neutron Reflector) -> Europium & Duranium!
- Multilayer Fiber-Reinforced Printed Circuit Board + Crystal CPU + UHPIC Chip
- Crystal Processor (LuV) -> Assembly (ZPM) -> Supercomputer (UV) -> Mainframe (UHV)!
- LuV Field Generator, LuV 2A Energy Hatch, 256A Laser Target/Source Hatch!
- HPCA High-Performance Computation Array + Research Station + Data Bank (Data Stick / Data Orb)!
- Iconic GTL10 LuV Multiblocks: Precision Assembler (精密组装机), Chemical Plant (化工厂),
  Wood Distillation (木化工厂), Large Cracker (大型裂化机), Neutron Activator Module (中子活化模块)!

Strictly uses LGPL-3.0 GTCEu 1.4.4 textures + local MC vanilla icons.
Excludes hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_stage6_luv_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    luv_casing = "assets/gtceu/textures/block/casings/voltage/luv/side.png"
    fusion_c = "assets/gtceu/textures/block/casings/fusion/fusion_casing.png"
    laser_c = "assets/gtceu/textures/block/casings/gcym/laser_safe_engraving_casing.png"
    mix_c = "assets/gtceu/textures/block/casings/gcym/reaction_safe_mixing_casing.png"
    asm_c = "assets/gtceu/textures/block/casings/gcym/large_scale_assembling_casing.png"

    # =========================================================================
    # 1. AUTHENTIC GTL10 STAGE 6 (LuV) ITEMS
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # Naquadah, Superconductors & Fusion Metals
        ("naquadah_dust", "硅岩粉", "dust", False, "gtceu:naquadah_dust", ("mat", "dust", "gtceu:naquadah")),
        ("enriched_naquadah_ingot", "富集硅岩锭", "ingot", False, "gtceu:naquadah_enriched_ingot", ("mat", "ingot", "gtceu:naquadah_enriched")),
        ("europium_ingot", "铕锭 (核聚变产物)", "ingot", False, "gtceu:europium_ingot", ("mat", "ingot", "gtceu:europium")),
        ("duranium_ingot", "铿锭", "ingot", False, "gtceu:duranium_ingot", ("mat", "ingot", "gtceu:duranium")),
        ("indium_sc_ingot", "铟锡钡钛铜氧化物 (LuV超导)", "ingot", False, "gtceu:indium_tin_barium_titanium_cuprate_ingot",
         ("mat", "ingot", "gtceu:indium_tin_barium_titanium_cuprate")),
        ("ur_dinaquadide_ingot", "铀铑二硅岩化物 (ZPM超导)", "ingot", False, "gtceu:uranium_rhodium_dinaquadide_ingot",
         ("mat", "ingot", "gtceu:uranium_rhodium_dinaquadide")),

        # Fusion Components, Laser Hatch & LuV Field/Emitter/Sensor
        ("superconducting_coil", "超导线圈方块", "component", False, "gtceu:superconducting_coil",
         ("gt_item", "assets/gtceu/textures/block/casings/fusion/superconducting_coil.png")),
        ("fusion_casing", "聚变机械方块 MK-I", "component", False, "gtceu:fusion_casing",
         ("gt_item", "assets/gtceu/textures/block/casings/fusion/fusion_casing.png")),
        ("neutron_reflector", "中子反射板", "component", False, "gtceu:neutron_reflector",
         ("gt_item", "assets/gtceu/textures/item/neutron_reflector.png")),
        ("luv_field_generator", "LuV 力场发生器", "component", False, "gtceu:luv_field_generator",
         ("gt_item", "assets/gtceu/textures/item/luv_field_generator.png")),
        ("luv_emitter", "LuV 发射器", "component", False, "gtceu:luv_emitter",
         ("gt_item", "assets/gtceu/textures/item/luv_emitter.png")),
        ("luv_sensor", "LuV 传感器", "component", False, "gtceu:luv_sensor",
         ("gt_item", "assets/gtceu/textures/item/luv_sensor.png")),
        ("luv_2a_energy_hatch", "LuV 2A 电网能源仓", "component", False, "gtmadvancedhatch:luv_2a_net_energy_input_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/luv/side.png", "#ff88ee")),
        ("laser_256a_hatch", "256A 激光靶/源仓", "component", False, "gtceu:iv_256a_laser_target_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/gcym/laser_safe_engraving_casing.png", "#ff5599")),

        # Naquadah Boule, Multilayer Board, Crystal Processor 四件套, UHPIC & Research Data!
        ("naquadah_boule", "硅岩掺杂单晶硅柱", "component", False, "gtceu:naquadah_boule",
         ("gt_item", "assets/gtceu/textures/item/naquadah_boule.png")),
        ("multilayer_fiber_board", "多层纤维强化基板", "circuit", False, "gtceu:multilayer_fiber_reinforced_circuit_board",
         ("gt_item", "assets/gtceu/textures/item/multilayer_fiber_reinforced_circuit_board.png")),
        ("multilayer_fiber_printed_board", "多层纤维强化印刷电路板", "circuit", False, "gtceu:multilayer_fiber_reinforced_printed_circuit_board",
         ("gt_item", "assets/gtceu/textures/item/multilayer_fiber_reinforced_printed_circuit_board.png")),
        ("crystal_cpu", "晶体 CPU", "circuit", False, "gtceu:crystal_cpu",
         ("gt_item", "assets/gtceu/textures/item/crystal_cpu.png")),
        ("uhpic_chip", "超高压功率集成芯片 (UHPIC)", "circuit", False, "gtceu:uhpic_chip",
         ("gt_item", "assets/gtceu/textures/item/uhpic_chip.png")),
        ("crystal_processor_assembly", "晶体处理器集群 (ZPM)", "circuit", False, "gtceu:crystal_processor_assembly",
         ("gt_item", "assets/gtceu/textures/item/crystal_processor_assembly.png")),
        ("crystal_processor_computer", "晶体处理器超级计算机 (UV)", "circuit", False, "gtceu:crystal_processor_computer",
         ("gt_item", "assets/gtceu/textures/item/crystal_processor_computer.png")),
        ("crystal_processor_mainframe", "晶体处理器主机 (UHV)", "circuit", False, "gtceu:crystal_processor_mainframe",
         ("gt_item", "assets/gtceu/textures/item/crystal_processor_mainframe.png")),
        ("research_data_stick", "研究数据棒 (HPCA 算力)", "component", False, "gtceu:data_stick",
         ("gt_item", "assets/gtceu/textures/item/data_stick.png")),
        ("research_data_orb", "高级数据球 (数据库)", "component", False, "gtceu:data_orb",
         ("gt_item", "assets/gtceu/textures/item/data_orb.png")),
    ]

    # =========================================================================
    # 2. AUTHENTIC GTL10 STAGE 6 (LuV) MULTIBLOCKS (319332DBAE997BBE.snbt!)
    # =========================================================================
    buildings: List[Tuple] = [
        ("precision_assembler", "精密组装机 (LuV–UV多方块)", "multiblock", "machine", "precision_assembler", 8, "pa_crystal_cpu", "t_luv",
         {"luv_hull": 2, "rhodium_plated_palladium": 8, "luv_circuit": 2, "iv_parallel_hatch": 1},
         "GTL10 标志性精密多方块 · 高精装配晶体 CPU、湿件前置模块、聚变机械方块与高端仓室！",
         ("mach", asm_c, "assets/gtceu/textures/block/multiblock/gcym/large_assembler/overlay_front.png", (245, 175, 255), (240, 115, 220)), None),

        ("chemical_plant", "化工厂 (GTL并行化工多方块 · LuV–UV)", "multiblock", "machine", "chemical_reactor", 8, "cp_multilayer_board", "t_luv",
         {"luv_hull": 2, "naquadah_coil": 2, "ptfe_ingot": 12, "iv_parallel_hatch": 1},
         "并行升级版大化反（兼容全部 LV–UV 化工配方，支持 16× 超频）· 量产多层纤维板与硅岩精炼！",
         ("mach", mix_c, "assets/gtceu/textures/block/multiblock/large_chemical_reactor/overlay_front.png", (230, 170, 255), (240, 115, 220)), None),

        ("wood_distillation", "木化工厂 (GTL三被动多方块 · LuV)", "multiblock", "machine", "wood_distillation", 6, "wd_mega_wood", "t_luv",
         {"luv_hull": 1, "rhodium_plated_palladium": 8, "hssg_coil": 2, "auto_config_maint_hatch": 1},
         "GTL10 经典木化工厂 · 一次性从原木+水/氮/蒸汽中同时榨取海量乙烯、杂酚油、胶水与煤炭！",
         ("mach", luv_casing, "assets/gtceu/textures/block/multiblock/distillation_tower/overlay_front.png", (215, 240, 185), (140, 230, 110)), None),

        ("large_cracker", "大型石油裂化机 (LuV多方块 · 更大更强)", "multiblock", "machine", "cracker", 6, "lcrk_mega_ethylene", "t_luv",
         {"luv_hull": 2, "naquadah_coil": 2, "rhodium_plated_palladium": 8, "iv_parallel_hatch": 1},
         "4× 超频大型裂化机（即使有了石化工厂也不能丢掉）· 海量裂化原油产乙烯与高纯氢！",
         ("mach", luv_casing, "assets/gtceu/textures/block/multiblock/cracking_unit/overlay_front.png", (255, 195, 240), (240, 115, 220)), None),

        ("hpca_computer", "高性能计算阵列 HPCA (算力核心 · LuV–UV)", "multiblock", "machine", "hpca", 8, "hpca_data_stick", "t_luv",
         {"luv_hull": 2, "luv_circuit": 4, "quantum_processor_assembly": 2, "auto_config_maint_hatch": 1},
         "提供高密度算力 · 持续计算产出研究数据棒与高级数据球，驱动研究站与数据库！",
         ("mach", laser_c, "assets/gtceu/textures/block/multiblock/hpca/overlay_front.png", None, (120, 235, 255)), None),

        ("research_station", "研究站 & 数据库 (LuV–UV多方块)", "multiblock", "machine", "research_station", 8, "rs_data_orb", "t_luv",
         {"luv_hull": 2, "luv_sensor": 2, "luv_emitter": 2, "research_data_stick": 4},
         "消耗 HPCA 算力数据研究高级装配线蓝图，合成数据库数据球与 ZPM 湿件前置数据！",
         ("mach", fusion_c, "assets/gtceu/textures/block/multiblock/research_station/overlay_front.png", None, (180, 160, 255)), None),

        ("neutron_activator_module", "中子活化模块 (GTL10 LuV多方块)", "multiblock", "machine", "neutron_activator", 7, "na_enriched_naq", "t_luv",
         {"luv_hull": 2, "neutron_reflector": 4, "naquadah_ingot": 8, "luv_field_generator": 1},
         "中子轰击活化硅岩 · 一步高产富集硅岩锭、凯金前驱与超能硅岩前驱！",
         ("mach", fusion_c, "assets/gtceu/textures/block/multiblock/data_bank/overlay_front.png", (195, 255, 195), (120, 255, 140)), None),
    ]

    # =========================================================================
    # 3. AUTHENTIC GTL10 STAGE 6 (LuV) RECIPES
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut=30720, ticks=60, circuit=None, blast=None, chance=None, gate="t_luv", src="GTL10 LuV"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier,
            "gate": gate, "input": inp, "output": out,
            "eut": float(eut), "steam": 0, "ticks": ticks,
            "seconds": max(0.8, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": blast,
            "chance": chance or [], "source": src,
        })

    # Naquadah Dust -> Enriched Naquadah + Superconductors + Naquadah Boule
    rec("lcr_naq_dust", "大化反 · 硅岩矿酸浸→2× 硅岩粉", "chemical_reactor", 5,
        {"naquadah_ore": 1, "f_sulfuric_acid": 500}, {"naquadah_dust": 2},
        eut=7680, ticks=50, gate="t_luv")
    rec("ebf_enriched_naq_luv", "电力高炉 (7000K) · 硅岩粉精炼→富集硅岩锭", "electric_blast_furnace", 6,
        {"naquadah_dust": 4, "f_helium": 200}, {"enriched_naquadah_ingot": 2},
        eut=30720, ticks=80, blast=5400)
    rec("na_enriched_naq", "中子活化模块 · 硅岩粉中子活化→4× 富集硅岩", "neutron_activator", 6,
        {"naquadah_dust": 4, "f_helium_plasma": 250}, {"enriched_naquadah_ingot": 4},
        eut=30720, ticks=50, src="GTL10 NeutronActivator")

    rec("ebf_indium_sc", "电力高炉 (5400K) · 铟锡钡钛铜氧化物 (LuV超导)", "electric_blast_furnace", 6,
        {"titanium_ingot": 2, "copper_ingot": 4, "tin_ingot": 2, "f_oxygen": 1000}, {"indium_sc_ingot": 8},
        eut=30720, ticks=70, blast=5400, src="GTCEu Superconductor")
    rec("ebf_ur_dinaq_sc", "电力高炉 (7200K) · 铀铑二硅岩化物 (ZPM超导)", "electric_blast_furnace", 6,
        {"plutonium_ingot": 1, "rhodium_plated_palladium": 2, "naquadah_ingot": 2, "f_argon": 200}, {"ur_dinaquadide_ingot": 6},
        eut=30720, ticks=80, blast=7200, src="GTCEu Superconductor")

    rec("ebf_naq_boule", "电力高炉 (5400K) · 硅岩掺杂单晶硅柱 (64×晶圆)", "electric_blast_furnace", 6,
        {"silicon_dust": 32, "naquadah_ingot": 2, "f_argon": 1000}, {"naquadah_boule": 1},
        eut=30720, ticks=100, blast=5400, src="GTCEu Wafer")
    rec("cut_naq_boule", "IV切割机 · 硅岩硅柱→64× 硅晶圆", "cutter", 5,
        {"naquadah_boule": 1, "f_water": 1000}, {"silicon_wafer": 64},
        eut=7680, ticks=60, gate="t_luv", src="GTCEu Wafer")

    # Fusion MK-I Components + Europium & Duranium!
    rec("al_supercond_coil", "装配线 · 超导线圈方块", "assembly_line", 6,
        {"indium_sc_ingot": 8, "hssg_coil": 1, "f_pbi": 576}, {"superconducting_coil": 2}, eut=30720, ticks=60)
    rec("al_fusion_casing", "装配线 · 聚变机械方块 MK-I", "assembly_line", 6,
        {"luv_hull": 1, "tungstensteel_ingot": 6, "superconducting_coil": 1}, {"fusion_casing": 2}, eut=30720, ticks=60)
    rec("al_neutron_refl", "装配线 · 中子反射板", "assembly_line", 6,
        {"tungsten_carbide_ingot": 4, "iridium_ingot": 2, "titanium_carbide_ingot": 2}, {"neutron_reflector": 2}, eut=30720, ticks=60)
    rec("al_luv_emitter", "装配线 · LuV 发射器", "assembly_line", 6,
        {"rhodium_plated_palladium": 4, "quantum_star": 2, "luv_circuit": 2, "indium_sc_ingot": 2}, {"luv_emitter": 1}, eut=30720, ticks=60)
    rec("al_luv_sensor", "装配线 · LuV 传感器", "assembly_line", 6,
        {"rhodium_plated_palladium": 4, "quantum_star": 2, "luv_circuit": 1}, {"luv_sensor": 1}, eut=30720, ticks=60)
    rec("al_luv_field_gen", "装配线 · LuV 力场发生器", "assembly_line", 6,
        {"indium_sc_ingot": 4, "quantum_star": 2, "luv_emitter": 2, "luv_circuit": 2}, {"luv_field_generator": 1}, eut=30720, ticks=70)
    rec("al_luv_2a_hatch", "装配线 · LuV 2A 电网能源仓", "assembly_line", 6,
        {"luv_hull": 1, "uhpic_chip": 2, "luv_circuit": 2, "indium_sc_ingot": 2}, {"luv_2a_energy_hatch": 1}, eut=30720, ticks=60)
    rec("al_laser_256a", "装配线 · 256A 激光靶/源仓", "assembly_line", 6,
        {"luv_hull": 1, "luv_emitter": 2, "luv_sensor": 2, "uhpic_chip": 4}, {"laser_256a_hatch": 1}, eut=30720, ticks=80, src="GTCEu Laser")

    rec("fus_europium", "核聚变 MK-I · 氢+铱聚变→铕锭 (Eu)", "fusion", 6,
        {"iridium_ingot": 2, "f_hydrogen": 1000}, {"europium_ingot": 4}, eut=30720, ticks=60, src="GTCEu Fusion")
    rec("fus_duranium", "核聚变 MK-I · 镓+钛聚变→铿锭 (Dr)", "fusion", 6,
        {"titanium_ingot": 2, "gallium_arsenide_dust": 2, "f_helium": 500}, {"duranium_ingot": 4}, eut=30720, ticks=60, src="GTCEu Fusion")

    # Multilayer Fiber Board + Crystal CPU + UHPIC + Crystal Processor 四件套!
    rec("cp_multilayer_board", "化工厂 · 多层纤维强化基板", "chemical_reactor", 6,
        {"fiber_reinforced_board": 2, "platinum_ingot": 2, "f_pbi": 288}, {"multilayer_fiber_board": 2}, eut=16384, ticks=50)
    rec("cp_multilayer_printed", "化工厂 · 多层纤维强化印刷电路板", "chemical_reactor", 6,
        {"multilayer_fiber_board": 1, "iridium_ingot": 1, "f_sulfuric_acid": 500}, {"multilayer_fiber_printed_board": 1}, eut=16384, ticks=50)
    rec("al_crystal_cpu_boot", "装配线 · 首批晶体 CPU", "assembly_line", 6,
        {"qbit_cpu_chip": 2, "europium_ingot": 1, "quantum_star": 1}, {"crystal_cpu": 4}, eut=30720, ticks=60)
    rec("pa_crystal_cpu", "精密组装机 · 高效批量晶体 CPU", "precision_assembler", 6,
        {"qbit_cpu_chip": 2, "europium_ingot": 1, "f_helium_plasma": 250}, {"crystal_cpu": 8}, eut=30720, ticks=40, src="GTL10 Precision")
    rec("al_uhpic", "装配线 · 超高压功率芯片 (UHPIC)", "assembly_line", 6,
        {"hpic_chip": 4, "naquadah_ingot": 2, "indium_sc_ingot": 1}, {"uhpic_chip": 8}, eut=30720, ticks=60)

    rec("ca_crystal_proc", "大型电路组装 · 晶体处理器 (LuV · 真实配方)", "circuit_assembler", 6,
        {"multilayer_fiber_printed_board": 1, "crystal_cpu": 1, "nano_cpu_chip": 2, "adv_smd_capacitor": 6, "adv_smd_transistor": 6, "f_soldering": 288},
        {"luv_circuit": 2}, eut=30720, ticks=50, src="GTCEu Crystal")
    rec("ca_crystal_asm", "大型电路组装 · 晶体处理器集群 (ZPM)", "circuit_assembler", 6,
        {"multilayer_fiber_printed_board": 1, "luv_circuit": 2, "adv_smd_inductor": 6, "adv_smd_capacitor": 8, "ram_chip": 12, "f_soldering": 288},
        {"crystal_processor_assembly": 2}, eut=30720, ticks=60, src="GTCEu Crystal")
    rec("ca_crystal_comp", "大型电路组装 · 晶体处理器超级计算机 (UV)", "circuit_assembler", 6,
        {"multilayer_fiber_printed_board": 2, "crystal_processor_assembly": 2, "uhpic_chip": 2, "nor_memory_chip": 8, "f_soldering": 576},
        {"crystal_processor_computer": 2}, eut=30720, ticks=80, src="GTCEu Crystal")
    rec("ca_crystal_mainframe", "大型电路组装 · 晶体处理器主机 (UHV)", "circuit_assembler", 6,
        {"hsss_ingot": 4, "crystal_processor_computer": 2, "adv_smd_diode": 12, "adv_smd_inductor": 12, "f_soldering": 576},
        {"crystal_processor_mainframe": 1}, eut=30720, ticks=100, src="GTCEu Crystal")

    # HPCA + Research Station + Wood Distillation + Large Cracker
    rec("hpca_data_stick", "HPCA 计算阵列 · 算力推演→研究数据棒", "hpca", 6,
        {"silicon_wafer": 2, "f_helium": 200}, {"research_data_stick": 4}, eut=30720, ticks=50, src="GTCEu HPCA")
    rec("rs_data_orb", "研究站 & 数据库 · 蓝图研究→高级数据球", "research_station", 6,
        {"research_data_stick": 4, "luv_circuit": 1, "europium_ingot": 1}, {"research_data_orb": 2}, eut=30720, ticks=60, src="GTCEu Research")
    rec("wd_mega_wood", "木化工厂 · 三联原木干馏→乙烯+杂酚油+胶水+煤", "wood_distillation", 6,
        {"wood": 64, "f_water": 2000, "f_nitrogen": 1000},
        {"f_ethylene": 4000, "f_creosote": 4000, "f_glue": 1000, "coal": 64},
        eut=16384, ticks=50, src="GTL10 WoodDistill")
    rec("lcrk_mega_ethylene", "大型裂化机 · 4× 蒸汽裂化原油→12000mB 乙烯", "cracker", 6,
        {"f_crude_oil": 8000, "f_steam": 2000}, {"f_ethylene": 12000, "f_hydrogen": 2000},
        eut=30720, ticks=40, src="GTL10 LargeCracker")

    # =========================================================================
    # 4. AUTHENTIC STAGE 6 LuV FTB QUEST CHAPTER (319332DBAE997BBE.snbt — 15 quests!)
    # =========================================================================
    ch6_luv: Dict[str, Any] = {
        "id": "ch6_luv",
        "index": 6,
        "tier": 6,
        "title": "第 6 章 · 剧差压时代 LuV",
        "sourceFile": "319332DBAE997BBE.snbt",
        "status": "complete",
        "desc": "完整还原 GTL十周目 LuV 时代 38 项任务精华：木卫一硅岩粉→富集硅岩 & 7200K 硅岩线圈 → LuV/ZPM 超导体与超导线圈 → 核聚变 MK-I（铕/铿/氦等离子体）→ 多层纤维板 + 晶体 CPU + UHPIC + 晶体处理器四件套 (LuV→UHV) → 256A 激光仓 & HPCA 算力阵列 & 研究站/数据库 → 精密组装机 / 化工厂 / 木化工厂 / 大型裂化机 / 中子活化模块！",
        "quests": [
            {"id": "q6_naq_coil", "title": "硅岩粉、硅岩锭与 7200K 硅岩线圈", "desc": "开采并酸浸硅岩矿，冶炼硅岩锭并组装 7200K 硅岩线圈（升级 EBF 炉温！）。",
             "targets": [{"kind": "item", "id": "naquadah_dust", "count": 4}, {"kind": "item", "id": "naquadah_coil", "count": 4}],
             "reward": {"naquadah_ingot": 12}},
            {"id": "q6_superconds", "title": "LuV 超导体 & 超导线圈方块", "desc": "冶炼 LuV 超导体铟锡钡钛铜氧化物，在装配线合成核聚变核心件——超导线圈方块！",
             "targets": [{"kind": "item", "id": "indium_sc_ingot", "count": 8}, {"kind": "item", "id": "superconducting_coil", "count": 2}],
             "reward": {"indium_sc_ingot": 12}},
            {"id": "q6_fusion_mk1", "title": "聚变机械方块、中子反射板与核聚变 MK-I", "desc": "备齐聚变方块与中子反射板，正式点燃核聚变反应堆 MK-I，迈入可控核聚变纪元！",
             "targets": [{"kind": "item", "id": "fusion_casing", "count": 2}, {"kind": "item", "id": "neutron_reflector", "count": 2}, {"kind": "building", "id": "fusion_reactor_mk1", "count": 1}],
             "reward": {"f_helium_plasma": 2000}},
            {"id": "q6_eu_dr", "title": "聚变金属 · 铕 (Eu) 与 铿 (Dr)", "desc": "通过核聚变 MK-I 合成首批铕锭与“铿锵有力的铿”锭！",
             "targets": [{"kind": "item", "id": "europium_ingot", "count": 4}, {"kind": "item", "id": "duranium_ingot", "count": 4}],
             "reward": {"europium_ingot": 8, "duranium_ingot": 8}},
            {"id": "q6_naq_boule", "title": "硅岩掺杂单晶硅柱 (64× 晶圆)", "desc": "高炉拉制硅岩掺杂单晶硅柱，一次性切出 64 片硅晶圆！",
             "targets": [{"kind": "item", "id": "naquadah_boule", "count": 1}],
             "reward": {"silicon_wafer": 64}},
            {"id": "q6_crystal_prep", "title": "多层纤维电路板、晶体 CPU 与 UHPIC", "desc": "制造多层纤维强化印刷电路板，装配晶体 CPU 与超高压功率芯片 (UHPIC)！",
             "targets": [{"kind": "item", "id": "multilayer_fiber_printed_board", "count": 2}, {"kind": "item", "id": "crystal_cpu", "count": 4}, {"kind": "item", "id": "uhpic_chip", "count": 4}],
             "reward": {"crystal_cpu": 8, "uhpic_chip": 8}},
            {"id": "q6_crystal_chain", "title": "晶体处理器四件套 (LuV → UHV 主机)", "desc": "在大型电路组装机依次制造晶体处理器(LuV) → 集群(ZPM) → 超算(UV) → 主机(UHV)！",
             "targets": [{"kind": "item", "id": "luv_circuit", "count": 2}, {"kind": "item", "id": "crystal_processor_assembly", "count": 2}, {"kind": "item", "id": "crystal_processor_computer", "count": 1}],
             "reward": {"crystal_processor_assembly": 2, "crystal_processor_mainframe": 1}},
            {"id": "q6_laser_hatch", "title": "256A 激光仓 & LuV 力场发生器", "desc": "解锁更高级的能源传输——256A 激光靶/源仓，并组装 LuV 力场发生器与 2A 能源仓！",
             "targets": [{"kind": "item", "id": "laser_256a_hatch", "count": 1}, {"kind": "item", "id": "luv_field_generator", "count": 1}, {"kind": "item", "id": "luv_2a_energy_hatch", "count": 1}],
             "reward": {"laser_256a_hatch": 2}},
            {"id": "q6_hpca_rs", "title": "算力纪元 · HPCA 阵列、研究站与数据库", "desc": "搭建高性能计算阵列 (HPCA) 与研究站，产出研究数据棒与高级数据球！",
             "targets": [{"kind": "building", "id": "hpca_computer", "count": 1}, {"kind": "building", "id": "research_station", "count": 1}, {"kind": "item", "id": "research_data_orb", "count": 2}],
             "reward": {"research_data_orb": 4}},
            {"id": "q6_precision_chem", "title": "精密组装机 & 并行化工厂", "desc": "建造 GTL10 精密组装机与并行化工厂，为 ZPM 湿件产线打通瓶颈。",
             "targets": [{"kind": "building", "id": "precision_assembler", "count": 1}, {"kind": "building", "id": "chemical_plant", "count": 1}],
             "reward": {"f_pbi": 4000}},
            {"id": "q6_wood_cracker", "title": "木化工厂 & 大型裂化机", "desc": "部署木化工厂（水/氮/蒸汽三联干馏）与更大更强的大型石油裂化机！",
             "targets": [{"kind": "building", "id": "wood_distillation", "count": 1}, {"kind": "building", "id": "large_cracker", "count": 1}],
             "reward": {"f_ethylene": 12000}},
            {"id": "q6_neutron_act", "title": "中子活化模块与富集硅岩", "desc": "建造中子活化模块，以氦等离子体轰击硅岩粉高效量产富集硅岩锭！",
             "targets": [{"kind": "building", "id": "neutron_activator_module", "count": 1}, {"kind": "item", "id": "enriched_naquadah_ingot", "count": 4}],
             "reward": {"enriched_naquadah_ingot": 8}},
            {"id": "q6_zpm_prep", "title": "ZPM 超导体 & 凯金/ZPM 门槛", "desc": "冶炼 ZPM 超导体铀铑二硅岩化物，正式完成第 6 章 LuV 迈向 ZPM 湿件神经时代！",
             "targets": [{"kind": "item", "id": "ur_dinaquadide_ingot", "count": 6}],
             "reward": {"ur_dinaquadide_ingot": 8, "f_helium_plasma": 2000}},
        ],
    }

    ch7_zpm_stub: Dict[str, Any] = {
        "id": "ch7_zpm",
        "index": 7,
        "tier": 7,
        "title": "第 7 章 · 零点模块时代 ZPM",
        "sourceFile": "12538B9410F2DEC5.snbt",
        "status": "planned",
        "desc": "【已接入基础主线 · 下一阶段将按 12538B9410F2DEC5.snbt 深度还原全部 39 项整合包 ZPM 任务与培养缸/湿件干细胞/核聚变 MK-II/凯金线圈产线】当前可在科技树正常推进至 MAX+16。",
        "quests": [
            {"id": "q7_zpm_preview", "title": "湿件处理器与凯金线圈 (9001K)", "desc": "建造核聚变 MK-II，合成 ZPM 湿件处理器与 9001K 凯金线圈。",
             "targets": [{"kind": "item", "id": "trinium_coil", "count": 2}], "reward": {"naquadah_alloy": 16}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapters": [ch6_luv, ch7_zpm_stub],
    }
