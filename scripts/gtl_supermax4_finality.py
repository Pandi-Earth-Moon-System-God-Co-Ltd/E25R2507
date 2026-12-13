"""Super-MAX Phase 4 Grand Finale: 终焉圣殿 & 终局审判 (MAX+13 -> MAX+16 · Tier 27-30).

Authentic GTL10 post-MAX grand finale structure covering:
- Fluids: 终焉虚空能流 (f_finality_void_flux), 大统一创世原液 (f_grand_convergence_fluid)
- Materials & Relics: 休伯利安舰载机壳, 终焉统御核心, 文明奇观奇点, 文明记忆结晶,
  存在证明铭牌, 命运丝线束, 终局共鸣印记, 毕业权限凭证, 终焉大统一线圈 (360,000K!)
- 4-Tier Finality Circuit Line:
  终焉一终序判定核 (MAX+13) -> 终焉二茧域集成阵 (MAX+14) -> 终焉三审判运算体 (MAX+15) -> 终焉四裁决主机 (MAX+16)
- 8 Grand Finale Megastructures:
  休伯利安号, 终焉级文明构造工场, 终焉级材料终极锻造厅, 崩坏能终极聚变核心 (Generator 80 EEU/t!),
  文明奇观总控圣殿, 命运织布机 & 文明审判回廊, 大统一祭坛, 毕业权限校验圣坛

Icons:
- 100% LGPL-3.0 GTCEu 1.4.4 tinted pixel-art overlays (zero ARR binary assets copied).
"""

from typing import Any, Callable, Dict, List, Tuple


def _tva(t: int) -> float:
    return float(max(7, (8 * (4 ** t) * 15) // 16))


def get_supermax4_finality_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    max_c = "assets/gtceu/textures/block/casings/voltage/max/side.png"
    ht_c = "assets/gtceu/textures/block/casings/gcym/high_temperature_smelting_casing.png"
    laser_c = "assets/gtceu/textures/block/casings/gcym/laser_safe_engraving_casing.png"
    asm_c = "assets/gtceu/textures/block/casings/gcym/large_scale_assembling_casing.png"
    atomic_c = "assets/gtceu/textures/block/casings/gcym/atomic_casing.png"
    fusion_c3 = "assets/gtceu/textures/block/casings/fusion/fusion_casing_mk3.png"
    vib_c = "assets/gtceu/textures/block/casings/gcym/vibration_safe_casing.png"

    # =========================================================================
    # 1. PHASE 4 ITEMS, FLUIDS, 360K COIL & 4-TIER FINALITY CIRCUITS (15 items)
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # Fluids (2)
        ("f_finality_void_flux", "终焉虚空能流 (mB)", "fluid", True, "f:gtl_ext:finality_void_flux",
         ("proc", "fluid", "#ff4898")),
        ("f_grand_convergence_fluid", "大统一创世原液 (mB)", "fluid", True, "f:gtl_ext:grand_convergence_fluid",
         ("proc", "fluid", "#fff4b0")),

        # Finality Relics & 360,000K Ultimate Coil (9)
        ("hyperion_ship_casing", "休伯利安舰载机壳", "component", False, "gtl_ext:casing_finality_hyperion",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/max/side.png", "#ff88c8")),
        ("finality_dominion_core", "终焉统御核心", "component", False, "gtl_ext:finality_dominion_core",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ff50a8")),
        ("civilization_wonder_singularity", "文明奇观奇点", "component", False, "gtl_ext:civilization_wonder_singularity",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#ffd870")),
        ("civilization_memory_crystal", "文明记忆结晶", "component", False, "gtl_ext:civilization_memory_crystal",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#98e8ff")),
        ("proof_of_existence_tablet", "存在证明铭牌", "component", False, "gtl_ext:proof_of_existence_tablet",
         ("gt_tint", "assets/gtceu/textures/item/data_orb.png", "#fff0a8")),
        ("destiny_thread_bundle", "命运丝线束", "component", False, "gtl_ext:destiny_thread_bundle",
         ("gt_tint", "assets/gtceu/textures/item/data_stick.png", "#ffa8f0")),
        ("endgame_resonance_sigil", "终局共鸣印记", "component", False, "gtl_ext:endgame_resonance_sigil",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ffe880")),
        ("graduation_authority_token", "毕业权限凭证 (全文明大毕业!)", "component", False, "gtl_ext:graduation_authority_token",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ffffff")),
        ("finality_convergence_coil", "终焉大统一线圈 (360,000K 终极线圈!)", "component", False, "gtl_ext:coil_finality_convergence",
         ("gt_tint", "assets/gtceu/textures/block/casings/coils/machine_coil_tritanium.png", "#ff70d8")),

        # 4-Tier Finality Circuit Line (Tier 27-30 · MAX+13..MAX+16)
        ("finality_1_circuit", "终焉一终序判定核 (MAX+13 电路)", "circuit", False, "gtl_ext:finality_1_processor",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor.png", "#ff78b8")),
        ("finality_2_circuit", "终焉二茧域集成阵 (MAX+14 电路)", "circuit", False, "gtl_ext:finality_2_assembly",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor_assembly.png", "#ff5090")),
        ("finality_3_circuit", "终焉三审判运算体 (MAX+15 电路)", "circuit", False, "gtl_ext:finality_3_computer",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor_computer.png", "#ffd068")),
        ("finality_4_circuit", "终焉四裁决主机 (MAX+16 终极电路!)", "circuit", False, "gtl_ext:finality_4_mainframe",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor_mainframe.png", "#ffffff")),
    ]

    # =========================================================================
    # 2. PHASE 4 GRAND FINALE MEGASTRUCTURES (8 buildings, Tier 27-30)
    # =========================================================================
    buildings: List[Tuple] = [
        ("hyperion_flagship", "休伯利安号 (MAX+13 · 舰载文明总旗舰)", "endgame", "machine", "hyperion_ship", 30, "hyp_void_dominion", "t_maxp13",
         {"max_hull": 8, "quantum_4_circuit": 4, "finality_buffer_unit": 8, "quantum_weaver_core": 2},
         "文明星舰旗舰「休伯利安号」· 统合舰载终焉观测穹顶与神之键圣龛，铸造休伯利安机壳、终焉统御核心与终焉虚空能流！",
         ("mach", max_c, "assets/gtceu/textures/block/multiblock/assembly_line/overlay_front.png", (255, 130, 210), (140, 225, 255)), None),

        ("finality_civilization_works", "终焉级文明构造工场 (MAX+13~+16 电路)", "endgame", "machine", "finality_works", 30, "fcw_fin_1", "t_maxp13",
         {"max_hull": 8, "hyperion_ship_casing": 6, "finality_dominion_core": 4, "maxp13_circuit": 2},
         "终焉阶段核心电路工场 · 完整构筑四阶终焉电路：终焉一 → 终焉二 → 终焉三 → 终焉四裁决主机！",
         ("mach", asm_c, "assets/gtceu/textures/block/multiblock/gcym/large_assembler/overlay_front.png", (255, 110, 185), (255, 225, 130)), None),

        ("finality_ultimate_forge", "终焉级材料终极锻造厅 (MAX+14 · 360,000K 线圈)", "endgame", "machine", "finality_forge", 30, "fuf_360k_coil", "t_maxp14",
         {"max_hull": 8, "finality_dominion_core": 6, "finality_1_circuit": 4, "eternity_module_core": 2},
         "以终焉之火锻造 360,000K 终焉大统一线圈（全游戏最高温终极线圈！）、文明奇观奇点与文明记忆结晶！",
         ("mach", ht_c, "assets/gtceu/textures/block/multiblock/gcym/mega_blast_furnace/overlay_front.png", (255, 135, 195), (255, 235, 125)), None),

        ("honkai_ultimate_fusion_core", "崩坏能终极聚变核心 (MAX+14 · 80 EEU/t 终焉能源!)", "power", "generator", "honkai_ult_fusion", 30, "", "t_maxp14",
         {"max_hull": 8, "finality_convergence_coil": 4, "finality_2_circuit": 2, "civilization_wonder_singularity": 4},
         "终焉级双能源湮灭聚变总站 · 消耗终焉虚空能流与大统一原液/量子原液，爆发 80 EEU/t (8.0e19 EU/t) 创世电力！",
         ("mach", fusion_c3, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front.png", (255, 95, 195), (255, 240, 145)),
         {"fuel": {"f_finality_void_flux": 200, "f_quantum_sea_fluid": 200}, "eu_per_tick": 8.0e19}),

        ("civilization_wonder_sanctum", "文明奇观总控圣殿 (MAX+15)", "endgame", "machine", "wonder_sanctum", 30, "cws_proof_destiny", "t_maxp15",
         {"max_hull": 8, "civilization_wonder_singularity": 6, "civilization_memory_crystal": 6, "finality_2_circuit": 4},
         "汇聚文明星环校验塔、存在证明纪念碑与神之键大圣堂 · 凝练存在证明铭牌与命运丝线束！",
         ("mach", vib_c, "assets/gtceu/textures/block/machines/world_accelerator/overlay_front.png", (255, 235, 150), (255, 145, 225)), None),

        ("destiny_loom_corridor", "命运织布机 & 文明审判回廊 (MAX+15)", "endgame", "machine", "destiny_loom", 30, "dlc_grand_fluid", "t_maxp15",
         {"max_hull": 8, "proof_of_existence_tablet": 4, "destiny_thread_bundle": 4, "finality_3_circuit": 2},
         "在文明审判回廊中操作命运织布机 · 编织大统一创世原液、终局共鸣印记与原初创世奇点！",
         ("mach", laser_c, "assets/gtceu/textures/block/multiblock/gcym/large_engraving_laser/overlay_front.png", (255, 215, 245), (255, 220, 105)), None),

        ("grand_convergence_altar", "大统一祭坛 (MAX+16 · 终焉大统一)", "endgame", "machine", "grand_altar", 30, "gca_authority_crown", "t_maxp16",
         {"max_hull": 16, "endgame_resonance_sigil": 6, "finality_convergence_coil": 4, "finality_4_circuit": 4},
         "跨越海渊、虚数、量子、终焉四大纪元的最高奇观 · 凝聚大统一创世原液，锻造毕业权限凭证与 MAX+16 终极创世冠冕！",
         ("mach", atomic_c, "assets/gtceu/textures/block/machines/world_accelerator_te/overlay_front.png", (255, 250, 215), (255, 175, 240)), None),

        ("graduation_verification_altar", "毕业权限校验圣坛 (MAX+16 · 全游大毕业!)", "endgame", "machine", "grad_altar", 30, "gva_true_graduation", "t_maxp16",
         {"max_hull": 16, "graduation_authority_token": 4, "max16_omega_crown": 2, "finality_4_circuit": 4},
         "面向整座宇宙的最终毕业校验圣坛 · 点亮无限工业 + GTL十周目全 25 章满贯终极荣耀！",
         ("mach", fusion_c3, "assets/gtceu/textures/block/machines/world_accelerator_te/overlay_front.png", (255, 255, 240), (255, 215, 95)), None),
    ]

    # =========================================================================
    # 3. RECIPES (14 recipes, 100% reachable across MAX+13 -> MAX+16)
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, ticks=35, gate="t_maxp13", src="超限·终焉"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier, "gate": gate,
            "input": inp, "output": out, "eut": _tva(tier), "steam": 0,
            "ticks": ticks, "seconds": max(0.6, round(ticks / 20.0, 2)),
            "circuit": None, "blastTemp": None, "chance": [], "source": src,
        })

    # MAX+13 Hyperion Flagship
    rec("hyp_void_dominion", "休伯利安号 · 休伯利安机壳 + 终焉统御核心 + 终焉虚空能流", "hyperion_ship", 27,
        {"finality_buffer_unit": 4, "divine_key_core": 4, "f_quantum_sea_fluid": 4000, "f_sc_metal_hydrogen": 4000},
        {"hyperion_ship_casing": 8, "finality_dominion_core": 8, "f_finality_void_flux": 6000},
        ticks=35, gate="t_maxp13")

    # MAX+14 Ultimate Material Forge & 360,000K Coil
    rec("fuf_360k_coil", "终焉级材料终极锻造厅 · 360,000K 终焉大统一线圈 + 文明奇观奇点 + 记忆结晶", "finality_forge", 28,
        {"hyperion_ship_casing": 4, "finality_dominion_core": 4, "quantum_entangle_coil": 2, "f_finality_void_flux": 4000},
        {"finality_convergence_coil": 4, "civilization_wonder_singularity": 8, "civilization_memory_crystal": 8},
        ticks=40, gate="t_maxp14")

    # 4-Tier Finality Civilization Works (Tier 27 -> 30)
    rec("fcw_fin_1", "终焉文明构造 · 终焉一终序判定核 (MAX+13)", "finality_works", 27,
        {"quantum_4_circuit": 2, "hyperion_ship_casing": 4, "finality_dominion_core": 2, "f_finality_void_flux": 2000},
        {"finality_1_circuit": 4, "maxp13_circuit": 2}, ticks=35, gate="t_maxp13")
    rec("fcw_fin_2", "终焉文明构造 · 终焉二茧域集成阵 (MAX+14)", "finality_works", 28,
        {"finality_1_circuit": 2, "civilization_wonder_singularity": 4, "eternity_module_core": 2, "finality_convergence_coil": 1},
        {"finality_2_circuit": 4, "maxp14_circuit": 2}, ticks=35, gate="t_maxp14")
    rec("fcw_fin_3", "终焉文明构造 · 终焉三审判运算体 (MAX+15)", "finality_works", 29,
        {"finality_2_circuit": 2, "proof_of_existence_tablet": 4, "genesis_singularity": 2, "f_finality_void_flux": 4000},
        {"finality_3_circuit": 4, "maxp15_circuit": 2}, ticks=35, gate="t_maxp15")
    rec("fcw_fin_4", "终焉文明构造 · 终焉四裁决主机 (MAX+16 终极电路!)", "finality_works", 30,
        {"finality_3_circuit": 2, "endgame_resonance_sigil": 4, "finality_convergence_coil": 2, "f_grand_convergence_fluid": 4000},
        {"finality_4_circuit": 4, "maxp16_circuit": 2}, ticks=40, gate="t_maxp16")

    # MAX+15 Wonder Sanctum & Destiny Loom
    rec("cws_proof_destiny", "文明奇观总控圣殿 · 存在证明铭牌 + 命运丝线束", "wonder_sanctum", 29,
        {"civilization_wonder_singularity": 4, "civilization_memory_crystal": 4, "artifact_void_archives": 2, "f_finality_void_flux": 4000},
        {"proof_of_existence_tablet": 8, "destiny_thread_bundle": 8},
        ticks=35, gate="t_maxp15")
    rec("dlc_grand_fluid", "命运织布机 · 大统一创世原液 + 终局共鸣印记 + 原初创世奇点", "destiny_loom", 29,
        {"proof_of_existence_tablet": 4, "destiny_thread_bundle": 4, "eternity_module_core": 2, "f_finality_void_flux": 4000},
        {"f_grand_convergence_fluid": 6000, "endgame_resonance_sigil": 8, "genesis_singularity": 8},
        ticks=35, gate="t_maxp15")

    # MAX+16 Grand Convergence Altar & Graduation Verification Altar
    rec("gca_authority_crown", "大统一祭坛 · 毕业权限凭证 + MAX+16 终极创世冠冕", "grand_altar", 30,
        {"endgame_resonance_sigil": 4, "finality_4_circuit": 2, "genesis_singularity": 4, "f_grand_convergence_fluid": 4000},
        {"graduation_authority_token": 4, "max16_omega_crown": 4, "maxp16_circuit": 4},
        ticks=40, gate="t_maxp16")
    rec("gva_true_graduation", "毕业权限校验圣坛 · 终极文明大毕业礼赞!", "grad_altar", 30,
        {"graduation_authority_token": 1, "max16_omega_crown": 1, "f_grand_convergence_fluid": 2000},
        {"graduation_authority_token": 2, "max16_omega_crown": 2, "fishbig_plush": 2, "finality_4_circuit": 2},
        ticks=30, gate="t_maxp16")

    # =========================================================================
    # 4. CHAPTER: SUPER-MAX PHASE 4 — 终焉圣殿 & 终局审判 (10 quests)
    # =========================================================================
    chapter: Dict[str, Any] = {
        "id": "ch18_finality",
        "index": 18,
        "tier": 30,
        "title": "✦ 超限篇 IV · 终焉圣殿 & 终局审判 (MAX+13~+16)",
        "sourceFile": "ch5_finality + ch6_finale (T27-30)",
        "status": "complete",
        "desc": "【超限扩展终章 · Tier 27–30（MAX+13 ~ MAX+16）】登临终焉圣殿、迎接最终审判：启航星舰旗舰「休伯利安号」提取终焉虚空能流 → 在终焉级材料锻造厅铸出全游戏最高温 360,000K 终焉大统一线圈 → 点燃 80 EEU/t 崩坏能终极聚变核心 → 完整推进四阶终焉电路（终焉一 → 终焉四裁决主机）→ 在文明奇观总控圣殿与命运织布机编织大统一创世原液 → 踏上大统一祭坛与毕业权限校验圣坛，加冕 MAX+16 终极毕业荣耀！",
        "quests": [
            {"id": "qsm4_hyperion", "title": "进入终焉阶段 · 星舰旗舰「休伯利安号」(MAX+13)", "desc": "建造休伯利安号，铸造休伯利安舰载机壳、终焉统御核心与终焉虚空能流！",
             "targets": [{"kind": "building", "id": "hyperion_flagship", "count": 1}, {"kind": "item", "id": "finality_dominion_core", "count": 8}, {"kind": "item", "id": "f_finality_void_flux", "count": 6000}],
             "reward": {"hyperion_ship_casing": 8}},
            {"id": "qsm4_fin_c1", "title": "终焉级文明构造工场 · 终焉一终序判定核 (MAX+13)", "desc": "建造终焉级文明构造工场，构筑 MAX+13 阶终焉一终序判定核！",
             "targets": [{"kind": "building", "id": "finality_civilization_works", "count": 1}, {"kind": "item", "id": "finality_1_circuit", "count": 4}],
             "reward": {"finality_1_circuit": 4}},
            {"id": "qsm4_360k_coil", "title": "终焉级材料终极锻造厅 · 360,000K 终焉大统一线圈 (MAX+14)", "desc": "建造终焉级材料终极锻造厅，锻出全游戏最高温 360,000K 终焉大统一线圈与文明奇观奇点！",
             "targets": [{"kind": "building", "id": "finality_ultimate_forge", "count": 1}, {"kind": "item", "id": "finality_convergence_coil", "count": 4}, {"kind": "item", "id": "civilization_wonder_singularity", "count": 8}],
             "reward": {"finality_convergence_coil": 4}},
            {"id": "qsm4_fin_c2", "title": "终焉二茧域集成阵 (MAX+14)", "desc": "结合因果永恒核心与终焉大统一线圈，合成 MAX+14 阶终焉二茧域集成阵！",
             "targets": [{"kind": "item", "id": "finality_2_circuit", "count": 4}],
             "reward": {"finality_2_circuit": 4}},
            {"id": "qsm4_ult_fusion", "title": "崩坏能终极聚变核心 (80 EEU/t 创世能源!)", "desc": "建造崩坏能终极聚变核心，以 80 EEU/t 磅礴创世电力点亮终焉圣殿！",
             "targets": [{"kind": "building", "id": "honkai_ultimate_fusion_core", "count": 1}],
             "reward": {"f_finality_void_flux": 8000}},
            {"id": "qsm4_wonder_sanctum", "title": "文明奇观总控圣殿 · 存在证明与命运丝线 (MAX+15)", "desc": "建造文明奇观总控圣殿，凝练存在证明铭牌与命运丝线束！",
             "targets": [{"kind": "building", "id": "civilization_wonder_sanctum", "count": 1}, {"kind": "item", "id": "proof_of_existence_tablet", "count": 8}, {"kind": "item", "id": "destiny_thread_bundle", "count": 8}],
             "reward": {"proof_of_existence_tablet": 8}},
            {"id": "qsm4_destiny_loom", "title": "命运织布机 & 终焉三审判运算体 (MAX+15)", "desc": "建造命运织布机编织大统一创世原液与终局共鸣印记，并合成 MAX+15 终焉三审判运算体！",
             "targets": [{"kind": "building", "id": "destiny_loom_corridor", "count": 1}, {"kind": "item", "id": "f_grand_convergence_fluid", "count": 6000}, {"kind": "item", "id": "finality_3_circuit", "count": 4}],
             "reward": {"endgame_resonance_sigil": 8}},
            {"id": "qsm4_fin_c4", "title": "终焉四裁决主机 (MAX+16 终极电路!)", "desc": "以大统一创世原液与终局共鸣印记铸出全游戏最高阶电路——终焉四裁决主机！",
             "targets": [{"kind": "item", "id": "finality_4_circuit", "count": 4}],
             "reward": {"finality_4_circuit": 4}},
            {"id": "qsm4_grand_altar", "title": "大统一祭坛 · 毕业权限凭证 & MAX+16 终极创世冠冕", "desc": "建造大统一祭坛，融合四大超限纪元之力锻造毕业权限凭证与 MAX+16 终极创世冠冕！",
             "targets": [{"kind": "building", "id": "grand_convergence_altar", "count": 1}, {"kind": "item", "id": "graduation_authority_token", "count": 4}, {"kind": "item", "id": "max16_omega_crown", "count": 2}],
             "reward": {"graduation_authority_token": 4}},
            {"id": "qsm4_graduation", "title": "毕业权限校验圣坛 · 迈向终局 (全 24 章大满贯!)", "desc": "建造毕业权限校验圣坛完成最终校验！从 ULV 原始蒸汽到 MAX+16 终焉大统一，祝贺你们小组完成整座无限工业宇宙！",
             "targets": [{"kind": "building", "id": "graduation_verification_altar", "count": 1}],
             "reward": {"max16_omega_crown": 4, "fishbig_plush": 4, "finality_4_circuit": 4}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapter": chapter,
    }
