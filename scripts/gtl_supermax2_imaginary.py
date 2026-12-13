"""Super-MAX Phase 2 Expansion: 虚数之树阶段 (MAX+5 -> MAX+8 · Tier 19-22).

Authentic GTL10 post-MAX progression structure covering:
- Fluids: 虚数稳相能液 (f_imaginary_phase_fluid), 虚数晶格浆液 (f_imaginary_lattice_slurry)
- Materials & Components: 流体合金, 纳米陶瓷, 相转移镜面, 天命·虚数核心, 逆熵·虚数核心,
  前文明资料片段, 虚数晶格机壳, 虚数编织核心, 虚数锚定线圈 (120,000K)
- 4-Tier Imaginary Circuit Line:
  虚数一枝序芯元 (MAX+5) -> 虚数二树冠集成体 (MAX+6) -> 虚数三虚律运算枢 (MAX+7) -> 虚数四虚序主脑 (MAX+8)
- 7 Megastructures (+ 1 Dual-Energy Generator):
  虚数之树观测阵, 崩坏能稳相纯化厂, 魂钢超结构锻造厅, 虚数锚定装置,
  虚数级电路演算圣堂, 虚数物质编织机, 虚数梦境熔炉, 双能源稳定供给总站 (Generator 500 TEU/t)

Icons:
- 100% LGPL-3.0 GTCEu 1.4.4 tinted pixel-art overlays (zero ARR binary assets copied).
"""

from typing import Any, Callable, Dict, List, Tuple


def _tva(t: int) -> float:
    return float(max(7, (8 * (4 ** t) * 15) // 16))


def get_supermax2_imaginary_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    max_c = "assets/gtceu/textures/block/casings/voltage/max/side.png"
    ht_c = "assets/gtceu/textures/block/casings/gcym/high_temperature_smelting_casing.png"
    laser_c = "assets/gtceu/textures/block/casings/gcym/laser_safe_engraving_casing.png"
    asm_c = "assets/gtceu/textures/block/casings/gcym/large_scale_assembling_casing.png"
    atomic_c = "assets/gtceu/textures/block/casings/gcym/atomic_casing.png"
    fusion_c3 = "assets/gtceu/textures/block/casings/fusion/fusion_casing_mk3.png"
    vib_c = "assets/gtceu/textures/block/casings/gcym/vibration_safe_casing.png"

    # =========================================================================
    # 1. PHASE 2 ITEMS, FLUIDS, COIL & 4-TIER IMAGINARY CIRCUITS (15 items)
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # Fluids (2)
        ("f_imaginary_phase_fluid", "虚数稳相能液 (mB)", "fluid", True, "f:gtl_ext:imaginary_phase_fluid",
         ("proc", "fluid", "#ffd860")),
        ("f_imaginary_lattice_slurry", "虚数晶格浆液 (mB)", "fluid", True, "f:gtl_ext:imaginary_lattice_slurry",
         ("proc", "fluid", "#d898ff")),

        # Imaginary Materials & Components (9)
        ("fluid_alloy_ingot", "流体合金 (Fluid Alloy)", "ingot", False, "gtl_ext:fluid_alloy",
         ("mat", "ingot", "#98e8ff")),
        ("nano_ceramic_plate", "纳米陶瓷板", "component", False, "gtl_ext:nano_ceramic",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/quartz/plate.png", "#eef6ff")),
        ("phase_transfer_mirror", "相转移镜面", "component", False, "gtl_ext:phase_transfer_mirror",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#b8e8ff")),
        ("schicksal_imaginary_core", "天命·虚数核心", "component", False, "gtl_ext:schicksal_imaginary_core",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ffe068")),
        ("anti_entropy_imaginary_core", "逆熵·虚数核心", "component", False, "gtl_ext:anti_entropy_imaginary_core",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#58c0ff")),
        ("precivilization_data_frag", "前文明资料片段", "component", False, "gtl_ext:data_precivilization_fragment",
         ("gt_tint", "assets/gtceu/textures/item/data_stick.png", "#ffd088")),
        ("imaginary_lattice_casing", "虚数晶格机壳", "component", False, "gtl_ext:casing_imaginary_lattice",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/max/side.png", "#ffd058")),
        ("imaginary_weave_core", "虚数编织核心", "component", False, "gtl_ext:imaginary_weave_core",
         ("gt_tint", "assets/gtceu/textures/item/data_orb.png", "#ffe680")),
        ("imaginary_anchor_coil", "虚数锚定线圈 (120,000K)", "component", False, "gtl_ext:coil_imaginary_anchor",
         ("gt_tint", "assets/gtceu/textures/block/casings/coils/machine_coil_naquadah.png", "#ffcf48")),

        # 4-Tier Imaginary Circuit Line (Tier 19-22 · MAX+5..MAX+8)
        ("imaginary_1_circuit", "虚数一枝序芯元 (MAX+5 电路)", "circuit", False, "gtl_ext:imaginary_1_processor",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor.png", "#ffe878")),
        ("imaginary_2_circuit", "虚数二树冠集成体 (MAX+6 电路)", "circuit", False, "gtl_ext:imaginary_2_assembly",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor_assembly.png", "#ffc848")),
        ("imaginary_3_circuit", "虚数三虚律运算枢 (MAX+7 电路)", "circuit", False, "gtl_ext:imaginary_3_computer",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor_computer.png", "#ffa038")),
        ("imaginary_4_circuit", "虚数四虚序主脑 (MAX+8 电路)", "circuit", False, "gtl_ext:imaginary_4_mainframe",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor_mainframe.png", "#ff7858")),
    ]

    # =========================================================================
    # 2. PHASE 2 MEGASTRUCTURES (8 buildings, Tier 19-22)
    # =========================================================================
    buildings: List[Tuple] = [
        ("imaginary_tree_obs_array", "虚数之树观测阵 (MAX+5)", "endgame", "machine", "imag_tree_obs", 30, "ito_preciv_cores", "t_maxp5",
         {"max_hull": 4, "abyss_4_circuit": 4, "artifact_void_archives": 2, "supratemporal_engine": 2},
         "直面宇宙本源「虚数之树」的观测阵 · 捕获天命/逆熵·虚数核心与前文明资料片段！",
         ("mach", laser_c, "assets/gtceu/textures/block/machines/world_accelerator/overlay_front.png", (255, 225, 110), (255, 165, 65)), None),

        ("honkai_phase_purification", "崩坏能稳相纯化厂 (MAX+5)", "endgame", "machine", "honkai_phase_pure", 30, "hpp_phase_fluids", "t_maxp5",
         {"max_hull": 4, "abyss_4_circuit": 2, "oriented_soulium_component": 8},
         "将液态崩坏能与海渊冷却液稳相纯化为虚数稳相能液与虚数晶格浆液！",
         ("mach", atomic_c, "assets/gtceu/textures/block/multiblock/distillation_tower/overlay_front.png", (255, 210, 95), (210, 130, 255)), None),

        ("soulium_superstructure_forge", "魂钢超结构锻造厅 (MAX+5)", "endgame", "machine", "soulium_superforge", 30, "ssf_alloy_mirror", "t_maxp5",
         {"max_hull": 4, "soulium_ingot": 16, "abyss_flux_coil": 2, "maxp5_circuit": 2},
         "锻造流体合金、纳米陶瓷、相转移镜面与虚数晶格机壳，撑起虚数时代巨构骨架！",
         ("mach", ht_c, "assets/gtceu/textures/block/multiblock/gcym/mega_blast_furnace/overlay_front.png", (175, 235, 255), (255, 215, 115)), None),

        ("imaginary_anchor_device", "虚数锚定装置 (MAX+6 · 120,000K 线圈)", "endgame", "machine", "imag_anchor", 30, "iad_anchor_coil", "t_maxp6",
         {"max_hull": 4, "imaginary_lattice_casing": 8, "phase_transfer_mirror": 4, "imaginary_1_circuit": 2},
         "在虚数枝干上锚定现实坐标 · 组装 120,000K 虚数锚定线圈与虚数编织核心！",
         ("mach", vib_c, "assets/gtceu/textures/block/multiblock/implosion_compressor/overlay_front.png", (255, 200, 70), (255, 130, 60)), None),

        ("imaginary_circuit_sanctum", "虚数级电路演算圣堂 (MAX+5~+8)", "endgame", "machine", "imag_circuit_s", 30, "ics_imag_1", "t_maxp5",
         {"max_hull": 4, "schicksal_imaginary_core": 2, "anti_entropy_imaginary_core": 2, "maxp5_circuit": 2},
         "虚数阶段专用电路演算圣堂 · 完整推进虚数一枝序芯元 → 虚数二树冠集成体 → 虚数三虚律运算枢 → 虚数四虚序主脑！",
         ("mach", asm_c, "assets/gtceu/textures/block/multiblock/assembly_line/overlay_front.png", (255, 220, 95), (255, 140, 75)), None),

        ("dual_energy_supply_station", "双能源稳定供给总站 (MAX+6 · 500 TEU/t!)", "power", "generator", "dual_energy_st", 30, "", "t_maxp6",
         {"max_hull": 8, "imaginary_lattice_casing": 8, "imaginary_2_circuit": 2, "schicksal_imaginary_core": 2},
         "虚数阶段双能源供给总站 · 消耗虚数稳相能液与崩坏能燃料棒，稳定输出 500 TEU/t (5.0e14 EU/t)！",
         ("mach", fusion_c3, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front.png", (255, 215, 85), (120, 215, 255)),
         {"fuel": {"f_imaginary_phase_fluid": 200, "honkai_fuel_rod": 1}, "eu_per_tick": 5.0e14}),

        ("imaginary_matter_weaver", "虚数物质编织机 (MAX+7)", "endgame", "machine", "imag_weaver", 30, "imw_weave_hqdm", "t_maxp7",
         {"max_hull": 8, "imaginary_weave_core": 4, "imaginary_anchor_coil": 2, "imaginary_3_circuit": 2},
         "直接从虚数空间编织重夸克简并物质前驱、时空静滞核心与海量虚数合金！",
         ("mach", max_c, "assets/gtceu/textures/block/multiblock/gcym/large_assembler/overlay_front.png", (255, 195, 120), (225, 130, 255)), None),

        ("imaginary_dream_furnace", "虚数梦境熔炉 (MAX+8 · 虚数终章)", "endgame", "machine", "imag_dream_f", 30, "idf_imag_finale", "t_maxp8",
         {"max_hull": 8, "imaginary_anchor_coil": 4, "hqdm_coil": 2, "imaginary_4_circuit": 2},
         "虚数阶段巅峰熔炉 · 以 178,000K 梦境炉火淬炼重夸克简并物质与虚数终极核心，开启 MAX+9 量子之海！",
         ("mach", fusion_c3, "assets/gtceu/textures/block/machines/world_accelerator_te/overlay_front.png", (255, 175, 95), (255, 110, 210)), None),
    ]

    # =========================================================================
    # 3. RECIPES (14 recipes, 100% reachable across MAX+5 -> MAX+8)
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, ticks=35, gate="t_maxp5", src="超限·虚数"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier, "gate": gate,
            "input": inp, "output": out, "eut": _tva(tier), "steam": 0,
            "ticks": ticks, "seconds": max(0.6, round(ticks / 20.0, 2)),
            "circuit": None, "blastTemp": None, "chance": [], "source": src,
        })

    # MAX+5 Core Fluids, Cores & Superstructures
    rec("ito_preciv_cores", "虚数之树观测阵 · 天命/逆熵·虚数核心 + 前文明资料片段", "imag_tree_obs", 19,
        {"artifact_void_archives": 2, "abyss_4_circuit": 1, "f_liquid_honkai": 2000},
        {"schicksal_imaginary_core": 6, "anti_entropy_imaginary_core": 6, "precivilization_data_frag": 8},
        ticks=35, gate="t_maxp5")
    rec("hpp_phase_fluids", "崩坏能稳相纯化厂 · 虚数稳相能液 + 虚数晶格浆液", "honkai_phase_pure", 19,
        {"f_liquid_honkai": 4000, "f_abyss_coolant": 2000, "compressed_honkai_core": 4},
        {"f_imaginary_phase_fluid": 6000, "f_imaginary_lattice_slurry": 4000},
        ticks=30, gate="t_maxp5")
    rec("ssf_alloy_mirror", "魂钢超结构锻造厅 · 流体合金 + 纳米陶瓷 + 相转移镜面 + 虚数晶格机壳", "soulium_superforge", 19,
        {"oriented_soulium_component": 4, "shirabon_ingot": 4, "f_imaginary_lattice_slurry": 2000},
        {"fluid_alloy_ingot": 12, "nano_ceramic_plate": 12, "phase_transfer_mirror": 8, "imaginary_lattice_casing": 8},
        ticks=35, gate="t_maxp5")

    # MAX+6 Anchor Coil & Weave Core
    rec("iad_anchor_coil", "虚数锚定装置 · 120,000K 虚数锚定线圈 + 虚数编织核心", "imag_anchor", 20,
        {"imaginary_lattice_casing": 4, "phase_transfer_mirror": 4, "shirabon_coil": 2, "f_imaginary_phase_fluid": 2000},
        {"imaginary_anchor_coil": 4, "imaginary_weave_core": 6},
        ticks=40, gate="t_maxp6")

    # 4-Tier Imaginary Circuit Sanctum (Tier 19 -> 22)
    rec("ics_imag_1", "虚数电路演算 · 虚数一枝序芯元 (MAX+5)", "imag_circuit_s", 19,
        {"abyss_4_circuit": 2, "schicksal_imaginary_core": 2, "anti_entropy_imaginary_core": 2, "f_imaginary_phase_fluid": 2000},
        {"imaginary_1_circuit": 4, "maxp5_circuit": 2}, ticks=35, gate="t_maxp5")
    rec("ics_imag_2", "虚数电路演算 · 虚数二树冠集成体 (MAX+6)", "imag_circuit_s", 20,
        {"imaginary_1_circuit": 2, "fluid_alloy_ingot": 8, "nano_ceramic_plate": 8, "astral_nexus_core": 2},
        {"imaginary_2_circuit": 4, "maxp6_circuit": 2}, ticks=35, gate="t_maxp6")
    rec("ics_imag_3", "虚数电路演算 · 虚数三虚律运算枢 (MAX+7)", "imag_circuit_s", 21,
        {"imaginary_2_circuit": 2, "imaginary_weave_core": 4, "spacetime_stasis_core": 2, "imaginary_anchor_coil": 1},
        {"imaginary_3_circuit": 4, "maxp7_circuit": 2}, ticks=35, gate="t_maxp7")
    rec("ics_imag_4", "虚数电路演算 · 虚数四虚序主脑 (MAX+8)", "imag_circuit_s", 22,
        {"imaginary_3_circuit": 2, "hqdm_ingot": 4, "imaginary_anchor_coil": 2, "f_imaginary_lattice_slurry": 4000},
        {"imaginary_4_circuit": 4, "maxp8_circuit": 2}, ticks=40, gate="t_maxp8")

    # MAX+7..MAX+8 Weaver & Dream Furnace
    rec("imw_weave_hqdm", "虚数物质编织机 · 编织时空静滞 + 星界汇聚 + 流体合金大爆发", "imag_weaver", 21,
        {"imaginary_weave_core": 2, "precivilization_data_frag": 4, "f_imaginary_phase_fluid": 4000},
        {"spacetime_stasis_core": 8, "astral_nexus_core": 8, "fluid_alloy_ingot": 24, "phase_transfer_mirror": 12},
        ticks=35, gate="t_maxp7")
    rec("idf_imag_finale", "虚数梦境熔炉 · 重夸克简并 + 虚数双核 + 178K 炉火爆发", "imag_dream_f", 22,
        {"imaginary_4_circuit": 1, "f_imaginary_phase_fluid": 4000, "f_imaginary_lattice_slurry": 4000},
        {"imaginary_4_circuit": 1, "hqdm_ingot": 24, "schicksal_imaginary_core": 12, "anti_entropy_imaginary_core": 12, "imaginary_weave_core": 8},
        ticks=35, gate="t_maxp8")

    # =========================================================================
    # 4. CHAPTER: SUPER-MAX PHASE 2 — 虚数之树阶段 (10 quests)
    # =========================================================================
    chapter: Dict[str, Any] = {
        "id": "ch16_imaginary",
        "index": 16,
        "tier": 22,
        "title": "✦ 超限篇 II · 虚数之树阶段 (MAX+5~+8)",
        "sourceFile": "ch3_imaginary (T19-22)",
        "status": "complete",
        "desc": "【超限扩展第 2 篇 · Tier 19–22（MAX+5 ~ MAX+8）】从海渊跃升至「虚数之树」：建造虚数之树观测阵与崩坏能稳相纯化厂，提取天命/逆熵·虚数核心与虚数稳相能液 → 在魂钢超结构锻造厅炼制流体合金、纳米陶瓷与相转移镜面 → 锚定 120,000K 虚数锚定线圈与 500 TEU/t 双能源总站 → 完整推进四阶虚数电路（虚数一 → 虚数四），最终点燃虚数梦境熔炉！",
        "quests": [
            {"id": "qsm2_tree_obs", "title": "进入虚数阶段 · 虚数之树观测阵", "desc": "建造虚数之树观测阵，捕获天命·虚数核心、逆熵·虚数核心与前文明资料片段！",
             "targets": [{"kind": "building", "id": "imaginary_tree_obs_array", "count": 1}, {"kind": "item", "id": "schicksal_imaginary_core", "count": 6}, {"kind": "item", "id": "anti_entropy_imaginary_core", "count": 6}],
             "reward": {"precivilization_data_frag": 12}},
            {"id": "qsm2_phase_pure", "title": "崩坏能稳相纯化厂 · 虚数双流体", "desc": "建造崩坏能稳相纯化厂，提纯虚数稳相能液与虚数晶格浆液！",
             "targets": [{"kind": "building", "id": "honkai_phase_purification", "count": 1}, {"kind": "item", "id": "f_imaginary_phase_fluid", "count": 6000}, {"kind": "item", "id": "f_imaginary_lattice_slurry", "count": 4000}],
             "reward": {"f_imaginary_phase_fluid": 6000}},
            {"id": "qsm2_superforge", "title": "魂钢超结构锻造厅 · 流体合金与相转移镜面", "desc": "建造魂钢超结构锻造厅，锻造流体合金、纳米陶瓷、相转移镜面与虚数晶格机壳！",
             "targets": [{"kind": "building", "id": "soulium_superstructure_forge", "count": 1}, {"kind": "item", "id": "fluid_alloy_ingot", "count": 12}, {"kind": "item", "id": "phase_transfer_mirror", "count": 8}],
             "reward": {"imaginary_lattice_casing": 8}},
            {"id": "qsm2_imag_c1", "title": "虚数级电路演算圣堂 · 虚数一枝序芯元 (MAX+5)", "desc": "建造虚数级电路演算圣堂，产出 MAX+5 阶虚数一枝序芯元！",
             "targets": [{"kind": "building", "id": "imaginary_circuit_sanctum", "count": 1}, {"kind": "item", "id": "imaginary_1_circuit", "count": 4}],
             "reward": {"imaginary_1_circuit": 4}},
            {"id": "qsm2_anchor_coil", "title": "虚数锚定装置 · 120,000K 虚数锚定线圈 (MAX+6)", "desc": "建造虚数锚定装置，锚定 120,000K 虚数锚定线圈与虚数编织核心！",
             "targets": [{"kind": "building", "id": "imaginary_anchor_device", "count": 1}, {"kind": "item", "id": "imaginary_anchor_coil", "count": 4}, {"kind": "item", "id": "imaginary_weave_core", "count": 6}],
             "reward": {"imaginary_anchor_coil": 4}},
            {"id": "qsm2_imag_c2", "title": "虚数二树冠集成体 (MAX+6)", "desc": "在虚数电路演算圣堂升级合成 MAX+6 阶虚数二树冠集成体！",
             "targets": [{"kind": "item", "id": "imaginary_2_circuit", "count": 4}],
             "reward": {"imaginary_2_circuit": 4}},
            {"id": "qsm2_dual_station", "title": "双能源稳定供给总站 (500 TEU/t!)", "desc": "建造双能源稳定供给总站，以虚数稳相能液爆发 500 TEU/t 澎湃能源！",
             "targets": [{"kind": "building", "id": "dual_energy_supply_station", "count": 1}],
             "reward": {"f_imaginary_phase_fluid": 8000}},
            {"id": "qsm2_weaver_c3", "title": "虚数物质编织机 & 虚数三虚律运算枢 (MAX+7)", "desc": "建造虚数物质编织机，并推进至 MAX+7 阶虚数三虚律运算枢！",
             "targets": [{"kind": "building", "id": "imaginary_matter_weaver", "count": 1}, {"kind": "item", "id": "imaginary_3_circuit", "count": 4}],
             "reward": {"imaginary_3_circuit": 4}},
            {"id": "qsm2_imag_c4", "title": "虚数四虚序主脑 (MAX+8) & 178K 重夸克简并线圈", "desc": "结合重夸克简并物质与虚数锚定线圈，铸造虚数阶段巅峰电路——虚数四虚序主脑！",
             "targets": [{"kind": "item", "id": "imaginary_4_circuit", "count": 4}, {"kind": "item", "id": "hqdm_coil", "count": 2}],
             "reward": {"imaginary_4_circuit": 4}},
            {"id": "qsm2_dream_furnace", "title": "虚数梦境熔炉 · 虚数阶段毕业", "desc": "建造虚数梦境熔炉，以梦境炉火点亮通往 MAX+9 量子之海的航道！",
             "targets": [{"kind": "building", "id": "imaginary_dream_furnace", "count": 1}],
             "reward": {"hqdm_ingot": 24, "f_imaginary_lattice_slurry": 8000}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapter": chapter,
    }
