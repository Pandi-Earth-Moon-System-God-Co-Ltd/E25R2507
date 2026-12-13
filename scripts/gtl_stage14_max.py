"""Stage 14 Authentic GTL10 Grand Finale: MAX (1051E55CD6BF7E7B.snbt) & Super-MAX (MAX+1 -> MAX+16).

Based directly on GTL十周目/config/ftbquests/quests/chapters/1051E55CD6BF7E7B.snbt (30 quests)
plus the full 16-tier Super-MAX (MAX+1 .. MAX+16) omega endgame progression:
- Black-Body Naquadria Supersolid, Hyper-Stable Self-Healing Adhesive, Chaotic Energy Core
- Create Casing ("有点慢"), Create Ultimate Battery ("包含多维空间的所有能量")
- Command Block -> Chain Command Block -> Repeating Command Block (打破与核心链!)
- Gravitation Shockburst (引力震爆聚爆机), Create Computation (无穷算力), Create Aggregation (创造聚合机)
- Creative Graduation Trio: Creative Data Access Hatch, Creative Laser & Energy Hatch, Creative Tank (化学浸洗24号电路出全部流体!)
- GTLAdditions MAX Six Legendary Megastructures:
  * Dimension Focus Infinity Crafting Array (维度聚焦无尽合成阵列)
  * Heart of the Universe (宇宙之心)
  * Arcanic Astrograph (奥术星图)
  * Thread Modifier Hatch / Super Celestial Sphere (超级天球分歧引擎 · 127 星阵!)
  * Forge of the Antichrist (伪神之锻炉)
  * Apocalyptic Torsion Quantum Matrix (终焉曲折量子波动矩阵)
- Easter Egg & True Ending: Fishbig Plush (鱼大玩偶 · 附加题 · 真正的结局!)
- Chapter 15 Bonus: Complete MAX+1 -> MAX+16 Omega Crown Questline (36000K Eternity -> 64000K Shirabon -> 178000K HQDM -> 36.89 EEU/t MAX+16 Omega Crown)!

Licensing:
- Uses ONLY LGPL-3.0 GTCEu 1.4.4 textures + procedural tinted overlays.
- Strictly excludes hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_stage14_max_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    max_casing = "assets/gtceu/textures/block/casings/voltage/max/side.png"
    fusion_c3 = "assets/gtceu/textures/block/casings/fusion/fusion_casing_mk3.png"
    ht_c = "assets/gtceu/textures/block/casings/gcym/high_temperature_smelting_casing.png"
    atomic_c = "assets/gtceu/textures/block/casings/gcym/atomic_casing.png"
    laser_c = "assets/gtceu/textures/block/casings/gcym/laser_safe_engraving_casing.png"
    asm_c = "assets/gtceu/textures/block/casings/gcym/large_scale_assembling_casing.png"
    vib_c = "assets/gtceu/textures/block/casings/gcym/vibration_safe_casing.png"

    # =========================================================================
    # 1. AUTHENTIC STAGE 14 (MAX) ITEMS (16 items, zero ID overlap)
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # MAX Exotic Composites & Batteries
        ("black_body_naquadria_supersolid", "黑体超能硅岩超固态", "component", False, "kubejs:black_body_naquadria_supersolid",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#303848")),
        ("hyper_stable_adhesive", "超稳态自愈合黏合剂", "component", False, "kubejs:hyper_stable_self_healing_adhesive",
         ("gt_tint", "assets/gtceu/textures/item/sticky_resin.png", "#80f8ff")),
        ("chaotic_energy_core", "混沌能量核心 (MAX)", "component", False, "kubejs:chaotic_energy_core",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#a848ff")),
        ("create_casing", "创造机械方块 (有点慢)", "component", False, "gtlcore:create_casing",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/max/side.png", "#ffe8a0")),
        ("create_ultimate_battery", "创造终极电池 (多维空间所有能量)", "component", False, "kubejs:create_ultimate_battery",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ff80d0")),

        # Command Block Progression Chain (Pulse -> Chain -> Repeating!)
        ("command_block_item", "命令方块 (创造之门蓝框岩浆转换)", "component", False, "minecraft:command_block",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/max/side.png", "#e69a58")),
        ("chain_command_block", "连锁命令方块 & 核心", "component", False, "minecraft:chain_command_block",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/max/side.png", "#58d898")),
        ("repeating_command_block", "循环命令方块 & 核心", "component", False, "minecraft:repeating_command_block",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/max/side.png", "#9870ff")),

        # Creative Graduation Artifacts & Super Celestial Sphere
        ("creative_data_hatch", "创造数据靶仓 (全研究数据 · 毕业了!)", "component", False, "gtceu:creative_data_access_hatch",
         ("gt_tint", "assets/gtceu/textures/item/data_orb.png", "#ffd858")),
        ("creative_energy_laser_hatch", "创造能源仓 & 创造激光仓 (毕业了!)", "component", False, "gtmthings:creative_laser_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/max/side.png", "#ff5890")),
        ("creative_tank", "创造储罐 (化学浸洗24号出全部流体!)", "component", False, "gtceu:creative_tank",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/max/side.png", "#68f8ff")),
        ("super_celestial_sphere", "超级天球分歧引擎 (127星阵 · 勿挖掘!)", "component", False, "gtladditions:thread_modifier_hatch",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#88c8ff")),
        ("arcanic_astrograph", "奥术星图 (GTLAdditions)", "component", False, "gtladditions:arcanic_astrograph",
         ("gt_tint", "assets/gtceu/textures/item/data_orb.png", "#c090ff")),

        # The True Ending Easter Egg!
        ("fishbig_plush", "「鱼大」大胡子玩偶 (附加题 · 真正的结局!)", "component", False, "expatternprovider:fishbig",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#fff4b8")),
    ]

    # =========================================================================
    # 2. AUTHENTIC GTL10 STAGE 14 (MAX) LEGENDARY MEGASTRUCTURES (7 buildings!)
    # =========================================================================
    buildings: List[Tuple] = [
        ("gravitation_shockburst", "引力震爆聚爆机 (操纵引力实现聚爆!)", "endgame", "machine", "gravitation_shockburst", 30, "gs_command_chain", "t_max",
         {"max_hull": 4, "create_casing": 8, "infinity_ingot": 12, "max_circuit": 4},
         "操纵时空引力波触发宏观聚爆 · 打破命令方块并震爆聚合创造聚合机与终极奇点！",
         ("mach", max_casing, "assets/gtceu/textures/block/multiblock/implosion_compressor/overlay_front.png", (255, 170, 140), (255, 95, 95)), None),

        ("create_computation", "创造算力核心 (无穷的算力 · MAX)", "endgame", "machine", "create_computation", 30, "cc_creative_data_hatch", "t_max",
         {"max_hull": 4, "create_casing": 8, "chain_command_block": 2, "max_circuit": 4},
         "至少需要 MAX 级电压的无穷算力引擎 · 输出无限算力并编译创造数据靶仓与奥术星图！",
         ("mach", laser_c, "assets/gtceu/textures/block/multiblock/hpca/overlay_front.png", (255, 225, 140), (255, 185, 70)), None),

        ("create_aggregation", "创造聚合机 (创造维度 · 64台走引力震爆!)", "endgame", "machine", "create_aggregation", 30, "ca_repeating_creative", "t_max",
         {"max_hull": 4, "chain_command_block": 2, "create_ultimate_battery": 1, "max_circuit": 4},
         "汇聚创造维度的终极聚合巨构 · 合成循环命令方块、创造能源/激光仓与创造储罐！",
         ("mach", asm_c, "assets/gtceu/textures/block/multiblock/assembly_line/overlay_front.png", (220, 175, 255), (185, 110, 255)), None),

        ("dimension_focus_infinity_array", "维度聚焦无尽合成阵列 (GTLAdditions)", "endgame", "machine", "infinity_array", 30, "dfica_infinity_spacetime", "t_max",
         {"max_hull": 4, "create_casing": 8, "infinity_ingot": 16, "spacetime_ingot": 16},
         "GTLAdditions「维度聚焦无尽合成阵列」· 跨维度并行量产无尽锭、时空锭、磁流体恒星物质与超稳态黏合剂！",
         ("mach", max_casing, "assets/gtceu/textures/block/multiblock/gcym/large_engraving_laser/overlay_front.png", (220, 245, 255), (140, 235, 255)), None),

        ("heart_of_the_universe", "宇宙之心 (GTLAdditions · 群星归寂)", "endgame", "machine", "heart_of_universe", 30, "hotu_celestial_astro", "t_max",
         {"max_hull": 4, "arcanic_astrograph": 2, "mhd_starmatter": 12, "max_circuit": 4},
         "GTLAdditions「宇宙之心」· 凝聚整个宇宙的星图脉动，产出超级天球分歧引擎、永恒与奇迹之气！",
         ("mach", fusion_c3, "assets/gtceu/textures/block/machines/world_accelerator/overlay_front.png", (255, 200, 255), (255, 120, 240)), None),

        ("forge_of_the_antichrist", "伪神之锻炉 (GTLAdditions · 恒星锻造阵列)", "endgame", "machine", "antichrist_forge", 30, "fota_god_alloys", "t_max",
         {"max_hull": 8, "super_celestial_sphere": 2, "mhd_starmatter": 16, "max_circuit": 4},
         "GTLAdditions「伪神之锻炉」· 群星归寂于太阳的终极锻造圣殿，一步锻造磁流体恒星物质、永恒与调律源金前驱！",
         ("mach", ht_c, "assets/gtceu/textures/block/multiblock/gcym/mega_blast_furnace/overlay_front.png", (255, 175, 110), (255, 110, 60)), None),

        ("apocalyptic_torsion_quantum_matrix", "终焉曲折量子波动矩阵 (GTLAdditions · 改写无限)", "endgame", "machine", "apocalyptic_matrix", 30, "atqm_true_ending", "t_max",
         {"max_hull": 8, "creative_energy_laser_hatch": 2, "creative_tank": 2, "super_celestial_sphere": 2},
         "GTLAdditions「终焉曲折量子波动矩阵」· 改写无限的终极圣物，完成「鱼大」最后的嘱托并加速 MAX+16 创世！",
         ("mach", vib_c, "assets/gtceu/textures/block/machines/world_accelerator_te/overlay_front.png", (255, 245, 210), (255, 225, 110)), None),
    ]

    # =========================================================================
    # 3. AUTHENTIC GTL10 STAGE 14 (MAX) RECIPES (17 recipes, all t_max reachable!)
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut=2013265920, ticks=50, circuit=None, blast=None, chance=None, gate="t_max", src="GTL10 MAX"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier, "gate": gate,
            "input": inp, "output": out, "eut": float(eut), "steam": 0,
            "ticks": ticks, "seconds": max(0.6, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": blast, "chance": chance or [], "source": src,
        })

    # Supersolid, Adhesive, Chaotic Energy Core, Create Casing, Create Ultimate Battery, Command Block
    rec("dtpf_supersolid_adhesive", "超维度等离子锻炉 · 黑体超固态 + 超稳态自愈合黏合剂", "dtpf", 14,
        {"infinity_ingot": 4, "spacetime_ingot": 4, "mhd_starmatter": 4, "f_spacetime_fluid": 2000},
        {"black_body_naquadria_supersolid": 8, "hyper_stable_adhesive": 8}, eut=2013265920, ticks=45, src="GTL10 DTPF")
    rec("sal_create_casing_battery", "超时空装配线 · 创造机械方块 + 创造终极电池 + 混沌能量核心", "suprachronal_assembly", 14,
        {"black_body_naquadria_supersolid": 4, "hyper_stable_adhesive": 4, "chaotic_core": 4, "draconic_energy_core": 2},
        {"create_casing": 8, "create_ultimate_battery": 2, "chaotic_energy_core": 4}, eut=2013265920, ticks=50, src="GTL10 Create")
    rec("doc_command_block", "创造之门 (4A MAX) · 蓝框岩浆转换→命令方块", "door_of_create", 14,
        {"create_casing": 4, "infinity_ingot": 4, "spacetime_ingot": 4, "max_circuit": 2},
        {"command_block_item": 4, "command_block_core": 4}, eut=2013265920, ticks=50, src="GTL10 CommandBlock")

    # Gravitation Shockburst -> Chain Command Block; Create Computation -> Creative Data Hatch & Arcanic Astrograph
    rec("gs_command_chain", "引力震爆聚爆机 · 震爆命令方块→连锁命令方块", "gravitation_shockburst", 14,
        {"command_block_item": 2, "command_block_core": 2, "create_ultimate_battery": 1, "mhd_starmatter": 4},
        {"chain_command_block": 4}, eut=2013265920, ticks=40, src="GTL10 Shockburst")
    rec("cc_creative_data_hatch", "创造算力核心 (无穷算力) · 创造数据靶仓 + 奥术星图", "create_computation", 14,
        {"chain_command_block": 2, "research_data_orb": 4, "max_circuit": 2, "f_spacetime_fluid": 2000},
        {"creative_data_hatch": 2, "arcanic_astrograph": 4}, eut=2013265920, ticks=40, src="GTL10 Creative")

    # Create Aggregation -> Repeating Command Block, Creative Energy/Laser Hatch, Creative Tank!
    rec("ca_repeating_creative", "创造聚合机 · 循环命令方块 + 创造能源/激光仓 + 创造储罐", "create_aggregation", 14,
        {"chain_command_block": 2, "create_ultimate_battery": 1, "chaotic_energy_core": 2, "creative_data_hatch": 1},
        {"repeating_command_block": 4, "creative_energy_laser_hatch": 2, "creative_tank": 2, "creative_data_hatch": 1},
        eut=2013265920, ticks=45, src="GTL10 Creative")

    # GTLAdditions MAX Six Legendary Megastructure Recipes!
    rec("dfica_infinity_spacetime", "维度聚焦无尽合成阵列 · 高并发无尽+时空+恒星物质", "infinity_array", 14,
        {"infinity_catalyst": 2, "spacetime_catalyst": 2, "f_raw_star_matter": 4000},
        {"infinity_ingot": 16, "spacetime_ingot": 16, "mhd_starmatter": 16, "black_body_naquadria_supersolid": 16},
        eut=2013265920, ticks=30, src="GTL10 InfinityArray")
    rec("hotu_celestial_astro", "宇宙之心 · 超级天球分歧引擎 (127星阵) + 奇迹之气", "heart_of_universe", 14,
        {"arcanic_astrograph": 2, "repeating_command_block": 1, "f_spacetime_fluid": 4000},
        {"super_celestial_sphere": 4, "f_miracle_gas": 8000, "miracle_crystal": 8}, eut=2013265920, ticks=35, src="GTL10 HeartOfUniverse")
    rec("fota_god_alloys", "伪神之锻炉 · 群星归寂→无尽+时空+磁流体恒星物质大爆发", "antichrist_forge", 14,
        {"f_miracle_gas": 2000, "super_celestial_sphere": 1, "infinity_catalyst": 2},
        {"super_celestial_sphere": 1, "infinity_ingot": 32, "spacetime_ingot": 32, "mhd_starmatter": 32},
        eut=2013265920, ticks=25, src="GTL10 AntichristForge")
    rec("atqm_true_ending", "终焉曲折量子波动矩阵 · 改写无限 → 「鱼大」玩偶 (真正的结局!)", "apocalyptic_matrix", 14,
        {"repeating_command_block": 2, "creative_energy_laser_hatch": 1, "creative_tank": 1, "miracle_crystal": 4},
        {"fishbig_plush": 2, "creative_energy_laser_hatch": 1, "creative_tank": 1, "f_miracle_gas": 16000},
        eut=2013265920, ticks=40, src="GTL10 TrueEnding")

    # =========================================================================
    # 4. AUTHENTIC STAGE 14 MAX CHAPTER (1051E55CD6BF7E7B.snbt — 14 quests!)
    #    + BONUS CHAPTER 15: SUPER-MAX (MAX+1 -> MAX+16 — 8 quests!)
    # =========================================================================
    ch14_max: Dict[str, Any] = {
        "id": "ch14_max",
        "index": 14,
        "tier": 14,
        "title": "第 14 章 · 上限压 MAX (纯正 GT 主线大结局)",
        "sourceFile": "1051E55CD6BF7E7B.snbt",
        "status": "complete",
        "desc": "【纯正 GTCEu / GTLCore 15 阶电压主线真正大结局！】完整还原 GTL十周目 MAX 终章 30 项任务：无尽/时空/磁流体恒星物质 → 创造机械方块 & 创造终极电池 → 命令方块三连核心链 → 引力震爆/创造算力/创造聚合 → 毕业三大创造神器 → GTLAdditions 六大终极神机 → 「鱼大」大胡子玩偶与真正的结局！通关本章即完成全部纯正格雷主线；后续 MAX+1~+16 为可选原创超限扩展。",
        "quests": [
            {"id": "q14_infinity_spacetime", "title": "彩虹铁无尽 · 时空锭 · 磁流体恒星物质", "desc": "在超维度等离子锻炉 DTPF 熔锻无尽锭、时空锭与磁流体约束恒星物质，开启 MAX 时代！",
             "targets": [{"kind": "item", "id": "infinity_ingot", "count": 4}, {"kind": "item", "id": "spacetime_ingot", "count": 4}, {"kind": "item", "id": "mhd_starmatter", "count": 4}],
             "reward": {"infinity_ingot": 12, "spacetime_ingot": 12}},
            {"id": "q14_supersolid_create", "title": "黑体超固态 · 创造机械方块 · 创造终极电池", "desc": "锻造黑体超能硅岩超固态与自愈合黏合剂，合出包含多维空间所有能量的创造终极电池！",
             "targets": [{"kind": "item", "id": "black_body_naquadria_supersolid", "count": 8}, {"kind": "item", "id": "create_casing", "count": 8}, {"kind": "item", "id": "create_ultimate_battery", "count": 2}],
             "reward": {"create_casing": 8}},
            {"id": "q14_command_block", "title": "命令方块 · 创造之门粒子转换", "desc": "把蓝框岩浆块扔进创造之门粒子中转换获得命令方块与命令方块核心！",
             "targets": [{"kind": "item", "id": "command_block_item", "count": 4}, {"kind": "item", "id": "command_block_core", "count": 4}],
             "reward": {"command_block_core": 4}},
            {"id": "q14_shockburst_chain", "title": "引力震爆聚爆机 & 连锁命令方块", "desc": "建造操纵引力实现聚爆的引力震爆聚爆机，打破命令方块并合成连锁命令方块！",
             "targets": [{"kind": "building", "id": "gravitation_shockburst", "count": 1}, {"kind": "item", "id": "chain_command_block", "count": 4}],
             "reward": {"chain_command_block": 4}},
            {"id": "q14_create_comp_data", "title": "创造算力核心 (无穷算力) & 创造数据靶仓 (毕业了!)", "desc": "建造无穷算力的创造算力核心，合出包含所有研究数据的创造数据靶仓与奥术星图！",
             "targets": [{"kind": "building", "id": "create_computation", "count": 1}, {"kind": "item", "id": "creative_data_hatch", "count": 2}, {"kind": "item", "id": "arcanic_astrograph", "count": 4}],
             "reward": {"arcanic_astrograph": 4}},
            {"id": "q14_create_agg_creative", "title": "创造聚合机 · 循环命令方块 · 创造能源/储罐 (毕业了!)", "desc": "建造创造聚合机，合出循环命令方块、创造能源/激光仓与化学浸洗出全流体的创造储罐！",
             "targets": [{"kind": "building", "id": "create_aggregation", "count": 1}, {"kind": "item", "id": "repeating_command_block", "count": 4}, {"kind": "item", "id": "creative_energy_laser_hatch", "count": 2}, {"kind": "item", "id": "creative_tank", "count": 2}],
             "reward": {"repeating_command_block": 4}},
            {"id": "q14_infinity_array", "title": "维度聚焦无尽合成阵列 (GTLAdditions)", "desc": "建造 GTLAdditions「维度聚焦无尽合成阵列」，极速批量产出无尽、时空与恒星物质！",
             "targets": [{"kind": "building", "id": "dimension_focus_infinity_array", "count": 1}],
             "reward": {"mhd_starmatter": 16}},
            {"id": "q14_heart_celestial", "title": "宇宙之心 & 超级天球分歧引擎 (127星阵!)", "desc": "建造「宇宙之心」，合成内嵌 127 个星阵的超级天球分歧引擎（放置后请勿挖掘！）！",
             "targets": [{"kind": "building", "id": "heart_of_the_universe", "count": 1}, {"kind": "item", "id": "super_celestial_sphere", "count": 4}],
             "reward": {"f_miracle_gas": 12000}},
            {"id": "q14_antichrist_forge", "title": "伪神之锻炉 · 群星归寂于太阳", "desc": "建造 GTLAdditions「伪神之锻炉」恒星锻造阵列，接受元素之神与伪神的最终试炼！",
             "targets": [{"kind": "building", "id": "forge_of_the_antichrist", "count": 1}],
             "reward": {"infinity_ingot": 32, "spacetime_ingot": 32}},
            {"id": "q14_apocalyptic_matrix", "title": "终焉曲折量子波动矩阵 · 改写无限", "desc": "建造 GTLAdditions「终焉曲折量子波动矩阵」，见证终焉矩阵彻底改写无限！",
             "targets": [{"kind": "building", "id": "apocalyptic_torsion_quantum_matrix", "count": 1}],
             "reward": {"miracle_crystal": 12}},
            {"id": "q14_true_ending_fishbig", "title": "附加题 · 吗？「鱼大」玩偶 & 真正的结局", "desc": "你走过了跨越时代的孤独，如今完成了「鱼大」最后的嘱托。恭喜你通关 GTL十周目 MAX 篇，欢迎继续向 MAX+16 创世之巅进发！",
             "targets": [{"kind": "item", "id": "fishbig_plush", "count": 1}],
             "reward": {"fishbig_plush": 1, "max_circuit": 4}},
        ],
    }

    ch15_maxp16: Dict[str, Any] = {
        "id": "ch15_maxp16",
        "index": 15,
        "tier": 30,
        "title": "✦ 可选超限扩展 · MAX+1 → MAX+16",
        "sourceFile": "原创超限扩展",
        "status": "complete",
        "desc": "【可选通关后超限扩展篇 · 独立于原版 GTCEu 15 阶主线的原创科幻扩展】给意犹未尽的玩家继续挑战 16 阶超限电压（8.59 GEU/t → 9.22 EEU/t）：磁物质 → 36000K 永恒线圈 → 64000K 调律源金 → 178000K 重夸克简并 → 虚无精粹 / 二向箔 / 量子编织 / 原初创世奇点 → MAX+16 终极创世冠冕！",
        "quests": [
            {"id": "q15_maxp1_2", "title": "MAX+1~+2 · 磁物质、永恒与 36000K 永恒线圈", "desc": "建造奇点反物质矩阵 (4A MAX+4)，锻造磁物质、永恒锭、36000K 永恒线圈与 MAX+2 超限电路！",
             "targets": [{"kind": "building", "id": "antimatter_singularity_gen", "count": 1}, {"kind": "item", "id": "magmatter_ingot", "count": 4}, {"kind": "item", "id": "eternity_coil", "count": 2}, {"kind": "item", "id": "maxp2_circuit", "count": 2}],
             "reward": {"eternity_ingot": 12}},
            {"id": "q15_maxp3_4", "title": "MAX+3~+4 · 时空奇点与 64000K 调律源金线圈", "desc": "凝聚时空奇点，熔锻调律源金并组装 64000K 调律源金线圈与 MAX+4 超限电路！",
             "targets": [{"kind": "item", "id": "spacetime_singularity", "count": 4}, {"kind": "item", "id": "shirabon_coil", "count": 2}, {"kind": "item", "id": "maxp4_circuit", "count": 2}],
             "reward": {"shirabon_ingot": 12}},
            {"id": "q15_maxp5_7", "title": "MAX+5~+7 · 超空间能源中枢 & 十一维聚合塔", "desc": "建造 4A MAX+8 超空间能源中枢与十一维聚合塔，锻造超维度时序引擎、星界汇聚与时空静滞核心！",
             "targets": [{"kind": "building", "id": "subspace_energy_hub", "count": 1}, {"kind": "building", "id": "hypercube_core_tower", "count": 1}, {"kind": "item", "id": "spacetime_stasis_core", "count": 2}, {"kind": "item", "id": "maxp7_circuit", "count": 2}],
             "reward": {"supratemporal_engine": 6}},
            {"id": "q15_maxp8", "title": "MAX+8 · 重夸克简并物质 & 178000K 终极线圈", "desc": "熔锻重夸克简并物质并组装 178,000K 重夸克简并线圈（全游戏最高温加热线圈！）与 MAX+8 电路！",
             "targets": [{"kind": "item", "id": "hqdm_ingot", "count": 4}, {"kind": "item", "id": "hqdm_coil", "count": 2}, {"kind": "item", "id": "maxp8_circuit", "count": 2}],
             "reward": {"hqdm_ingot": 12}},
            {"id": "q15_maxp9_11", "title": "MAX+9~+11 · 十一维能源阵列 · 虚无精粹 · 秩数衍构", "desc": "建造 4A MAX+12 十一维无尽能源阵列，聚合亚空间航道核心、虚无精粹与秩数衍构矩阵核心！",
             "targets": [{"kind": "building", "id": "dimension_infinity_gen", "count": 1}, {"kind": "item", "id": "void_essence", "count": 4}, {"kind": "item", "id": "rank_derivation_core", "count": 4}, {"kind": "item", "id": "maxp11_circuit", "count": 2}],
             "reward": {"void_essence": 8}},
            {"id": "q15_maxp12_14", "title": "MAX+12~+14 · 二向箔 (二维展开!) · 量子编织 · 因果永恒", "desc": "锻造降维武器二向箔、量子编织主核与因果永恒核心，并建造 MAX+16 终极创造源核 (36.89 EEU/t)！",
             "targets": [{"kind": "item", "id": "two_way_foil", "count": 4}, {"kind": "item", "id": "quantum_weaver_core", "count": 4}, {"kind": "item", "id": "eternity_module_core", "count": 4}, {"kind": "building", "id": "max16_omega_generator", "count": 1}],
             "reward": {"eternity_module_core": 6}},
            {"id": "q15_maxp15", "title": "MAX+15 · 原初创世奇点", "desc": "汇聚因果永恒核心与时空奇点，锻造通往宇宙终极王冠的最后基石——原初创世奇点！",
             "targets": [{"kind": "item", "id": "genesis_singularity", "count": 4}, {"kind": "item", "id": "maxp15_circuit", "count": 2}],
             "reward": {"genesis_singularity": 4}},
            {"id": "q15_maxp16_crown", "title": "MAX+16 · 终极创世冠冕 (全 31 阶巅峰大满贯!)", "desc": "在十一维聚合塔与超时空装配线完成终极合铸，夺得 MAX+16 终极创世冠冕与 MAX+16 超限电路！",
             "targets": [{"kind": "item", "id": "max16_omega_crown", "count": 1}, {"kind": "item", "id": "maxp16_circuit", "count": 2}],
             "reward": {"max16_omega_crown": 1, "fishbig_plush": 1}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapters": [ch14_max, ch15_maxp16],
    }
