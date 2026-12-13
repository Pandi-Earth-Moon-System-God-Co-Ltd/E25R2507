"""Super-MAX Phase 1 Expansion: 崩坏能纪元 & 海渊阶段 (MAX+1 -> MAX+4 · Tier 15-18).

Authentic GTL10 post-MAX progression structure covering:
- Honkai Energy Era (MAX Transition): Raw Honkai Particle -> Honkai Crystal -> 3-Part Crystal ->
  Compressed Honkai Core -> Liquid Honkai Energy -> Honkai Fuel Rod -> Soulium Smelting Chain ->
  Void Archives (虚空万藏).
- Abyss Phase (Tier 15-18 · MAX+1..MAX+4):
  * Fluids: 液态崩坏能, 海渊冷却液
  * Coil: 海渊磁束线圈 (48,000K)
  * 4-Tier Circuit Line: 海渊一演算核心 -> 海渊二演算矩阵 -> 海渊三智算中枢 -> 海渊四统御主机
  * 8 Megastructures: 崩坏能吸收塔, 崩坏能结晶凝结厂, 魂钢冶铸中心, 海渊研究解析矩阵,
    虚空万藏解析室, 海渊级电路铸造平台, 大型崩坏能反应堆 (Generator), 量子之海观测塔.

Icons:
- 100% LGPL-3.0 GTCEu 1.4.4 tinted pixel-art overlays (zero ARR binary assets copied).
"""

from typing import Any, Callable, Dict, List, Tuple


def _tva(t: int) -> float:
    return float(max(7, (8 * (4 ** t) * 15) // 16))


def get_supermax1_abyss_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    max_c = "assets/gtceu/textures/block/casings/voltage/max/side.png"
    ht_c = "assets/gtceu/textures/block/casings/gcym/high_temperature_smelting_casing.png"
    laser_c = "assets/gtceu/textures/block/casings/gcym/laser_safe_engraving_casing.png"
    asm_c = "assets/gtceu/textures/block/casings/gcym/large_scale_assembling_casing.png"
    atomic_c = "assets/gtceu/textures/block/casings/gcym/atomic_casing.png"
    fusion_c3 = "assets/gtceu/textures/block/casings/fusion/fusion_casing_mk3.png"
    vib_c = "assets/gtceu/textures/block/casings/gcym/vibration_safe_casing.png"

    # =========================================================================
    # 1. PHASE 1 ITEMS, FLUIDS, COIL & 4-TIER ABYSS CIRCUITS (21 items)
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # Fluids (2)
        ("f_liquid_honkai", "液态崩坏能 (mB)", "fluid", True, "f:gtl_ext:liquid_honkai_energy",
         ("proc", "fluid", "#e858c8")),
        ("f_abyss_coolant", "海渊冷却液 (mB)", "fluid", True, "f:gtl_ext:abyss_coolant",
         ("proc", "fluid", "#3088d8")),

        # Honkai Energy & Crystals (6)
        ("raw_honkai_particle", "原始崩坏能颗粒", "dust", False, "gtl_ext:raw_honkai_particle",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/dull/dust.png", "#f068d8")),
        ("honkai_energy_crystal", "崩坏碎片", "component", False, "gtl_ext:honkai_energy_crystal",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#ff70e0")),
        ("stabilized_honkai_crystal", "三分结晶", "component", False, "gtl_ext:stabilized_honkai_crystal",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#d848ff")),
        ("compressed_honkai_core", "崩坏结晶", "component", False, "gtl_ext:compressed_honkai_core",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#f048b8")),
        ("honkai_fuel_rod", "高密度崩坏能燃料棒", "component", False, "gtl_ext:dense_honkai_fuel_rod",
         ("gt_tint", "assets/gtceu/textures/item/data_stick.png", "#ff58a8")),
        ("honkai_suppressant", "崩坏抑制剂", "component", False, "gtl_ext:honkai_suppressant",
         ("gt_tint", "assets/gtceu/textures/item/data_stick.png", "#58d8ff")),

        # Soulium Chain & Abyss Components (9)
        ("soulium_precursor_mix", "魂钢前体混合物", "dust", False, "gtl_ext:soulium_precursor_mix",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/metallic/dust.png", "#d8b068")),
        ("soulium_proto_mass", "稳定魂钢初生质", "component", False, "gtl_ext:stabilized_soulium_proto_mass",
         ("mat", "ingot", "#e8c878")),
        ("soulium_ingot", "魂钢锭 (Soulium)", "ingot", False, "gtl_ext:soulium_ingot",
         ("mat", "ingot", "#ffd870")),
        ("oriented_soulium_component", "定向魂钢构件", "component", False, "gtl_ext:oriented_soulium_component",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/metallic/plate.png", "#ffe088")),
        ("artifact_void_archives", "虚空万藏 (前文明圣遗物)", "component", False, "gtl_ext:artifact_void_archives",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ffdf50")),
        ("abyss_energy_modulator", "海渊能量调制器", "component", False, "gtl_ext:abyss_energy_modulator",
         ("gt_tint", "assets/gtceu/textures/item/data_orb.png", "#48a0ff")),
        ("abyss_data_core", "海渊数据核心", "component", False, "gtl_ext:abyss_data_core",
         ("gt_tint", "assets/gtceu/textures/item/data_orb.png", "#70c8ff")),
        ("abyss_stable_frame", "海渊稳定框架", "component", False, "gtl_ext:abyss_stable_frame",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/max/side.png", "#3878c8")),
        ("abyss_flux_coil", "海渊磁束线圈 (48,000K)", "component", False, "gtl_ext:coil_abyss_flux",
         ("gt_tint", "assets/gtceu/textures/block/casings/coils/machine_coil_tritanium.png", "#4898ff")),

        # 4-Tier Abyss Circuit Line (Tier 15-18 · MAX+1..MAX+4)
        ("abyss_1_circuit", "海渊一演算核心 (MAX+1 电路)", "circuit", False, "gtl_ext:abyss_1_processor",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor.png", "#68b8ff")),
        ("abyss_2_circuit", "海渊二演算矩阵 (MAX+2 电路)", "circuit", False, "gtl_ext:abyss_2_assembly",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor_assembly.png", "#4890ff")),
        ("abyss_3_circuit", "海渊三智算中枢 (MAX+3 电路)", "circuit", False, "gtl_ext:abyss_3_computer",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor_computer.png", "#6870ff")),
        ("abyss_4_circuit", "海渊四统御主机 (MAX+4 电路)", "circuit", False, "gtl_ext:abyss_4_mainframe",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor_mainframe.png", "#9060ff")),
    ]

    # =========================================================================
    # 2. PHASE 1 MEGASTRUCTURES (8 buildings, Tier 14-18)
    # =========================================================================
    buildings: List[Tuple] = [
        ("honkai_absorption_tower", "崩坏能吸收塔 (MAX · 21×21×48)", "endgame", "machine", "honkai_absorb", 30, "hat_raw_honkai", "t_max",
         {"max_hull": 4, "infinity_ingot": 12, "max_circuit": 4},
         "MAX 级后解锁的第一座崩坏能核心多方块 · 从世界弥散场中源源不断吸收原始崩坏能颗粒与崩坏碎片！",
         ("mach", max_c, "assets/gtceu/textures/block/multiblock/large_miner/overlay_front.png", (245, 115, 220), (200, 65, 255)), None),

        ("honkai_crystal_condenser", "崩坏能结晶凝结厂 (MAX)", "endgame", "machine", "honkai_condense", 30, "hcc_crystal_liquid", "t_max",
         {"max_hull": 4, "honkai_energy_crystal": 8, "max_circuit": 4},
         "将原始崩坏能颗粒凝结为三分结晶、崩坏结晶、液态崩坏能与高密度崩坏能燃料棒！",
         ("mach", atomic_c, "assets/gtceu/textures/block/multiblock/vacuum_freezer/overlay_front.png", (220, 100, 255), (255, 120, 200)), None),

        ("soulium_smeltery", "魂钢冶铸中心 (MAX+1 · 海渊冶炼)", "endgame", "machine", "soulium_smelt", 30, "ss_soulium_chain", "t_maxp1",
         {"max_hull": 4, "magmatter_ingot": 8, "compressed_honkai_core": 8, "maxp1_circuit": 2},
         "多步冶铸流程将磁物质、崩坏结晶与前文明纳米基质转化为魂钢锭与定向魂钢构件！",
         ("mach", ht_c, "assets/gtceu/textures/block/multiblock/gcym/mega_blast_furnace/overlay_front.png", (255, 215, 115), (240, 145, 70)), None),

        ("abyss_research_matrix", "海渊研究解析矩阵 (MAX+1)", "endgame", "machine", "abyss_research", 30, "arm_abyss_parts", "t_maxp1",
         {"max_hull": 4, "soulium_ingot": 12, "maxp1_circuit": 2},
         "海渊阶段主研究平台 · 产出海渊数据核心、海渊能量调制器、海渊稳定框架与海渊冷却液！",
         ("mach", laser_c, "assets/gtceu/textures/block/multiblock/hpca/overlay_front.png", (95, 185, 255), (140, 120, 255)), None),

        ("void_archives_chamber", "虚空万藏解析室 (MAX+2)", "endgame", "machine", "void_archives", 30, "vac_void_archives", "t_maxp2",
         {"max_hull": 4, "oriented_soulium_component": 8, "abyss_data_core": 4, "maxp2_circuit": 2},
         "解析封存于金色立方中的前文明知识库——「虚空万藏」，解锁 48,000K 海渊磁束线圈与理构电路！",
         ("mach", vib_c, "assets/gtceu/textures/block/machines/world_accelerator/overlay_front.png", (255, 225, 95), (255, 175, 45)), None),

        ("abyss_circuit_foundry", "海渊级电路铸造平台 (MAX+1~+4)", "endgame", "machine", "abyss_circuit_f", 30, "acf_abyss_1", "t_maxp1",
         {"max_hull": 4, "soulium_ingot": 8, "abyss_energy_modulator": 4, "maxp1_circuit": 2},
         "海渊阶段专用电路铸造平台 · 完整铸造海渊一演算核心 → 海渊二演算矩阵 → 海渊三智算中枢 → 海渊四统御主机！",
         ("mach", asm_c, "assets/gtceu/textures/block/multiblock/assembly_line/overlay_front.png", (105, 175, 255), (150, 95, 255)), None),

        ("large_honkai_reactor", "大型崩坏能反应堆 (MAX+2 · 2 TEU/t 双能源主力!)", "power", "generator", "honkai_reactor", 30, "", "t_maxp2",
         {"max_hull": 4, "oriented_soulium_component": 8, "abyss_stable_frame": 4, "abyss_2_circuit": 2},
         "海渊阶段主力崩坏能反应堆 · 燃烧高密度崩坏能燃料棒与液态崩坏能，直出 2.0 TEU/t 澎湃电力！",
         ("mach", fusion_c3, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front.png", (255, 105, 210), (140, 180, 255)),
         {"fuel": {"honkai_fuel_rod": 1, "f_liquid_honkai": 200}, "eu_per_tick": 2.0e12}),

        ("sea_of_quanta_observatory", "量子之海观测塔 (MAX+4 · 虚数之门)", "endgame", "machine", "quanta_obs", 30, "sqo_abyss_finale", "t_maxp4",
         {"max_hull": 8, "artifact_void_archives": 2, "abyss_flux_coil": 4, "abyss_4_circuit": 2},
         "海渊阶段终极地标 · 窥探现实之下的量子之海与虚数枝干，为迈入 MAX+5 虚数阶段铺平道路！",
         ("mach", fusion_c3, "assets/gtceu/textures/block/machines/world_accelerator_te/overlay_front.png", (120, 210, 255), (185, 110, 255)), None),
    ]

    # =========================================================================
    # 3. RECIPES (15 recipes, 100% reachable from MAX -> MAX+4)
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, ticks=35, gate="t_maxp1", src="超限·海渊"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier, "gate": gate,
            "input": inp, "output": out, "eut": _tva(tier), "steam": 0,
            "ticks": ticks, "seconds": max(0.6, round(ticks / 20.0, 2)),
            "circuit": None, "blastTemp": None, "chance": [], "source": src,
        })

    # MAX Honkai Transition
    rec("hat_raw_honkai", "崩坏能吸收塔 · 采集原始崩坏能颗粒 + 崩坏碎片", "honkai_absorb", 14,
        {"f_miracle_gas": 500},
        {"raw_honkai_particle": 16, "honkai_energy_crystal": 8}, ticks=30, gate="t_max")
    rec("hcc_crystal_liquid", "崩坏能结晶凝结厂 · 三分结晶 + 崩坏结晶 + 液态崩坏能", "honkai_condense", 14,
        {"raw_honkai_particle": 8, "honkai_energy_crystal": 4, "f_spatial_fluid": 1000},
        {"stabilized_honkai_crystal": 8, "compressed_honkai_core": 4, "f_liquid_honkai": 4000}, ticks=35, gate="t_max")
    rec("hcc_fuel_suppressant", "崩坏能结晶凝结厂 · 高密度崩坏能燃料棒 + 崩坏抑制剂", "honkai_condense", 15,
        {"compressed_honkai_core": 4, "f_liquid_honkai": 2000, "magmatter_ingot": 2},
        {"honkai_fuel_rod": 8, "honkai_suppressant": 8}, ticks=30, gate="t_maxp1")

    # MAX+1 Soulium & Abyss Parts
    rec("ss_soulium_chain", "魂钢冶铸中心 · 魂钢前体 → 魂钢初生质 → 魂钢锭", "soulium_smelt", 15,
        {"magmatter_ingot": 4, "compressed_honkai_core": 4, "max_circuit": 2, "f_liquid_honkai": 2000},
        {"soulium_precursor_mix": 8, "soulium_proto_mass": 8, "soulium_ingot": 12}, ticks=40, gate="t_maxp1")
    rec("ss_oriented_soulium", "魂钢冶铸中心 · 定向魂钢构件", "soulium_smelt", 16,
        {"soulium_ingot": 8, "eternity_ingot": 4, "honkai_suppressant": 4},
        {"oriented_soulium_component": 8}, ticks=35, gate="t_maxp2")
    rec("arm_abyss_parts", "海渊研究解析矩阵 · 海渊数据核心 + 调制器 + 稳定框架 + 冷却液", "abyss_research", 15,
        {"soulium_ingot": 4, "stabilized_honkai_crystal": 4, "f_liquid_honkai": 1000},
        {"abyss_data_core": 6, "abyss_energy_modulator": 6, "abyss_stable_frame": 6, "f_abyss_coolant": 4000}, ticks=35, gate="t_maxp1")

    # MAX+2 Void Archives & 48,000K Abyss Flux Coil
    rec("vac_void_archives", "虚空万藏解析室 · 构筑「虚空万藏」圣遗物", "void_archives", 16,
        {"oriented_soulium_component": 4, "abyss_data_core": 4, "eternity_ingot": 4, "f_liquid_honkai": 2000},
        {"artifact_void_archives": 4}, ticks=40, gate="t_maxp2")
    rec("vac_abyss_coil", "虚空万藏解析室 · 48,000K 海渊磁束线圈", "void_archives", 17,
        {"oriented_soulium_component": 8, "eternity_coil": 2, "abyss_stable_frame": 4, "f_abyss_coolant": 2000},
        {"abyss_flux_coil": 4}, ticks=40, gate="t_maxp3")

    # 4-Tier Abyss Circuit Foundry (Tier 15 -> 18)
    rec("acf_abyss_1", "海渊电路铸造 · 海渊一演算核心 (MAX+1)", "abyss_circuit_f", 15,
        {"soulium_ingot": 4, "abyss_data_core": 2, "abyss_energy_modulator": 2, "max_circuit": 2, "f_abyss_coolant": 1000},
        {"abyss_1_circuit": 4, "maxp1_circuit": 2}, ticks=35, gate="t_maxp1")
    rec("acf_abyss_2", "海渊电路铸造 · 海渊二演算矩阵 (MAX+2)", "abyss_circuit_f", 16,
        {"abyss_1_circuit": 2, "oriented_soulium_component": 4, "eternity_ingot": 4, "f_liquid_honkai": 2000},
        {"abyss_2_circuit": 4, "maxp2_circuit": 2}, ticks=35, gate="t_maxp2")
    rec("acf_abyss_3", "海渊电路铸造 · 海渊三智算中枢 (MAX+3)", "abyss_circuit_f", 17,
        {"abyss_2_circuit": 2, "artifact_void_archives": 1, "spacetime_singularity": 2, "abyss_flux_coil": 1},
        {"abyss_3_circuit": 4, "maxp3_circuit": 2}, ticks=35, gate="t_maxp3")
    rec("acf_abyss_4", "海渊电路铸造 · 海渊四统御主机 (MAX+4)", "abyss_circuit_f", 18,
        {"abyss_3_circuit": 2, "shirabon_ingot": 4, "abyss_flux_coil": 2, "f_abyss_coolant": 2000},
        {"abyss_4_circuit": 4, "maxp4_circuit": 2}, ticks=40, gate="t_maxp4")

    # MAX+4 Sea of Quanta Observatory Finale
    rec("sqo_abyss_finale", "量子之海观测塔 · 深海观测爆发 (虚空万藏+调律源金+崩坏结晶)", "quanta_obs", 18,
        {"abyss_4_circuit": 1, "f_liquid_honkai": 4000, "f_abyss_coolant": 4000},
        {"abyss_4_circuit": 1, "artifact_void_archives": 4, "compressed_honkai_core": 16, "shirabon_ingot": 16, "miracle_crystal": 12},
        ticks=35, gate="t_maxp4")

    # =========================================================================
    # 4. CHAPTER: SUPER-MAX PHASE 1 — 崩坏纪元 & 海渊阶段 (10 quests)
    # =========================================================================
    chapter: Dict[str, Any] = {
        "id": "ch15_abyss",
        "index": 15,
        "tier": 18,
        "title": "✦ 超限篇 I · 崩坏纪元 & 海渊阶段 (MAX+1~+4)",
        "sourceFile": "ch1_honkai + ch2_abyss (T15-18)",
        "status": "complete",
        "desc": "【超限扩展第 1 篇 · Tier 15–18（MAX+1 ~ MAX+4）】迈过 MAX 主线终点后开启全新双能源工业：建造崩坏能吸收塔与结晶凝结厂，提取液态崩坏能与三分/崩坏结晶 → 在魂钢冶铸中心炼制魂钢与定向魂钢构件 → 解析前文明圣遗物「虚空万藏」与 48,000K 海渊磁束线圈 → 完整推进四阶海渊电路（海渊一 → 海渊四）与大型崩坏能反应堆（2 TEU/t），最终建成量子之海观测塔！",
        "quests": [
            {"id": "qsm1_absorb", "title": "开始崩坏纪元 · 崩坏能吸收塔", "desc": "建造 21×21×48 崩坏能吸收塔，采集首批原始崩坏能颗粒与崩坏碎片！",
             "targets": [{"kind": "building", "id": "honkai_absorption_tower", "count": 1}, {"kind": "item", "id": "raw_honkai_particle", "count": 16}, {"kind": "item", "id": "honkai_energy_crystal", "count": 8}],
             "reward": {"honkai_energy_crystal": 16}},
            {"id": "qsm1_condense", "title": "崩坏能结晶凝结厂 · 三分结晶与液态崩坏能", "desc": "建造崩坏能结晶凝结厂，凝结三分结晶、崩坏结晶并液化出液态崩坏能！",
             "targets": [{"kind": "building", "id": "honkai_crystal_condenser", "count": 1}, {"kind": "item", "id": "compressed_honkai_core", "count": 4}, {"kind": "item", "id": "f_liquid_honkai", "count": 4000}],
             "reward": {"compressed_honkai_core": 8}},
            {"id": "qsm1_soulium", "title": "魂钢冶铸中心 · 前文明金属魂钢 (MAX+1)", "desc": "建造魂钢冶铸中心，将磁物质与崩坏结晶冶炼为魂钢锭！",
             "targets": [{"kind": "building", "id": "soulium_smeltery", "count": 1}, {"kind": "item", "id": "soulium_ingot", "count": 12}],
             "reward": {"soulium_ingot": 16}},
            {"id": "qsm1_abyss_research", "title": "海渊研究解析矩阵 · 海渊核心与冷却液", "desc": "建造海渊研究解析矩阵，产出海渊数据核心、海渊能量调制器、海渊稳定框架与海渊冷却液！",
             "targets": [{"kind": "building", "id": "abyss_research_matrix", "count": 1}, {"kind": "item", "id": "abyss_data_core", "count": 6}, {"kind": "item", "id": "f_abyss_coolant", "count": 4000}],
             "reward": {"abyss_stable_frame": 8}},
            {"id": "qsm1_abyss_c1", "title": "海渊级电路铸造平台 · 海渊一演算核心 (MAX+1)", "desc": "建造海渊级电路铸造平台，产出 MAX+1 阶海渊一演算核心！",
             "targets": [{"kind": "building", "id": "abyss_circuit_foundry", "count": 1}, {"kind": "item", "id": "abyss_1_circuit", "count": 4}],
             "reward": {"abyss_1_circuit": 4}},
            {"id": "qsm1_void_archives", "title": "虚空万藏解析室 · 圣遗物与海渊二演算矩阵 (MAX+2)", "desc": "锻造定向魂钢构件，建造虚空万藏解析室，解析出「虚空万藏」并升级至海渊二演算矩阵！",
             "targets": [{"kind": "building", "id": "void_archives_chamber", "count": 1}, {"kind": "item", "id": "artifact_void_archives", "count": 4}, {"kind": "item", "id": "abyss_2_circuit", "count": 4}],
             "reward": {"artifact_void_archives": 4}},
            {"id": "qsm1_reactor", "title": "大型崩坏能反应堆 (2.0 TEU/t 双能源主力)", "desc": "制造高密度崩坏能燃料棒，建造大型崩坏能反应堆，彻底解决海渊与虚数阶段的能源瓶颈！",
             "targets": [{"kind": "building", "id": "large_honkai_reactor", "count": 1}, {"kind": "item", "id": "honkai_fuel_rod", "count": 8}],
             "reward": {"honkai_fuel_rod": 16}},
            {"id": "qsm1_coil_c3", "title": "48,000K 海渊磁束线圈 & 海渊三智算中枢 (MAX+3)", "desc": "在虚空万藏解析室组装 48,000K 海渊磁束线圈，并铸造 MAX+3 海渊三智算中枢！",
             "targets": [{"kind": "item", "id": "abyss_flux_coil", "count": 4}, {"kind": "item", "id": "abyss_3_circuit", "count": 4}],
             "reward": {"abyss_flux_coil": 4}},
            {"id": "qsm1_c4", "title": "海渊四统御主机 (MAX+4) & 64000K 调律源金线圈", "desc": "结合调律源金与海渊磁束线圈，铸造海渊阶段巅峰电路——海渊四统御主机！",
             "targets": [{"kind": "item", "id": "abyss_4_circuit", "count": 4}, {"kind": "item", "id": "shirabon_coil", "count": 2}],
             "reward": {"abyss_4_circuit": 4}},
            {"id": "qsm1_observatory", "title": "量子之海观测塔 · 海渊阶段毕业", "desc": "建造量子之海观测塔，窥探现实之下的无尽星海，正式迈入 MAX+5 虚数之树阶段！",
             "targets": [{"kind": "building", "id": "sea_of_quanta_observatory", "count": 1}],
             "reward": {"shirabon_ingot": 16, "f_liquid_honkai": 8000}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapter": chapter,
    }
