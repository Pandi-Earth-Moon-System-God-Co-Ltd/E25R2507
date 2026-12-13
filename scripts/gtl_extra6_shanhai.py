"""Extra Chapter 6 Authentic GTL10 Catalog: 帝山海 · 原初工坊扩展篇 (dishanhai_ftb.snbt).

Covers iconic items, modules, and primordial megastructures from the GTL10 Shanhai expansion:
- 零光子机壳, 引力子碎片, 永恒格雷工坊数据模块, 超级磁盘阵列, 寰宇洁净重力维护仓,
  终焉聚合枢纽核心, 原初世界碎片, 原初世线蚀刻片, 原初韶光晶核, 原初六源统御核, 原初万象衍生核, 山海通宝
- 10 Primordial Megastructures:
  时空波矩阵, 七十二变, 世线剥离震荡发生器, 原初世界碎片采集器, 原初混沌蜉蝣解构结晶炉,
  原初天琼组装核心, 原初永恒熔炼炉, 原初因果编织矩阵, 原初韶光聚合核心, 原初欧米伽引擎 (120 EEU/t!)

Icons:
- 100% LGPL-3.0 GTCEu 1.4.4 tinted pixel-art overlays (zero ARR binary assets copied).
"""

from typing import Any, Callable, Dict, List, Tuple


def _tva(t: int) -> float:
    return float(max(7, (8 * (4 ** t) * 15) // 16))


def get_extra6_shanhai_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    uhv_c = "assets/gtceu/textures/block/casings/voltage/uhv/side.png"
    uev_c = "assets/gtceu/textures/block/casings/voltage/uev/side.png"
    uiv_c = "assets/gtceu/textures/block/casings/voltage/uiv/side.png"
    uxv_c = "assets/gtceu/textures/block/casings/voltage/uxv/side.png"
    opv_c = "assets/gtceu/textures/block/casings/voltage/opv/side.png"
    max_c = "assets/gtceu/textures/block/casings/voltage/max/side.png"
    ht_c = "assets/gtceu/textures/block/casings/gcym/high_temperature_smelting_casing.png"
    laser_c = "assets/gtceu/textures/block/casings/gcym/laser_safe_engraving_casing.png"
    asm_c = "assets/gtceu/textures/block/casings/gcym/large_scale_assembling_casing.png"
    atomic_c = "assets/gtceu/textures/block/casings/gcym/atomic_casing.png"
    fusion_c3 = "assets/gtceu/textures/block/casings/fusion/fusion_casing_mk3.png"
    vib_c = "assets/gtceu/textures/block/casings/gcym/vibration_safe_casing.png"

    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        ("zero_photon_casing", "零光子机壳 (山海)", "component", False, "gtl_ext:casing_zero_photon",
         ("tpl", "tpl_casing", "#c8e0ff")),
        ("graviton_shard_sh", "引力子碎片 (山海)", "component", False, "gtl_ext:graviton_shard",
         ("tpl", "tpl_gem", "#88a8ff")),
        ("eternal_workshop_data_mod", "永恒格雷工坊数据模块", "component", False, "gtl_ext:eternal_workshop_data_module",
         ("tpl", "tpl_data_orb", "#ffd870")),
        ("super_disk_array_sh", "超级磁盘阵列 (山海)", "component", False, "gtl_ext:super_disk_array",
         ("tpl", "tpl_data_orb", "#70e8ff")),
        ("cosmic_clean_gravity_hatch", "寰宇洁净重力维护仓", "component", False, "gtl_ext:cosmic_clean_gravity_maintenance_hatch",
         ("tpl", "tpl_casing", "#90f0ff")),
        ("primordial_world_fragment", "原初世界碎片", "component", False, "gtl_ext:primordial_world_fragment",
         ("tpl", "tpl_star", "#c888ff")),
        ("primordial_worldline_wafer", "原初世线蚀刻晶圆", "component", False, "gtl_ext:primordial_worldline_wafer",
         ("tpl", "tpl_wafer", "#ff98e0")),
        ("primordial_shaoguang_core", "原初韶光晶核", "component", False, "gtl_ext:primordial_shaoguang_core",
         ("tpl", "tpl_star", "#ffe878")),
        ("primordial_sixfold_core", "原初六源统御核", "component", False, "gtl_ext:primordial_sixfold_core",
         ("tpl", "tpl_star", "#70ffb8")),
        ("primordial_myriad_core", "原初万象衍生核", "component", False, "gtl_ext:primordial_myriad_core",
         ("tpl", "tpl_star", "#78d8ff")),
        ("primordial_coin_sh", "原初铸币·山海通宝", "component", False, "gtl_ext:primordial_coin",
         ("tpl", "tpl_gear", "#ffd048")),
        ("finality_agg_hub_core", "终焉聚合枢纽核心 (山海)", "component", False, "gtl_ext:finality_agg_hub_core",
         ("tpl", "tpl_star", "#ff68c8")),
    ]

    buildings: List[Tuple] = [
        ("spacetime_wave_matrix_sh", "时空波矩阵 (山海 · UHV+)", "endgame", "machine", "sh_wave_matrix", 30, "sh_zero_graviton", "t_uhv",
         {"uhv_hull": 4, "neutronium_ingot": 12, "uhv_circuit": 4},
         "帝山海「时空波矩阵」· 捕获零光子场与引力子涟漪，铸造零光子机壳、引力子碎片与超级磁盘阵列！",
         ("mach", uhv_c, "assets/gtceu/textures/block/machines/world_accelerator/overlay_front.png", (140, 200, 255), (120, 140, 255)), None),

        ("seventy_two_changes_sh", "七十二变 (山海 · UEV+ 全能阵列)", "endgame", "machine", "sh_72_changes", 30, "sh_72_transform", "t_uev",
         {"uev_hull": 4, "zero_photon_casing": 8, "graviton_shard_sh": 6, "uev_circuit": 4},
         "帝山海「七十二变」· 幻化百种工业形态，一键产出永恒格雷工坊数据模块、寰宇洁净维护仓与原初铸币！",
         ("mach", uev_c, "assets/gtceu/textures/block/multiblock/gcym/large_assembler/overlay_front.png", (130, 255, 195), (255, 220, 95)), None),

        ("worldline_oscillator_sh", "世线剥离震荡发生器 (山海 · UIV+)", "endgame", "machine", "sh_worldline_osc", 30, "sh_worldline_etch", "t_uiv",
         {"uiv_hull": 4, "eternal_workshop_data_mod": 4, "uiv_circuit": 4},
         "帝山海「世线剥离震荡发生器」· 剥离平行世界线刻蚀原初世线蚀刻晶圆与超时空流体！",
         ("mach", laser_c, "assets/gtceu/textures/block/multiblock/gcym/large_engraving_laser/overlay_front.png", (255, 140, 230), (165, 120, 255)), None),

        ("primordial_fragment_collector", "原初世界碎片采集器 (山海 · UXV+)", "endgame", "machine", "sh_frag_collect", 30, "sh_world_frags", "t_uxv",
         {"uxv_hull": 4, "primordial_worldline_wafer": 6, "uxv_circuit": 4},
         "帝山海「原初世界碎片采集器」· 跨维度打捞原初世界碎片与海量星辉/无尽前驱！",
         ("mach", uxv_c, "assets/gtceu/textures/block/multiblock/large_miner/overlay_front.png", (205, 140, 255), (255, 185, 110)), None),

        ("primordial_ephemeral_furnace", "原初混沌蜉蝣解构结晶炉 (山海 · OpV+)", "endgame", "machine", "sh_ephemeral_f", 30, "sh_shaoguang_crystal", "t_opv",
         {"opv_hull": 4, "primordial_world_fragment": 8, "opv_circuit": 4},
         "帝山海「原初混沌蜉蝣解构结晶炉」· 在瞬息混沌中凝结原初韶光晶核与原初六源统御核！",
         ("mach", ht_c, "assets/gtceu/textures/block/multiblock/gcym/mega_blast_furnace/overlay_front.png", (255, 220, 120), (140, 255, 200)), None),

        ("primordial_tianqiong_core", "原初天琼组装核心 (山海 · MAX)", "endgame", "machine", "sh_tianqiong", 30, "sh_myriad_hub", "t_max",
         {"max_hull": 4, "primordial_shaoguang_core": 6, "primordial_sixfold_core": 6, "max_circuit": 4},
         "帝山海「原初天琼组装核心」· 统合天琼万象，组装原初万象衍生核与终焉聚合枢纽核心！",
         ("mach", asm_c, "assets/gtceu/textures/block/multiblock/assembly_line/overlay_front.png", (140, 235, 255), (255, 120, 215)), None),

        ("primordial_eternal_smelter", "原初永恒熔炼炉 (山海 · MAX+2)", "endgame", "machine", "sh_eternal_smelt", 30, "sh_eternal_burst", "t_maxp2",
         {"max_hull": 8, "primordial_myriad_core": 6, "abyss_2_circuit": 4},
         "帝山海「原初永恒熔炼炉」· 零损耗高并发冶炼磁物质、永恒、魂钢与调律源金！",
         ("mach", ht_c, "assets/gtceu/textures/block/multiblock/gcym/mega_blast_furnace/overlay_front.png", (255, 195, 105), (255, 110, 180)), None),

        ("primordial_causal_matrix", "原初因果编织矩阵 (山海 · MAX+6)", "endgame", "machine", "sh_causal_weave", 30, "sh_causal_burst", "t_maxp6",
         {"max_hull": 8, "finality_agg_hub_core": 6, "imaginary_2_circuit": 4},
         "帝山海「原初因果编织矩阵」· 编织因果律直产虚数双核、流体合金、重夸克简并前驱与山海通宝！",
         ("mach", vib_c, "assets/gtceu/textures/block/machines/world_accelerator_te/overlay_front.png", (255, 220, 120), (190, 140, 255)), None),

        ("primordial_shaoguang_agg", "原初韶光聚合核心 (山海 · MAX+10)", "endgame", "machine", "sh_shaoguang_agg", 30, "sh_quantum_burst", "t_maxp10",
         {"max_hull": 8, "primordial_shaoguang_core": 12, "quantum_2_circuit": 4},
         "帝山海「原初韶光聚合核心」· 汇聚千界韶光，爆发神之键核心、二向箔、虚无精粹与量子超导！",
         ("mach", atomic_c, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front.png", (255, 240, 150), (175, 120, 255)), None),

        ("primordial_omega_engine", "原初欧米伽引擎 (山海 · MAX+14 · 120 EEU/t!)", "power", "generator", "sh_omega_engine", 30, "", "t_maxp14",
         {"max_hull": 16, "finality_agg_hub_core": 8, "primordial_myriad_core": 8, "finality_2_circuit": 4},
         "帝山海终极动力奇观「原初欧米伽引擎」· 燃尽原初世界碎片与终焉虚空能流，爆发全游巅峰 120 EEU/t (1.2e20 EU/t)！",
         ("mach", fusion_c3, "assets/gtceu/textures/block/machines/world_accelerator_te/overlay_front.png", (255, 245, 200), (255, 115, 215)),
         {"fuel": {"primordial_world_fragment": 1, "f_finality_void_flux": 200}, "eu_per_tick": 1.2e20}),
    ]

    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, ticks=35, gate="t_max", src="帝山海·原初工坊"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier, "gate": gate,
            "input": inp, "output": out, "eut": _tva(tier), "steam": 0,
            "ticks": ticks, "seconds": max(0.6, round(ticks / 20.0, 2)),
            "circuit": None, "blastTemp": None, "chance": [], "source": src,
        })

    rec("sh_zero_graviton", "时空波矩阵 · 零光子机壳 + 引力子碎片 + 超级磁盘阵列", "sh_wave_matrix", 9,
        {"neutronium_ingot": 4, "f_spatial_fluid": 1000},
        {"zero_photon_casing": 8, "graviton_shard_sh": 8, "super_disk_array_sh": 4}, ticks=35, gate="t_uhv")
    rec("sh_72_transform", "七十二变 · 永恒格雷工坊数据模块 + 寰宇洁净维护仓 + 山海通宝", "sh_72_changes", 10,
        {"zero_photon_casing": 4, "graviton_shard_sh": 4, "super_disk_array_sh": 2},
        {"eternal_workshop_data_mod": 6, "cosmic_clean_gravity_hatch": 4, "primordial_coin_sh": 16}, ticks=35, gate="t_uev")
    rec("sh_worldline_etch", "世线剥离震荡发生器 · 原初世线蚀刻晶圆", "sh_worldline_osc", 11,
        {"eternal_workshop_data_mod": 2, "graviton_shard_sh": 4, "f_quark_gluon": 2000},
        {"primordial_worldline_wafer": 10}, ticks=35, gate="t_uiv")
    rec("sh_world_frags", "原初世界碎片采集器 · 原初世界碎片", "sh_frag_collect", 12,
        {"primordial_worldline_wafer": 4, "f_spatial_fluid": 2000},
        {"primordial_world_fragment": 12, "starmetal_ingot": 12}, ticks=35, gate="t_uxv")
    rec("sh_shaoguang_crystal", "原初混沌蜉蝣解构结晶炉 · 原初韶光晶核 + 六源统御核", "sh_ephemeral_f", 13,
        {"primordial_world_fragment": 4, "cosmic_clean_gravity_hatch": 2, "f_miracle_gas": 2000},
        {"primordial_shaoguang_core": 8, "primordial_sixfold_core": 8}, ticks=35, gate="t_opv")
    rec("sh_myriad_hub", "原初天琼组装核心 · 原初万象衍生核 + 终焉聚合枢纽核心", "sh_tianqiong", 14,
        {"primordial_shaoguang_core": 4, "primordial_sixfold_core": 4, "infinity_ingot": 4, "spacetime_ingot": 4},
        {"primordial_myriad_core": 8, "finality_agg_hub_core": 8}, ticks=35, gate="t_max")
    rec("sh_eternal_burst", "原初永恒熔炼炉 · 磁物质/永恒/魂钢/调律源金高产爆发", "sh_eternal_smelt", 16,
        {"primordial_world_fragment": 4, "f_liquid_honkai": 2000},
        {"magmatter_ingot": 16, "eternity_ingot": 16, "soulium_ingot": 16, "shirabon_ingot": 12}, ticks=30, gate="t_maxp2")
    rec("sh_causal_burst", "原初因果编织矩阵 · 虚数双核 + 流体合金 + 山海通宝爆发", "sh_causal_weave", 20,
        {"primordial_myriad_core": 2, "f_imaginary_phase_fluid": 2000},
        {"schicksal_imaginary_core": 12, "anti_entropy_imaginary_core": 12, "fluid_alloy_ingot": 24, "primordial_coin_sh": 32}, ticks=30, gate="t_maxp6")
    rec("sh_quantum_burst", "原初韶光聚合核心 · 神之键 + 虚无精粹 + 二向箔爆发", "sh_shaoguang_agg", 24,
        {"primordial_shaoguang_core": 4, "f_quantum_sea_fluid": 2000},
        {"divine_key_core": 12, "void_essence": 12, "two_way_foil": 8, "sc_metal_hydrogen_ingot": 24}, ticks=30, gate="t_maxp10")

    chapter: Dict[str, Any] = {
        "id": "ch_extra6_shanhai",
        "index": 24,
        "tier": 28,
        "title": "外传 · 帝山海 & 原初工坊 (UHV–MAX+14)",
        "sourceFile": "dishanhai_ftb.snbt",
        "status": "complete",
        "desc": "完整收录十周目整合包「帝山海」原初工坊超级巨构体系：时空波矩阵 → 七十二变 → 世线剥离震荡发生器 → 原初世界碎片采集器 → 原初混沌蜉蝣解构结晶炉 → 原初天琼组装核心 → 原初永恒熔炼炉 → 原初因果编织矩阵 → 原初韶光聚合核心 → 120 EEU/t 原初欧米伽引擎！",
        "quests": [
            {"id": "qe6_wave", "title": "时空波矩阵 · 零光子机壳与引力子碎片", "desc": "建造时空波矩阵，产出零光子机壳、引力子碎片与超级磁盘阵列！",
             "targets": [{"kind": "building", "id": "spacetime_wave_matrix_sh", "count": 1}, {"kind": "item", "id": "zero_photon_casing", "count": 8}],
             "reward": {"graviton_shard_sh": 8}},
            {"id": "qe6_72", "title": "七十二变 · 永恒格雷工坊与山海通宝", "desc": "建造七十二变全能巨构，产出永恒格雷工坊数据模块、寰宇洁净重力维护仓与山海通宝！",
             "targets": [{"kind": "building", "id": "seventy_two_changes_sh", "count": 1}, {"kind": "item", "id": "eternal_workshop_data_mod", "count": 6}],
             "reward": {"primordial_coin_sh": 32}},
            {"id": "qe6_worldline", "title": "世线剥离震荡发生器 & 原初世界碎片采集器", "desc": "刻蚀原初世线晶圆，建造原初世界碎片采集器打捞原初世界碎片！",
             "targets": [{"kind": "building", "id": "worldline_oscillator_sh", "count": 1}, {"kind": "building", "id": "primordial_fragment_collector", "count": 1}, {"kind": "item", "id": "primordial_world_fragment", "count": 12}],
             "reward": {"primordial_world_fragment": 16}},
            {"id": "qe6_ephemeral", "title": "原初混沌蜉蝣解构结晶炉 · 韶光与六源核", "desc": "建造原初混沌蜉蝣解构结晶炉，凝结原初韶光晶核与原初六源统御核！",
             "targets": [{"kind": "building", "id": "primordial_ephemeral_furnace", "count": 1}, {"kind": "item", "id": "primordial_shaoguang_core", "count": 8}],
             "reward": {"primordial_sixfold_core": 8}},
            {"id": "qe6_tianqiong", "title": "原初天琼组装核心 · 万象衍生与终焉聚合枢纽", "desc": "建造原初天琼组装核心，组装原初万象衍生核与终焉聚合枢纽核心！",
             "targets": [{"kind": "building", "id": "primordial_tianqiong_core", "count": 1}, {"kind": "item", "id": "finality_agg_hub_core", "count": 8}],
             "reward": {"primordial_myriad_core": 8}},
            {"id": "qe6_eternal_causal", "title": "原初永恒熔炼炉 & 原初因果编织矩阵", "desc": "部署原初永恒熔炼炉（MAX+2）与原初因果编织矩阵（MAX+6），实现全超限基础材料零瓶颈爆发！",
             "targets": [{"kind": "building", "id": "primordial_eternal_smelter", "count": 1}, {"kind": "building", "id": "primordial_causal_matrix", "count": 1}],
             "reward": {"primordial_coin_sh": 64}},
            {"id": "qe6_shaoguang_agg", "title": "原初韶光聚合核心 (MAX+10)", "desc": "建造原初韶光聚合核心，量子阶段高产神之键核心、二向箔与虚无精粹！",
             "targets": [{"kind": "building", "id": "primordial_shaoguang_agg", "count": 1}],
             "reward": {"primordial_shaoguang_core": 16}},
            {"id": "qe6_omega_engine", "title": "原初欧米伽引擎 (120 EEU/t · 全游巅峰动力!)", "desc": "建造帝山海终极动力奇观「原初欧米伽引擎」，爆发 120 EEU/t (1.2e20 EU/t) 驱动全宇宙！",
             "targets": [{"kind": "building", "id": "primordial_omega_engine", "count": 1}],
             "reward": {"primordial_world_fragment": 32, "finality_agg_hub_core": 8}},
        ],
    }

    return {"items": items, "buildings": buildings, "recipes": recipes, "chapter": chapter}
