"""Complete MV (Tier 2) -> MAX+16 (Tier 30) GTL10 Catalog Extension for Godot 4.
Imported by scripts/export-godot-data.py and merged with the ULV -> LV vertical slice
to create the full 31-tier (ULV..MAX+16) pure-GregTech database (gtl_max16.json).

Licensing boundary:
- Uses ONLY LGPL-3.0 GTCEu 1.4.4 textures + procedural tinted overlays + local MC vanilla icons.
- Strictly excludes hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


# 12 Heating Coil Tiers (1800K Cupronickel -> 178,000K HQDM)
COIL_TIERS: List[Dict[str, Any]] = [
    {"id": "cupronickel_coil", "name": "白铜线圈", "temp": 1800, "tier": 1, "discount": 1},
    {"id": "kanthal_coil", "name": "坎塔尔线圈", "temp": 2700, "tier": 2, "discount": 1},
    {"id": "nichrome_coil", "name": "镍铬合金线圈", "temp": 3600, "tier": 3, "discount": 2},
    {"id": "rtm_coil", "name": "钌钨钼线圈", "temp": 4500, "tier": 4, "discount": 2},
    {"id": "hssg_coil", "name": "高速钢-G 线圈", "temp": 5400, "tier": 5, "discount": 4},
    {"id": "naquadah_coil", "name": "硅岩线圈", "temp": 7200, "tier": 6, "discount": 4},
    {"id": "trinium_coil", "name": "凯金线圈", "temp": 9001, "tier": 7, "discount": 8},
    {"id": "tritanium_coil", "name": "三钛线圈", "temp": 10800, "tier": 8, "discount": 8},
    {"id": "abyssalalloy_coil", "name": "渊狱合金线圈", "temp": 12600, "tier": 8, "discount": 12},
    {"id": "titansteel_coil", "name": "泰坦钢线圈", "temp": 14400, "tier": 9, "discount": 16},
    {"id": "adamantine_coil", "name": "精金线圈", "temp": 16200, "tier": 10, "discount": 16},
    {"id": "naquadriatictaranium_coil", "name": "超能硅岩-塔兰线圈", "temp": 18000, "tier": 10, "discount": 24},
    {"id": "uruium_coil", "name": "乌鲁线圈", "temp": 27300, "tier": 11, "discount": 24},
    {"id": "starmetal_coil", "name": "星辉线圈", "temp": 29800, "tier": 12, "discount": 32},
    {"id": "infinity_coil", "name": "无尽线圈", "temp": 31000, "tier": 13, "discount": 32},
    {"id": "hypogen_coil", "name": "海珀珍线圈", "temp": 34000, "tier": 13, "discount": 16},
    {"id": "eternity_coil", "name": "永恒线圈", "temp": 36000, "tier": 16, "discount": 32},
    {"id": "abyss_flux_coil", "name": "海渊磁束线圈", "temp": 48000, "tier": 17, "discount": 48},
    {"id": "shirabon_coil", "name": "调律源金线圈", "temp": 64000, "tier": 18, "discount": 64},
    {"id": "imaginary_anchor_coil", "name": "虚数锚定线圈", "temp": 120000, "tier": 20, "discount": 96},
    {"id": "hqdm_coil", "name": "重夸克简并线圈", "temp": 178000, "tier": 22, "discount": 128},
    {"id": "quantum_entangle_coil", "name": "量子纠缠超导线圈", "temp": 220000, "tier": 24, "discount": 192},
    {"id": "finality_convergence_coil", "name": "终焉大统一线圈", "temp": 360000, "tier": 28, "discount": 256},
]


def tier_v(t: int) -> int:
    return 8 * (4 ** t)


def tier_va(t: int) -> int:
    return max(7, (tier_v(t) * 15) // 16)


def get_mv_to_max16_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    # =========================================================================
    # 1. ITEMS & FLUIDS (MV Tier 2 -> MAX+16 Tier 30)
    # =========================================================================
    # (id, name, category, is_fluid, gt_source_id, icon_spec)
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # --- New Mid/High-Tier Ores & Fluids ---
        ("f_crude_oil", "原油 (mB)", "fluid", True, "f:gtceu:oil", ("proc", "fluid", "#1e1e22")),
        ("f_ethylene", "乙烯 (mB)", "fluid", True, "f:gtceu:ethylene", ("proc", "gas", "#d8e2e8")),
        ("f_polyethylene", "聚乙烯 (mB)", "fluid", True, "f:gtceu:polyethylene", ("proc", "fluid", "#d8dcd8")),
        ("f_ptfe", "聚四氟乙烯 PTFE (mB)", "fluid", True, "f:gtceu:polytetrafluoroethylene", ("proc", "fluid", "#545864")),
        ("f_epoxy", "环氧树脂 (mB)", "fluid", True, "f:gtceu:epoxy", ("proc", "fluid", "#c98b24")),
        ("f_pbi", "聚苯并咪唑 PBI (mB)", "fluid", True, "f:gtceu:polybenzimidazole", ("proc", "fluid", "#2c2a30")),
        ("f_helium_plasma", "氦等离子体 (mB)", "fluid", True, "f:gtceu:helium_plasma", ("proc", "gas", "#fff088")),
        ("f_neutron_plasma", "中子等离子体 (mB)", "fluid", True, "f:gtceu:neutronium_plasma", ("proc", "gas", "#eef8ff")),
        ("f_quark_gluon", "高能夸克胶子等离子体 (mB)", "fluid", True, "f:gtceu:quark_gluon_plasma", ("proc", "gas", "#ff48c8")),
        ("f_spatial_fluid", "空间流体 (mB)", "fluid", True, "f:gtceu:spatialfluid", ("proc", "fluid", "#48b8ff")),
        ("f_miracle_gas", "奇迹之气 (mB)", "fluid", True, "f:gtceu:miracle_gas", ("proc", "gas", "#ffcf58")),

        ("chrome_ore", "红宝石/铬矿", "ore", False, "gtceu:raw_ruby", ("mat", "raw_ore", "gtceu:chrome")),
        ("rutile_ore", "金红石矿", "ore", False, "gtceu:raw_ilmenite", ("mat", "raw_ore", "gtceu:titanium")),
        ("tungstate_ore", "钨酸矿", "ore", False, "gtceu:raw_tungstate", ("mat", "raw_ore", "gtceu:tungsten")),
        ("platinum_ore", "铂族矿", "ore", False, "gtceu:raw_platinum", ("mat", "raw_ore", "gtceu:platinum")),
        ("naquadah_ore", "硅岩矿", "ore", False, "gtceu:raw_naquadah", ("mat", "raw_ore", "gtceu:naquadah")),

        # --- MV (Tier 2, 128 EU/t) ---
        ("silicon_ingot", "硅锭", "ingot", False, "gtceu:silicon_ingot", ("mat", "ingot", "gtceu:silicon")),
        ("kanthal_ingot", "坎塔尔合金锭", "ingot", False, "gtceu:kanthal_ingot", ("mat", "ingot", "gtceu:kanthal")),
        ("kanthal_coil", "坎塔尔线圈方块 (2700K)", "component", False, "gtceu:kanthal_coil_block", ("gt_item", "assets/gtceu/textures/block/casings/coils/machine_coil_kanthal.png")),
        ("mv_hull", "MV 机器方块", "component", False, "gtceu:mv_machine_hull", ("gt_item", "assets/gtceu/textures/block/casings/voltage/mv/side.png")),
        ("mv_circuit", "MV 良好电子电路", "circuit", False, "gtceu:good_electronic_circuit", ("gt_item", "assets/gtceu/textures/item/good_electronic_circuit.png")),

        # --- HV (Tier 3, 512 EU/t) ---
        ("chrome_ingot", "铬锭", "ingot", False, "gtceu:chromium_ingot", ("mat", "ingot", "gtceu:chromium")),
        ("stainless_steel", "不锈钢锭", "ingot", False, "gtceu:stainless_steel_ingot", ("mat", "ingot", "gtceu:stainless_steel")),
        ("nichrome_ingot", "镍铬合金锭", "ingot", False, "gtceu:nichrome_ingot", ("mat", "ingot", "gtceu:nichrome")),
        ("nichrome_coil", "镍铬合金线圈 (3600K)", "component", False, "gtceu:nichrome_coil_block", ("gt_item", "assets/gtceu/textures/block/casings/coils/machine_coil_nichrome.png")),
        ("hv_hull", "HV 机器方块", "component", False, "gtceu:hv_machine_hull", ("gt_item", "assets/gtceu/textures/block/casings/voltage/hv/side.png")),
        ("hv_circuit", "HV 集成处理器", "circuit", False, "gtceu:micro_processor", ("gt_item", "assets/gtceu/textures/item/micro_processor.png")),

        # --- EV (Tier 4, 2,048 EU/t) ---
        ("titanium_ingot", "钛锭", "ingot", False, "gtceu:titanium_ingot", ("mat", "ingot", "gtceu:titanium")),
        ("rtm_alloy_ingot", "钌钨钼合金锭", "ingot", False, "gtceu:rtm_alloy_ingot", ("mat", "ingot", "gtceu:rtm_alloy")),
        ("rtm_coil", "钌钨钼线圈 (4500K)", "component", False, "gtceu:rtm_alloy_coil_block", ("gt_item", "assets/gtceu/textures/block/casings/coils/machine_coil_rtm_alloy.png")),
        ("ev_hull", "EV 机器方块", "component", False, "gtceu:ev_machine_hull", ("gt_item", "assets/gtceu/textures/block/casings/voltage/ev/side.png")),
        ("ev_circuit", "EV 纳米处理器", "circuit", False, "gtceu:nano_processor", ("gt_item", "assets/gtceu/textures/item/nano_processor.png")),

        # --- IV (Tier 5, 8,192 EU/t) ---
        ("tungstensteel_ingot", "钨钢锭", "ingot", False, "gtceu:tungsten_steel_ingot", ("mat", "ingot", "gtceu:tungsten_steel")),
        ("platinum_ingot", "铂锭", "ingot", False, "gtceu:platinum_ingot", ("mat", "ingot", "gtceu:platinum")),
        ("hssg_ingot", "高速钢-G 锭", "ingot", False, "gtceu:hssg_ingot", ("mat", "ingot", "gtceu:hssg")),
        ("hssg_coil", "高速钢-G 线圈 (5400K)", "component", False, "gtceu:hssg_coil_block", ("gt_item", "assets/gtceu/textures/block/casings/coils/machine_coil_hssg.png")),
        ("iv_hull", "IV 机器方块", "component", False, "gtceu:iv_machine_hull", ("gt_item", "assets/gtceu/textures/block/casings/voltage/iv/side.png")),
        ("iv_circuit", "IV 量子处理器", "circuit", False, "gtceu:quantum_processor", ("gt_item", "assets/gtceu/textures/item/quantum_processor.png")),

        # --- LuV (Tier 6, 32,768 EU/t) ---
        ("iridium_ingot", "铱锭", "ingot", False, "gtceu:iridium_ingot", ("mat", "ingot", "gtceu:iridium")),
        ("rhodium_plated_palladium", "镀铑钯锭", "ingot", False, "gtceu:rhodium_plated_palladium_ingot", ("mat", "ingot", "gtceu:rhodium_plated_palladium")),
        ("naquadah_ingot", "硅岩锭", "ingot", False, "gtceu:naquadah_ingot", ("mat", "ingot", "gtceu:naquadah")),
        ("naquadah_coil", "硅岩线圈 (7200K)", "component", False, "gtceu:naquadah_coil_block", ("gt_item", "assets/gtceu/textures/block/casings/coils/machine_coil_naquadah.png")),
        ("luv_hull", "LuV 机器方块", "component", False, "gtceu:luv_machine_hull", ("gt_item", "assets/gtceu/textures/block/casings/voltage/luv/side.png")),
        ("luv_circuit", "LuV 晶体处理器", "circuit", False, "gtceu:crystal_processor", ("gt_item", "assets/gtceu/textures/item/crystal_processor.png")),

        # --- ZPM (Tier 7, 131,072 EU/t) ---
        ("naquadah_alloy", "硅岩合金锭", "ingot", False, "gtceu:naquadah_alloy_ingot", ("mat", "ingot", "gtceu:naquadah_alloy")),
        ("trinium_ingot", "凯金锭", "ingot", False, "gtceu:trinium_ingot", ("mat", "ingot", "gtceu:trinium")),
        ("trinium_coil", "凯金线圈 (9001K)", "component", False, "gtceu:trinium_coil_block", ("gt_item", "assets/gtceu/textures/block/casings/coils/machine_coil_trinium.png")),
        ("zpm_hull", "ZPM 机器方块", "component", False, "gtceu:zpm_machine_hull", ("gt_item", "assets/gtceu/textures/block/casings/voltage/zpm/side.png")),
        ("zpm_circuit", "ZPM 湿件处理器", "circuit", False, "gtceu:wetware_processor", ("gt_item", "assets/gtceu/textures/item/wetware_processor.png")),

        # --- UV (Tier 8, 524,288 EU/t) ---
        ("darmstadtium_ingot", "镄锭", "ingot", False, "gtceu:darmstadtium_ingot", ("mat", "ingot", "gtceu:darmstadtium")),
        ("tritanium_ingot", "三钛锭", "ingot", False, "gtceu:tritanium_ingot", ("mat", "ingot", "gtceu:tritanium")),
        ("tritanium_coil", "三钛线圈 (10800K)", "component", False, "gtceu:tritanium_coil_block", ("gt_item", "assets/gtceu/textures/block/casings/coils/machine_coil_tritanium.png")),
        ("neutronium_ingot", "中子素锭", "ingot", False, "gtceu:neutronium_ingot", ("mat", "ingot", "gtceu:neutronium")),
        ("uv_hull", "UV 机器方块", "component", False, "gtceu:uv_machine_hull", ("gt_item", "assets/gtceu/textures/block/casings/voltage/uv/side.png")),
        ("uv_circuit", "UV 湿件主机", "circuit", False, "gtceu:wetware_processor_mainframe", ("gt_item", "assets/gtceu/textures/item/wetware_processor_mainframe.png")),

        # --- UHV (Tier 9, 2.10 MEU/t) ---
        ("enriched_naquadria", "超能硅岩锭", "ingot", False, "gtceu:naquadria_ingot", ("mat", "ingot", "gtceu:naquadria")),
        ("qft_core", "量子场操纵核心", "component", False, "gtceu:quantum_star", ("gt_item", "assets/gtceu/textures/item/quantum_star.png")),
        ("uhv_hull", "UHV 机器方块", "component", False, "gtceu:uhv_machine_hull", ("gt_item", "assets/gtceu/textures/block/casings/voltage/uhv/side.png")),
        ("uhv_circuit", "UHV 生物神经主机", "circuit", False, "gtlcore:bioware_mainframe", ("gt_tint", "assets/gtceu/textures/item/wetware_processor_mainframe.png", "#55ff99")),

        # --- UEV (Tier 10, 8.39 MEU/t) ---
        ("vibranium_ingot", "振金锭", "ingot", False, "gtceu:vibranium_ingot", ("mat", "ingot", "gtceu:vibranium")),
        ("starmetal_ingot", "星辉锭", "ingot", False, "gtceu:starmetal_ingot", ("mat", "ingot", "gtceu:starmetal")),
        ("uev_hull", "UEV 机器方块", "component", False, "gtceu:uev_machine_hull", ("gt_item", "assets/gtceu/textures/block/casings/voltage/uev/side.png")),
        ("uev_circuit", "UEV 光学主机", "circuit", False, "gtlcore:optical_mainframe", ("gt_tint", "assets/gtceu/textures/item/crystal_processor_mainframe.png", "#ffe666")),

        # --- UIV (Tier 11, 33.55 MEU/t) ---
        ("draconium_ingot", "龙锭", "ingot", False, "gtceu:draconium_ingot", ("mat", "ingot", "gtceu:draconium")),
        ("awakened_draconium", "觉醒龙锭", "ingot", False, "gtceu:draconiumawakened_ingot", ("mat", "ingot", "gtceu:draconiumawakened")),
        ("uiv_hull", "UIV 机器方块", "component", False, "gtceu:uiv_machine_hull", ("gt_item", "assets/gtceu/textures/block/casings/voltage/uiv/side.png")),
        ("uiv_circuit", "UIV 异星主机", "circuit", False, "gtlcore:exotic_mainframe", ("gt_tint", "assets/gtceu/textures/item/quantum_processor_mainframe.png", "#ff66cc")),

        # --- UXV (Tier 12, 134.2 MEU/t) ---
        ("cosmic_neutronium", "宇宙中子素锭", "ingot", False, "gtceu:cosmicneutronium_ingot", ("mat", "ingot", "gtceu:cosmicneutronium")),
        ("uxv_hull", "UXV 机器方块", "component", False, "gtceu:uxv_machine_hull", ("gt_item", "assets/gtceu/textures/block/casings/voltage/uxv/side.png")),
        ("uxv_circuit", "UXV 寰宇主机", "circuit", False, "gtlcore:cosmic_mainframe", ("gt_tint", "assets/gtceu/textures/item/nano_processor_mainframe.png", "#44e0ff")),

        # --- OpV (Tier 13, 536.9 MEU/t) ---
        ("chaos_matter", "混沌物质锭", "ingot", False, "gtceu:chaos_ingot", ("mat", "ingot", "gtceu:chaos")),
        ("hypogen_ingot", "海珀珍锭", "ingot", False, "gtceu:hypogen_ingot", ("mat", "ingot", "gtceu:hypogen")),
        ("hypogen_coil", "海珀珍线圈 (34000K)", "component", False, "kubejs:hypogen_coil_block", ("gt_tint", "assets/gtceu/textures/block/casings/coils/machine_coil_superconductor.png", "#ff9658")),
        ("opv_hull", "OpV 机器方块", "component", False, "gtceu:opv_machine_hull", ("gt_item", "assets/gtceu/textures/block/casings/voltage/opv/side.png")),
        ("opv_circuit", "OpV 超时空主机", "circuit", False, "gtlcore:suprachronal_opv", ("gt_tint", "assets/gtceu/textures/item/wetware_processor_mainframe.png", "#7098ff")),

        # --- MAX (Tier 14, 2.15 GEU/t) ---
        ("infinity_ingot", "无尽锭", "ingot", False, "gtceu:infinity_ingot", ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/ingot.png", "#e8f6ff")),
        ("spacetime_ingot", "时空锭", "ingot", False, "gtceu:spacetime_ingot", ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/ingot.png", "#b6d8ff")),
        ("mhd_starmatter", "磁流体约束恒星物质", "ingot", False, "gtceu:magnetohydrodynamicallyconstrainedstarmatter_ingot", ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/ingot.png", "#ffe8a0")),
        ("max_hull", "MAX 创造机器方块", "component", False, "gtceu:max_machine_hull", ("gt_item", "assets/gtceu/textures/block/casings/voltage/max/side.png")),
        ("max_circuit", "MAX 超时空复合主机", "circuit", False, "kubejs:suprachronal_mainframe_complex", ("gt_tint", "assets/gtceu/textures/item/wetware_processor_mainframe.png", "#ff5252")),
    ]

    # --- MAX+1 (Tier 15) -> MAX+16 (Tier 30) Authentic GTL10 Super-MAX Progression! ---
    maxp_specs = [
        (1,  "magmatter_ingot",          "磁物质锭",             "gtceu:magmatter_ingot",             "#ff66aa", "ingot"),
        (2,  "eternity_ingot",           "永恒锭",               "gtceu:eternity_ingot",              "#ffd966", "ingot"),
        (3,  "spacetime_singularity",    "时空奇点",             "gtlcore:spacetime_singularity",     "#66d9ff", "gem"),
        (4,  "shirabon_ingot",           "调律源金锭 (64000K)",  "gtceu:shirabon_ingot",              "#e02472", "ingot"),
        (5,  "supratemporal_engine",     "超维度时序增压引擎",   "gtladditions:supratemporal_engine", "#70a8ff", "gear"),
        (6,  "astral_nexus_core",        "星界汇聚枢纽核心",     "gtladditions:astral_nexus_core",    "#b078ff", "gem"),
        (7,  "spacetime_stasis_core",    "时空静滞核心",         "gtladditions:spacetime_stasis",     "#40f0d8", "gem"),
        (8,  "hqdm_ingot",               "重夸克简并物质 (178kK)","gtceu:heavy_quark_degenerate_matter","#58e840","ingot"),
        (9,  "subspace_corridor_core",   "亚空间航道枢纽核心",   "gtladditions:subspace_corridor",    "#ff8c38", "gear"),
        (10, "void_essence",             "虚无精粹",             "gtlsupb:void_essence",              "#8c48ff", "gem"),
        (11, "rank_derivation_core",     "秩数衍构矩阵核心",     "gtlsupb:rank_derivation_core",      "#ff5890", "gear"),
        (12, "two_way_foil",             "二向箔",               "kubejs:two_way_foil",               "#e8f4ff", "plate"),
        (13, "quantum_weaver_core",      "量子编织主核",         "gtlsupb:quantum_weaver_core",       "#38f5ff", "gem"),
        (14, "eternity_module_core",     "因果永恒核心",         "gtlsupb:eternity_module_core",      "#ffe048", "gem"),
        (15, "genesis_singularity",      "原初创世奇点",         "gtlcore:genesis_singularity",       "#ff78e8", "gem"),
        (16, "max16_omega_crown",        "MAX+16 终极创世冠冕",  "gtlcore:max16_omega_crown",         "#ffffff", "crown"),
    ]
    # Extra iconic Super-MAX coils & intermediate items
    items.extend([
        ("eternity_coil", "永恒线圈 (36000K)", "component", False, "kubejs:eternity_coil_block", ("gt_tint", "assets/gtceu/textures/block/casings/coils/machine_coil_superconductor.png", "#ffd848")),
        ("shirabon_coil", "调律源金线圈 (64000K)", "component", False, "gtlcore:shirabon_coil_block", ("gt_tint", "assets/gtceu/textures/block/casings/coils/machine_coil_superconductor.png", "#e62472")),
        ("hqdm_coil", "重夸克简并线圈 (178000K)", "component", False, "gtlcore:hqdm_coil_block", ("gt_tint", "assets/gtceu/textures/block/casings/coils/machine_coil_superconductor.png", "#52f040")),
        ("miracle_crystal", "奇迹结晶", "component", False, "gtlcore:miracle_crystal", ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ffdd66")),
        ("command_block_core", "命令方块核心", "component", False, "minecraft:command_block", ("gt_tint", "assets/gtceu/textures/block/casings/voltage/max/side.png", "#f0a060")),
    ])
    for step, mid, mname, src, chex, shape in maxp_specs:
        tier_idx = 14 + step
        if shape == "crown":
            items.append((mid, mname, "component", False, src, ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ffffff")))
        elif shape == "ingot":
            items.append((mid, mname, "ingot", False, src, ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/ingot.png", chex)))
        elif shape == "plate":
            items.append((mid, mname, "component", False, src, ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/plate.png", chex)))
        elif shape == "gear":
            items.append((mid, mname, "component", False, src, ("gt_tint", "assets/gtceu/textures/item/material_sets/metallic/gear.png", chex)))
        else:
            items.append((mid, mname, "component", False, src, ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", chex)))
        # Every MAX+k tier also has its own Super-MAX Circuit (MAX+1 .. MAX+16)!
        items.append((
            f"maxp{step}_circuit",
            f"MAX+{step} 超限电路",
            "circuit",
            False,
            f"gtlcore:maxp{step}_universal_circuit",
            ("gt_tint", "assets/gtceu/textures/item/wetware_processor_mainframe.png", chex),
        ))

    # =========================================================================
    # 2. NEW DEPOSITS (Mid/High-Tier Raw Sources)
    # =========================================================================
    deposits = [
        {"id": "f_crude_oil", "name": "原油油田", "color": "#262830"},
        {"id": "chrome_ore", "name": "红宝石/铬矿脉", "color": "#e05882"},
        {"id": "rutile_ore", "name": "金红石/钛矿脉", "color": "#d888e0"},
        {"id": "tungstate_ore", "name": "钨酸矿脉", "color": "#5868a8"},
        {"id": "platinum_ore", "name": "铂族矿脉", "color": "#e8e8c8"},
        {"id": "naquadah_ore", "name": "星际硅岩矿脉", "color": "#387848"},
    ]

    # =========================================================================
    # 3. BUILDINGS (MV -> MAX+16 Generators, Processors & Iconic Multiblocks)
    # =========================================================================
    # Groups: "power" | "lv" (LV-EV singleblocks) | "multiblock" (LV-UV multis) | "endgame" (UHV-MAX+16)
    def vcas(tname: str) -> str:
        return f"assets/gtceu/textures/block/casings/voltage/{tname}/side.png"

    fusion_c1 = "assets/gtceu/textures/block/casings/fusion/fusion_casing.png"
    fusion_c2 = "assets/gtceu/textures/block/casings/fusion/fusion_casing_mk2.png"
    fusion_c3 = "assets/gtceu/textures/block/casings/fusion/fusion_casing_mk3.png"
    atomic_c = "assets/gtceu/textures/block/casings/gcym/atomic_casing.png"
    ht_c = "assets/gtceu/textures/block/casings/gcym/high_temperature_smelting_casing.png"
    corr_c = "assets/gtceu/textures/block/casings/gcym/corrosion_proof_casing.png"
    asm_c = "assets/gtceu/textures/block/casings/gcym/large_scale_assembling_casing.png"

    # (id, name, group, kind, recipeType, maxTier, defaultRecipe, gate, cost, desc, tex_spec, gen_spec)
    buildings: List[Tuple] = [
        # --- POWER GENERATORS (Tier 2 MV -> Tier 30 MAX+16) ---
        ("mv_diesel_gen", "MV 内燃发电机", "power", "generator", "", 2, "", "t_mv",
         {"mv_hull": 1, "aluminium_ingot": 4, "mv_circuit": 1},
         "消耗乙烯 100 mB/s 产出 128 EU/t (2.56 kEU/s) MV 电力。",
         ("mach", vcas("mv"), "assets/gtceu/textures/block/multiblock/generator/large_combustion_engine/overlay_front.png", None, (80, 215, 255)),
         {"eu_per_tick": tier_v(2), "tier": 2, "fuel": {"f_ethylene": 100}}),

        ("hv_gas_turbine", "HV 燃气涡轮机", "power", "generator", "", 3, "", "t_hv",
         {"hv_hull": 1, "stainless_steel": 4, "hv_circuit": 1},
         "消耗乙烯 + 氧气产出 512 EU/t (10.24 kEU/s) HV 电力。",
         ("mach", vcas("hv"), "assets/gtceu/textures/block/multiblock/generator/large_gas_turbine/overlay_front.png", None, (255, 200, 60)),
         {"eu_per_tick": tier_v(3), "tier": 3, "fuel": {"f_ethylene": 150, "f_oxygen": 100}}),

        ("ev_nuclear_turbine", "EV 核裂变蒸汽涡轮", "power", "generator", "", 4, "", "t_ev",
         {"ev_hull": 1, "titanium_ingot": 4, "ev_circuit": 1},
         "消耗氢气 + 水产出 2.05 kEU/t (40.96 kEU/s) EV 电力。",
         ("mach", vcas("ev"), "assets/gtceu/textures/block/multiblock/generator/large_steam_turbine/overlay_front.png", None, (190, 110, 255)),
         {"eu_per_tick": tier_v(4), "tier": 4, "fuel": {"f_hydrogen": 200, "f_water": 400}}),

        ("iv_supercritical_turbine", "IV 超临界蒸汽涡轮", "power", "generator", "", 5, "", "t_iv",
         {"iv_hull": 1, "tungstensteel_ingot": 4, "iv_circuit": 1},
         "消耗氢氧燃料产出 8.19 kEU/t (163.8 kEU/s) IV 电力。",
         ("mach", vcas("iv"), "assets/gtceu/textures/block/multiblock/generator/extreme_combustion_engine/overlay_front.png", None, (110, 130, 255)),
         {"eu_per_tick": tier_v(5), "tier": 5, "fuel": {"f_hydrogen": 400, "f_oxygen": 200}}),

        ("luv_plasma_gen", "LuV 聚变等离子涡轮", "power", "generator", "", 6, "", "t_luv",
         {"luv_hull": 1, "rhodium_plated_palladium": 4, "luv_circuit": 1},
         "消耗氦等离子体产出 32.8 kEU/t (655.4 kEU/s) LuV 电力。",
         ("mach", vcas("luv"), "assets/gtceu/textures/block/multiblock/generator/large_plasma_turbine/overlay_front.png", None, (240, 115, 220)),
         {"eu_per_tick": tier_v(6), "tier": 6, "fuel": {"f_helium_plasma": 50}}),

        ("zpm_plasma_turbine", "ZPM 特大等离子涡轮", "power", "generator", "", 7, "", "t_zpm",
         {"zpm_hull": 1, "naquadah_alloy": 4, "zpm_circuit": 1},
         "消耗氦等离子体产出 131 kEU/t (2.62 MEU/s) ZPM 电力。",
         ("mach", vcas("zpm"), "assets/gtceu/textures/block/multiblock/generator/large_plasma_turbine/overlay_front.png", None, (255, 115, 115)),
         {"eu_per_tick": tier_v(7), "tier": 7, "fuel": {"f_helium_plasma": 100}}),

        ("uv_plasma_turbine", "UV 中子等离子发电塔", "power", "generator", "", 8, "", "t_uv",
         {"uv_hull": 1, "tritanium_ingot": 4, "uv_circuit": 1},
         "消耗中子等离子体产出 524 kEU/t (10.49 MEU/s) UV 电力。",
         ("mach", vcas("uv"), "assets/gtceu/textures/block/multiblock/generator/large_plasma_turbine/overlay_front.png", None, (70, 235, 220)),
         {"eu_per_tick": tier_v(8), "tier": 8, "fuel": {"f_neutron_plasma": 50}}),

        ("hyper_reactor_mk1", "超能反应堆 MK-I (UHV–UEV)", "power", "generator", "", 10, "", "t_uhv",
         {"uhv_hull": 1, "enriched_naquadria": 4, "uhv_circuit": 1},
         "消耗中子等离子体产出 8.39 MEU/t (UEV 级) 超高能电力！",
         ("mach", vcas("uhv"), "assets/gtceu/textures/block/multiblock/power_substation/overlay_front.png", None, (255, 70, 90)),
         {"eu_per_tick": tier_v(10), "tier": 10, "fuel": {"f_neutron_plasma": 80}}),

        ("hyper_reactor_mk2", "进阶超能反应堆 MK-II (UIV)", "power", "generator", "", 11, "", "t_uiv",
         {"uiv_hull": 1, "awakened_draconium": 4, "uiv_circuit": 1},
         "消耗中子等离子体产出 33.55 MEU/t (UIV 级) 电力。",
         ("mach", vcas("uiv"), "assets/gtceu/textures/block/multiblock/power_substation/overlay_front.png", None, (90, 255, 160)),
         {"eu_per_tick": tier_v(11), "tier": 11, "fuel": {"f_neutron_plasma": 120}}),

        ("dyson_sphere_ctrl", "戴森球控制系统 (4A OpV)", "power", "generator", "", 13, "", "t_uxv",
         {"uxv_hull": 2, "cosmic_neutronium": 4, "uxv_circuit": 2},
         "环恒星戴森球能量阵列 · 零燃料持续产出 2.15 GEU/t (4A OpV 级) 恒星电力！",
         ("mach", vcas("uxv"), "assets/gtceu/textures/block/machines/world_accelerator/overlay_front.png", None, (255, 215, 70)),
         {"eu_per_tick": tier_v(13) * 4, "tier": 13, "fuel": {}}),

        ("door_of_create_gen", "创造之门源核 (4A MAX)", "power", "generator", "", 14, "", "t_max",
         {"max_hull": 2, "infinity_ingot": 4, "spacetime_ingot": 4, "max_circuit": 2},
         "开启创造之门汲取虚空原力 · 零燃料持续产出 8.59 GEU/t (4A MAX 级)！",
         ("mach", vcas("max"), "assets/gtceu/textures/block/machines/world_accelerator/overlay_front.png", (255, 220, 220), (255, 80, 80)),
         {"eu_per_tick": tier_v(14) * 4, "tier": 14, "fuel": {}}),

        ("antimatter_singularity_gen", "奇点反物质矩阵 (4A MAX+4)", "power", "generator", "", 18, "", "t_maxp1",
         {"max_hull": 2, "magmatter_ingot": 4, "maxp1_circuit": 2},
         "零燃料奇点湮灭发电 · 持续产出 2.20 TEU/t (4A MAX+4 级) 电力！",
         ("mach", vcas("max"), "assets/gtceu/textures/block/multiblock/power_substation/overlay_front.png", (255, 140, 210), (255, 100, 190)),
         {"eu_per_tick": tier_v(18) * 4, "tier": 18, "fuel": {}}),

        ("subspace_energy_hub", "超空间次元稳定中枢 (4A MAX+8)", "power", "generator", "", 22, "", "t_maxp5",
         {"max_hull": 4, "supratemporal_engine": 2, "maxp5_circuit": 2},
         "锚定亚空间零点能 · 持续产出 562.9 TEU/t (4A MAX+8 级) 电力！",
         ("mach", vcas("max"), "assets/gtceu/textures/block/multiblock/power_substation/overlay_front.png", (110, 215, 255), (80, 220, 255)),
         {"eu_per_tick": tier_v(22) * 4, "tier": 22, "fuel": {}}),

        ("dimension_infinity_gen", "十一维无尽能源阵列 (4A MAX+12)", "power", "generator", "", 26, "", "t_maxp9",
         {"max_hull": 4, "subspace_corridor_core": 2, "maxp9_circuit": 2},
         "维度坍缩能量虹吸 · 持续产出 144.1 PEU/t (4A MAX+12 级) 电力！",
         ("mach", vcas("max"), "assets/gtceu/textures/block/machines/world_accelerator_te/overlay_front.png", (255, 190, 90), (255, 180, 70)),
         {"eu_per_tick": tier_v(26) * 4, "tier": 26, "fuel": {}}),

        ("max16_omega_generator", "MAX+16 终极创造源核 (4A · 36.89 EEU/t)", "power", "generator", "", 30, "", "t_maxp13",
         {"max_hull": 8, "quantum_weaver_core": 2, "maxp13_circuit": 2},
         "终极 MAX+16 宇宙原核 · 零燃料持续产出 36.89 EEU/t (4A MAX+16 满额超限电力)！",
         ("mach", vcas("max"), "assets/gtceu/textures/block/machines/world_accelerator_te/overlay_front.png", (245, 240, 255), (255, 255, 255)),
         {"eu_per_tick": tier_v(30) * 4, "tier": 30, "fuel": {}}),

        # --- TIERED ASSEMBLERS (MV -> EV, Overclocking lower-tier recipes!) ---
        ("mv_assembler", "MV 高级组装机", "lv", "machine", "assembler", 2, "asm_mv_hull", "t_mv",
         {"mv_hull": 1, "aluminium_ingot": 4, "lv_circuit": 2},
         "MV 级组装机（对 LV 配方自动 2× 超频），制造 MV 部件、坎塔尔线圈与良好电子电路。",
         ("mach", vcas("mv"), "assets/gtceu/textures/block/machines/assembler/overlay_front.png", None, (80, 215, 255)), None),

        ("hv_assembler", "HV 精密组装机", "lv", "machine", "assembler", 3, "asm_hv_hull", "t_hv",
         {"hv_hull": 1, "stainless_steel": 4, "mv_circuit": 2},
         "HV 级组装机（对低级配方自动超频），制造 HV 部件、镍铬线圈与集成处理器。",
         ("mach", vcas("hv"), "assets/gtceu/textures/block/machines/assembler/overlay_front.png", None, (255, 200, 60)), None),

        ("ev_assembler", "EV 纳米组装机", "lv", "machine", "assembler", 4, "asm_ev_hull", "t_ev",
         {"ev_hull": 1, "titanium_ingot": 4, "hv_circuit": 2},
         "EV 级组装机，制造 EV 部件、RTM 线圈与纳米处理器。",
         ("mach", vcas("ev"), "assets/gtceu/textures/block/machines/assembler/overlay_front.png", None, (190, 110, 255)), None),

        # --- ICONIC GT MULTIBLOCKS (MV -> UV) ---
        ("petrochemical_plant", "石化裂解工厂 (MV–HV)", "multiblock", "machine", "petrochemical", 3, "petro_ethylene", "t_mv",
         {"lv_hull": 1, "aluminium_ingot": 8, "steel_plate": 8},
         "GTL 标志性石化多方块 · 裂解原油制乙烯、聚乙烯、聚四氟乙烯 (PTFE) 与环氧树脂。",
         ("mach", vcas("mv"), "assets/gtceu/textures/block/multiblock/cracking_unit/overlay_front.png", None, (80, 215, 255)), None),

        ("large_chemical_reactor", "大型化学反应釜 LCR (HV–IV)", "multiblock", "machine", "chemical_reactor", 5, "lcr_ptfe", "t_hv",
         {"mv_hull": 1, "stainless_steel": 8, "mv_circuit": 2},
         "无损超频大型反应釜（支持全部 LV–IV 化工配方与高级聚合物、矿石酸浸提纯）。",
         ("mach", corr_c, "assets/gtceu/textures/block/multiblock/large_chemical_reactor/overlay_front.png", None, (255, 200, 60)), None),

        ("vacuum_freezer", "真空冷冻机 (HV–ZPM)", "multiblock", "machine", "vacuum_freezer", 7, "vf_kanthal", "t_hv",
         {"hv_hull": 1, "aluminium_ingot": 8, "stainless_steel": 4},
         "将高温热锭与等离子体急速冷却定型（钛、钨钢、硅岩合金等高温冶金必备）。",
         ("mach", vcas("hv"), "assets/gtceu/textures/block/multiblock/vacuum_freezer/overlay_front.png", None, (120, 230, 255)), None),

        ("assembly_line", "装配线 (IV–UHV)", "multiblock", "machine", "assembly_line", 9, "al_iv_hull", "t_iv",
         {"iv_hull": 1, "tungstensteel_ingot": 8, "ev_circuit": 4},
         "GT 经典重型装配线 · 制造 IV–UHV 机器方块、高端线圈、量子/晶体/湿件/生物电路与核聚变核心。",
         ("mach", asm_c, "assets/gtceu/textures/block/multiblock/assembly_line/overlay_front.png", None, (110, 130, 255)), None),

        ("fusion_reactor_mk1", "核聚变反应堆 MK-I (LuV)", "multiblock", "machine", "fusion", 6, "fus_helium_plasma", "t_luv",
         {"luv_hull": 2, "naquadah_coil": 2, "luv_circuit": 2},
         "一阶托卡马克核聚变堆 · 氢核聚变产出氦等离子体，并合成镀铑钯与铱等重元素！",
         ("mach", fusion_c1, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front.png", None, (240, 115, 220)), None),

        ("fusion_reactor_mk2", "核聚变反应堆 MK-II (ZPM–UV)", "multiblock", "machine", "fusion", 8, "fus_neutron_plasma", "t_zpm",
         {"zpm_hull": 2, "trinium_coil": 2, "zpm_circuit": 2},
         "二/三阶高能核聚变堆 · 合成镄、三钛、中子素与高能中子等离子体！",
         ("mach", fusion_c2, "assets/gtceu/textures/block/multiblock/fusion_reactor/fusion/overlay_front.png", None, (255, 115, 115)), None),

        ("mega_blast_furnace", "超级冶炼炉 / 转底炉 (UV–MAX+16)", "multiblock", "machine", "electric_blast_furnace", 30, "ebf_tritanium", "t_uv",
         {"uv_hull": 2, "tritanium_coil": 4, "uv_circuit": 2},
         "GTL 终极超级高炉 · 兼容 1800K–178,000K 全谱高温冶炼，自带高速无损超频！",
         ("mach", ht_c, "assets/gtceu/textures/block/multiblock/gcym/mega_blast_furnace/overlay_front.png", None, (70, 235, 220)), None),

        # --- ENDGAME MEGASTRUCTURES (UHV Tier 9 -> MAX+16 Tier 30) ---
        ("qft_manipulator", "量子操纵者 QFT (UHV–MAX+16)", "endgame", "machine", "qft", 30, "qft_enriched_naq", "t_uhv",
         {"uhv_hull": 2, "qft_core": 2, "uhv_circuit": 2},
         "量子场论直接操纵物质 · 跨级合成超能硅岩、高能夸克胶子、奇迹结晶、空间流体与超限奇点！",
         ("mach", atomic_c, "assets/gtceu/textures/block/machines/mass_fabricator/overlay_front.png", (160, 235, 255), (100, 255, 180)), None),

        ("space_elevator", "太空电梯 / 恒星锻炉 (UEV–UIV)", "endgame", "machine", "stellar_forge", 12, "sf_vibranium", "t_uev",
         {"uev_hull": 2, "starmetal_ingot": 4, "uev_circuit": 2},
         "近地轨道太空电梯与恒星炎炀锻炉 · 采集星辉、锻造振金、龙锭与觉醒龙！",
         ("mach", vcas("uev"), "assets/gtceu/textures/block/multiblock/gcym/blast_alloy_smelter/overlay_front.png", None, (140, 255, 90)), None),

        ("suprachronal_assembly_line", "超时空装配线 (UXV–MAX+16)", "endgame", "machine", "suprachronal_assembly", 30, "sal_uxv_circuit", "t_uxv",
         {"uxv_hull": 2, "cosmic_neutronium": 4, "uiv_circuit": 4},
         "跨越时间线的终极装配线 · 制造 UXV–MAX+16 全部超限电路、机器方块、线圈与创世组件！",
         ("mach", vcas("uxv"), "assets/gtceu/textures/block/multiblock/assembly_line/overlay_front.png", (190, 235, 255), (80, 225, 255)), None),

        ("eye_of_harmony", "鸿蒙之眼 (OpV–MAX+16)", "endgame", "machine", "cosmos_sim", 30, "eoh_chaos", "t_opv",
         {"opv_hull": 2, "hypogen_coil": 2, "opv_circuit": 2},
         "模拟微缩宇宙演化 · 产出混沌物质、海珀珍、宇宙中子素与原初创世物质！",
         ("mach", fusion_c3, "assets/gtceu/textures/block/multiblock/research_station/overlay_front.png", (190, 170, 255), (120, 160, 255)), None),

        ("dtpf_forge", "超维度等离子锻炉 DTPF (MAX–MAX+16)", "endgame", "machine", "dtpf", 30, "dtpf_infinity", "t_max",
         {"max_hull": 2, "hypogen_coil": 4, "opv_circuit": 4},
         "超维度等离子熔锻 · 冶炼无尽、时空、磁流体恒星物质、磁物质、永恒、调律源金与重夸克简并物质！",
         ("mach", vcas("max"), "assets/gtceu/textures/block/multiblock/gcym/mega_blast_furnace/overlay_front.png", (255, 190, 170), (255, 95, 95)), None),

        ("hypercube_core_tower", "十一维聚合塔 / 秩数衍构 (MAX+5 ~ +16)", "endgame", "machine", "hyper_synthesis", 30, "r_maxp5_mat", "t_maxp5",
         {"max_hull": 4, "shirabon_ingot": 4, "maxp4_circuit": 2},
         "十一维超立方聚合与秩数衍构矩阵 · 锻造 MAX+5 至 MAX+16 全部时空、虚无、永恒与终极创世奇点！",
         ("mach", vcas("max"), "assets/gtceu/textures/block/multiblock/hpca/overlay_front.png", (180, 245, 255), (255, 240, 150)), None),
    ]

    # Clean up redundant fix loop (already clean above)

    # =========================================================================
    # 4. RECIPES (MV Tier 2 -> MAX+16 Tier 30, 100% Connected DAG!)
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut=None, ticks=60, steam=0, circuit=None, blast=None, chance=None, gate="", src="GTL10"):
        e = float(tier_va(tier)) if eut is None else float(eut)
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier,
            "gate": gate,
            "input": inp, "output": out,
            "eut": e, "steam": steam, "ticks": ticks,
            "seconds": max(0.8, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": blast,
            "chance": chance or [], "source": src,
        })

    # --- MV (Tier 2, 128 EU/t) ---
    rec("petro_ethylene", "石化工厂 · 原油裂解→乙烯", "petrochemical", 2, {"f_crude_oil": 1000, "f_steam": 500}, {"f_ethylene": 1000}, ticks=50, gate="t_mv", src="GTCEu Cracker")
    rec("petro_pe", "石化工厂 · 乙烯聚合→聚乙烯 (PE)", "petrochemical", 2, {"f_ethylene": 1000, "f_oxygen": 500}, {"f_polyethylene": 1000}, ticks=60, gate="t_mv", src="GTCEu Polymers")
    rec("ebf_silicon", "电力高炉 (1700K) · 硅粉→硅锭", "electric_blast_furnace", 2, {"silicon_dust": 1}, {"silicon_ingot": 1}, ticks=60, blast=1700, gate="t_mv")
    rec("ebf_kanthal", "电力高炉 (1800K) · 铝+铁+铬→坎塔尔合金", "electric_blast_furnace", 2, {"aluminium_ingot": 1, "iron_ingot": 1, "chrome_ore": 1}, {"kanthal_ingot": 3}, ticks=80, blast=1800, gate="t_mv")
    rec("asm_mv_hull", "组装机 · MV 机器方块 (铝板+铜线缆)", "assembler", 1, {"aluminium_plate": 8, "copper_cable": 2}, {"mv_hull": 1}, ticks=50, gate="lv_ebf", src="GTL10 LV")
    rec("asm_mv_circuit", "组装机 · MV 良好电子电路", "assembler", 2, {"lv_circuit": 2, "silicon_ingot": 2, "f_polyethylene": 144, "f_soldering": 144}, {"mv_circuit": 2}, ticks=60, gate="t_mv")
    rec("asm_kanthal_coil", "组装机 · 坎塔尔线圈 (2700K)", "assembler", 2, {"kanthal_ingot": 8, "aluminium_ingot": 2, "f_polyethylene": 288}, {"kanthal_coil": 1}, ticks=80, gate="t_mv")

    # --- HV (Tier 3, 512 EU/t) ---
    rec("ebf_chrome", "电力高炉 (1800K) · 铬矿→铬锭", "electric_blast_furnace", 3, {"chrome_ore": 2}, {"chrome_ingot": 2}, ticks=60, blast=1800, gate="t_hv")
    rec("ebf_stainless", "电力高炉 (2400K) · 铁+镍+铬→不锈钢", "electric_blast_furnace", 3, {"iron_ingot": 6, "nickel_ingot": 1, "chrome_ingot": 1}, {"stainless_steel": 8}, ticks=80, blast=2400, gate="t_hv")
    rec("ebf_nichrome", "电力高炉 (2700K) · 镍+铬→镍铬合金", "electric_blast_furnace", 3, {"nickel_ingot": 4, "chrome_ingot": 1}, {"nichrome_ingot": 5}, ticks=80, blast=2700, gate="t_hv")
    rec("lcr_ptfe", "大型反应釜 · 聚四氟乙烯 (PTFE)", "chemical_reactor", 3, {"f_ethylene": 1000, "f_chlorine": 1000, "f_oxygen": 1000}, {"f_ptfe": 1000}, ticks=60, gate="t_hv", src="GTCEu Polymers")
    rec("vf_kanthal", "真空冷冻机 · 铬/不锈钢快速定型", "vacuum_freezer", 3, {"chrome_ore": 2, "iron_ingot": 4}, {"stainless_steel": 6}, ticks=40, gate="t_hv")
    rec("asm_hv_hull", "组装机 · HV 机器方块", "assembler", 2, {"stainless_steel": 8, "gold_wire": 4, "f_ptfe": 288}, {"hv_hull": 1}, ticks=50, gate="t_hv")
    rec("asm_hv_circuit", "组装机 · HV 集成处理器", "assembler", 3, {"mv_circuit": 2, "silicon_ingot": 4, "f_ptfe": 288}, {"hv_circuit": 2}, ticks=60, gate="t_hv")
    rec("asm_nichrome_coil", "组装机 · 镍铬线圈 (3600K)", "assembler", 3, {"nichrome_ingot": 8, "stainless_steel": 2, "f_ptfe": 288}, {"nichrome_coil": 1}, ticks=80, gate="t_hv")

    # --- EV (Tier 4, 2,048 EU/t) ---
    rec("lcr_epoxy", "大型反应釜 · 环氧树脂 (Epoxy)", "chemical_reactor", 4, {"f_ethylene": 1000, "f_chlorine": 1000, "naoh_dust": 2}, {"f_epoxy": 1000}, ticks=60, gate="t_ev", src="GTCEu Polymers")
    rec("ebf_titanium", "电力高炉 (2700K) · 金红石+氯→钛锭", "electric_blast_furnace", 4, {"rutile_ore": 2, "f_chlorine": 1000}, {"titanium_ingot": 2}, ticks=70, blast=2700, gate="t_ev")
    rec("ebf_rtm", "电力高炉 (3600K) · 钛+钨酸矿→钌钨钼合金", "electric_blast_furnace", 4, {"titanium_ingot": 2, "tungstate_ore": 2, "stainless_steel": 2}, {"rtm_alloy_ingot": 4}, ticks=80, blast=3600, gate="t_ev")
    rec("asm_ev_hull", "组装机 · EV 机器方块", "assembler", 3, {"titanium_ingot": 8, "aluminium_ingot": 4, "f_epoxy": 288}, {"ev_hull": 1}, ticks=50, gate="t_ev")
    rec("asm_ev_circuit", "组装机 · EV 纳米处理器", "assembler", 4, {"hv_circuit": 2, "titanium_ingot": 2, "f_epoxy": 288}, {"ev_circuit": 2}, ticks=60, gate="t_ev")
    rec("asm_rtm_coil", "组装机 · RTM 线圈 (4500K)", "assembler", 4, {"rtm_alloy_ingot": 8, "titanium_ingot": 2, "f_epoxy": 288}, {"rtm_coil": 1}, ticks=80, gate="t_ev")

    # --- IV (Tier 5, 8,192 EU/t) ---
    rec("ebf_tungstensteel", "电力高炉 (3600K) · 钨酸矿+钢→钨钢锭", "electric_blast_furnace", 5, {"tungstate_ore": 2, "steel_ingot": 2}, {"tungstensteel_ingot": 4}, ticks=70, blast=3600, gate="t_iv")
    rec("ebf_platinum", "电力高炉 (3600K) · 铂族矿精炼→铂锭", "electric_blast_furnace", 5, {"platinum_ore": 2, "f_sulfuric_acid": 500}, {"platinum_ingot": 2}, ticks=60, blast=3600, gate="t_iv")
    rec("ebf_hssg", "电力高炉 (4500K) · 钨钢+铬→高速钢-G", "electric_blast_furnace", 5, {"tungstensteel_ingot": 4, "chrome_ingot": 2}, {"hssg_ingot": 6}, ticks=80, blast=4500, gate="t_iv")
    rec("lcr_pbi", "大型反应釜 · 聚苯并咪唑 (PBI)", "chemical_reactor", 5, {"f_epoxy": 1000, "f_ptfe": 500, "f_nitrogen": 1000}, {"f_pbi": 1000}, ticks=60, gate="t_iv")
    rec("al_iv_hull", "装配线 · IV 机器方块", "assembly_line", 5, {"tungstensteel_ingot": 8, "platinum_ingot": 2, "f_pbi": 288}, {"iv_hull": 1}, ticks=50, gate="t_iv")
    rec("asm_iv_hull_boot", "EV组装机 · 首批 IV 机器方块", "assembler", 4, {"tungstensteel_ingot": 8, "platinum_ingot": 2, "f_epoxy": 576}, {"iv_hull": 1}, ticks=80, gate="t_iv")
    rec("al_iv_circuit", "装配线 · IV 量子处理器", "assembly_line", 5, {"ev_circuit": 2, "platinum_ingot": 2, "f_pbi": 288}, {"iv_circuit": 2}, ticks=60, gate="t_iv")
    rec("al_hssg_coil", "装配线 · HSS-G 线圈 (5400K)", "assembly_line", 5, {"hssg_ingot": 8, "tungstensteel_ingot": 2, "f_pbi": 288}, {"hssg_coil": 1}, ticks=70, gate="t_iv")

    # --- LuV (Tier 6, 32,768 EU/t) ---
    rec("ebf_iridium", "电力高炉 (4500K) · 铂族矿→铱锭", "electric_blast_furnace", 6, {"platinum_ore": 3, "f_chlorine": 1000}, {"iridium_ingot": 2}, ticks=70, blast=4500, gate="t_luv")
    rec("ebf_rpp", "电力高炉 (4500K) · 铂+铱→镀铑钯", "electric_blast_furnace", 6, {"platinum_ingot": 3, "iridium_ingot": 1}, {"rhodium_plated_palladium": 4}, ticks=70, blast=4500, gate="t_luv")
    rec("ebf_naquadah", "电力高炉 (5400K) · 硅岩矿→硅岩锭", "electric_blast_furnace", 6, {"naquadah_ore": 2, "f_sulfuric_acid": 1000}, {"naquadah_ingot": 2}, ticks=80, blast=5400, gate="t_luv")
    rec("al_luv_hull", "装配线 · LuV 机器方块", "assembly_line", 6, {"rhodium_plated_palladium": 8, "iridium_ingot": 2, "f_pbi": 576}, {"luv_hull": 1}, ticks=50, gate="t_luv")
    rec("al_luv_circuit", "装配线 · LuV 晶体处理器", "assembly_line", 6, {"iv_circuit": 2, "iridium_ingot": 2, "f_pbi": 288}, {"luv_circuit": 2}, ticks=60, gate="t_luv")
    rec("al_naquadah_coil", "装配线 · 硅岩线圈 (7200K)", "assembly_line", 6, {"naquadah_ingot": 8, "rhodium_plated_palladium": 2, "f_pbi": 288}, {"naquadah_coil": 1}, ticks=70, gate="t_luv")
    rec("fus_helium_plasma", "核聚变 MK-I · 氢聚变→氦等离子体", "fusion", 6, {"f_hydrogen": 1000, "f_oxygen": 500}, {"f_helium_plasma": 1000}, ticks=40, gate="t_luv", src="GTCEu Fusion")

    # --- ZPM (Tier 7, 131,072 EU/t) ---
    rec("ebf_naq_alloy", "电力高炉 (7200K) · 硅岩+铱→硅岩合金", "electric_blast_furnace", 7, {"naquadah_ingot": 2, "iridium_ingot": 2}, {"naquadah_alloy": 4}, ticks=70, blast=7200, gate="t_zpm")
    rec("ebf_trinium", "电力高炉 (7200K) · 硅岩矿深度提纯→凯金", "electric_blast_furnace", 7, {"naquadah_ore": 3, "f_helium_plasma": 500}, {"trinium_ingot": 3}, ticks=70, blast=7200, gate="t_zpm")
    rec("al_zpm_hull", "装配线 · ZPM 机器方块", "assembly_line", 7, {"naquadah_alloy": 8, "trinium_ingot": 2, "f_pbi": 576}, {"zpm_hull": 1}, ticks=50, gate="t_zpm")
    rec("al_zpm_circuit", "装配线 · ZPM 湿件处理器", "assembly_line", 7, {"luv_circuit": 2, "trinium_ingot": 2, "f_helium_plasma": 250}, {"zpm_circuit": 2}, ticks=60, gate="t_zpm")
    rec("al_trinium_coil", "装配线 · 凯金线圈 (9001K)", "assembly_line", 7, {"trinium_ingot": 8, "naquadah_alloy": 2, "f_pbi": 576}, {"trinium_coil": 1}, ticks=70, gate="t_zpm")
    rec("fus_neutron_plasma", "核聚变 MK-II · 氦等离子+硅岩→中子等离子体", "fusion", 7, {"f_helium_plasma": 1000, "naquadah_ingot": 1}, {"f_neutron_plasma": 1000}, ticks=50, gate="t_zpm", src="GTCEu Fusion")

    # --- UV (Tier 8, 524,288 EU/t) ---
    rec("fus_darmstadtium", "核聚变 MK-II · 镄核聚变合成", "fusion", 8, {"rhodium_plated_palladium": 2, "f_neutron_plasma": 500}, {"darmstadtium_ingot": 4}, ticks=60, gate="t_uv")
    rec("ebf_tritanium", "高炉 (9001K) · 钛+凯金+中子→三钛", "electric_blast_furnace", 8, {"titanium_ingot": 2, "trinium_ingot": 2, "f_neutron_plasma": 250}, {"tritanium_ingot": 4}, ticks=70, blast=9001, gate="t_uv")
    rec("fus_neutronium", "核聚变 MK-II · 聚变致密化→中子素锭", "fusion", 8, {"naquadah_alloy": 2, "f_neutron_plasma": 1000}, {"neutronium_ingot": 4}, ticks=70, gate="t_uv")
    rec("al_uv_hull", "装配线 · UV 机器方块", "assembly_line", 8, {"tritanium_ingot": 8, "darmstadtium_ingot": 2, "f_neutron_plasma": 250}, {"uv_hull": 1}, ticks=50, gate="t_uv")
    rec("al_uv_circuit", "装配线 · UV 湿件主机", "assembly_line", 8, {"zpm_circuit": 2, "neutronium_ingot": 2, "darmstadtium_ingot": 2}, {"uv_circuit": 2}, ticks=60, gate="t_uv")
    rec("al_tritanium_coil", "装配线 · 三钛线圈 (10800K)", "assembly_line", 8, {"tritanium_ingot": 8, "neutronium_ingot": 2, "f_neutron_plasma": 500}, {"tritanium_coil": 1}, ticks=70, gate="t_uv")

    # --- UHV (Tier 9, 2.10 MEU/t) ---
    rec("ebf_enriched_naq", "超级高炉 (10800K) · 超能硅岩冶炼", "electric_blast_furnace", 9, {"naquadah_alloy": 2, "neutronium_ingot": 2, "f_neutron_plasma": 500}, {"enriched_naquadria": 4}, ticks=60, blast=10800, gate="t_uhv")
    rec("al_qft_core", "装配线 · 量子场操纵核心", "assembly_line", 9, {"neutronium_ingot": 4, "uv_circuit": 2, "tritanium_coil": 1}, {"qft_core": 2}, ticks=60, gate="t_uhv")
    rec("al_uhv_hull", "装配线 · UHV 机器方块", "assembly_line", 9, {"neutronium_ingot": 8, "enriched_naquadria": 2, "f_neutron_plasma": 500}, {"uhv_hull": 1}, ticks=50, gate="t_uhv")
    rec("al_uhv_circuit", "装配线 · UHV 生物神经主机", "assembly_line", 9, {"uv_circuit": 2, "enriched_naquadria": 2, "qft_core": 1}, {"uhv_circuit": 2}, ticks=60, gate="t_uhv")
    rec("qft_enriched_naq", "量子操纵者 · 量子场倍增超能硅岩", "qft", 9, {"naquadah_ore": 4, "f_neutron_plasma": 500}, {"enriched_naquadria": 8}, ticks=40, gate="t_uhv")

    # --- UEV (Tier 10, 8.39 MEU/t) ---
    rec("qft_starmetal", "量子操纵者 · 星辉凝聚", "qft", 10, {"neutronium_ingot": 2, "enriched_naquadria": 2, "f_neutron_plasma": 500}, {"starmetal_ingot": 4}, ticks=50, gate="t_uev")
    rec("sf_vibranium", "恒星锻炉 · 振金高能锻造", "stellar_forge", 10, {"starmetal_ingot": 2, "tritanium_ingot": 4, "f_neutron_plasma": 500}, {"vibranium_ingot": 4}, ticks=60, gate="t_uev")
    rec("qft_uev_hull", "量子操纵者 · UEV 机器方块", "qft", 10, {"starmetal_ingot": 4, "enriched_naquadria": 4, "uhv_hull": 1}, {"uev_hull": 1}, ticks=50, gate="t_uev")
    rec("qft_uev_circuit", "量子操纵者 · UEV 光学主机", "qft", 10, {"uhv_circuit": 2, "starmetal_ingot": 2, "qft_core": 1}, {"uev_circuit": 2}, ticks=50, gate="t_uev")

    # --- UIV (Tier 11, 33.55 MEU/t) ---
    rec("sf_draconium", "恒星锻炉 · 龙锭恒星锻造", "stellar_forge", 11, {"vibranium_ingot": 2, "starmetal_ingot": 2, "f_neutron_plasma": 1000}, {"draconium_ingot": 4}, ticks=60, gate="t_uiv")
    rec("sf_awakened_drac", "恒星锻炉 · 觉醒龙锭", "stellar_forge", 11, {"draconium_ingot": 4, "qft_core": 1, "f_neutron_plasma": 1000}, {"awakened_draconium": 4}, ticks=60, gate="t_uiv")
    rec("qft_uiv_hull", "量子操纵者 · UIV 机器方块", "qft", 11, {"awakened_draconium": 4, "vibranium_ingot": 4, "uev_hull": 1}, {"uiv_hull": 1}, ticks=50, gate="t_uiv")
    rec("qft_uiv_circuit", "量子操纵者 · UIV 异星主机", "qft", 11, {"uev_circuit": 2, "awakened_draconium": 2, "vibranium_ingot": 2}, {"uiv_circuit": 2}, ticks=50, gate="t_uiv")

    # --- UXV (Tier 12, 134.2 MEU/t) ---
    rec("qft_quark_gluon", "量子操纵者 · 高能夸克胶子等离子体", "qft", 12, {"f_neutron_plasma": 2000, "awakened_draconium": 2}, {"f_quark_gluon": 2000}, ticks=50, gate="t_uxv", src="GTLCore QFT")
    rec("sf_cosmic_neut", "恒星锻炉 · 宇宙中子素 (24800K)", "stellar_forge", 12, {"neutronium_ingot": 4, "awakened_draconium": 2, "f_quark_gluon": 1000}, {"cosmic_neutronium": 4}, ticks=60, blast=24800, gate="t_uxv")
    rec("qft_uxv_hull", "量子操纵者 · UXV 机器方块", "qft", 12, {"cosmic_neutronium": 4, "awakened_draconium": 4, "uiv_hull": 1}, {"uxv_hull": 1}, ticks=50, gate="t_uxv")
    rec("sal_uxv_circuit", "超时空装配线 · UXV 寰宇主机", "suprachronal_assembly", 12, {"uiv_circuit": 2, "cosmic_neutronium": 2, "f_quark_gluon": 500}, {"uxv_circuit": 2}, ticks=50, gate="t_uxv")

    # --- OpV (Tier 13, 536.9 MEU/t) ---
    rec("qft_chaos_boot", "量子操纵者 · 首批混沌与海珀珍", "qft", 13, {"cosmic_neutronium": 4, "f_quark_gluon": 1500}, {"chaos_matter": 4, "hypogen_ingot": 4}, ticks=60, gate="t_opv")
    rec("eoh_chaos", "鸿蒙之眼 · 宇宙模拟→混沌+海珀珍+空间流体", "cosmos_sim", 13, {"f_quark_gluon": 1000, "cosmic_neutronium": 1}, {"chaos_matter": 8, "hypogen_ingot": 8, "f_spatial_fluid": 2000}, ticks=50, gate="t_opv", src="GTLCore EyeOfHarmony")
    rec("sal_hypogen_coil", "超时空装配线 · 海珀珍线圈 (34000K)", "suprachronal_assembly", 13, {"hypogen_ingot": 8, "chaos_matter": 2, "tritanium_coil": 1}, {"hypogen_coil": 1}, ticks=60, gate="t_opv")
    rec("sal_opv_hull", "超时空装配线 · OpV 机器方块", "suprachronal_assembly", 13, {"hypogen_ingot": 4, "chaos_matter": 4, "uxv_hull": 1}, {"opv_hull": 1}, ticks=50, gate="t_opv")
    rec("sal_opv_circuit", "超时空装配线 · OpV 超时空主机", "suprachronal_assembly", 13, {"uxv_circuit": 2, "hypogen_ingot": 2, "chaos_matter": 2}, {"opv_circuit": 2}, ticks=50, gate="t_opv")

    # --- MAX (Tier 14, 2.15 GEU/t) ---
    rec("sal_max_hull", "超时空装配线 · MAX 创造机器方块", "suprachronal_assembly", 14, {"hypogen_ingot": 6, "chaos_matter": 6, "opv_hull": 1, "f_spatial_fluid": 1000}, {"max_hull": 2}, ticks=50, gate="t_max")
    rec("dtpf_infinity", "超维度等离子锻炉 · 无尽锭 (32000K)", "dtpf", 14, {"cosmic_neutronium": 4, "hypogen_ingot": 4, "f_quark_gluon": 2000}, {"infinity_ingot": 4}, ticks=60, blast=32000, gate="t_max", src="GTLCore DTPF")
    rec("dtpf_spacetime", "超维度等离子锻炉 · 时空锭", "dtpf", 14, {"infinity_ingot": 2, "chaos_matter": 4, "f_spatial_fluid": 2000}, {"spacetime_ingot": 4}, ticks=60, gate="t_max", src="GTLCore DTPF")
    rec("dtpf_mhd", "超维度等离子锻炉 · 磁流体约束恒星物质", "dtpf", 14, {"spacetime_ingot": 2, "infinity_ingot": 2, "f_quark_gluon": 2000}, {"mhd_starmatter": 4}, ticks=60, gate="t_max", src="GTLCore DTPF")
    rec("sal_max_circuit", "超时空装配线 · MAX 超时空复合主机", "suprachronal_assembly", 14, {"opv_circuit": 2, "infinity_ingot": 2, "spacetime_ingot": 2, "mhd_starmatter": 1}, {"max_circuit": 2}, ticks=60, gate="t_max", src="GTLCore")

    # --- MAX+1 (Tier 15) -> MAX+16 (Tier 30) Complete 16-Tier Super-MAX Chains! ---
    # MAX+1: Magmatter + Command Block Core + MAX+1 Circuit
    rec("dtpf_magmatter", "DTPF · 磁物质锻造 (MAX+1)", "dtpf", 15, {"mhd_starmatter": 2, "spacetime_ingot": 2, "f_spatial_fluid": 2000}, {"magmatter_ingot": 4}, ticks=50, gate="t_maxp1", src="GTLCore SPS/DTPF")
    rec("qft_command_core", "量子操纵者 · 命令方块核心 (MAX+1)", "qft", 15, {"magmatter_ingot": 2, "infinity_ingot": 2, "max_circuit": 1}, {"command_block_core": 2}, ticks=50, gate="t_maxp1", src="GTLCore DoorOfCreate")
    rec("sal_maxp1_circuit", "超时空装配线 · MAX+1 超限电路", "suprachronal_assembly", 15, {"max_circuit": 2, "magmatter_ingot": 2, "command_block_core": 1}, {"maxp1_circuit": 2}, ticks=50, gate="t_maxp1")

    # MAX+2: Eternity + Eternity Coil (36000K) + MAX+2 Circuit
    rec("dtpf_eternity", "DTPF · 永恒物质锻造 (36000K · MAX+2)", "dtpf", 16, {"magmatter_ingot": 2, "spacetime_ingot": 2, "f_quark_gluon": 2000}, {"eternity_ingot": 4}, ticks=50, blast=36000, gate="t_maxp2", src="GTLCore DTPF")
    rec("sal_eternity_coil", "超时空装配线 · 永恒线圈 (36000K)", "suprachronal_assembly", 16, {"eternity_ingot": 8, "hypogen_coil": 1, "magmatter_ingot": 2}, {"eternity_coil": 1}, ticks=60, gate="t_maxp2")
    rec("sal_maxp2_circuit", "超时空装配线 · MAX+2 超限电路", "suprachronal_assembly", 16, {"maxp1_circuit": 2, "eternity_ingot": 2, "eternity_coil": 1}, {"maxp2_circuit": 2}, ticks=50, gate="t_maxp2")

    # MAX+3: Spacetime Singularity + MAX+3 Circuit
    rec("qft_st_singularity", "量子操纵者 · 时空奇点坍缩 (MAX+3)", "qft", 17, {"eternity_ingot": 2, "spacetime_ingot": 4, "f_spatial_fluid": 2000}, {"spacetime_singularity": 4}, ticks=50, gate="t_maxp3")
    rec("sal_maxp3_circuit", "超时空装配线 · MAX+3 超限电路", "suprachronal_assembly", 17, {"maxp2_circuit": 2, "spacetime_singularity": 2}, {"maxp3_circuit": 2}, ticks=50, gate="t_maxp3")

    # MAX+4: Shirabon (64000K) + Shirabon Coil + Miracle Crystal + MAX+4 Circuit
    rec("dtpf_shirabon", "DTPF · 调律源金 (64000K · MAX+4)", "dtpf", 18, {"eternity_ingot": 2, "spacetime_singularity": 2, "f_quark_gluon": 2000}, {"shirabon_ingot": 4}, ticks=50, blast=64000, gate="t_maxp4")
    rec("qft_miracle_crystal", "量子操纵者 · 奇迹结晶 (MAX+4)", "qft", 18, {"shirabon_ingot": 2, "spacetime_singularity": 2, "f_spatial_fluid": 2000}, {"miracle_crystal": 4, "f_miracle_gas": 2000}, ticks=50, gate="t_maxp4", src="GTLAdditions QFT")
    rec("sal_shirabon_coil", "超时空装配线 · 调律源金线圈 (64000K)", "suprachronal_assembly", 18, {"shirabon_ingot": 8, "eternity_coil": 1}, {"shirabon_coil": 1}, ticks=60, gate="t_maxp4")
    rec("sal_maxp4_circuit", "超时空装配线 · MAX+4 超限电路", "suprachronal_assembly", 18, {"maxp3_circuit": 2, "shirabon_ingot": 2, "miracle_crystal": 2}, {"maxp4_circuit": 2}, ticks=50, gate="t_maxp4")

    # MAX+5..MAX+16 Progressive Super-MAX Synthesis Chain (every single tier playable & chained!)
    chain_defs = [
        (5,  "supratemporal_engine",   "十一维聚合塔 · 超维度时序增压引擎",   "hyper_synthesis", {"shirabon_ingot": 2, "miracle_crystal": 2, "f_miracle_gas": 1000}),
        (6,  "astral_nexus_core",      "十一维聚合塔 · 星界汇聚枢纽核心",     "hyper_synthesis", {"supratemporal_engine": 2, "miracle_crystal": 2, "f_spatial_fluid": 2000}),
        (7,  "spacetime_stasis_core",  "十一维聚合塔 · 时空静滞核心",         "hyper_synthesis", {"astral_nexus_core": 2, "spacetime_singularity": 2, "f_miracle_gas": 1500}),
        (8,  "hqdm_ingot",             "DTPF · 重夸克简并物质 (178000K)",     "dtpf",            {"spacetime_stasis_core": 2, "shirabon_ingot": 4, "f_quark_gluon": 3000}),
        (9,  "subspace_corridor_core", "十一维聚合塔 · 亚空间航道枢纽核心",   "hyper_synthesis", {"hqdm_ingot": 2, "spacetime_stasis_core": 2, "f_spatial_fluid": 2000}),
        (10, "void_essence",           "鸿蒙之眼 · 虚无精粹提取",             "cosmos_sim",      {"subspace_corridor_core": 2, "chaos_matter": 4, "f_miracle_gas": 2000}),
        (11, "rank_derivation_core",   "十一维聚合塔 · 秩数衍构矩阵核心",     "hyper_synthesis", {"void_essence": 2, "subspace_corridor_core": 2, "f_quark_gluon": 3000}),
        (12, "two_way_foil",           "十一维聚合塔 · 二向箔维度封装",       "hyper_synthesis", {"rank_derivation_core": 2, "spacetime_singularity": 4, "f_spatial_fluid": 3000}),
        (13, "quantum_weaver_core",    "量子操纵者 · 量子编织主核",           "qft",             {"two_way_foil": 2, "hqdm_ingot": 4, "f_miracle_gas": 3000}),
        (14, "eternity_module_core",   "十一维聚合塔 · 因果永恒核心",         "hyper_synthesis", {"quantum_weaver_core": 2, "eternity_ingot": 8, "void_essence": 2}),
        (15, "genesis_singularity",    "鸿蒙之眼 · 原初创世奇点凝聚",         "cosmos_sim",      {"eternity_module_core": 2, "two_way_foil": 2, "miracle_crystal": 4}),
        (16, "max16_omega_crown",      "十一维聚合塔 · MAX+16 终极创世冠冕",  "hyper_synthesis", {"genesis_singularity": 4, "eternity_module_core": 2, "hqdm_coil": 1, "maxp15_circuit": 2}),
    ]
    for step, item_id, rname, mtype, inp in chain_defs:
        t_idx = 14 + step
        g = f"t_maxp{step}"
        bt = 178000 if item_id == "hqdm_ingot" else None
        rec(f"r_maxp{step}_mat", f"{rname} (MAX+{step})", mtype, t_idx, inp, {item_id: 4 if step < 16 else 1}, ticks=50, blast=bt, gate=g, src="GTL10 MAX+")
        if step == 8:
            rec("sal_hqdm_coil", "超时空装配线 · 重夸克简并线圈 (178000K)", "suprachronal_assembly", 22, {"hqdm_ingot": 8, "shirabon_coil": 1}, {"hqdm_coil": 1}, ticks=60, gate="t_maxp8")
        prev_circ = f"maxp{step - 1}_circuit"
        rec(f"sal_maxp{step}_circuit", f"超时空装配线 · MAX+{step} 超限电路", "suprachronal_assembly", t_idx, {prev_circ: 2, item_id: 1}, {f"maxp{step}_circuit": 2}, ticks=45, gate=g, src="GTL10 MAX+")

    # =========================================================================
    # 5. BRANCHING DSP TECH TREE (Columns 6 -> 25, ALL 31 TIERS COVERED!)
    # =========================================================================
    techs: List[Dict[str, Any]] = [
        # MV -> UV (Columns 6..12)
        {"id": "t_mv", "name": "MV 中压与石化工程 (128 EU/t)", "tierLabel": "MV", "tier": 2, "era": "MV · 中压石化时代",
         "col": 6, "row": 1, "icon": "res://assets/icons/machines/petrochemical_plant.png",
         "requires": ["lv_ebf"], "cost": {"aluminium_ingot": 6, "lv_circuit": 4, "f_sulfuric_acid": 1000},
         "desc": "解锁原油石化裂解、聚乙烯 (PE)、硅锭、坎塔尔线圈 (2700K) 与 MV 组装机/内燃机。"},

        {"id": "t_hv", "name": "HV 高压与不锈钢化工 (512 EU/t)", "tierLabel": "HV", "tier": 3, "era": "HV · 高压化工时代",
         "col": 7, "row": 1, "icon": "res://assets/icons/machines/large_chemical_reactor.png",
         "requires": ["t_mv"], "cost": {"mv_circuit": 4, "kanthal_coil": 2, "f_polyethylene": 1000},
         "desc": "解锁不锈钢、聚四氟乙烯 (PTFE)、镍铬线圈 (3600K)、真空冷冻机与大型化学反应釜 (LCR)。"},

        {"id": "t_ev", "name": "EV 超高压与钛合金 (2.05 kEU/t)", "tierLabel": "EV", "tier": 4, "era": "EV · 超高压时代",
         "col": 8, "row": 1, "icon": "res://assets/icons/items/titanium_ingot.png",
         "requires": ["t_hv"], "cost": {"hv_circuit": 4, "stainless_steel": 8, "nichrome_coil": 2},
         "desc": "解锁金红石氯化炼钛、环氧树脂、钌钨钼线圈 (4500K) 与 EV 核裂变蒸汽涡轮。"},

        {"id": "t_iv", "name": "IV 强导压与装配线 (8.19 kEU/t)", "tierLabel": "IV", "tier": 5, "era": "IV · 强导压时代",
         "col": 9, "row": 1, "icon": "res://assets/icons/machines/assembly_line.png",
         "requires": ["t_ev"], "cost": {"ev_circuit": 4, "titanium_ingot": 8, "rtm_coil": 2},
         "desc": "解锁钨钢、铂族提纯、聚苯并咪唑 (PBI)、高速钢-G 线圈 (5400K) 与重型装配线。"},

        {"id": "t_luv", "name": "LuV 剧差压与核聚变 MK-I (32.8 kEU/t)", "tierLabel": "LuV", "tier": 6, "era": "LuV · 剧差压时代",
         "col": 10, "row": 1, "icon": "res://assets/icons/machines/fusion_reactor_mk1.png",
         "requires": ["t_iv"], "cost": {"iv_circuit": 4, "tungstensteel_ingot": 8, "hssg_coil": 2},
         "desc": "解锁镀铑钯、硅岩线圈 (7200K)、核聚变反应堆 MK-I 与氦等离子体发电！"},

        {"id": "t_zpm", "name": "ZPM 零点压与聚变 MK-II (131 kEU/t)", "tierLabel": "ZPM", "tier": 7, "era": "ZPM · 零点压时代",
         "col": 11, "row": 1, "icon": "res://assets/icons/machines/fusion_reactor_mk2.png",
         "requires": ["t_luv"], "cost": {"luv_circuit": 4, "naquadah_coil": 2, "f_helium_plasma": 1000},
         "desc": "解锁硅岩合金、凯金线圈 (9001K)、湿件神经处理器与二阶核聚变堆（中子等离子体）。"},

        {"id": "t_uv", "name": "UV 极限压与中子素 (524 kEU/t)", "tierLabel": "UV", "tier": 8, "era": "UV · 极限压时代",
         "col": 12, "row": 1, "icon": "res://assets/icons/machines/mega_blast_furnace.png",
         "requires": ["t_zpm"], "cost": {"zpm_circuit": 4, "trinium_coil": 2, "f_neutron_plasma": 1000},
         "desc": "解锁三钛线圈 (10800K)、中子素、UV 湿件主机与全谱超级冶炼炉 (转底炉)！"},

        # UHV -> MAX (Columns 13..18, strictly one voltage tier per column!)
        {"id": "t_uhv", "name": "UHV 极高压与量子操纵者 QFT (2.10 MEU/t)", "tierLabel": "UHV", "tier": 9, "era": "UHV · 极高压时代",
         "col": 13, "row": 1, "icon": "res://assets/icons/machines/qft_manipulator.png",
         "requires": ["t_uv"], "cost": {"uv_circuit": 4, "neutronium_ingot": 6, "tritanium_coil": 2},
         "desc": "解锁量子操纵者 (QFT)、超能硅岩、生物神经主机与超能反应堆 MK-I (8.39 MEU/t)。"},

        {"id": "t_uev", "name": "UEV 极超压与恒星锻炉 (8.39 MEU/t)", "tierLabel": "UEV", "tier": 10, "era": "UEV · 极超压时代",
         "col": 14, "row": 1, "icon": "res://assets/icons/machines/space_elevator.png",
         "requires": ["t_uhv"], "cost": {"uhv_circuit": 4, "enriched_naquadria": 6, "qft_core": 2},
         "desc": "解锁太空电梯、恒星炎炀锻炉、星辉、振金与 UEV 光学主机。"},

        {"id": "t_uiv", "name": "UIV 极巨压与觉醒龙 (33.6 MEU/t)", "tierLabel": "UIV", "tier": 11, "era": "UIV · 极巨压时代",
         "col": 15, "row": 1, "icon": "res://assets/icons/items/awakened_draconium.png",
         "requires": ["t_uev"], "cost": {"uev_circuit": 4, "vibranium_ingot": 6, "starmetal_ingot": 6},
         "desc": "解锁龙与觉醒龙锻造、UIV 异星主机与进阶超能反应堆 MK-II (33.55 MEU/t)。"},

        {"id": "t_uxv", "name": "UXV 极顶压与戴森球 (134 MEU/t)", "tierLabel": "UXV", "tier": 12, "era": "UXV · 极顶压时代",
         "col": 16, "row": 1, "icon": "res://assets/icons/machines/dyson_sphere_ctrl.png",
         "requires": ["t_uiv"], "cost": {"uiv_circuit": 4, "awakened_draconium": 6, "f_neutron_plasma": 2000},
         "desc": "解锁戴森球控制系统（零燃料 536.9 MEU/t）、超时空装配线、宇宙中子素与夸克胶子等离子体！"},

        {"id": "t_opv", "name": "OpV 过载压与鸿蒙之眼 (537 MEU/t)", "tierLabel": "OpV", "tier": 13, "era": "OpV · 过载压时代",
         "col": 17, "row": 1, "icon": "res://assets/icons/machines/eye_of_harmony.png",
         "requires": ["t_uxv"], "cost": {"uxv_circuit": 4, "cosmic_neutronium": 6, "f_quark_gluon": 2000},
         "desc": "解锁鸿蒙之眼宇宙模拟、混沌物质、海珀珍线圈 (34000K) 与 OpV 超时空主机。"},

        {"id": "t_max", "name": "MAX 上限压与创造之门 (2.15 GEU/t)", "tierLabel": "MAX", "tier": 14, "era": "MAX · 上限压时代",
         "col": 18, "row": 1, "icon": "res://assets/icons/machines/dtpf_forge.png",
         "requires": ["t_opv"], "cost": {"opv_circuit": 4, "hypogen_coil": 2, "chaos_matter": 6},
         "desc": "解锁超维度等离子锻炉 (DTPF)、无尽、时空、磁流体恒星物质与创造之门 (2.15 GEU/t)！"},
    ]

    # MAX+1 .. MAX+16 (Columns 19..34, strictly one voltage tier per column left-to-right!)
    maxp_tech_meta = [
        (1,  19, 1, "MAX+1 磁物质与命令核心",   "MAX+1 · 奇点反物质",   ["t_max"],    {"max_circuit": 4, "infinity_ingot": 4, "spacetime_ingot": 4},     "res://assets/icons/machines/antimatter_singularity_gen.png", "突破 MAX 上限！解锁磁物质、命令方块核心与奇点反物质矩阵 (549.8 GEU/t)。"),
        (2,  20, 0, "MAX+2 永恒物质与永恒线圈", "MAX+2 · 永恒锻造",     ["t_maxp1"],  {"maxp1_circuit": 4, "magmatter_ingot": 4},                        "res://assets/icons/items/eternity_coil.png",                 "解锁永恒锭与 36,000K 永恒线圈，突破时间热力学极限。"),
        (3,  21, 1, "MAX+3 时空奇点坍缩",       "MAX+3 · 引力震爆",     ["t_maxp2"],  {"maxp2_circuit": 4, "eternity_ingot": 4},                         "res://assets/icons/items/spacetime_singularity.png",         "在量子操纵者中压缩永恒与时空生成时空奇点。"),
        (4,  22, 2, "MAX+4 调律源金与奇迹结晶", "MAX+4 · 调律源金",     ["t_maxp3"],  {"maxp3_circuit": 4, "spacetime_singularity": 4},                  "res://assets/icons/items/shirabon_coil.png",                 "冶炼 64,000K 调律源金并凝聚奇迹结晶与奇迹之气。"),
        (5,  23, 1, "MAX+5 十一维聚合与亚空间", "MAX+5 · 亚空间中枢",   ["t_maxp4"],  {"maxp4_circuit": 4, "shirabon_coil": 1, "miracle_crystal": 4},    "res://assets/icons/machines/hypercube_core_tower.png",       "解锁十一维聚合塔与超空间次元稳定中枢 (140.7 TEU/t)！"),
        (6,  24, 0, "MAX+6 星界汇聚枢纽",       "MAX+6 · 星界网络",     ["t_maxp5"],  {"maxp5_circuit": 4, "supratemporal_engine": 4},                   "res://assets/icons/items/astral_nexus_core.png",             "构筑跨越星域的星界汇聚枢纽核心。"),
        (7,  25, 1, "MAX+7 时空静滞与扭曲",     "MAX+7 · 时空静滞",     ["t_maxp6"],  {"maxp6_circuit": 4, "astral_nexus_core": 4},                      "res://assets/icons/items/spacetime_stasis_core.png",         "冻结局部宇宙熵增，掌握时空静滞核心。"),
        (8,  26, 2, "MAX+8 重夸克简并物质",     "MAX+8 · 178kK 简并态", ["t_maxp7"],  {"maxp7_circuit": 4, "spacetime_stasis_core": 4},                  "res://assets/icons/items/hqdm_coil.png",                     "在 178,000K 极端条件下锻造重夸克简并物质与终极简并线圈！"),
        (9,  27, 1, "MAX+9 亚空间航道能源阵",   "MAX+9 · 维度虹吸",     ["t_maxp8"],  {"maxp8_circuit": 4, "hqdm_coil": 1},                              "res://assets/icons/machines/dimension_infinity_gen.png",     "解锁十一维无尽能源阵列 (36.0 PEU/t) 与亚空间航道枢纽！"),
        (10, 28, 0, "MAX+10 虚无精粹与湮灭",    "MAX+10 · 虚无领域",    ["t_maxp9"],  {"maxp9_circuit": 4, "subspace_corridor_core": 4},                 "res://assets/icons/items/void_essence.png",                  "从鸿蒙之眼提取纯粹虚无精粹，迈入 PEU 级终极加工。"),
        (11, 29, 1, "MAX+11 秩数衍构矩阵",      "MAX+11 · 秩数衍构",    ["t_maxp10"], {"maxp10_circuit": 4, "void_essence": 4},                          "res://assets/icons/items/rank_derivation_core.png",          "打通高维秩数衍构装配体系，重构万象工业拓扑。"),
        (12, 30, 2, "MAX+12 二向箔维度坍缩",    "MAX+12 · 降维封装",    ["t_maxp11"], {"maxp11_circuit": 4, "rank_derivation_core": 4},                  "res://assets/icons/items/two_way_foil.png",                  "制造二向箔，将高维工业法则封装入二维奇点片层。"),
        (13, 31, 1, "MAX+13 量子编织与终极源核","MAX+13 · EEU 纪元",    ["t_maxp12"], {"maxp12_circuit": 4, "two_way_foil": 4},                          "res://assets/icons/machines/max16_omega_generator.png",      "解锁量子编织主核与 MAX+16 终极创造源核 (9.22 EEU/t)！"),
        (14, 32, 0, "MAX+14 因果律永恒中枢",    "MAX+14 · 因果永恒",    ["t_maxp13"], {"maxp13_circuit": 4, "quantum_weaver_core": 4},                   "res://assets/icons/items/eternity_module_core.png",          "将整座宇宙工厂锚定于永恒因果闭环之中。"),
        (15, 33, 1, "MAX+15 原初创世奇点",      "MAX+15 · 创世前夜",    ["t_maxp14"], {"maxp14_circuit": 4, "eternity_module_core": 4},                  "res://assets/icons/items/genesis_singularity.png",           "在鸿蒙之眼中点燃原初创世奇点，只差最后一步登顶 MAX+16！"),
        (16, 34, 1, "MAX+16 无限工业终极创世",  "MAX+16 · 终极登神",    ["t_maxp15"], {"maxp15_circuit": 4, "genesis_singularity": 4, "hqdm_coil": 1},   "res://assets/icons/items/max16_omega_crown.png",             "9.22 EEU/t 终极巅峰！解锁合成 MAX+16 终极创世冠冕，成就纯粹格雷科技大圆满！"),
    ]
    for step, col, row, tname, era, reqs, cost, icon, desc in maxp_tech_meta:
        techs.append({
            "id": f"t_maxp{step}",
            "name": f"{tname}",
            "tierLabel": f"MAX+{step}",
            "tier": 14 + step,
            "era": era,
            "col": col,
            "row": row,
            "icon": icon,
            "requires": reqs,
            "cost": cost,
            "desc": desc,
        })

    # =========================================================================
    # 6. MILESTONES (MV -> MAX+16, appended to ULV -> LV m1..m8)
    # =========================================================================
    milestones = [
        {"id": "m9",  "tier": "MV",     "title": "石化裂解与聚乙烯",        "target": "mv_circuit",            "count": 2, "desc": "建设石化工厂裂解聚乙烯，制造 MV 良好电子电路与坎塔尔线圈 (2700K)。"},
        {"id": "m10", "tier": "HV",     "title": "不锈钢与 PTFE 化工",      "target": "hv_circuit",            "count": 2, "desc": "搭建大型化学反应釜合成 PTFE，量产 HV 集成处理器。"},
        {"id": "m11", "tier": "EV",     "title": "金红石炼钛与环氧树脂",    "target": "titanium_ingot",        "count": 4, "desc": "氯化金红石冶炼钛锭，进入 EV 极高压纳米工业。"},
        {"id": "m12", "tier": "IV",     "title": "钨钢与重型装配线",        "target": "iv_circuit",            "count": 2, "desc": "建造 GT 经典装配线，组装 IV 量子处理器与高速钢-G 线圈。"},
        {"id": "m13", "tier": "LuV",    "title": "核聚变 MK-I 点火成功",    "target": "f_helium_plasma",       "count": 1000, "desc": "点燃核聚变反应堆 MK-I，产出首批氦等离子体！"},
        {"id": "m14", "tier": "ZPM",    "title": "湿件神经与凯金线圈",      "target": "zpm_circuit",           "count": 2, "desc": "量产 ZPM 湿件处理器与 9001K 凯金线圈。"},
        {"id": "m15", "tier": "UV",     "title": "中子素与三钛超级高炉",    "target": "neutronium_ingot",      "count": 4, "desc": "聚变合成中子素，建造全谱超级冶炼炉。"},
        {"id": "m16", "tier": "UHV",    "title": "量子操纵者 QFT 启航",     "target": "uhv_circuit",           "count": 2, "desc": "运行量子操纵者与超能反应堆，迈入 MEU/t 纪元。"},
        {"id": "m17", "tier": "UEV",    "title": "太空电梯与振金星辉",      "target": "vibranium_ingot",       "count": 4, "desc": "部署太空电梯与恒星炎炀锻炉锻造振金。"},
        {"id": "m18", "tier": "UIV",    "title": "觉醒龙与异星主机",        "target": "awakened_draconium",    "count": 4, "desc": "完成觉醒龙锻造与 UIV 异星主机量产。"},
        {"id": "m19", "tier": "UXV",    "title": "戴森球控制系统并网",      "target": "uxv_circuit",           "count": 2, "desc": "启动零燃料戴森球能量阵列与超时空装配线！"},
        {"id": "m20", "tier": "OpV",    "title": "鸿蒙之眼与海珀珍 34kK",   "target": "hypogen_coil",          "count": 2, "desc": "运行鸿蒙之眼宇宙模拟，组装 34,000K 海珀珍线圈。"},
        {"id": "m21", "tier": "MAX",    "title": "无尽、时空与创造之门",    "target": "max_circuit",           "count": 2, "desc": "在超维度等离子锻炉冶炼无尽与时空，点亮 2.15 GEU/t MAX 纪元！"},
        {"id": "m22", "tier": "MAX+4",  "title": "调律源金 (64kK) 与奇迹",  "target": "miracle_crystal",       "count": 4, "desc": "跨越 MAX+1~+4，合成磁物质、永恒、时空奇点与奇迹结晶！"},
        {"id": "m23", "tier": "MAX+8",  "title": "重夸克简并物质 (178kK)",  "target": "hqdm_coil",             "count": 1, "desc": "点亮超空间次元中枢 (140.7 TEU/t)，完成 178,000K 终极线圈！"},
        {"id": "m24", "tier": "MAX+12", "title": "虚无、秩数与二向箔",      "target": "two_way_foil",          "count": 2, "desc": "跨越 PEU/t 维度鸿沟，制造二向箔封装宇宙法则。"},
        {"id": "m25", "tier": "MAX+16", "title": "MAX+16 终极创世冠冕！",   "target": "max16_omega_crown",     "count": 1, "desc": "点亮 9.22 EEU/t 终极创造源核，锻造 MAX+16 终极创世冠冕通关！"},
    ]

    return {
        "coils": COIL_TIERS,
        "items": items,
        "deposits": deposits,
        "buildings": buildings,
        "recipes": recipes,
        "techs": techs,
        "milestones": milestones,
    }
