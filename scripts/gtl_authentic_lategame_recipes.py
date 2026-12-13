"""Authentic Lore-Accurate Multi-Recipe Suites for ALL 64 Late-Game, GTLAdd, GTLsupb, Super-MAX & Shanhai Megastructures.

Replaces generic auto-cloned `_batch4/_turbo16/_synergy` fallbacks with genuine, domain-specific
GTL10 recipes tailored to every single late-game machine's authentic role in the modpack.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_authentic_lategame_packs() -> Dict[str, List[Tuple[str, str, int, Dict[str, int], Dict[str, int]]]]:
    """Returns machineType -> list of (rid, name, tier, input_dict, output_dict)."""
    return {
        # --- GTLCore / GTLAdditions / Line-Torn (UV -> MAX) ---
        "magic_manufacturer": [
            ("mm_mana_synth", "魔力制造机 · 能量凝聚纯净魔力 (Mana)", 10, {"f_spatial_fluid": 500, "f_neutron_plasma": 500}, {"f_mana": 8000}),
            ("mm_starlight", "魔力制造机 · 魔力引星 → 液态星光 (Liquid Starlight)", 10, {"f_mana": 4000, "f_helium_plasma": 1000}, {"f_liquid_starlight": 6000}),
            ("mm_dragon_blood", "魔力制造机 · 魔力龙仪式 → 龙血 (Dragon Blood)", 11, {"f_mana": 4000, "f_unknown_water": 2000}, {"f_dragon_blood": 4000}),
            ("mm_mana_alloys", "魔力制造机 · 魔力灌注星辉与宇宙中子", 12, {"f_mana": 8000, "cosmic_neutronium": 4}, {"starmetal_ingot": 12, "f_liquid_starlight": 8000}),
        ],
        "dragon_egg_copier": [
            ("dec_dragon_blood", "龙蛋复制机 · 无菌生物培养基萃取龙血 ×8000", 12, {"f_biohmediumsterilized": 2000}, {"f_dragon_blood": 8000}),
            ("dec_draconium", "龙蛋复制机 · 龙蛋粒子剥离 → 龙粉 ×32 + 龙血", 12, {"f_biohmediumsterilized": 2000, "f_uu_amplifier": 1000}, {"m_draconium_dust": 32, "f_dragon_blood": 4000}),
            ("dec_echo_dragon", "龙蛋复制机 · 魔力龙息激发 → 回响等离子 + 龙粉", 12, {"f_biohmediumsterilized": 2000, "f_mana": 2000}, {"f_echoite_plasma": 6000, "m_draconium_dust": 48}),
        ],
        "draconic_collapse": [
            ("dcc_chaos_plasma", "龙怒坍缩核心 · 龙核坍缩 → 混沌等离子 + 混沌核心", 13, {"f_dragon_blood": 4000, "f_cosmic_mesh_plasma": 2000}, {"f_chaos_plasma": 8000, "m_draconium_dust": 64}),
            ("dcc_star_wafer", "龙怒坍缩核心 · 龙素涂覆星辉 & 混沌 SoC 晶圆", 13, {"f_dragon_blood": 2000, "starmetal_wafer_add": 4}, {"chaos_soc_wafer": 12, "extraordinary_soc_wafer": 12}),
            ("dcc_quantum_anom", "龙怒坍缩核心 · 引爆神龙核 → 夸克胶子 + 奇迹之气", 13, {"f_chaos_plasma": 2000, "f_dragon_blood": 2000}, {"f_quark_gluon": 16000, "f_miracle_gas": 8000}),
        ],
        "space_probe": [
            ("sp_heavy_lepton", "太空探测接收站 · 捕获深空重轻子混合流", 11, {"f_spatial_fluid": 500}, {"f_heavy_lepton": 12000}),
            ("sp_starlight_qgp", "太空探测接收站 · 捕获星光脉冲与夸克胶子", 11, {"f_spatial_fluid": 500}, {"f_liquid_starlight": 8000, "f_quark_gluon": 8000}),
            ("sp_dwarf_signal", "太空探测接收站 · 捕获白矮星/黑矮星物质流", 12, {"f_spatial_fluid": 1000}, {"f_white_dwarf_mtter": 6000, "f_black_dwarf_mtter": 6000}),
            ("sp_cosmic_elem", "太空探测接收站 · 深空扫描捕获宇宙素 (Cosmic Element)", 13, {"f_spatial_fluid": 1000}, {"f_cosmic_element": 8000, "f_primordialmatter": 4000}),
        ],
        "nano_core": [
            ("nc_carbon_metal", "纳米蜂群核心 · 0.05× 超高速纳米精炼全高阶合金", 12, {"f_uu_matter": 2000, "f_soldering": 1000}, {"tritanium_ingot": 32, "neutronium_ingot": 24, "cosmic_neutronium": 16}),
            ("nc_soc_swarms", "纳米蜂群核心 · 纳米蜂群光刻全系 SoC 晶圆", 12, {"silicon_ingot": 16, "f_phonon_medium": 1000}, {"starmetal_wafer_add": 24, "chaos_soc_wafer": 16, "primary_spacetime_soc_wafer": 12}),
            ("nc_cosmic_core", "纳米蜂群核心 · 宇宙纳米蜂群重构无尽与时空", 14, {"f_primordialmatter": 2000, "f_spacetime_fluid": 1000}, {"infinity_ingot": 24, "spacetime_ingot": 24}),
        ],
        "space_elevator_uv": [
            ("seuv_fuel_prep", "太空电梯轨道锚 · 轨域合成稠密肼与凛冰燃料", 8, {"f_rocket_fuel": 4000, "f_oxygen": 4000}, {"f_dense_hydrazine": 4000, "f_cryo_fuel": 4000}),
            ("seuv_barnarda", "太空电梯轨道锚 · 巴纳德 C 轨道样本与星际稀土", 8, {"f_rocket_fuel": 2000}, {"m_monazite_ore": 48, "m_uruium_ore": 32, "f_unknown_water": 8000}),
            ("seuv_high_orbit", "太空电梯轨道锚 · 近地轨道萃取中子与空间流体", 9, {"f_cryo_fuel": 2000}, {"f_neutron_plasma": 6000, "f_spatial_fluid": 4000}),
        ],
        "door_of_create": [
            ("doc_magmatter", "创造之门 · 64× 磁流体压缩 → 磁物质锭 ×16", 14, {"mhd_starmatter": 8, "f_spacetime_fluid": 2000}, {"magmatter_ingot": 16}),
            ("doc_eternity", "创造之门 · 原始物质+时空流体 → 永恒锭 ×12 + 时间流体", 15, {"f_primordialmatter": 4000, "f_spacetime_fluid": 2000}, {"eternity_ingot": 12, "f_temporalfluid": 6000}),
            ("doc_create_blocks", "创造之门 · 维度构筑创造机械方块 ×16", 14, {"infinity_ingot": 8, "spacetime_ingot": 8}, {"create_casing": 16}),
        ],
        "gravitation_shockburst": [
            ("gs_supersolid", "引力震爆聚爆机 · 宏观引力聚爆黑体超固态 ×16", 14, {"infinity_ingot": 4, "spacetime_ingot": 4, "mhd_starmatter": 4}, {"black_body_naquadria_supersolid": 16, "hyper_stable_adhesive": 16}),
            ("gs_singularity", "引力震爆聚爆机 · 引力坍缩凝聚时空奇点 ×8", 16, {"spacetime_ingot": 8, "eternity_ingot": 4}, {"spacetime_singularity": 8}),
            ("gs_qcd_super", "引力震爆聚爆机 · 震爆浓缩超级量子色动力学爆弹 ×4", 14, {"qcd_charge": 4, "f_antimatter": 2000}, {"qcd_charge_super": 4}),
        ],
        "create_computation": [
            ("cc_astro_batch", "创造算力核心 · 无穷算力编译奥术星图 ×8 + 超时空数据模块 ×8", 14, {"chain_command_block": 1, "f_spacetime_fluid": 2000}, {"arcanic_astrograph": 8, "suprachronal_data_module": 8}),
            ("cc_all_circuits", "创造算力核心 · 无穷算力辅助直出 MAX 电路 ×8", 14, {"opv_circuit": 4, "infinity_ingot": 8}, {"max_circuit": 8}),
            ("cc_supermax_data", "创造算力核心 · 推演超限海渊/虚数数据核心", 16, {"f_liquid_honkai": 2000, "soulium_ingot": 4}, {"abyss_data_core": 12, "precivilization_data_frag": 12}),
        ],
        "create_aggregation": [
            ("ca_battery", "创造聚合机 · 聚合创造终极电池 ×4 + 混沌能量核心 ×8", 14, {"create_casing": 8, "black_body_naquadria_supersolid": 8, "f_spacetime_fluid": 2000}, {"create_ultimate_battery": 4, "chaotic_energy_core": 8}),
            ("ca_command_all", "创造聚合机 · 聚合脉冲/连锁/循环三连命令方块", 14, {"create_casing": 8, "mhd_starmatter": 8}, {"command_block_item": 8, "chain_command_block": 8, "repeating_command_block": 4}),
            ("ca_creative_all", "创造聚合机 · 聚合创造能源仓 + 创造储罐 + 创造数据靶仓", 14, {"repeating_command_block": 2, "f_miracle_gas": 4000}, {"creative_energy_laser_hatch": 4, "creative_tank": 4, "creative_data_hatch": 4}),
        ],
        "creative_comp": [
            ("cp_data_orb", "创造算力提供者 · 梦之岛思念公园全套研究数据球 ×32", 14, {"f_spacetime_fluid": 1000}, {"research_data_orb": 32, "suprachronal_data_module": 8}),
            ("cp_me_inf", "创造算力提供者 · 无限存储元件 & 超级磁盘阵列", 14, {"me_storage_cell_64k": 4, "f_spacetime_fluid": 1000}, {"me_infinity_cell": 8, "super_disk_array_sh": 4}),
            ("cp_max_circ", "创造算力提供者 · 零耗算力编译 OpV & MAX 电路", 14, {"infinity_ingot": 8, "spacetime_ingot": 8}, {"opv_circuit": 8, "max_circuit": 6}),
        ],
        "infinity_array": [
            ("dfica_catalysts", "维度聚焦无尽阵列 · 批量合成无尽催化剂 & 时空催化剂", 14, {"f_raw_star_matter_plasma": 4000, "f_uu_matter": 8000}, {"infinity_catalyst": 16, "spacetime_catalyst": 16}),
            ("dfica_create_parts", "维度聚焦无尽阵列 · 批量聚焦创造方块 + 黑体超固态 + 黏合剂", 14, {"infinity_ingot": 8, "spacetime_ingot": 8}, {"create_casing": 16, "black_body_naquadria_supersolid": 24, "hyper_stable_adhesive": 24}),
            ("dfica_supermax", "维度聚焦无尽阵列 · 超限跨维聚焦磁物质 + 永恒 + 调律源金", 18, {"f_primordialmatter": 4000, "f_miracle_gas": 4000}, {"magmatter_ingot": 24, "eternity_ingot": 24, "shirabon_ingot": 24}),
        ],
        "heart_of_universe": [
            ("hotu_cosmic_fluids", "宇宙之心 · 群星脉动直出宇宙素 + 原始物质 + 奇迹之气", 14, {"arcanic_astrograph": 1, "f_spacetime_fluid": 2000}, {"f_cosmic_element": 16000, "f_primordialmatter": 12000, "f_miracle_gas": 16000}),
            ("hotu_dwarf_pair", "宇宙之心 · 凝聚白矮星物质 + 黑矮星物质 + 原始恒星等离子", 14, {"arcanic_astrograph": 1, "f_quark_gluon": 4000}, {"f_white_dwarf_mtter": 16000, "f_black_dwarf_mtter": 16000, "f_raw_star_matter_plasma": 16000}),
            ("hotu_miracle_crys", "宇宙之心 · 凝结宇宙奇迹结晶 ×24 + 时间流体", 14, {"f_miracle_gas": 4000, "f_primordialmatter": 2000}, {"miracle_crystal": 24, "f_temporalfluid": 12000}),
        ],
        "antichrist_forge": [
            ("fota_helioflare", "伪神之锻炉 · [恒星烈焰能量模组] 爆燃白/黑矮星 + 原始恒星等离子", 14, {"f_cosmic_element": 4000, "qcd_charge": 1}, {"f_white_dwarf_mtter": 24000, "f_black_dwarf_mtter": 24000, "f_raw_star_matter_plasma": 24000}),
            ("fota_heliothermal", "伪神之锻炉 · [恒星热能等离子模组] 炼制超越金属 + 激化DTEC + 混沌等离子", 14, {"f_dimensionallytranscendentresidue": 4000, "f_spacetime_fluid": 2000}, {"f_transcendentmetal": 16000, "f_exciteddtec": 16000, "f_chaos_plasma": 16000}),
            ("fota_heliophase", "伪神之锻炉 · [恒星相位龙脉结晶模组] 锻造创律/灿茶/原初恒坚钢 ×48", 14, {"f_phonon_medium": 4000, "f_dragon_blood": 2000}, {"creon_ingot": 48, "mellion_ingot": 48, "proto_halkonite_ingot": 48}),
            ("fota_heliofusion", "伪神之锻炉 · [恒星聚变异化模组] 一步锻造磁物质/永恒/调律源金/重夸克", 18, {"f_primordialmatter": 4000, "f_miracle_gas": 4000}, {"magmatter_ingot": 32, "eternity_ingot": 32, "shirabon_ingot": 32, "hqdm_ingot": 16}),
        ],
        "apocalyptic_matrix": [
            ("atqm_rewrite_creative", "终焉曲折量子波动矩阵 · 改写无限 → 创造电池 + 创造能源 + 创造储罐", 14, {"repeating_command_block": 2, "f_miracle_gas": 4000}, {"create_ultimate_battery": 4, "creative_energy_laser_hatch": 4, "creative_tank": 4}),
            ("atqm_rewrite_singularity", "终焉曲折量子波动矩阵 · 改写时空 → 时空奇点 + 奇迹结晶 + 液态时空", 16, {"f_primordialmatter": 4000, "f_spacetime_fluid": 2000}, {"spacetime_singularity": 16, "miracle_crystal": 32, "f_spacetime_fluid": 16000}),
            ("atqm_rewrite_supermax", "终焉曲折量子波动矩阵 · 终焉共鸣 → 原初创世奇点前驱与二向箔", 26, {"f_quantum_sea_fluid": 4000, "f_miracle_gas": 8000}, {"two_way_foil": 12, "quantum_weaver_core": 8, "eternity_module_core": 8}),
        ],
        "fuxi_furnace": [
            ("ff_transcendent", "伏羲八卦锻天炉 · 乾坤八卦锻造超越金属 + 磁流体恒星物质", 13, {"f_spacetime_fluid": 2000, "f_white_dwarf_mtter": 4000}, {"f_transcendentmetal": 12000, "mhd_starmatter": 24}),
            ("ff_inf_spacetime", "伏羲八卦锻天炉 · 八卦熔炉直出无尽锭 ×32 + 时空锭 ×32", 14, {"f_raw_star_matter_plasma": 4000, "f_black_dwarf_mtter": 4000}, {"infinity_ingot": 32, "spacetime_ingot": 32}),
            ("ff_super_alloys", "伏羲八卦锻天炉 · 终极八卦冶铸磁物质 + 永恒 + 调律源金 + 重夸克", 22, {"f_primordialmatter": 4000, "f_heavy_quark_degenerate_matter_plasma": 4000}, {"magmatter_ingot": 24, "eternity_ingot": 24, "shirabon_ingot": 24, "hqdm_ingot": 24}),
        ],
        "fuxi_bagua": [
            ("icv_abyss_titan", "炽隙裂炼穹 · 裂隙冶铸渊狱合金与泰坦钢前驱", 8, {"tritanium_ingot": 8, "naquadah_alloy": 8, "f_helium_plasma": 2000}, {"abyssalalloy_coil": 2, "titansteel_coil": 2}),
            ("icv_creon_batch", "炽隙裂炼穹 · 裂隙连铸创律/灿茶/原初恒坚钢 ×24", 10, {"f_phonon_medium": 2000, "neutronium_ingot": 8}, {"creon_ingot": 24, "mellion_ingot": 24, "proto_halkonite_ingot": 24}),
        ],
        "taixu_turbid": [
            ("tx_phonon_seed", "太虚浊化阵 · 声子晶体种晶 ×16 + 无损声子传输介质 ×8000", 9, {"creon_ingot": 4, "f_spatial_fluid": 2000}, {"phononic_seed_crystal": 16, "f_phonon_medium": 8000}),
            ("tx_proto_bio", "太虚浊化阵 · 晶化原生质液 ×8000 + 突变活性焊锡 ×4000", 10, {"mellion_ingot": 4, "f_biohmediumsterilized": 2000}, {"f_crystalline_protoplasm": 8000, "f_mutated_living_solder": 4000}),
            ("tx_dtr_purify", "太虚浊化阵 · 浊化回收超维度残渣 → 宇宙素 + 原始物质", 12, {"f_dimensionallytranscendentresidue": 4000, "f_phonon_medium": 2000}, {"f_cosmic_element": 8000, "f_primordialmatter": 4000}),
        ],
        "lucid_etch": [
            ("vtn_starmetal_w", "万象转录节点 · 声子激光批量刻蚀星辉晶圆 ×32", 10, {"silicon_ingot": 16, "f_phonon_medium": 2000}, {"starmetal_wafer_add": 32}),
            ("vtn_data_mod", "万象转录节点 · 转录超时空数据模块 ×16 + 永恒工坊数据模块 ×8", 12, {"primary_spacetime_soc_wafer": 8, "f_crystalline_protoplasm": 2000}, {"suprachronal_data_module": 16, "eternal_workshop_data_mod": 8}),
        ],
        "nebula_reaper": [
            ("acv_treasure_ores", "密藏之匣 · 宝藏精华液具象化星际稀有矿 ×64", 11, {"f_treasures_essence": 2000}, {"naquadah_ore": 64, "m_vibranium_ore": 48, "m_orichalcum_ore": 48, "m_uruium_ore": 48}),
            ("acv_cosmic_cache", "密藏之匣 · 汲取宇宙素 + 白/黑矮星物质 + 原始物质", 13, {"f_mining_essence": 2000, "f_treasures_essence": 2000}, {"f_cosmic_element": 12000, "f_white_dwarf_mtter": 8000, "f_black_dwarf_mtter": 8000}),
            ("acv_miracle_cache", "密藏之匣 · 密藏深空奇迹之气与时空流体", 14, {"f_treasures_essence": 4000}, {"f_miracle_gas": 16000, "f_spacetime_fluid": 8000}),
        ],
        "subspace_hub": [
            ("sch_sat_parts", "亚空间航道枢纽 · 并行合成全套 SoC 晶圆与声子介质", 13, {"f_mining_essence": 2000, "f_treasures_essence": 2000}, {"chaos_soc_wafer": 16, "extraordinary_soc_wafer": 16, "primary_spacetime_soc_wafer": 16, "f_phonon_medium": 8000}),
            ("sch_corridor_core", "亚空间航道枢纽 · 航道核心 + 亚空间超限电路并行", 23, {"suprachronal_data_module": 4, "f_phonon_medium": 4000}, {"subspace_corridor_core": 12, "maxp9_circuit": 4}),
            ("sch_omnilogistics", "亚空间航道枢纽 · 跨维度调拨原初恒坚钢/无尽/时空", 14, {"f_spatial_fluid": 4000}, {"proto_halkonite_ingot": 32, "infinity_ingot": 24, "spacetime_ingot": 24}),
        ],
        "nexus_sat_mk4": [
            ("ns4_wafer_burst", "枢纽卫星工厂 MK-4 · 轨道批量刻蚀星辉/混沌/超凡/时空 SoC", 14, {"f_phonon_medium": 4000, "silicon_ingot": 32}, {"starmetal_wafer_add": 32, "chaos_soc_wafer": 24, "extraordinary_soc_wafer": 24, "primary_spacetime_soc_wafer": 24}),
            ("ns4_fluid_burst", "枢纽卫星工厂 MK-4 · 轨道爆发声子/原生质/精华全流体", 14, {"f_spatial_fluid": 4000}, {"f_phonon_crystal_solution": 12000, "f_phonon_medium": 12000, "f_crystalline_protoplasm": 12000, "f_treasures_essence": 12000}),
            ("ns4_circuit_burst", "枢纽卫星工厂 MK-4 · 轨道批量组装 UV–MAX 全系高阶电路", 14, {"primary_spacetime_soc_wafer": 8, "suprachronal_data_module": 4}, {"uiv_circuit": 8, "uxv_circuit": 8, "opv_circuit": 8, "max_circuit": 6}),
        ],
        "omniversal_eye": [
            ("oe_miracle_flow", "万界之瞳 · 洞悉万界 → 奇迹之气 + 原始物质 + 宇宙素", 14, {"ling_zhu_core": 1, "mo_wan_core": 1, "f_spacetime_fluid": 2000}, {"ling_zhu_core": 1, "mo_wan_core": 1, "f_miracle_gas": 16000, "f_primordialmatter": 12000, "f_cosmic_element": 16000}),
            ("oe_honkai_link", "万界之瞳 · 乾坤观测深海 → 液态崩坏能 + 魂钢 + 虚空万藏", 16, {"ling_zhu_core": 2, "mo_wan_core": 2, "f_liquid_honkai": 2000}, {"f_liquid_honkai": 16000, "soulium_ingot": 24, "artifact_void_archives": 4}),
            ("oe_quantum_link", "万界之瞳 · 乾坤观测量子之海 → 量子原液 + 世界泡样本", 23, {"ling_zhu_core": 4, "mo_wan_core": 4, "f_quantum_sea_fluid": 2000}, {"f_quantum_sea_fluid": 16000, "world_bubble_sample": 16, "divine_key_core": 8}),
        ],
        "forging_ship": [
            ("fhs_star_celestial", "超恒星苍穹煅天舰 · [星煅+天工模组] 批量锻造永恒/海渊/调律源金线圈", 18, {"ling_zhu_core": 2, "mo_wan_core": 2, "f_miracle_gas": 4000}, {"eternity_coil": 6, "abyss_flux_coil": 6, "shirabon_coil": 6}),
            ("fhs_world_singul", "超恒星苍穹煅天舰 · [寰世+奇点模组] 批量锻造时空奇点 + 超维度时序 + 星界汇聚", 20, {"ling_zhu_core": 4, "mo_wan_core": 4, "f_imaginary_phase_fluid": 4000}, {"spacetime_singularity": 16, "supratemporal_engine": 12, "astral_nexus_core": 12}),
            ("fhs_void_eternity", "超恒星苍穹煅天舰 · [造物+创生+虚无+永恒模组] 锻造虚无精粹 + 二向箔 + 因果永恒", 26, {"ling_zhu_core": 4, "mo_wan_core": 4, "f_quantum_sea_fluid": 4000}, {"void_essence": 16, "two_way_foil": 8, "eternity_module_core": 8}),
        ],
        "microcosm_foundry": [
            ("mf_coils_ult", "超稳态环形奇迹空间站 · 环站锻造虚数锚定/重夸克/量子纠缠线圈", 24, {"ling_zhu_core": 4, "mo_wan_core": 4, "f_sc_metal_hydrogen": 4000}, {"imaginary_anchor_coil": 6, "hqdm_coil": 6, "quantum_entangle_coil": 6}),
            ("mf_quantum_burst", "超稳态环形奇迹空间站 · 环站高产秩数衍构 + 量子编织 + 二向箔", 26, {"f_quantum_sea_fluid": 4000, "f_phonon_medium": 4000}, {"rank_derivation_core": 16, "quantum_weaver_core": 12, "two_way_foil": 12}),
            ("mf_finality_burst", "超稳态环形奇迹空间站 · 环站终焉锻造原初创世奇点 + 360K线圈前驱", 29, {"f_finality_void_flux": 4000, "ling_zhu_core": 4, "mo_wan_core": 4}, {"genesis_singularity": 12, "finality_dominion_core": 16, "civilization_wonder_singularity": 12}),
        ],
        "light_hunter": [
            ("lh_starlight_beam", "猎光号空间站 · 轨域捕获高纯液态星光 + 宇宙素", 11, {"f_spatial_fluid": 1000}, {"f_liquid_starlight": 16000, "f_cosmic_element": 8000}),
            ("lh_photon_alloys", "猎光号空间站 · 光子聚焦精炼星辉与宇宙中子素", 12, {"f_liquid_starlight": 4000}, {"starmetal_ingot": 24, "cosmic_neutronium": 24}),
            ("lh_zero_photon", "猎光号空间站 · 剥离零光子机壳与引力子碎片", 12, {"f_liquid_starlight": 4000, "f_heavy_lepton": 2000}, {"zero_photon_casing": 16, "graviton_shard_sh": 16}),
        ],
        "macro_stripper": [
            ("mas_strip_quark", "宏原子谐振碎片剥离器 · 剥离夸克胶子 + 重夸克简并等离子", 12, {"f_neutron_plasma": 4000}, {"f_quark_gluon": 16000, "f_heavy_quark_degenerate_matter_plasma": 8000}),
            ("mas_strip_dtr", "宏原子谐振碎片剥离器 · 剥离超维度残渣 + 原始物质 + 超越金属", 13, {"f_spacetime_fluid": 2000}, {"f_dimensionallytranscendentresidue": 12000, "f_primordialmatter": 8000, "f_transcendentmetal": 8000}),
            ("mas_strip_world", "宏原子谐振碎片剥离器 · 宏原子剥离原初世界碎片 ×16", 13, {"f_cosmic_element": 4000}, {"primordial_world_fragment": 16, "f_white_dwarf_mtter": 8000}),
        ],
        "rift_engine": [
            ("re_rift_fluids", "骸变速隙机 · 撕开时空裂隙直取液态时空 + 时间/空间流体", 13, {"f_spatial_fluid": 2000}, {"f_spacetime_fluid": 8000, "f_temporalfluid": 8000, "f_spatial_fluid": 12000}),
            ("re_rift_chaos", "骸变速隙机 · 裂隙汲取混沌等离子 + 激化DTEC + 宇宙网格", 13, {"f_dimensionallytranscendentresidue": 2000}, {"f_chaos_plasma": 12000, "f_exciteddtec": 12000, "f_cosmic_mesh_plasma": 12000}),
            ("re_rift_void", "骸变速隙机 · 超限裂隙直取虚无精粹 + 终焉虚空能流", 27, {"f_quantum_sea_fluid": 4000}, {"void_essence": 16, "f_finality_void_flux": 8000}),
        ],
        "matter_refactor": [
            ("mr_recast_alloys", "物质重构模块 · 任意矿石重构为三钛/中子/宇宙中子/星辉", 11, {"iron_ore": 64, "f_uu_matter": 2000}, {"tritanium_ingot": 32, "neutronium_ingot": 24, "cosmic_neutronium": 24, "starmetal_ingot": 16}),
            ("mr_recast_inf", "物质重构模块 · UU物质捏造无尽/时空/磁流体恒星物质", 14, {"f_uu_matter": 8000, "f_miracle_gas": 2000}, {"infinity_ingot": 24, "spacetime_ingot": 24, "mhd_starmatter": 24}),
            ("mr_recast_super", "物质重构模块 · 超限捏造永恒/调律源金/重夸克简并", 22, {"f_uu_matter": 16000, "f_primordialmatter": 4000}, {"eternity_ingot": 24, "shirabon_ingot": 24, "hqdm_ingot": 24}),
        ],
        "celestial_deduce": [
            ("cded_data_all", "天机推演模块 · 洞察万物直出研究数据球 + 超时空数据模块", 8, {"f_helium_plasma": 2000}, {"research_data_orb": 16, "suprachronal_data_module": 8}),
            ("cded_astro", "天机推演模块 · 推演星辰直出奥术星图 + 超级天球分歧引擎", 14, {"f_spacetime_fluid": 2000}, {"arcanic_astrograph": 8, "super_celestial_sphere": 4}),
            ("cded_finality", "天机推演模块 · 推演因果直出前文明资料 + 存在证明铭牌", 29, {"f_finality_void_flux": 4000}, {"precivilization_data_frag": 24, "proof_of_existence_tablet": 12}),
        ],
        "fishbig_torn": [
            ("fbt_fishbig_army", "鱼大处理模块 · 终极撕裂量产「鱼大」玩偶 + 奇迹结晶", 14, {"f_miracle_gas": 4000, "infinity_ingot": 8}, {"fishbig_plush": 8, "miracle_crystal": 32}),
            ("fbt_creative_trio", "鱼大处理模块 · 终极撕裂一步直出三大创造毕业神器", 14, {"repeating_command_block": 2, "f_miracle_gas": 4000}, {"creative_data_hatch": 4, "creative_energy_laser_hatch": 4, "creative_tank": 4}),
            ("fbt_omega_boost", "鱼大处理模块 · 鱼大祝福直出 MAX+16 创世奇点与冠冕前驱", 30, {"f_grand_convergence_fluid": 4000}, {"genesis_singularity": 12, "max16_omega_crown": 4, "fishbig_plush": 4}),
        ],

        # --- Super-MAX Phase 1 (Honkai & Abyss T15-18) ---
        "honkai_absorb": [
            ("hat_dense_shard", "崩坏能吸收塔 · 高压捕获崩坏碎片 ×16 + 三分结晶 ×4", 15, {"f_miracle_gas": 1000}, {"honkai_energy_crystal": 16, "stabilized_honkai_crystal": 4}),
            ("hat_direct_liquid", "崩坏能吸收塔 · 弥散场直接液化 → 液态崩坏能 ×8000", 15, {"f_spatial_fluid": 1000}, {"f_liquid_honkai": 8000, "raw_honkai_particle": 16}),
            ("hat_suppress_pre", "崩坏能吸收塔 · 副产崩坏抑制剂 ×8 + 崩坏结晶 ×4", 16, {"f_miracle_gas": 1000}, {"honkai_suppressant": 8, "compressed_honkai_core": 4}),
        ],
        "honkai_condense": [
            ("hcc_liquid_burst", "崩坏能结晶凝结厂 · 崩坏结晶逆液化 → 液态崩坏能 ×12000", 15, {"compressed_honkai_core": 4}, {"f_liquid_honkai": 12000}),
            ("hcc_coolant_mix", "崩坏能结晶凝结厂 · 凝结海渊冷却液 ×8000 + 三分结晶 ×12", 16, {"f_liquid_honkai": 2000, "f_water": 4000}, {"f_abyss_coolant": 8000, "stabilized_honkai_crystal": 12}),
        ],
        "soulium_smelt": [
            ("ss_bulk_soulium", "魂钢冶铸中心 · 魂钢初生质精炼 → 魂钢锭 ×24", 16, {"soulium_proto_mass": 8, "f_liquid_honkai": 2000}, {"soulium_ingot": 24}),
            ("ss_abyss_frame", "魂钢冶铸中心 · 定向魂钢+海渊冷却液 → 海渊稳定框架 ×12", 17, {"oriented_soulium_component": 8, "f_abyss_coolant": 2000}, {"abyss_stable_frame": 12}),
        ],
        "abyss_research": [
            ("arm_coolant_burst", "海渊研究解析矩阵 · 深海低温合成海渊冷却液 ×12000", 16, {"f_liquid_honkai": 2000, "f_cryo_fuel": 2000}, {"f_abyss_coolant": 12000}),
            ("arm_modulator_core", "海渊研究解析矩阵 · 批量解析海渊数据核心 & 调制器 ×12", 17, {"oriented_soulium_component": 4, "f_abyss_coolant": 2000}, {"abyss_data_core": 12, "abyss_energy_modulator": 12}),
            ("arm_pre_imag", "海渊研究解析矩阵 · 解析前文明资料片段 ×12", 18, {"artifact_void_archives": 2, "f_abyss_coolant": 2000}, {"precivilization_data_frag": 12}),
        ],
        "void_archives": [
            ("vac_mimic_soulium", "虚空万藏解析室 · 拟态复现定向魂钢构件 ×16 + 魂钢锭 ×32", 17, {"artifact_void_archives": 1, "f_liquid_honkai": 4000}, {"artifact_void_archives": 1, "oriented_soulium_component": 16, "soulium_ingot": 32}),
            ("vac_mimic_shirabon", "虚空万藏解析室 · 拟态调律源金 + 永恒锭爆发", 18, {"artifact_void_archives": 1, "f_abyss_coolant": 4000}, {"artifact_void_archives": 1, "shirabon_ingot": 16, "eternity_ingot": 16}),
        ],
        "quanta_obs": [
            ("sqo_bubble_peek", "量子之海观测塔 · 提前窥探世界泡样本 ×6 + 量子原液", 18, {"f_liquid_honkai": 4000, "f_abyss_coolant": 4000}, {"world_bubble_sample": 6, "f_quantum_sea_fluid": 4000}),
            ("sqo_imag_preview", "量子之海观测塔 · 观测虚数枝干 → 虚数双核前驱 + 稳相能液", 19, {"abyss_4_circuit": 1, "f_liquid_honkai": 4000}, {"abyss_4_circuit": 1, "f_imaginary_phase_fluid": 6000, "precivilization_data_frag": 12}),
            ("sqo_fuel_supply", "量子之海观测塔 · 观测高能崩坏潮汐 → 崩坏燃料棒 ×16 + 液态崩坏能", 18, {"f_abyss_coolant": 2000}, {"honkai_fuel_rod": 16, "f_liquid_honkai": 16000}),
        ],

        # --- Super-MAX Phase 2 (Imaginary Tree T19-22) ---
        "imag_tree_obs": [
            ("ito_schicksal_ae", "虚数之树观测阵 · 双枝共振直出天命/逆熵·虚数核心 ×12", 20, {"f_imaginary_phase_fluid": 4000}, {"schicksal_imaginary_core": 12, "anti_entropy_imaginary_core": 12}),
            ("ito_stasis_astral", "虚数之树观测阵 · 观测星界汇聚与时空静滞核心", 21, {"precivilization_data_frag": 4, "f_imaginary_phase_fluid": 4000}, {"astral_nexus_core": 12, "spacetime_stasis_core": 12}),
            ("ito_branch_fluids", "虚数之树观测阵 · 采集虚数双流体大爆发", 20, {"f_liquid_honkai": 4000}, {"f_imaginary_phase_fluid": 16000, "f_imaginary_lattice_slurry": 12000}),
        ],
        "honkai_phase_pure": [
            ("hpp_pure_phase", "崩坏能稳相纯化厂 · 高效稳相纯化虚数稳相能液 ×16000", 20, {"f_liquid_honkai": 4000, "honkai_suppressant": 4}, {"f_imaginary_phase_fluid": 16000}),
            ("hpp_lattice_slurry", "崩坏能稳相纯化厂 · 魂钢晶格悬浮 → 虚数晶格浆液 ×12000", 20, {"soulium_ingot": 4, "f_imaginary_phase_fluid": 4000}, {"f_imaginary_lattice_slurry": 12000}),
            ("hpp_fuel_upgrade", "崩坏能稳相纯化厂 · 稳相灌注高密度崩坏燃料棒 ×24", 20, {"compressed_honkai_core": 4, "f_imaginary_phase_fluid": 2000}, {"honkai_fuel_rod": 24}),
        ],
        "soulium_superforge": [
            ("ssf_fluid_alloy", "魂钢超结构锻造厅 · 精锻流体合金 ×24 + 纳米陶瓷板 ×24", 20, {"soulium_ingot": 8, "f_imaginary_lattice_slurry": 2000}, {"fluid_alloy_ingot": 24, "nano_ceramic_plate": 24}),
            ("ssf_mirrors_casing", "魂钢超结构锻造厅 · 精密铸造相转移镜面 ×16 + 虚数晶格机壳 ×16", 20, {"fluid_alloy_ingot": 8, "nano_ceramic_plate": 8}, {"phase_transfer_mirror": 16, "imaginary_lattice_casing": 16}),
            ("ssf_hqdm_forge", "魂钢超结构锻造厅 · 结合重夸克等离子锻造重夸克简并锭 ×16", 22, {"fluid_alloy_ingot": 8, "f_heavy_quark_degenerate_matter_plasma": 4000}, {"hqdm_ingot": 16}),
        ],
        "imag_anchor": [
            ("iad_weave_cores", "虚数锚定装置 · 批量锚定虚数编织核心 ×12 + 虚数晶格机壳 ×12", 21, {"phase_transfer_mirror": 4, "f_imaginary_phase_fluid": 4000}, {"imaginary_weave_core": 12, "imaginary_lattice_casing": 12}),
            ("iad_hqdm_coil", "虚数锚定装置 · 锚定组装 178,000K 重夸克简并线圈 ×4", 22, {"hqdm_ingot": 8, "imaginary_anchor_coil": 2}, {"hqdm_coil": 4}),
            ("iad_temporal", "虚数锚定装置 · 锚定时间与空间双流体大爆发", 21, {"imaginary_weave_core": 2, "f_imaginary_lattice_slurry": 2000}, {"f_temporalfluid": 16000, "f_spatial_fluid": 16000}),
        ],
        "imag_weaver": [
            ("imw_supratemp", "虚数物质编织机 · 编织超维度时序引擎 + 星界汇聚 + 时空静滞", 21, {"imaginary_weave_core": 2, "f_imaginary_lattice_slurry": 4000}, {"supratemporal_engine": 12, "astral_nexus_core": 12, "spacetime_stasis_core": 12}),
            ("imw_hqdm_weave", "虚数物质编织机 · 直接编织重夸克简并锭 ×24", 22, {"imaginary_weave_core": 4, "f_imaginary_phase_fluid": 4000}, {"hqdm_ingot": 24}),
            ("imw_subspace_pre", "虚数物质编织机 · 编织亚空间航道核心 ×8", 23, {"imaginary_weave_core": 4, "f_quantum_sea_fluid": 2000}, {"subspace_corridor_core": 8}),
        ],
        "imag_dream_f": [
            ("idf_coils_dream", "虚数梦境熔炉 · 梦境淬炼 120K 虚数锚定线圈 & 178K 重夸克线圈", 22, {"hqdm_ingot": 8, "f_imaginary_phase_fluid": 4000}, {"imaginary_anchor_coil": 4, "hqdm_coil": 4}),
            ("idf_quantum_bridge", "虚数梦境熔炉 · 梦境跃迁初产量子之海原液 + 世界泡样本", 22, {"imaginary_weave_core": 4, "f_imaginary_lattice_slurry": 4000}, {"f_quantum_sea_fluid": 8000, "world_bubble_sample": 8}),
            ("idf_alloy_burst", "虚数梦境熔炉 · 全虚数合金与相转移镜面大爆发", 22, {"f_imaginary_phase_fluid": 4000}, {"fluid_alloy_ingot": 32, "nano_ceramic_plate": 32, "phase_transfer_mirror": 24}),
        ],

        # --- Super-MAX Phase 3 (Sea of Quanta T23-26) ---
        "thousand_train": [
            ("trt_bubble_legacy", "千界一乘 · 航线 A：太虚世界泡打捞远古意志 ×16 + 远古传承 ×12", 23, {"f_imaginary_phase_fluid": 4000}, {"ancient_will": 16, "ancient_legacy": 12, "world_bubble_sample": 8}),
            ("trt_bubble_hydro", "千界一乘 · 航线 B：极寒世界泡抽取超导金属氢液 ×16000", 24, {"f_quantum_sea_fluid": 2000}, {"f_sc_metal_hydrogen": 16000, "einstein_ringmagnet": 8}),
            ("trt_bubble_void", "千界一乘 · 航线 C：深渊世界泡采集虚无精粹 + 二向箔前驱", 25, {"f_quantum_sea_fluid": 4000}, {"void_essence": 12, "rank_derivation_core": 12, "world_bubble_sample": 12}),
        ],
        "bubble_melt": [
            ("wbm_hydrogen_ingot", "世界泡熔解回收炉 · 熔解提纯超导金属氢锭 ×24 + 液态金属氢", 24, {"world_bubble_sample": 6, "f_quantum_sea_fluid": 2000}, {"sc_metal_hydrogen_ingot": 24, "f_sc_metal_hydrogen": 12000}),
            ("wbm_ringmagnet", "世界泡熔解回收炉 · 回收爱因斯坦环磁机 ×12 + 远古传承 ×16", 24, {"world_bubble_sample": 6, "f_sc_metal_hydrogen": 2000}, {"einstein_ringmagnet": 12, "ancient_legacy": 16}),
            ("wbm_q_fluid", "世界泡熔解回收炉 · 整泡液化 → 量子之海原液 ×16000", 23, {"world_bubble_sample": 8}, {"f_quantum_sea_fluid": 16000}),
        ],
        "q_sc_lattice": [
            ("qsl_hydro_casing", "量子级超导晶格工厂 · 压铸超导金属氢锭 ×24 + 量子通量机壳 ×16", 24, {"f_sc_metal_hydrogen": 4000, "einstein_ringmagnet": 4}, {"sc_metal_hydrogen_ingot": 24, "quantum_flux_casing": 16}),
            ("qsl_coil_bulk", "量子级超导晶格工厂 · 批量缠绕 220,000K 量子纠缠超导线圈 ×6", 25, {"sc_metal_hydrogen_ingot": 12, "quantum_flux_casing": 8, "f_sc_metal_hydrogen": 4000}, {"quantum_entangle_coil": 6}),
            ("qsl_weaver_core", "量子级超导晶格工厂 · 超导晶格编织量子编织主核 ×8", 26, {"quantum_entangle_coil": 2, "void_essence": 4}, {"quantum_weaver_core": 8}),
        ],
        "q_thought_f": [
            ("qtf_two_way_foil", "量子思维铸造厂 · 思维降维铸造二向箔 ×12", 26, {"void_essence": 4, "rank_derivation_core": 4, "f_quantum_sea_fluid": 4000}, {"two_way_foil": 12}),
            ("qtf_quantum_weaver", "量子思维铸造厂 · 思维纠缠铸造量子编织主核 ×12", 27, {"two_way_foil": 4, "f_sc_metal_hydrogen": 4000}, {"quantum_weaver_core": 12}),
            ("qtf_ancient_will", "量子思维铸造厂 · 意识凝聚远古意志 ×24 + 远古传承 ×24", 24, {"f_quantum_sea_fluid": 4000}, {"ancient_will": 24, "ancient_legacy": 24}),
        ],
        "divine_gallery": [
            ("dkg_key_resonance", "神之键展示室 · 十二神之键共鸣 → 神之键核心 ×16", 25, {"ancient_will": 8, "ancient_legacy": 8, "f_quantum_sea_fluid": 4000}, {"divine_key_core": 16}),
            ("dkg_void_archive", "神之键展示室 · 第一神之键共鸣 → 虚空万藏 ×12 + 终焉缓冲 ×16", 25, {"divine_key_core": 2, "f_sc_metal_hydrogen": 4000}, {"artifact_void_archives": 12, "finality_buffer_unit": 16}),
            ("dkg_eternity_core", "神之键展示室 · 诸键共鸣凝练因果永恒核心 ×8", 27, {"divine_key_core": 4, "two_way_foil": 4}, {"eternity_module_core": 8}),
        ],
        "finality_buf": [
            ("fpb_void_flux_pre", "终焉压力缓冲阵 · 缓冲终焉余波初产终焉虚空能流 ×8000", 26, {"finality_buffer_unit": 4, "f_quantum_sea_fluid": 4000}, {"f_finality_void_flux": 8000}),
            ("fpb_buffer_burst", "终焉压力缓冲阵 · 批量构筑终焉缓冲基元 ×24 + 量子通量机壳 ×24", 26, {"f_sc_metal_hydrogen": 4000, "divine_key_core": 4}, {"finality_buffer_unit": 24, "quantum_flux_casing": 24}),
            ("fpb_hyperion_pre", "终焉压力缓冲阵 · 预备休伯利安舰载机壳 ×8", 27, {"finality_buffer_unit": 4, "f_finality_void_flux": 2000}, {"hyperion_ship_casing": 8}),
        ],

        # --- Super-MAX Phase 4 (Finality & Finale T27-30) ---
        "hyperion_ship": [
            ("hyp_deck_flux", "休伯利安号 · [舰载双能源甲板] 汲取终焉虚空能流 ×16000", 27, {"f_quantum_sea_fluid": 4000, "f_sc_metal_hydrogen": 4000}, {"f_finality_void_flux": 16000}),
            ("hyp_deck_obs", "休伯利安号 · [舰载终焉观测穹顶] 观测文明奇观奇点 ×12 + 记忆结晶 ×12", 28, {"f_finality_void_flux": 4000}, {"civilization_wonder_singularity": 12, "civilization_memory_crystal": 12}),
            ("hyp_deck_shrine", "休伯利安号 · [舰载神之键圣龛] 锻造终焉统御核心 ×16 + 休伯利安机壳 ×16", 28, {"divine_key_core": 4, "f_finality_void_flux": 4000}, {"finality_dominion_core": 16, "hyperion_ship_casing": 16}),
        ],
        "finality_forge": [
            ("fuf_coil_bulk", "终焉级材料终极锻造厅 · 批量锻造 360,000K 终焉大统一线圈 ×6", 28, {"finality_dominion_core": 8, "quantum_entangle_coil": 2, "f_finality_void_flux": 4000}, {"finality_convergence_coil": 6}),
            ("fuf_eternity_genesis", "终焉级材料终极锻造厅 · 终极锻造因果永恒核心 ×12 + 原初创世奇点 ×8", 29, {"civilization_wonder_singularity": 8, "f_finality_void_flux": 4000}, {"eternity_module_core": 12, "genesis_singularity": 8}),
            ("fuf_all_alloys", "终焉级材料终极锻造厅 · 终焉全金属爆发 (魂钢/流体合金/超导氢/重夸克)", 28, {"f_finality_void_flux": 4000}, {"soulium_ingot": 48, "fluid_alloy_ingot": 48, "sc_metal_hydrogen_ingot": 48, "hqdm_ingot": 48}),
        ],
        "wonder_sanctum": [
            ("cws_memorial", "文明奇观总控圣殿 · [存在证明纪念碑] 铭刻存在证明铭牌 ×16", 29, {"civilization_memory_crystal": 8, "f_finality_void_flux": 4000}, {"proof_of_existence_tablet": 16}),
            ("cws_star_ring", "文明奇观总控圣殿 · [文明星环校验塔] 凝聚文明奇观奇点 ×16 + 命运丝线 ×16", 29, {"finality_dominion_core": 8, "f_finality_void_flux": 4000}, {"civilization_wonder_singularity": 16, "destiny_thread_bundle": 16}),
            ("cws_cathedral", "文明奇观总控圣殿 · [神之键大圣堂] 批量共鸣神之键核心 ×24 + 虚空万藏 ×16", 29, {"proof_of_existence_tablet": 4, "f_finality_void_flux": 4000}, {"divine_key_core": 24, "artifact_void_archives": 16}),
        ],
        "destiny_loom": [
            ("dlc_convergence", "命运织布机 · 编织大统一创世原液 ×16000", 29, {"destiny_thread_bundle": 4, "f_finality_void_flux": 4000}, {"f_grand_convergence_fluid": 16000}),
            ("dlc_sigil_genesis", "命运织布机 · 文明审判回廊裁决 → 终局共鸣印记 ×16 + 原初创世奇点 ×12", 29, {"proof_of_existence_tablet": 4, "destiny_thread_bundle": 4, "f_grand_convergence_fluid": 4000}, {"endgame_resonance_sigil": 16, "genesis_singularity": 12}),
            ("dlc_fate_weave", "命运织布机 · 轮回说书台复现四纪元核心电路", 30, {"f_grand_convergence_fluid": 4000}, {"abyss_4_circuit": 4, "imaginary_4_circuit": 4, "quantum_4_circuit": 4, "finality_3_circuit": 4}),
        ],
        "grand_altar": [
            ("gca_crown_bulk", "大统一祭坛 · 四纪元大统一锻造 MAX+16 终极创世冠冕 ×8", 30, {"genesis_singularity": 8, "endgame_resonance_sigil": 8, "f_grand_convergence_fluid": 4000}, {"max16_omega_crown": 8}),
            ("gca_circuit_ult", "大统一祭坛 · 终极电路升华 → MAX+16 终极电路 ×8 + 终焉四裁决主机 ×8", 30, {"finality_3_circuit": 4, "f_grand_convergence_fluid": 4000}, {"maxp16_circuit": 8, "finality_4_circuit": 8}),
            ("gca_token_bulk", "大统一祭坛 · 凝聚毕业权限凭证 ×8 + 360K 终焉线圈 ×4", 30, {"endgame_resonance_sigil": 8, "f_grand_convergence_fluid": 4000}, {"graduation_authority_token": 8, "finality_convergence_coil": 4}),
        ],
        "grad_altar": [
            ("gva_all_coils", "毕业权限校验圣坛 · 全宇宙 4 大终极超限线圈典藏礼盒", 30, {"graduation_authority_token": 1, "f_grand_convergence_fluid": 4000}, {"graduation_authority_token": 1, "abyss_flux_coil": 4, "imaginary_anchor_coil": 4, "quantum_entangle_coil": 4, "finality_convergence_coil": 4}),
            ("gva_all_circuits", "毕业权限校验圣坛 · 四纪元巅峰主机大满贯典藏", 30, {"graduation_authority_token": 1, "f_grand_convergence_fluid": 4000}, {"graduation_authority_token": 1, "abyss_4_circuit": 4, "imaginary_4_circuit": 4, "quantum_4_circuit": 4, "finality_4_circuit": 4}),
            ("gva_eternal_glory", "毕业权限校验圣坛 · 无限工业 × GTL十周目终极纪念冠冕", 30, {"f_grand_convergence_fluid": 4000}, {"max16_omega_crown": 8, "fishbig_plush": 8, "graduation_authority_token": 4}),
        ],

        # --- Shanhai 帝山海 Primordial Workshop (9 machines) ---
        "sh_wave_matrix": [
            ("sh_wm_photon", "时空波矩阵 · 零光子共振批量产出零光子机壳 ×16", 9, {"f_spatial_fluid": 2000}, {"zero_photon_casing": 16}),
            ("sh_wm_graviton", "时空波矩阵 · 引力波捕获引力子碎片 ×16 + 超级磁盘阵列 ×8", 10, {"f_neutron_plasma": 2000, "f_spatial_fluid": 1000}, {"graviton_shard_sh": 16, "super_disk_array_sh": 8}),
            ("sh_wm_fluid", "时空波矩阵 · 时空涟漪催化空间流体与重轻子", 11, {"graviton_shard_sh": 4}, {"f_spatial_fluid": 12000, "f_heavy_lepton": 8000}),
        ],
        "sh_72_changes": [
            ("sh_72_workshop", "七十二变 · 幻化永恒格雷工坊数据模块 ×12 + 寰宇洁净维护仓 ×8", 10, {"zero_photon_casing": 4, "graviton_shard_sh": 4}, {"eternal_workshop_data_mod": 12, "cosmic_clean_gravity_hatch": 8}),
            ("sh_72_coins", "七十二变 · 原初铸币幻化山海通宝 ×64", 10, {"graviton_shard_sh": 4}, {"primordial_coin_sh": 64}),
            ("sh_72_alloys", "七十二变 · 七十二变万象金属 (创律/灿茶/原初恒坚/宇宙中子)", 11, {"primordial_coin_sh": 16, "f_spatial_fluid": 2000}, {"creon_ingot": 24, "mellion_ingot": 24, "proto_halkonite_ingot": 24, "cosmic_neutronium": 24}),
        ],
        "sh_worldline_osc": [
            ("sh_wo_wafers", "世线剥离震荡发生器 · 批量刻蚀原初世线蚀刻晶圆 ×24", 11, {"eternal_workshop_data_mod": 4, "f_quark_gluon": 2000}, {"primordial_worldline_wafer": 24}),
            ("sh_wo_soc", "世线剥离震荡发生器 · 世线刻蚀全套 SoC 晶圆", 12, {"primordial_worldline_wafer": 4, "f_phonon_medium": 2000}, {"starmetal_wafer_add": 16, "chaos_soc_wafer": 16, "primary_spacetime_soc_wafer": 16}),
            ("sh_wo_time", "世线剥离震荡发生器 · 剥离时间流体与液态时空", 13, {"primordial_worldline_wafer": 4, "f_spatial_fluid": 2000}, {"f_temporalfluid": 12000, "f_spacetime_fluid": 6000}),
        ],
        "sh_frag_collect": [
            ("sh_fc_frags", "原初世界碎片采集器 · 跨维度打捞原初世界碎片 ×24", 12, {"f_spatial_fluid": 2000}, {"primordial_world_fragment": 24}),
            ("sh_fc_ores", "原初世界碎片采集器 · 打捞深空珍稀矿脉 (山铜/秘银/振金/乌鲁/硅岩)", 12, {"primordial_world_fragment": 2}, {"m_orichalcum_ore": 64, "m_mithril_ore": 64, "m_vibranium_ore": 64, "m_uruium_ore": 64, "naquadah_ore": 64}),
            ("sh_fc_fluids", "原初世界碎片采集器 · 打捞白/黑矮星物质与原始物质", 13, {"primordial_world_fragment": 4}, {"f_white_dwarf_mtter": 12000, "f_black_dwarf_mtter": 12000, "f_primordialmatter": 8000}),
        ],
        "sh_ephemeral_f": [
            ("sh_ef_cores", "原初混沌蜉蝣解构结晶炉 · 解构凝结韶光晶核 ×16 + 六源统御核 ×16", 13, {"primordial_world_fragment": 6, "f_miracle_gas": 2000}, {"primordial_shaoguang_core": 16, "primordial_sixfold_core": 16}),
            ("sh_ef_chaos", "原初混沌蜉蝣解构结晶炉 · 蜉蝣解构混沌等离子 + 奇迹结晶", 13, {"primordial_world_fragment": 4, "f_chaos_plasma": 2000}, {"miracle_crystal": 24, "f_exciteddtec": 12000}),
            ("sh_ef_dtr", "原初混沌蜉蝣解构结晶炉 · 结晶超维度残渣 → 无尽+时空锭", 14, {"f_dimensionallytranscendentresidue": 4000, "primordial_shaoguang_core": 2}, {"infinity_ingot": 24, "spacetime_ingot": 24}),
        ],
        "sh_tianqiong": [
            ("sh_tq_hub", "原初天琼组装核心 · 批量组装万象衍生核 ×16 + 终焉聚合枢纽核 ×16", 14, {"primordial_shaoguang_core": 6, "primordial_sixfold_core": 6}, {"primordial_myriad_core": 16, "finality_agg_hub_core": 16}),
            ("sh_tq_creative", "原初天琼组装核心 · 天琼组装创造方块 + 创造电池", 14, {"primordial_myriad_core": 4, "f_spacetime_fluid": 2000}, {"create_casing": 24, "create_ultimate_battery": 4}),
            ("sh_tq_circuits", "原初天琼组装核心 · 天琼组装 UXV/OpV/MAX 三阶巅峰电路", 14, {"primordial_myriad_core": 4, "f_miracle_gas": 2000}, {"uxv_circuit": 12, "opv_circuit": 10, "max_circuit": 8}),
        ],
        "sh_eternal_smelt": [
            ("sh_es_coils", "原初永恒熔炼炉 · 零损耗熔铸永恒/海渊/调律源金线圈", 18, {"primordial_world_fragment": 4, "f_liquid_honkai": 4000}, {"eternity_coil": 6, "abyss_flux_coil": 6, "shirabon_coil": 6}),
            ("sh_es_soulium", "原初永恒熔炼炉 · 永恒炉火直出定向魂钢构件 ×32 + 虚空万藏 ×8", 17, {"f_liquid_honkai": 4000, "f_abyss_coolant": 4000}, {"oriented_soulium_component": 32, "artifact_void_archives": 8}),
            ("sh_es_singul", "原初永恒熔炼炉 · 冶炼时空奇点 ×16 + 奇迹结晶 ×32", 18, {"primordial_world_fragment": 4, "f_miracle_gas": 4000}, {"spacetime_singularity": 16, "miracle_crystal": 32}),
        ],
        "sh_causal_weave": [
            ("sh_cw_coils", "原初因果编织矩阵 · 因果编织 120K 虚数线圈 + 178K 重夸克线圈", 22, {"primordial_myriad_core": 4, "f_imaginary_phase_fluid": 4000}, {"imaginary_anchor_coil": 6, "hqdm_coil": 6}),
            ("sh_cw_hqdm", "原初因果编织矩阵 · 编织重夸克简并 ×32 + 时空静滞 ×16", 22, {"f_imaginary_lattice_slurry": 4000, "primordial_myriad_core": 2}, {"hqdm_ingot": 32, "spacetime_stasis_core": 16}),
            ("sh_cw_circuits", "原初因果编织矩阵 · 因果直出虚数一~四全套电路", 22, {"f_imaginary_phase_fluid": 4000, "primordial_coin_sh": 16}, {"imaginary_1_circuit": 6, "imaginary_2_circuit": 6, "imaginary_3_circuit": 6, "imaginary_4_circuit": 4}),
        ],
        "sh_shaoguang_agg": [
            ("sh_sa_qcoils", "原初韶光聚合核心 · 聚合 220K 量子纠缠线圈 + 量子编织主核", 26, {"primordial_shaoguang_core": 6, "f_sc_metal_hydrogen": 4000}, {"quantum_entangle_coil": 6, "quantum_weaver_core": 12}),
            ("sh_sa_qcirc", "原初韶光聚合核心 · 聚合量子一~四全套电路 + 终焉缓冲", 26, {"f_quantum_sea_fluid": 4000, "primordial_shaoguang_core": 4}, {"quantum_1_circuit": 6, "quantum_2_circuit": 6, "quantum_3_circuit": 6, "quantum_4_circuit": 4, "finality_buffer_unit": 16}),
            ("sh_sa_finality", "原初韶光聚合核心 · 韶光直出终焉统御核心 + 360K 终焉线圈", 28, {"finality_agg_hub_core": 4, "f_finality_void_flux": 4000}, {"finality_dominion_core": 16, "finality_convergence_coil": 4}),
        ],
    }
