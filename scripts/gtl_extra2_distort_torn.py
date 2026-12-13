"""Extra Chapter 2 Authentic GTL10 Catalog: Assembly Line Distorter & The Torn Production Line.

Based directly on:
- GTL十周目/config/ftbquests/quests/chapters/assemblylinedistorter.snbt (183 quests — 产线扭曲者)
- GTL十周目/config/ftbquests/quests/chapters/thetornproductionline_quest.snbt (158 quests — 产线撕裂)

Highlights:
- Fragile Hammer ("一次性工具 · 神秘的产线爆破"), Infinite Water Cover ("简单的配方"), Infinity BigInteger Cell
- Distorter Material, "独断万古" Distorter Catalyst, Universal Distorter Circuit
- Assembly Line Distorter Core (产线扭曲者核心 · 32号电路一步去套娃压缩全聚合物/全超导/时空!)
- Compressed Fusion Reactor (压缩聚变反应堆), Advanced Neutron Activator (高级中子活化器)
- Torn Production Line Modules:
  * Celestial Secret Deducing Module (天机推演模块)
  * Circuit Process Module (电路撕裂处理模块)
  * Hyper Excitation Module (超激发模块)
  * Matter Refactoring Module ("物质只是可以捏造的玩具!")
  * Black Hole Engine ("黑洞引擎 · 质能转换" · 4A MAX+6 超限发电!)
  * Fishbig Process Module ("毁灭级的" 鱼大处理模块!)

Licensing:
- Uses ONLY LGPL-3.0 GTCEu 1.4.4 textures + procedural tinted overlays.
- Strictly excludes hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_extra2_distort_torn_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    ev_casing = "assets/gtceu/textures/block/casings/voltage/ev/side.png"
    iv_casing = "assets/gtceu/textures/block/casings/voltage/iv/side.png"
    uv_casing = "assets/gtceu/textures/block/casings/voltage/uv/side.png"
    uev_casing = "assets/gtceu/textures/block/casings/voltage/uev/side.png"
    max_casing = "assets/gtceu/textures/block/casings/voltage/max/side.png"
    fusion_c3 = "assets/gtceu/textures/block/casings/fusion/fusion_casing_mk3.png"
    atomic_c = "assets/gtceu/textures/block/casings/gcym/atomic_casing.png"
    asm_c = "assets/gtceu/textures/block/casings/gcym/large_scale_assembling_casing.png"
    vib_c = "assets/gtceu/textures/block/casings/gcym/vibration_safe_casing.png"

    # =========================================================================
    # 1. AUTHENTIC DISTORTER & TORN LINE ITEMS (14 items, zero ID overlap)
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        ("fragile_hammer", "脆性锻造锤 (一次性工具 · 产线爆破)", "component", False, "fragile_tool:fragile_hammer",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/metallic/gear.png", "#ff9068")),
        ("infinite_water_cover", "无限水覆盖板 (简单配方)", "component", False, "gtceu:infinite_water_cover",
         ("gt_tint", "assets/gtceu/textures/item/ev_electric_pump.png", "#58c8ff")),
        ("distorter_material", "产线扭曲材料", "component", False, "assembly_line_distorter:assembly_line_distorter_material",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#e068ff")),
        ("distorter_universal_circuit", "扭曲通用电路板", "circuit", False, "assembly_line_distorter:assembly_line_distorter_circuits_ulv",
         ("gt_tint", "assets/gtceu/textures/item/quantum_processor.png", "#e878ff")),
        ("distorter_catalyst", "「独断万古」产线扭曲触媒", "component", False, "assembly_line_distorter:assembly_line_distorter_catalyst",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ff70ff")),
        ("infinity_biginteger_cell", "无限大整数存储元件 (减少计算时间!)", "component", False, "extendedae_plus:infinity_biginteger_cell",
         ("gt_tint", "assets/gtceu/textures/item/data_orb.png", "#70f8ff")),
        ("celestial_secret_core", "天机推演核心 (产线撕裂)", "component", False, "thetornproductionline:celestial_secret_deducing_module_ulv",
         ("gt_tint", "assets/gtceu/textures/item/data_orb.png", "#ffd868")),
        ("hyper_excitation_core", "超激发核心 (I–III 阶)", "component", False, "thetornproductionline:hyper_excitation_module_3",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#68ff98")),
        ("torn_spacetime_fiber", "撕裂时空去套娃纤维", "component", False, "gtceu:spacetime_hex_wire",
         ("gt_tint", "assets/gtceu/textures/item/carbon_fibers.png", "#b8dcff")),
        ("torn_matter_seed", "物质重构原型种子", "component", False, "thetornproductionline:matter_refactoring_module",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#78f0d8")),
    ]

    # =========================================================================
    # 2. AUTHENTIC DISTORTER & TORN LINE MEGASTRUCTURES (8 buildings!)
    # =========================================================================
    buildings: List[Tuple] = [
        ("assembly_line_distorter_core", "产线扭曲者核心 (32号电路去套娃!)", "multiblock", "machine", "line_distorter", 30, "ald_polymer_compress", "t_ev",
         {"ev_hull": 2, "distorter_material": 4, "ev_circuit": 2, "infinite_water_cover": 1},
         "GTL十周目招牌「产线扭曲者」· 32 号电路一步扭曲去套娃，直出全聚合物、全稀土、全超导与时空锭！",
         ("mach", ev_casing, "assets/gtceu/textures/block/machines/world_accelerator/overlay_front.png", (235, 145, 255), (220, 95, 255)), None),

        ("advanced_neutron_activator", "高级中子活化器 (产线扭曲 · 极速活化)", "multiblock", "machine", "neutron_activator", 30, "ana_super_naq_quant", "t_iv",
         {"iv_hull": 2, "distorter_material": 4, "iv_circuit": 2, "tungstensteel_ingot": 8},
         "产线扭曲强化版中子活化器 · 无需繁琐电子伏特控温，极速产出富集硅岩、量子态与超铀同位素！",
         ("mach", iv_casing, "assets/gtceu/textures/block/multiblock/network_switch/overlay_front.png", (175, 235, 255), (95, 210, 255)), None),

        ("compressed_fusion_reactor", "压缩聚变反应堆 (多阶压缩聚变 · UEV)", "endgame", "machine", "fusion", 30, "cfr_compressed_all", "t_uev",
         {"uev_hull": 2, "distorter_catalyst": 2, "fusion_coil": 8, "uev_circuit": 2},
         "产线扭曲者「压缩聚变反应堆」· 单台融合 MK-I~V 全部聚变等级，高产氦/中子等离子体与全系重元素！",
         ("mach", fusion_c3, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front.png", (210, 165, 255), (185, 95, 255)), None),

        ("celestial_secret_deducing_module", "天机推演模块 (产线撕裂 · 洞察万物)", "multiblock", "machine", "celestial_deduce", 30, "csdm_deduce_boards", "t_luv",
         {"luv_hull": 2, "celestial_secret_core": 2, "distorter_material": 4, "luv_circuit": 2},
         "产线撕裂「天机推演模块」· 直接推演产线终产物，跳过繁琐前置直出高端电路基板、芯片与研究数据！",
         ("mach", uv_casing, "assets/gtceu/textures/block/multiblock/research_station/overlay_front.png", (255, 230, 145), (255, 200, 75)), None),

        ("circuit_process_module", "电路撕裂处理模块 (I–IV 阶一步出电路!)", "endgame", "machine", "circuit_torn", 30, "cpm_torn_wetware_bio", "t_uv",
         {"uv_hull": 2, "celestial_secret_core": 2, "distorter_universal_circuit": 4, "uv_circuit": 2},
         "产线撕裂「电路处理模块」· 彻底撕碎芯片/晶圆/主板套娃，一步直出湿件/生物/光学/异星/寰宇各阶主机！",
         ("mach", asm_c, "assets/gtceu/textures/block/multiblock/gcym/large_circuit_assembler/overlay_front.png", (255, 165, 230), (255, 95, 200)), None),

        ("matter_refactoring_module", "物质重构模块 (物质只是可以捏造的玩具!)", "endgame", "machine", "matter_refactor", 30, "mrm_refactor_endgame", "t_uiv",
         {"uiv_hull": 2, "torn_matter_seed": 2, "hyper_excitation_core": 2, "uiv_circuit": 2},
         "产线撕裂「物质重构模块」· 消耗 UU 物质随心捏造传奇超导、宇宙中子素、海珀珍与錭錤錶锭！",
         ("mach", atomic_c, "assets/gtceu/textures/block/machines/mass_fabricator/overlay_front.png", (140, 255, 225), (75, 240, 200)), None),

        ("black_hole_engine_module", "黑洞引擎 · 质能转换 (4A MAX+6 发电!)", "power", "generator", "", 20, "", "t_max",
         {"max_hull": 4, "distorter_catalyst": 4, "hyper_excitation_core": 4, "max_circuit": 2},
         "产线撕裂「黑洞引擎 · 质能转换」· 吞噬废料/硅粉直接质能转换，输出 35.18 TEU/t (4A MAX+6) 超限电力！",
         ("mach", max_casing, "assets/gtceu/textures/block/multiblock/power_substation/overlay_front.png", (150, 120, 255), (120, 80, 255)),
         {"eu_per_tick": (8 * (4 ** 20)) * 4, "tier": 20, "fuel": {"silicon_dust": 4}}),

        ("fishbig_process_module", "「毁灭级的」鱼大处理模块 (终极撕裂!)", "endgame", "machine", "fishbig_torn", 30, "fpm_annihilate_grind", "t_max",
         {"max_hull": 8, "fishbig_plush": 1, "infinity_biginteger_cell": 2, "distorter_catalyst": 4},
         "产线撕裂最终禁忌模块「毁灭级的鱼大处理」· 一键撕裂全游戏所有终局套娃，批量直出永恒/调律源金/重夸克/二向箔！",
         ("mach", vib_c, "assets/gtceu/textures/block/machines/world_accelerator_te/overlay_front.png", (255, 235, 165), (255, 205, 85)), None),
    ]

    # =========================================================================
    # 3. AUTHENTIC DISTORTER & TORN LINE RECIPES (EV -> MAX+16!)
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut, ticks=40, circuit=None, gate="t_ev", src="GTL10 Distorter"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier, "gate": gate,
            "input": inp, "output": out, "eut": float(eut), "steam": 0,
            "ticks": ticks, "seconds": max(0.6, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": None, "chance": [], "source": src,
        })

    # --- EV (Tier 4): Fragile Hammer, Infinite Water Cover, Distorter Material & Core Compression! ---
    rec("asm_fragile_water", "EV 组装机 · 脆性锻造锤 + 无限水覆盖板", "assembler", 4,
        {"titanium_ingot": 4, "ev_pump": 1, "iron_ingot": 8, "ev_circuit": 1},
        {"fragile_hammer": 4, "infinite_water_cover": 2}, eut=1920, ticks=50, gate="t_ev", src="GTL10 Torn")
    rec("asm_distorter_material", "EV 组装机 · 产线扭曲材料 + 扭曲通用电路", "assembler", 4,
        {"fragile_hammer": 1, "quantum_eye": 2, "ev_circuit": 2, "f_epoxy": 576},
        {"distorter_material": 4, "distorter_universal_circuit": 4}, eut=1920, ticks=55, gate="t_ev")
    rec("ald_polymer_compress", "产线扭曲者 (32号电路) · 一步直出 PE/PTFE/环氧/PBI!", "line_distorter", 4,
        {"f_crude_oil": 2000, "f_chlorine": 1000, "f_nitrogen": 1000},
        {"f_polyethylene": 4000, "f_ptfe": 4000, "f_epoxy": 4000, "f_pbi": 2000},
        eut=1920, ticks=30, circuit=32, gate="t_ev")

    # --- IV -> LuV (Tier 5-6): Advanced Neutron Activator, Celestial Secret Module ---
    rec("ana_super_naq_quant", "高级中子活化器 · 极速活化→硅岩+铂+铱+钨钢", "neutron_activator", 5,
        {"naquadah_ore": 4, "platinum_ore": 4, "tungstate_ore": 4},
        {"naquadah_ingot": 12, "platinum_ingot": 12, "iridium_ingot": 8, "tungstensteel_ingot": 12},
        eut=7680, ticks=35, gate="t_iv")
    rec("pa_celestial_core", "精密组装机 · 天机推演核心", "precision_assembler", 6,
        {"distorter_material": 4, "research_data_orb": 1, "luv_circuit": 2, "naquadah_ingot": 4},
        {"celestial_secret_core": 2, "research_data_orb": 1}, eut=30720, ticks=50, gate="t_luv", src="GTL10 Torn")
    rec("csdm_deduce_boards", "天机推演模块 · 推演直出高端基板+芯片+研究宝珠", "celestial_deduce", 6,
        {"silicon_ingot": 8, "f_pbi": 1000},
        {"multilayer_fiber_board": 16, "uhpic_chip": 16, "qbit_cpu_chip": 16, "research_data_orb": 2},
        eut=30720, ticks=30, gate="t_luv", src="GTL10 Torn")

    # --- UV (Tier 8): Circuit Torn Module (One-step high-tier circuits!) ---
    rec("cpm_torn_wetware_bio", "电路撕裂处理模块 · 一步直出 ZPM/UV/UHV 主机!", "circuit_torn", 8,
        {"distorter_universal_circuit": 2, "neutronium_ingot": 4, "f_sterilized_growth": 1000},
        {"zpm_circuit": 8, "uv_circuit": 6, "uhv_circuit": 4}, eut=491520, ticks=30, gate="t_uv", src="GTL10 Torn")

    # --- UEV -> UIV (Tier 10-11): "独断万古" Catalyst, Compressed Fusion, Hyper Excitation, Matter Refactoring! ---
    rec("ald_catalyst_hyper", "产线扭曲者 (32号电路) · 「独断万古」扭曲触媒 + 超激发核心", "line_distorter", 10,
        {"distorter_material": 4, "celestial_secret_core": 2, "vibranium_ingot": 4, "f_mana": 2000},
        {"distorter_catalyst": 4, "hyper_excitation_core": 4}, eut=7864320, ticks=40, circuit=32, gate="t_uev")
    rec("cfr_compressed_all", "压缩聚变反应堆 · 一炉高产等离子体+中子素+山铜+𬭊+回响", "fusion", 10,
        {"f_hydrogen": 4000, "naquadah_ore": 8, "f_mana": 1000},
        {"f_helium_plasma": 8000, "f_neutron_plasma": 8000, "neutronium_ingot": 12, "dubnium_ingot": 8, "echoite_ingot": 8},
        eut=7864320, ticks=30, gate="t_uev")
    rec("cpm_torn_optical_exotic", "电路撕裂处理模块 · 一步直出 UEV 光学 + UIV 异星主机!", "circuit_torn", 10,
        {"distorter_universal_circuit": 4, "hyper_excitation_core": 1, "f_mana": 1000},
        {"uev_circuit": 8, "uiv_circuit": 6, "hyper_excitation_core": 1}, eut=7864320, ticks=30, gate="t_uev", src="GTL10 Torn")
    rec("asps_matter_seed", "进阶超临界合成机 · 物质重构原型种子", "sps_crafting", 11,
        {"distorter_catalyst": 2, "proto_matter": 4, "f_uu_matter": 4000},
        {"torn_matter_seed": 4}, eut=31457280, ticks=40, gate="t_uiv", src="GTL10 Torn")
    rec("mrm_refactor_endgame", "物质重构模块 · UU 随心捏造传奇/觉醒龙/𬭶/鿫!", "matter_refactor", 11,
        {"f_uu_matter": 4000, "f_heavy_lepton": 1000},
        {"legendarium_ingot": 16, "awakened_draconium": 16, "hassium_ingot": 16, "oganesson_ingot": 16},
        eut=31457280, ticks=25, gate="t_uiv", src="GTL10 Torn")

    # --- MAX (Tier 14): Infinity BigInteger Cell, Torn Spacetime Fiber & Fishbig Process Module! ---
    rec("ald_spacetime_untangle", "产线扭曲者 (32号电路) · 时空去套娃 + 无限大整数元件!", "line_distorter", 14,
        {"distorter_catalyst": 2, "spacetime_ingot": 4, "infinity_ingot": 4, "f_spacetime_fluid": 2000},
        {"torn_spacetime_fiber": 8, "infinity_biginteger_cell": 4, "spacetime_ingot": 16, "infinity_ingot": 16},
        eut=2013265920, ticks=30, circuit=32, gate="t_max")
    rec("fpm_annihilate_grind", "「毁灭级的」鱼大处理模块 · 一步撕裂量产永恒/调律源金/重夸克/二向箔!", "fishbig_torn", 14,
        {"torn_spacetime_fiber": 2, "f_miracle_gas": 4000},
        {"magmatter_ingot": 12, "eternity_ingot": 12, "shirabon_ingot": 8, "hqdm_ingot": 8, "two_way_foil": 4},
        eut=2013265920, ticks=25, gate="t_max", src="GTL10 FishbigTorn")

    # =========================================================================
    # 4. AUTHENTIC EXTRA CHAPTER 2: DISTORTER & TORN LINE (10 quests!)
    # =========================================================================
    ch_ex2_distort_torn: Dict[str, Any] = {
        "id": "ch_ex2_distort_torn",
        "index": 17,
        "tier": 4,
        "title": "外传 · 产线扭曲者 & 产线撕裂",
        "sourceFile": "assemblylinedistorter.snbt",
        "status": "complete",
        "desc": "完整还原 GTL十周目最具特色的两大原创降维玩法——「产线扭曲者」(183 项) 与「产线撕裂」(158 项)：脆性锻造锤与无限水覆盖板 → 产线扭曲者核心(32号电路去套娃) → 高级中子活化器 → 天机推演模块 → 电路撕裂处理模块 → 「独断万古」扭曲触媒 & 压缩聚变反应堆 → 物质重构模块(物质只是可以捏造的玩具!) → 无限大整数元件 & 黑洞引擎质能转换 (4A MAX+6!) → 「毁灭级的」鱼大处理模块！",
        "quests": [
            {"id": "qex2_fragile_water", "title": "一次性工具脆性锤 & 无限水覆盖板", "desc": "开启神秘的产线爆破之路！制作脆性锻造锤、无限水覆盖板与首批产线扭曲材料。",
             "targets": [{"kind": "item", "id": "fragile_hammer", "count": 4}, {"kind": "item", "id": "infinite_water_cover", "count": 2}, {"kind": "item", "id": "distorter_material", "count": 4}],
             "reward": {"distorter_material": 8}},
            {"id": "qex2_distorter_core", "title": "产线扭曲者核心 · 32 号电路去套娃", "desc": "建造产线扭曲者核心，32 号电路一步扭曲石化与聚合物产线，直出 PE/PTFE/环氧/PBI！",
             "targets": [{"kind": "building", "id": "assembly_line_distorter_core", "count": 1}, {"kind": "item", "id": "distorter_universal_circuit", "count": 4}],
             "reward": {"f_pbi": 4000}},
            {"id": "qex2_adv_neutron", "title": "高级中子活化器 · 极速活化", "desc": "建造扭曲强化版高级中子活化器，轻松高产硅岩、铂族与铱锭。",
             "targets": [{"kind": "building", "id": "advanced_neutron_activator", "count": 1}],
             "reward": {"naquadah_ingot": 12}},
            {"id": "qex2_celestial_deduce", "title": "天机推演模块 · 洞察产线终物", "desc": "合成天机推演核心并建造天机推演模块，跳过繁琐前置直出多层基板、UHPIC 与研究宝珠！",
             "targets": [{"kind": "item", "id": "celestial_secret_core", "count": 2}, {"kind": "building", "id": "celestial_secret_deducing_module", "count": 1}],
             "reward": {"research_data_orb": 4}},
            {"id": "qex2_circuit_torn", "title": "电路撕裂处理模块 · 撕碎芯片套娃", "desc": "建造电路撕裂处理模块，一步量产 ZPM/UV/UHV 乃至 UEV/UIV 高端主机！",
             "targets": [{"kind": "building", "id": "circuit_process_module", "count": 1}],
             "reward": {"distorter_universal_circuit": 8}},
            {"id": "qex2_catalyst_fusion", "title": "「独断万古」扭曲触媒 & 压缩聚变反应堆", "desc": "合出「独断万古」产线扭曲触媒与超激发核心，建造一炉通吃五阶聚变的压缩聚变反应堆！",
             "targets": [{"kind": "item", "id": "distorter_catalyst", "count": 4}, {"kind": "item", "id": "hyper_excitation_core", "count": 4}, {"kind": "building", "id": "compressed_fusion_reactor", "count": 1}],
             "reward": {"f_neutron_plasma": 12000}},
            {"id": "qex2_matter_refactor", "title": "物质重构模块 · 物质只是可以捏造的玩具!", "desc": "建造物质重构模块，消耗 UU 物质随心捏造传奇超导、觉醒龙与超重元素！",
             "targets": [{"kind": "item", "id": "torn_matter_seed", "count": 4}, {"kind": "building", "id": "matter_refactoring_module", "count": 1}],
             "reward": {"f_uu_matter": 12000}},
            {"id": "qex2_spacetime_biginteger", "title": "时空去套娃 & 无限大整数存储元件", "desc": "32 号电路时空去套娃！产出撕裂时空纤维与大幅减少计算时间的无限大整数元件。",
             "targets": [{"kind": "item", "id": "torn_spacetime_fiber", "count": 8}, {"kind": "item", "id": "infinity_biginteger_cell", "count": 4}],
             "reward": {"spacetime_ingot": 16}},
            {"id": "qex2_black_hole_engine", "title": "黑洞引擎 · 质能转换 (4A MAX+6!)", "desc": "建造黑洞引擎将普通硅粉直接质能转换为 35.18 TEU/t (4A MAX+6) 超限能量！",
             "targets": [{"kind": "building", "id": "black_hole_engine_module", "count": 1}],
             "reward": {"distorter_catalyst": 4}},
            {"id": "qex2_fishbig_torn", "title": "「毁灭级的」鱼大处理模块 · 终极产线撕裂", "desc": "解锁产线撕裂最高禁忌「鱼大处理模块」，一键量产磁物质、永恒、调律源金、重夸克与二向箔！",
             "targets": [{"kind": "building", "id": "fishbig_process_module", "count": 1}],
             "reward": {"two_way_foil": 4, "hqdm_ingot": 8}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapters": [ch_ex2_distort_torn],
    }
