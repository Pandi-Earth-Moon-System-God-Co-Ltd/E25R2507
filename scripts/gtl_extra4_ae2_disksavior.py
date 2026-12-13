"""Extra Chapter 4 Authentic GTL10 Catalog: AE2 Logistics & Disk Savior (ae2.snbt + disksavior.snbt).

Based directly on:
- GTL十周目/config/ftbquests/quests/chapters/ae2.snbt (10 quests — AE2 调整与样板自动化)
- GTL十周目/config/ftbquests/quests/chapters/disksavior.snbt (94 quests — 硬盘拯救者)

Highlights:
- Certus Quartz, Fluix Crystal, ME Controller Core, ME 64k Storage Cell, ME Infinity Cell
- Extended Pattern Provider (扩展样板供应器), ME Requester (ME 请求器), ME Interface & Extended IO Port
- Law-Cleaning Gravity Configuration Maintenance Hatch ("環太平洋擬装網" · 律法超净重力配置维护仓)
- Nuclear Waste ("西塞罗旷野的龙葵永不凋谢"), Steam Is My Last Life Corona Badge ("蒸汽是我最后的生命……")
- Super Quantum Chromodynamic Charge ("熵次元界大召唤" · 超级 QCD 爆弹)
- Iconic Facilities:
  * ME Pattern & Molecular Matrix (ME 扩展分子装配与样板矩阵)
  * Fluid Drilling Rig (流体钻井平台 · "現象之花的秘密")
  * Large Gas Collector (大型气体收集器)
  * Disk Savior Matrix (硬盘拯救者 · "救済の技法")
  * Creative Computation Provider ("夢之島思念公園" · 创造算力提供者)

Licensing:
- Uses ONLY LGPL-3.0 GTCEu 1.4.4 textures + procedural tinted overlays.
- Strictly excludes hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_extra4_ae2_disksavior_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    mv_casing = "assets/gtceu/textures/block/casings/voltage/mv/side.png"
    hv_casing = "assets/gtceu/textures/block/casings/voltage/hv/side.png"
    iv_casing = "assets/gtceu/textures/block/casings/voltage/iv/side.png"
    max_casing = "assets/gtceu/textures/block/casings/voltage/max/side.png"
    asm_c = "assets/gtceu/textures/block/casings/gcym/large_scale_assembling_casing.png"
    atomic_c = "assets/gtceu/textures/block/casings/gcym/atomic_casing.png"
    laser_c = "assets/gtceu/textures/block/casings/gcym/laser_safe_engraving_casing.png"

    # =========================================================================
    # 1. AUTHENTIC AE2 & DISK SAVIOR ITEMS (12 items, zero ID overlap)
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        ("certus_quartz_crystal", "赛特斯石英晶体 (AE2 核心)", "component", False, "ae2:certus_quartz_crystal",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#a8e8ff")),
        ("fluix_crystal", "福鲁伊克斯晶体 (Fluix)", "component", False, "ae2:fluix_crystal",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#b868ff")),
        ("me_controller_core", "ME 控制器核心 (需高级电路!)", "component", False, "ae2:controller",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/hv/side.png", "#b880ff")),
        ("me_storage_cell_64k", "ME 64k 存储元件 & 磁盘", "component", False, "ae2:item_storage_cell_64k",
         ("gt_tint", "assets/gtceu/textures/item/data_stick.png", "#70c8ff")),
        ("me_pattern_provider", "扩展样板供应器 (下单合成核心)", "component", False, "expatternprovider:ex_pattern_provider",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/ev/side.png", "#88d8ff")),
        ("me_requester", "ME 请求器 & 扩展 IO 端口", "component", False, "merequester:requester",
         ("gt_tint", "assets/gtceu/textures/item/data_orb.png", "#78f0ff")),
        ("me_infinity_cell", "ME 无限存储元件", "component", False, "ae2:creative_item_cell",
         ("gt_tint", "assets/gtceu/textures/item/data_orb.png", "#ff90ff")),
        ("nuclear_waste_sample", "核废料 (西塞罗旷野的龙葵永不凋谢)", "dust", False, "kubejs:nuclear_waste",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/dull/dust.png", "#78a838")),
        ("law_cleaning_gravity_maint", "律法超净重力配置维护仓 (環太平洋擬装網)", "component", False, "gtceu:law_cleaning_gravity_configuration_maintenance_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/cleanroom/sterilizing_filter_casing.png", "#88e0ff")),
        ("steam_last_life_badge", "「蒸汽是我最后的生命」日冕徽章", "component", False, "disksavior:steam_is_my_last_life",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#fff4c0")),
        ("qcd_charge_super", "超级量子色动力学爆弹 (熵次元界大召唤!)", "component", False, "disksavior:quantum_chromodynamic_charge_super",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ff38b8")),
    ]

    # =========================================================================
    # 2. AUTHENTIC AE2 & DISK SAVIOR FACILITIES (5 buildings!)
    # =========================================================================
    buildings: List[Tuple] = [
        ("me_pattern_matrix", "ME 扩展分子装配与样板矩阵 (MV–MAX)", "multiblock", "machine", "me_autocraft", 30, "me_auto_parts", "t_mv",
         {"mv_hull": 1, "certus_quartz_crystal": 8, "fluix_crystal": 8, "mv_circuit": 2},
         "AE2 自动下单合成矩阵 · 接入扩展样板供应器与 ME 请求器，一键批量自动补货常用线缆、基板与电子元件！",
         ("mach", mv_casing, "assets/gtceu/textures/block/multiblock/network_switch/overlay_front.png", (185, 165, 255), (140, 120, 255)), None),

        ("fluid_drilling_rig", "流体钻井平台 (MV–UV · 現象之花的秘密)", "multiblock", "machine", "fluid_drill", 12, "fdr_crude_gas", "t_mv",
         {"mv_hull": 1, "aluminium_ingot": 12, "steel_plate": 12, "mv_circuit": 2},
         "钻探基岩深层流体矿脉 · 无需手动寻矿，持续高速抽取原油、氮气、氦气与稀有流体！",
         ("mach", hv_casing, "assets/gtceu/textures/block/multiblock/large_miner/overlay_front.png", (165, 210, 255), (85, 195, 255)), None),

        ("large_gas_collector", "大型气体收集器 (HV–MAX · 硬盘拯救者)", "multiblock", "machine", "gas_collector", 30, "lgc_air_noble", "t_hv",
         {"hv_hull": 1, "stainless_steel": 12, "hv_pump": 2, "hv_circuit": 2},
         "硬盘拯救者实用多方块 · 高并行直接收集氧气、氮气、氩气与氦气，彻底解放空气压缩线！",
         ("mach", hv_casing, "assets/gtceu/textures/block/machines/gas_collector/overlay_front.png", (175, 245, 255), (90, 225, 255)), None),

        ("disk_savior_compressor", "硬盘拯救者 · 救済の技法矩阵 (IV–MAX)", "endgame", "machine", "disk_savior", 30, "ds_save_disk_iv", "t_iv",
         {"iv_hull": 2, "me_pattern_provider": 2, "me_requester": 2, "iv_circuit": 2},
         "GTL10「硬盘拯救者」核心巨构 · 避免 AE2 硬盘因杂项过多爆掉，高效重构核废料、副产与超级 QCD 爆弹！",
         ("mach", iv_casing, "assets/gtceu/textures/block/multiblock/hpca/overlay_front.png", (215, 185, 255), (175, 120, 255)), None),

        ("creative_computation_provider", "创造算力提供者 (夢之島思念公園 · MAX)", "endgame", "machine", "creative_comp", 30, "ccp_dream_island", "t_max",
         {"max_hull": 4, "creative_data_hatch": 1, "me_infinity_cell": 2, "law_cleaning_gravity_maint": 1},
         "「夢之島思念公園」· 创造级算力与磁盘终极归宿，凝聚日冕徽章「蒸汽是我最后的生命」与全谱数据宝珠！",
         ("mach", max_casing, "assets/gtceu/textures/block/multiblock/hpca/overlay_front.png", (255, 240, 185), (255, 215, 95)), None),
    ]

    # =========================================================================
    # 3. AUTHENTIC AE2 & DISK SAVIOR RECIPES (MV -> MAX!)
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut, ticks=45, circuit=None, gate="t_mv", src="GTL10 AE2"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier, "gate": gate,
            "input": inp, "output": out, "eut": float(eut), "steam": 0,
            "ticks": ticks, "seconds": max(0.6, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": None, "chance": [], "source": src,
        })

    # --- MV (Tier 2): Certus Quartz, Fluix, Fluid Drilling Rig, ME Pattern Matrix ---
    rec("mix_certus_fluix", "MV 搅拌机 · 赛特斯石英 + 福鲁伊克斯晶体", "mixer", 2,
        {"quartz_sand": 4, "redstone": 4, "silicon_ingot": 2, "f_water": 1000},
        {"certus_quartz_crystal": 8, "fluix_crystal": 8}, eut=96, ticks=50, gate="t_mv")
    rec("fdr_crude_gas", "流体钻井平台 · 深层钻采原油+氮气+氦气", "fluid_drill", 2,
        {"f_water": 500}, {"f_crude_oil": 4000, "f_nitrogen": 2000, "f_helium": 1000},
        eut=96, ticks=40, gate="t_mv", src="GTL10 DiskSavior")
    rec("me_auto_parts", "ME 样板矩阵 · 自动下单补货线缆/基板/铁板", "me_autocraft", 2,
        {"iron_ingot": 4, "copper_ingot": 4, "tin_ingot": 4, "rubber_bar": 2},
        {"iron_plate": 4, "copper_cable": 8, "tin_cable": 8}, eut=96, ticks=30, gate="t_mv")

    # --- HV -> EV (Tier 3-4): ME Controller, 64k Cell, Extended Pattern Provider, ME Requester, Large Gas Collector ---
    rec("asm_me_controller_cell", "HV 组装机 · ME 控制器核心 + 64k 存储元件", "assembler", 3,
        {"fluix_crystal": 8, "silicon_ingot": 8, "hv_circuit": 2, "stainless_steel": 4},
        {"me_controller_core": 2, "me_storage_cell_64k": 4}, eut=480, ticks=55, gate="t_hv")
    rec("lgc_air_noble", "大型气体收集器 · 极速收集氧/氮/氩/氦", "gas_collector", 3,
        {"f_air": 1000}, {"f_oxygen": 4000, "f_nitrogen": 4000, "f_argon": 2000, "f_helium": 2000},
        eut=480, ticks=30, gate="t_hv", src="GTL10 DiskSavior")
    rec("asm_me_provider_req", "EV 组装机 · 扩展样板供应器 + ME 请求器", "assembler", 4,
        {"me_controller_core": 1, "me_storage_cell_64k": 2, "ev_circuit": 2, "titanium_ingot": 4},
        {"me_pattern_provider": 4, "me_requester": 4}, eut=1920, ticks=55, gate="t_ev")

    # --- IV -> UV (Tier 5-8): Disk Savior Matrix, Nuclear Waste, Law-Cleaning Gravity Maint Hatch ---
    rec("ds_save_disk_iv", "硬盘拯救者 · 救済の技法 (回收核废料→钚/钐/钨钢!)", "disk_savior", 5,
        {"tungstate_ore": 4, "platinum_ore": 4, "f_sulfuric_acid": 1000},
        {"nuclear_waste_sample": 4, "plutonium_ingot": 4, "samarium_dust": 8, "tungstensteel_ingot": 8},
        eut=7680, ticks=40, gate="t_iv", src="GTL10 DiskSavior")
    rec("al_law_gravity_maint", "进阶装配线 · 律法超净重力配置维护仓 (環太平洋擬装網)", "assembly_line", 8,
        {"gravity_hatch": 1, "sterile_maint_hatch": 1, "auto_config_maint_hatch": 1, "neutronium_ingot": 4},
        {"law_cleaning_gravity_maint": 1}, eut=491520, ticks=55, gate="t_uv", src="GTL10 DiskSavior")

    # --- UXV -> MAX (Tier 12-14): ME Infinity Cell, Super QCD Charge ("熵次元界大召唤"), Creative Computation Provider! ---
    rec("ds_super_qcd_infcell", "硬盘拯救者 · 熵次元界大召唤 (超级 QCD 爆弹 + ME 无限元件!)", "disk_savior", 12,
        {"qcd_charge": 4, "me_storage_cell_64k": 4, "cosmic_neutronium": 4, "nuclear_waste_sample": 4},
        {"qcd_charge_super": 4, "me_infinity_cell": 4}, eut=125829120, ticks=45, gate="t_uxv", src="GTL10 DiskSavior")
    rec("ccp_dream_island", "创造算力提供者 (夢之島思念公園) · 日冕徽章「蒸汽是我最后的生命」", "creative_comp", 14,
        {"f_steam": 1000, "qcd_charge_super": 1},
        {"steam_last_life_badge": 2, "research_data_orb": 8, "f_miracle_gas": 8000},
        eut=2013265920, ticks=35, gate="t_max", src="GTL10 DiskSavior")

    # =========================================================================
    # 4. AUTHENTIC EXTRA CHAPTER 4: AE2 & DISK SAVIOR (9 quests!)
    # =========================================================================
    ch_ex4_ae2_disk: Dict[str, Any] = {
        "id": "ch_ex4_ae2_disk",
        "index": 19,
        "tier": 2,
        "title": "外传 · AE2 物流 & 硬盘拯救者",
        "sourceFile": "disksavior.snbt",
        "status": "complete",
        "desc": "整合包最后一篇官方外传！融合「AE2 调整」(10 项) 与充满诗意与硬核浪漫的「硬盘拯救者」(94 项)：赛特斯/福鲁伊克斯晶体 → 流体钻井平台(現象之花的秘密) & ME 扩展样板矩阵 → 大型气体收集器 & ME 控制器/64k 磁盘 → 扩展样板供应器与 ME 请求器 → 硬盘拯救者(救済の技法)与核废料回收 → 律法超净重力配置维护仓(環太平洋擬装網) → 超级 QCD 爆弹(熵次元界大召唤)与 ME 无限元件 → 创造算力提供者(夢之島思念公園)与日冕徽章「蒸汽是我最后的生命……」！",
        "quests": [
            {"id": "qex4_certus_drill", "title": "赛特斯/福鲁伊克斯 & 流体钻井平台 (現象之花的秘密)", "desc": "制备 AE2 核心晶体，建造 MV 流体钻井平台抽取原油/氮气，并搭起 ME 扩展分子装配与样板矩阵！",
             "targets": [{"kind": "item", "id": "certus_quartz_crystal", "count": 8}, {"kind": "item", "id": "fluix_crystal", "count": 8}, {"kind": "building", "id": "fluid_drilling_rig", "count": 1}, {"kind": "building", "id": "me_pattern_matrix", "count": 1}],
             "reward": {"fluix_crystal": 16}},
            {"id": "qex4_me_controller_gas", "title": "ME 控制器怎么合成不了？& 大型气体收集器", "desc": "用 HV 高级电路合成 ME 控制器核心与 64k 磁盘，并建造大型气体收集器彻底解放空气线！",
             "targets": [{"kind": "item", "id": "me_controller_core", "count": 2}, {"kind": "item", "id": "me_storage_cell_64k", "count": 4}, {"kind": "building", "id": "large_gas_collector", "count": 1}],
             "reward": {"me_storage_cell_64k": 4}},
            {"id": "qex4_provider_requester", "title": "扩展样板供应器 & ME 请求器 · 自动下单时代", "desc": "制造扩展样板供应器与 ME 请求器，实现全厂零手动补货自动下单合成！",
             "targets": [{"kind": "item", "id": "me_pattern_provider", "count": 4}, {"kind": "item", "id": "me_requester", "count": 4}],
             "reward": {"me_pattern_provider": 4}},
            {"id": "qex4_disk_savior", "title": "硬盘拯救者 · 救済の技法 & 西塞罗旷野的核废料", "desc": "建造「硬盘拯救者」矩阵，防止磁盘爆掉并高效回收核废料、钚、钐与钨钢！",
             "targets": [{"kind": "building", "id": "disk_savior_compressor", "count": 1}, {"kind": "item", "id": "nuclear_waste_sample", "count": 4}],
             "reward": {"plutonium_ingot": 8}},
            {"id": "qex4_law_maint", "title": "環太平洋擬装網 · 律法超净重力配置维护仓", "desc": "将重力仓、无菌超净仓与全自动五倍速配置仓合而为一，铸就终极律法维护仓！",
             "targets": [{"kind": "item", "id": "law_cleaning_gravity_maint", "count": 1}],
             "reward": {"law_cleaning_gravity_maint": 1}},
            {"id": "qex4_super_qcd_inf", "title": "熵次元界大召唤 · 超级 QCD 爆弹 & ME 无限元件", "desc": "在硬盘拯救者矩阵中召唤超级量子色动力学爆弹，并合出永不溢出的 ME 无限存储元件！",
             "targets": [{"kind": "item", "id": "qcd_charge_super", "count": 4}, {"kind": "item", "id": "me_infinity_cell", "count": 4}],
             "reward": {"me_infinity_cell": 4}},
            {"id": "qex4_dream_island_corona", "title": "夢之島思念公園 · 「蒸汽是我最后的生命……」", "desc": "建造创造算力提供者，重温第一缕蒸汽的初心，摘得象征太阳炽烈皇冠的日冕徽章，达成全 20 章大满贯！",
             "targets": [{"kind": "building", "id": "creative_computation_provider", "count": 1}, {"kind": "item", "id": "steam_last_life_badge", "count": 2}],
             "reward": {"steam_last_life_badge": 2, "fishbig_plush": 1}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapters": [ch_ex4_ae2_disk],
    }
