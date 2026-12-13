"""Super-MAX Phase 3 Expansion: 量子之海阶段 (MAX+9 -> MAX+12 · Tier 23-26).

Authentic GTL10 post-MAX progression structure covering:
- Fluids: 量子之海原液 (f_quantum_sea_fluid), 超导金属氢液 (f_sc_metal_hydrogen)
- Materials & Components: 世界泡样本, 爱因斯坦环磁机, 超导金属氢, 远古意志, 远古传承,
  神之键核心, 量子通量机壳, 终焉缓冲基元, 量子纠缠超导线圈 (220,000K)
- 4-Tier Quantum Circuit Line:
  量子一纠缠逻辑核 (MAX+9) -> 量子二界跃并行阵 (MAX+10) -> 量子三千界运算体 (MAX+11) -> 量子四量子裁定主机 (MAX+12)
- 8 Megastructures:
  千界一乘, 世界泡熔解回收炉, 量子级超导晶格工厂, 量子纠缠计算机,
  量子思维铸造厂, 神之键展示室, 量子级崩坏能聚变环 (Generator 200 PEU/t), 终焉压力缓冲阵

Icons:
- 100% LGPL-3.0 GTCEu 1.4.4 tinted pixel-art overlays (zero ARR binary assets copied).
"""

from typing import Any, Callable, Dict, List, Tuple


def _tva(t: int) -> float:
    return float(max(7, (8 * (4 ** t) * 15) // 16))


def get_supermax3_quantum_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    max_c = "assets/gtceu/textures/block/casings/voltage/max/side.png"
    ht_c = "assets/gtceu/textures/block/casings/gcym/high_temperature_smelting_casing.png"
    laser_c = "assets/gtceu/textures/block/casings/gcym/laser_safe_engraving_casing.png"
    asm_c = "assets/gtceu/textures/block/casings/gcym/large_scale_assembling_casing.png"
    atomic_c = "assets/gtceu/textures/block/casings/gcym/atomic_casing.png"
    fusion_c3 = "assets/gtceu/textures/block/casings/fusion/fusion_casing_mk3.png"
    vib_c = "assets/gtceu/textures/block/casings/gcym/vibration_safe_casing.png"

    # =========================================================================
    # 1. PHASE 3 ITEMS, FLUIDS, COIL & 4-TIER QUANTUM CIRCUITS (15 items)
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # Fluids (2)
        ("f_quantum_sea_fluid", "量子之海原液 (mB)", "fluid", True, "f:gtl_ext:quantum_sea_fluid",
         ("proc", "fluid", "#7848ff")),
        ("f_sc_metal_hydrogen", "超导金属氢液 (mB)", "fluid", True, "f:gtl_ext:sc_metal_hydrogen",
         ("proc", "fluid", "#80f8ff")),

        # Quantum Materials & Artifacts (9)
        ("world_bubble_sample", "世界泡样本", "component", False, "gtl_ext:world_bubble_sample",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#a078ff")),
        ("einstein_ringmagnet", "爱因斯坦环磁机", "component", False, "gtl_ext:einstein_ringmagnet",
         ("gt_tint", "assets/gtceu/textures/item/data_orb.png", "#70e8ff")),
        ("sc_metal_hydrogen_ingot", "超导金属氢锭", "ingot", False, "gtl_ext:superconductive_metal_hydrogen",
         ("mat", "ingot", "#98ffff")),
        ("ancient_will", "远古意志", "component", False, "gtl_ext:ancient_will",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#b880ff")),
        ("ancient_legacy", "远古传承", "component", False, "gtl_ext:ancient_legacy",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ff88d8")),
        ("divine_key_core", "神之键核心", "component", False, "gtl_ext:divine_key_core",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ffe870")),
        ("quantum_flux_casing", "量子通量机壳", "component", False, "gtl_ext:casing_quantum_flux",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/max/side.png", "#8860ff")),
        ("finality_buffer_unit", "终焉压力缓冲基元", "component", False, "gtl_ext:finality_buffer_unit",
         ("gt_tint", "assets/gtceu/textures/item/data_orb.png", "#d870ff")),
        ("quantum_entangle_coil", "量子纠缠超导线圈 (220,000K)", "component", False, "gtl_ext:coil_quantum_entangle",
         ("gt_tint", "assets/gtceu/textures/block/casings/coils/machine_coil_trinium.png", "#a868ff")),

        # 4-Tier Quantum Circuit Line (Tier 23-26 · MAX+9..MAX+12)
        ("quantum_1_circuit", "量子一纠缠逻辑核 (MAX+9 电路)", "circuit", False, "gtl_ext:quantum_1_processor",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor.png", "#a878ff")),
        ("quantum_2_circuit", "量子二界跃并行阵 (MAX+10 电路)", "circuit", False, "gtl_ext:quantum_2_assembly",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor_assembly.png", "#9050ff")),
        ("quantum_3_circuit", "量子三千界运算体 (MAX+11 电路)", "circuit", False, "gtl_ext:quantum_3_computer",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor_computer.png", "#c858ff")),
        ("quantum_4_circuit", "量子四量子裁定主机 (MAX+12 电路)", "circuit", False, "gtl_ext:quantum_4_mainframe",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor_mainframe.png", "#ff58e0")),
    ]

    # =========================================================================
    # 2. PHASE 3 MEGASTRUCTURES (8 buildings, Tier 23-26)
    # =========================================================================
    buildings: List[Tuple] = [
        ("thousand_realms_train", "千界一乘 (MAX+9 · 界跃穿梭列车)", "endgame", "machine", "thousand_train", 30, "trt_world_bubbles", "t_maxp9",
         {"max_hull": 8, "imaginary_4_circuit": 4, "subspace_corridor_core": 2, "imaginary_anchor_coil": 2},
         "第二神之键「千界一乘」· 穿越万千量子世界泡，采集世界泡样本、量子之海原液与远古意志！",
         ("mach", max_c, "assets/gtceu/textures/block/multiblock/large_miner/overlay_front.png", (165, 110, 255), (100, 225, 255)), None),

        ("world_bubble_meltdown", "世界泡熔解回收炉 (MAX+9)", "endgame", "machine", "bubble_melt", 30, "wbm_legacy_hydrogen", "t_maxp9",
         {"max_hull": 8, "world_bubble_sample": 6, "imaginary_4_circuit": 2},
         "熔解垂死世界泡回收远古传承、超导金属氢液与爱因斯坦环磁机！",
         ("mach", ht_c, "assets/gtceu/textures/block/multiblock/gcym/mega_blast_furnace/overlay_front.png", (200, 120, 255), (120, 245, 255)), None),

        ("quantum_sc_lattice_factory", "量子级超导晶格工厂 (MAX+10 · 220,000K 线圈)", "endgame", "machine", "q_sc_lattice", 30, "qsl_sc_coil", "t_maxp10",
         {"max_hull": 8, "einstein_ringmagnet": 4, "quantum_1_circuit": 2, "void_essence": 2},
         "压铸超导金属氢锭、量子通量机壳与 220,000K 量子纠缠超导线圈！",
         ("mach", atomic_c, "assets/gtceu/textures/block/multiblock/vacuum_freezer/overlay_front.png", (125, 245, 255), (165, 105, 255)), None),

        ("quantum_entangle_computer", "量子纠缠计算机 (MAX+9~+12 电路)", "endgame", "machine", "q_computer", 30, "qec_quant_1", "t_maxp9",
         {"max_hull": 8, "world_bubble_sample": 4, "imaginary_4_circuit": 4, "maxp9_circuit": 2},
         "量子阶段主算力核心 · 完整演算出四阶量子电路：量子一 → 量子二 → 量子三 → 量子四量子裁定主机！",
         ("mach", laser_c, "assets/gtceu/textures/block/multiblock/hpca/overlay_front.png", (175, 125, 255), (255, 110, 235)), None),

        ("quantum_thought_forge", "量子思维铸造厂 (MAX+10)", "endgame", "machine", "q_thought_f", 30, "qtf_void_rank", "t_maxp10",
         {"max_hull": 8, "quantum_flux_casing": 6, "quantum_2_circuit": 2, "ancient_legacy": 4},
         "以量子纠缠态将意识与物质统一铸造 · 批量锻造虚无精粹、秩数衍构核心与二向箔前驱！",
         ("mach", asm_c, "assets/gtceu/textures/block/multiblock/assembly_line/overlay_front.png", (210, 130, 255), (255, 185, 95)), None),

        ("divine_key_gallery", "神之键展示室 (MAX+11)", "endgame", "machine", "divine_gallery", 30, "dkg_divine_keys", "t_maxp11",
         {"max_hull": 8, "ancient_will": 8, "ancient_legacy": 8, "quantum_3_circuit": 2},
         "陈列并共鸣前文明诸神之键 · 凝练「神之键核心」与高阶终焉缓冲基元！",
         ("mach", vib_c, "assets/gtceu/textures/block/machines/world_accelerator/overlay_front.png", (255, 225, 110), (195, 120, 255)), None),

        ("quantum_honkai_fusion_ring", "量子级崩坏能聚变环 (MAX+11 · 200 PEU/t!)", "power", "generator", "q_honkai_fusion", 30, "", "t_maxp11",
         {"max_hull": 8, "quantum_entangle_coil": 4, "divine_key_core": 2, "quantum_3_circuit": 2},
         "量子阶段巨型聚变能源环 · 聚变量子之海原液与超导金属氢液，直出 200 PEU/t (2.0e17 EU/t)！",
         ("mach", fusion_c3, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front.png", (165, 110, 255), (120, 250, 255)),
         {"fuel": {"f_quantum_sea_fluid": 200, "f_sc_metal_hydrogen": 200}, "eu_per_tick": 2.0e17}),

        ("finality_pressure_buffer", "终焉压力缓冲阵 (MAX+12 · 终焉之门)", "endgame", "machine", "finality_buf", 30, "fpb_quantum_finale", "t_maxp12",
         {"max_hull": 8, "divine_key_core": 4, "quantum_entangle_coil": 4, "quantum_4_circuit": 2},
         "量子阶段终极护盾巨构 · 缓冲来自终焉之茧的压迫力，正式开启 MAX+13 终焉圣殿阶段！",
         ("mach", fusion_c3, "assets/gtceu/textures/block/machines/world_accelerator_te/overlay_front.png", (255, 120, 235), (150, 120, 255)), None),
    ]

    # =========================================================================
    # 3. RECIPES (14 recipes, 100% reachable across MAX+9 -> MAX+12)
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, ticks=35, gate="t_maxp9", src="超限·量子"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier, "gate": gate,
            "input": inp, "output": out, "eut": _tva(tier), "steam": 0,
            "ticks": ticks, "seconds": max(0.6, round(ticks / 20.0, 2)),
            "circuit": None, "blastTemp": None, "chance": [], "source": src,
        })

    # MAX+9 World Bubbles & Meltdown
    rec("trt_world_bubbles", "千界一乘 · 界跃采集世界泡样本 + 量子之海原液 + 远古意志", "thousand_train", 23,
        {"imaginary_weave_core": 2, "f_imaginary_phase_fluid": 4000},
        {"world_bubble_sample": 8, "ancient_will": 8, "f_quantum_sea_fluid": 6000},
        ticks=35, gate="t_maxp9")
    rec("wbm_legacy_hydrogen", "世界泡熔解回收炉 · 远古传承 + 爱因斯坦环磁机 + 超导金属氢液", "bubble_melt", 23,
        {"world_bubble_sample": 4, "fluid_alloy_ingot": 8, "f_quantum_sea_fluid": 2000},
        {"ancient_legacy": 8, "einstein_ringmagnet": 6, "f_sc_metal_hydrogen": 6000},
        ticks=35, gate="t_maxp9")

    # MAX+10 SC Lattice Factory & Thought Forge
    rec("qsl_sc_coil", "量子级超导晶格工厂 · 超导金属氢锭 + 量子通量机壳 + 220,000K 量子纠缠线圈", "q_sc_lattice", 24,
        {"einstein_ringmagnet": 4, "hqdm_coil": 2, "f_sc_metal_hydrogen": 4000, "void_essence": 2},
        {"sc_metal_hydrogen_ingot": 12, "quantum_flux_casing": 8, "quantum_entangle_coil": 4},
        ticks=40, gate="t_maxp10")
    rec("qtf_void_rank", "量子思维铸造厂 · 虚无精粹 + 秩数衍构 + 二向箔加速铸造", "q_thought_f", 24,
        {"ancient_will": 4, "ancient_legacy": 4, "f_quantum_sea_fluid": 4000},
        {"void_essence": 8, "rank_derivation_core": 8, "subspace_corridor_core": 8},
        ticks=35, gate="t_maxp10")

    # 4-Tier Quantum Entanglement Computer (Tier 23 -> 26)
    rec("qec_quant_1", "量子纠缠计算机 · 量子一纠缠逻辑核 (MAX+9)", "q_computer", 23,
        {"imaginary_4_circuit": 2, "world_bubble_sample": 4, "einstein_ringmagnet": 2, "f_quantum_sea_fluid": 2000},
        {"quantum_1_circuit": 4, "maxp9_circuit": 2}, ticks=35, gate="t_maxp9")
    rec("qec_quant_2", "量子纠缠计算机 · 量子二界跃并行阵 (MAX+10)", "q_computer", 24,
        {"quantum_1_circuit": 2, "sc_metal_hydrogen_ingot": 8, "quantum_flux_casing": 4, "void_essence": 2},
        {"quantum_2_circuit": 4, "maxp10_circuit": 2}, ticks=35, gate="t_maxp10")
    rec("qec_quant_3", "量子纠缠计算机 · 量子三千界运算体 (MAX+11)", "q_computer", 25,
        {"quantum_2_circuit": 2, "quantum_entangle_coil": 1, "rank_derivation_core": 2, "f_sc_metal_hydrogen": 4000},
        {"quantum_3_circuit": 4, "maxp11_circuit": 2}, ticks=35, gate="t_maxp11")
    rec("qec_quant_4", "量子纠缠计算机 · 量子四量子裁定主机 (MAX+12)", "q_computer", 26,
        {"quantum_3_circuit": 2, "divine_key_core": 4, "two_way_foil": 2, "finality_buffer_unit": 4},
        {"quantum_4_circuit": 4, "maxp12_circuit": 2}, ticks=40, gate="t_maxp12")

    # MAX+11..MAX+12 Divine Key Gallery & Finality Pressure Buffer
    rec("dkg_divine_keys", "神之键展示室 · 共鸣神之键核心 + 终焉压力缓冲基元", "divine_gallery", 25,
        {"ancient_will": 4, "ancient_legacy": 4, "artifact_void_archives": 2, "f_quantum_sea_fluid": 4000},
        {"divine_key_core": 8, "finality_buffer_unit": 8},
        ticks=35, gate="t_maxp11")
    rec("fpb_quantum_finale", "终焉压力缓冲阵 · 量子之海大爆发 (神之键+二向箔+终焉缓冲)", "finality_buf", 26,
        {"quantum_4_circuit": 1, "f_quantum_sea_fluid": 4000, "f_sc_metal_hydrogen": 4000},
        {"quantum_4_circuit": 1, "divine_key_core": 12, "finality_buffer_unit": 16, "two_way_foil": 8, "sc_metal_hydrogen_ingot": 24},
        ticks=35, gate="t_maxp12")

    # =========================================================================
    # 4. CHAPTER: SUPER-MAX PHASE 3 — 量子之海阶段 (10 quests)
    # =========================================================================
    chapter: Dict[str, Any] = {
        "id": "ch17_quantum",
        "index": 17,
        "tier": 26,
        "title": "✦ 超限篇 III · 量子之海阶段 (MAX+9~+12)",
        "sourceFile": "ch4_quantum (T23-26)",
        "status": "complete",
        "desc": "【超限扩展第 3 篇 · Tier 23–26（MAX+9 ~ MAX+12）】驶入无限世界泡漂浮的「量子之海」：启动第二神之键「千界一乘」与世界泡熔解回收炉，获取量子之海原液、超导金属氢与爱因斯坦环磁机 → 在量子级超导晶格工厂组装 220,000K 量子纠缠超导线圈 → 陈列「神之键展示室」并点燃 200 PEU/t 量子级崩坏能聚变环 → 完整推进四阶量子电路（量子一 → 量子四），建起终焉压力缓冲阵！",
        "quests": [
            {"id": "qsm3_train", "title": "进入量子阶段 · 第二神之键「千界一乘」", "desc": "建造千界一乘，穿梭万千世界泡采集世界泡样本、远古意志与量子之海原液！",
             "targets": [{"kind": "building", "id": "thousand_realms_train", "count": 1}, {"kind": "item", "id": "world_bubble_sample", "count": 8}, {"kind": "item", "id": "f_quantum_sea_fluid", "count": 6000}],
             "reward": {"world_bubble_sample": 8}},
            {"id": "qsm3_meltdown", "title": "世界泡熔解回收炉 · 超导金属氢与爱因斯坦环磁机", "desc": "建造世界泡熔解回收炉，回收远古传承、爱因斯坦环磁机与超导金属氢液！",
             "targets": [{"kind": "building", "id": "world_bubble_meltdown", "count": 1}, {"kind": "item", "id": "einstein_ringmagnet", "count": 6}, {"kind": "item", "id": "f_sc_metal_hydrogen", "count": 6000}],
             "reward": {"ancient_legacy": 8}},
            {"id": "qsm3_q_c1", "title": "量子纠缠计算机 · 量子一纠缠逻辑核 (MAX+9)", "desc": "建造量子纠缠计算机，演算出 MAX+9 阶量子一纠缠逻辑核！",
             "targets": [{"kind": "building", "id": "quantum_entangle_computer", "count": 1}, {"kind": "item", "id": "quantum_1_circuit", "count": 4}],
             "reward": {"quantum_1_circuit": 4}},
            {"id": "qsm3_sc_coil", "title": "量子级超导晶格工厂 · 220,000K 量子纠缠线圈 (MAX+10)", "desc": "建造量子级超导晶格工厂，压铸超导金属氢锭与 220,000K 量子纠缠超导线圈！",
             "targets": [{"kind": "building", "id": "quantum_sc_lattice_factory", "count": 1}, {"kind": "item", "id": "quantum_entangle_coil", "count": 4}],
             "reward": {"quantum_entangle_coil": 4}},
            {"id": "qsm3_thought_c2", "title": "量子思维铸造厂 & 量子二界跃并行阵 (MAX+10)", "desc": "建造量子思维铸造厂批量锻造虚无精粹，并升级至 MAX+10 阶量子二界跃并行阵！",
             "targets": [{"kind": "building", "id": "quantum_thought_forge", "count": 1}, {"kind": "item", "id": "quantum_2_circuit", "count": 4}],
             "reward": {"quantum_2_circuit": 4}},
            {"id": "qsm3_q_c3", "title": "量子三千界运算体 (MAX+11)", "desc": "结合秩数衍构核心与量子纠缠线圈，算出 MAX+11 阶量子三千界运算体！",
             "targets": [{"kind": "item", "id": "quantum_3_circuit", "count": 4}],
             "reward": {"quantum_3_circuit": 4}},
            {"id": "qsm3_divine_keys", "title": "神之键展示室 · 神之键核心与终焉缓冲基元", "desc": "建造神之键展示室，共鸣诸神之键凝练神之键核心与终焉压力缓冲基元！",
             "targets": [{"kind": "building", "id": "divine_key_gallery", "count": 1}, {"kind": "item", "id": "divine_key_core", "count": 8}, {"kind": "item", "id": "finality_buffer_unit", "count": 8}],
             "reward": {"divine_key_core": 8}},
            {"id": "qsm3_fusion_ring", "title": "量子级崩坏能聚变环 (200 PEU/t!)", "desc": "建造量子级崩坏能聚变环，以 200 PEU/t 量子聚变能源支撑终焉舰队！",
             "targets": [{"kind": "building", "id": "quantum_honkai_fusion_ring", "count": 1}],
             "reward": {"f_sc_metal_hydrogen": 8000}},
            {"id": "qsm3_q_c4", "title": "量子四量子裁定主机 (MAX+12) & 二向箔", "desc": "融合神之键核心与二向箔，铸造量子阶段巅峰电路——量子四量子裁定主机！",
             "targets": [{"kind": "item", "id": "quantum_4_circuit", "count": 4}, {"kind": "item", "id": "two_way_foil", "count": 4}],
             "reward": {"quantum_4_circuit": 4}},
            {"id": "qsm3_finality_buf", "title": "终焉压力缓冲阵 · 量子阶段毕业", "desc": "建造终焉压力缓冲阵，抵御终焉降临的压力，正式踏入 MAX+13 终焉圣殿！",
             "targets": [{"kind": "building", "id": "finality_pressure_buffer", "count": 1}],
             "reward": {"finality_buffer_unit": 16, "f_quantum_sea_fluid": 8000}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapter": chapter,
    }
