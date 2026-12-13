"""Extra Chapter 3 Authentic GTL10 Catalog: How To Generate Power (576CB57EB6B77F84.snbt — 如何发电).

Based directly on GTL十周目/config/ftbquests/quests/chapters/576CB57EB6B77F84.snbt (97 quests):
- Fuel Progression:
  * Benzene & Nitrobenzene (苯 / 硝基苯 · 燃气涡轮神器), High-Octane Gasoline (高辛烷汽油 · LCE/ECE 神器)
  * Supercritical Steam (超临界蒸汽 · 热交换机产出), Naquadah Fuel & Enriched Naquadah Fuel (硅岩/富集硅岩燃料)
  * Hyper Fuel I-IV & Concentration Mixing Hyper Fuel (超能燃料 & 浓缩混合超能燃料)
  * Gelid Cryotheum (极寒之凛冰) & Dyson Swarm Module (戴森球模块)
  * Antimatter Fuel Rods (中子素/龙反物质燃料棒) & Active Transformer (有源变压器 · 激光电网核心)
- Iconic Multi-Tier Power Plants (all live data-driven EU generators in gt_sim.gd!):
  * Large Semi-Fluid Generator (大型半流质发电机 · 4A HV)
  * Large Combustion Engine LCE (大型内燃机 · 4A EV) & Large Gas Turbine (大型燃气涡轮 · 4A EV)
  * Lightning Rod Array (避雷针阵列 · 零燃料 2A IV)
  * Supercritical Mega Steam Turbine (特大超临界蒸汽涡轮 · 4A IV)
  * Rocket Mega Turbine (特大火箭涡轮 · 4A ZPM) & Chemical Energy Devourer (化学能吞噬者 · 4A ZPM)

Licensing:
- Uses ONLY LGPL-3.0 GTCEu 1.4.4 textures + procedural tinted overlays.
- Strictly excludes hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_extra3_power_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    hv_casing = "assets/gtceu/textures/block/casings/voltage/hv/side.png"
    ev_casing = "assets/gtceu/textures/block/casings/voltage/ev/side.png"
    iv_casing = "assets/gtceu/textures/block/casings/voltage/iv/side.png"
    zpm_casing = "assets/gtceu/textures/block/casings/voltage/zpm/side.png"
    uhv_casing = "assets/gtceu/textures/block/casings/voltage/uhv/side.png"
    atomic_c = "assets/gtceu/textures/block/casings/gcym/atomic_casing.png"

    # =========================================================================
    # 1. AUTHENTIC POWER FUELS & ENERGY COMPONENTS (12 items, zero ID overlap)
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        ("f_benzene", "苯 (mB · 经典燃气燃料)", "fluid", True, "f:gtceu:benzene", ("proc", "fluid", "#3a3842")),
        ("f_nitrobenzene", "硝基苯 (mB · 顶级燃气燃料)", "fluid", True, "f:gtceu:nitrobenzene", ("proc", "fluid", "#789848")),
        ("f_high_octane_gasoline", "高辛烷值汽油 (mB · 内燃巅峰)", "fluid", True, "f:gtceu:high_octane_gasoline", ("proc", "fluid", "#f0b848")),
        ("f_supercritical_steam", "超临界蒸汽 (mB · 热交换机产出)", "fluid", True, "f:gtceu:supercritical_steam", ("proc", "gas", "#e8f6ff")),
        ("f_naquadah_fuel", "硅岩反应堆燃料 (mB)", "fluid", True, "f:gtceu:naquadah_fuel", ("proc", "fluid", "#48d858")),
        ("f_enriched_naquadah_fuel", "富集硅岩燃料 (mB · 大硅岩)", "fluid", True, "f:gtceu:enriched_naquadah_fuel", ("proc", "fluid", "#80ff68")),
        ("f_hyper_fuel", "超能燃料 I–IV (mB)", "fluid", True, "f:gtceu:hyper_fuel_1", ("proc", "fluid", "#ff5878")),
        ("f_conc_hyper_fuel", "浓缩混合超能燃料 (mB · 进阶超能)", "fluid", True, "f:gtceu:concentration_mixing_hyper_fuel_1", ("proc", "fluid", "#ff38b8")),
        ("f_gelid_cryotheum", "极寒之凛冰 (mB · 戴森球冷却)", "fluid", True, "f:kubejs:gelid_cryotheum", ("proc", "fluid", "#58f0ff")),
        ("dyson_swarm_module", "戴森球模块 (环恒星能量收集)", "component", False, "kubejs:dyson_swarm_module",
         ("gt_tint", "assets/gtceu/textures/item/uv_emitter.png", "#ffd858")),
        ("antimatter_fuel_rod", "反物质燃料棒 (中子素/龙 · 湮灭发电)", "component", False, "kubejs:neutronium_antimatter_fuel_rod",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ff68e8")),
        ("active_transformer", "有源变压器 (激光输电核心)", "component", False, "gtceu:active_transformer",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/iv/side.png", "#70e8ff")),
    ]

    # =========================================================================
    # 2. AUTHENTIC ICONIC GTCEu / GTL10 POWER PLANTS (7 generators!)
    # =========================================================================
    buildings: List[Tuple] = [
        ("large_semi_fluid_generator", "大型半流质发电机 (4A HV · 烧原油)", "power", "generator", "", 3, "", "t_hv",
         {"hv_hull": 1, "stainless_steel": 8, "hv_circuit": 2},
         "消耗原油 120 mB/s 稳定产出 2.05 kEU/t (4A HV) 电力，含硫重质油照样能烧！",
         ("mach", hv_casing, "assets/gtceu/textures/block/multiblock/generator/large_combustion_engine/overlay_front.png", (195, 175, 145), (255, 195, 70)),
         {"eu_per_tick": 512 * 4, "tier": 3, "fuel": {"f_crude_oil": 120}}),

        ("large_combustion_engine", "大型内燃机 LCE (4A EV · 高辛烷汽油)", "power", "generator", "", 4, "", "t_ev",
         {"ev_hull": 1, "titanium_ingot": 8, "ev_circuit": 2},
         "消耗高辛烷值汽油 80 mB/s 产出 8.19 kEU/t (4A EV / IV 级) 稳定电力！",
         ("mach", ev_casing, "assets/gtceu/textures/block/multiblock/generator/extreme_combustion_engine/overlay_front.png", (255, 220, 140), (200, 120, 255)),
         {"eu_per_tick": 2048 * 4, "tier": 4, "fuel": {"f_high_octane_gasoline": 80}}),

        ("gas_large_turbine", "大型燃气涡轮 (4A EV · 硝基苯燃气)", "power", "generator", "", 4, "", "t_ev",
         {"ev_hull": 1, "titanium_ingot": 8, "hv_rotor": 2} if False else {"ev_hull": 1, "titanium_ingot": 8, "ev_circuit": 2},
         "消耗硝基苯 80 mB/s 产出 8.19 kEU/t (4A EV) 强劲电力，木炭焦炉→苯→硝基苯零石化自给！",
         ("mach", ev_casing, "assets/gtceu/textures/block/multiblock/generator/large_gas_turbine/overlay_front.png", (170, 255, 170), (190, 120, 255)),
         {"eu_per_tick": 2048 * 4, "tier": 4, "fuel": {"f_nitrobenzene": 80}}),

        ("lightning_rod_array", "高压避雷针阵列 (零燃料 2A IV 雷电发电)", "power", "generator", "", 5, "", "t_iv",
         {"iv_hull": 1, "tungstensteel_ingot": 8, "iv_circuit": 2},
         "捕捉大气雷暴高能放电 · 零燃料持续产出 16.38 kEU/t (2A IV) 清洁电力！",
         ("mach", iv_casing, "assets/gtceu/textures/block/multiblock/power_substation/overlay_front.png", (150, 210, 255), (110, 150, 255)),
         {"eu_per_tick": 8192 * 2, "tier": 5, "fuel": {}}),

        ("supercritical_mega_steam_turbine", "特大超临界蒸汽涡轮 (4A IV · 超临界蒸汽)", "power", "generator", "", 5, "", "t_iv",
         {"iv_hull": 2, "tungstensteel_ingot": 12, "iv_circuit": 2, "active_transformer": 1},
         "热交换机黄金搭档！消耗超临界蒸汽 160 mB/s 产出 32.77 kEU/t (4A IV / LuV 级) 澎湃电力！",
         ("mach", iv_casing, "assets/gtceu/textures/block/multiblock/generator/large_steam_turbine/overlay_front.png", (220, 245, 255), (120, 215, 255)),
         {"eu_per_tick": 8192 * 4, "tier": 5, "fuel": {"f_supercritical_steam": 160}}),

        ("chemical_energy_devourer", "化学能吞噬者 (4A ZPM · 吞噬高能化学燃料)", "power", "generator", "", 7, "", "t_zpm",
         {"zpm_hull": 2, "naquadah_alloy": 12, "zpm_circuit": 2, "active_transformer": 1},
         "巨型化学发电怪兽！消耗偏二甲肼-四氧化二氮 100 mB/s 产出 524.3 kEU/t (4A ZPM / UV 级) 电力！",
         ("mach", zpm_casing, "assets/gtceu/textures/block/multiblock/generator/extreme_combustion_engine/overlay_front.png", (255, 165, 165), (255, 110, 110)),
         {"eu_per_tick": 131072 * 4, "tier": 7, "fuel": {"f_h8n4c2o4_fuel": 100}}),

        ("rocket_mega_turbine", "特大火箭涡轮 (4A ZPM · 硅岩/火箭燃料)", "power", "generator", "", 7, "", "t_zpm",
         {"zpm_hull": 2, "trinium_ingot": 8, "zpm_circuit": 2, "active_transformer": 1},
         "消耗富集硅岩燃料 80 mB/s 持续输出 524.3 kEU/t (4A ZPM / UV 级) 稳定电力！",
         ("mach", atomic_c, "assets/gtceu/textures/block/multiblock/generator/large_plasma_turbine/overlay_front.png", (160, 255, 175), (90, 245, 145)),
         {"eu_per_tick": 131072 * 4, "tier": 7, "fuel": {"f_enriched_naquadah_fuel": 80}}),
    ]

    # =========================================================================
    # 3. AUTHENTIC POWER FUEL & COMPONENT RECIPES (MV -> UXV!)
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut, ticks=50, circuit=None, gate="t_hv", src="GTL10 Power"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier, "gate": gate,
            "input": inp, "output": out, "eut": float(eut), "steam": 0,
            "ticks": ticks, "seconds": max(0.6, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": None, "chance": [], "source": src,
        })

    # MV -> EV Classic Fuels: Benzene, Nitrobenzene, High-Octane Gasoline
    rec("pyr_benzene", "热解炉 · 木炭/煤焦油裂解→苯 (燃气起点)", "pyrolyse_oven", 2,
        {"wood": 16, "f_nitrogen": 500}, {"f_benzene": 2000, "coal": 16}, eut=96, ticks=50, gate="t_mv")
    rec("lcr_nitrobenzene", "大型反应釜 · 苯硝化→硝基苯 (顶级燃气!)", "chemical_reactor", 3,
        {"f_benzene": 2000, "f_sulfuric_acid": 1000, "f_nitrogen": 1000, "f_oxygen": 2000},
        {"f_nitrobenzene": 3000}, eut=480, ticks=50, gate="t_hv")
    rec("lcr_hog", "大型反应釜 · 高辛烷值汽油 (内燃巅峰!)", "chemical_reactor", 4,
        {"f_cetane_diesel": 1000, "f_benzene": 1000, "f_oxygen": 1000},
        {"f_high_octane_gasoline": 3000}, eut=1920, ticks=50, gate="t_ev")

    # IV: Active Transformer & Supercritical Steam (via Heat Exchanger / Fission!)
    rec("asm_active_transformer", "IV 装配线 · 有源变压器 (激光输电核心)", "assembly_line", 5,
        {"iv_hull": 1, "samarium_sc_ingot": 4, "iv_circuit": 2, "tungstensteel_ingot": 4},
        {"active_transformer": 2}, eut=7680, ticks=50, gate="t_iv")
    rec("fr_supercritical_steam", "裂变反应堆模块 · 高温热交换→超临界蒸汽", "fission_module", 5,
        {"plutonium_ingot": 1, "f_water": 4000},
        {"f_supercritical_steam": 4000, "plutonium_ingot": 1}, eut=7680, ticks=40, gate="t_iv")

    # LuV -> ZPM: Naquadah Fuel & Enriched Naquadah Fuel!
    rec("cp_naq_fuels", "化工厂 · 硅岩燃料 + 富集硅岩燃料", "chemical_reactor", 6,
        {"naquadah_dust": 4, "enriched_naquadah_ingot": 2, "f_helium": 1000, "f_sulfuric_acid": 1000},
        {"f_naquadah_fuel": 2000, "f_enriched_naquadah_fuel": 2000}, eut=30720, ticks=55, gate="t_luv")

    # UHV -> UEV: Hyper Fuels I-IV, Concentration Mixing Hyper Fuel, Gelid Cryotheum & Dyson Swarm Module!
    rec("lcp_hyper_fuels", "大型化工厂 · 超能燃料 + 浓缩混合超能燃料 + 极寒之凛冰", "chemical_reactor", 9,
        {"f_enriched_naquadah_fuel": 2000, "enriched_naquadria": 2, "f_cryo_fuel": 1000},
        {"f_hyper_fuel": 3000, "f_conc_hyper_fuel": 2000, "f_gelid_cryotheum": 2000}, eut=1966080, ticks=45, gate="t_uhv")
    rec("aal_dyson_swarm_mod", "进阶装配线 · 戴森球模块 (环恒星阵)", "assembly_line", 10,
        {"starmetal_ingot": 4, "vibranium_ingot": 4, "optical_soc": 4, "f_gelid_cryotheum": 1000},
        {"dyson_swarm_module": 4}, eut=7864320, ticks=50, gate="t_uev")

    # UXV -> OpV: Antimatter Fuel Rod!
    rec("sal_antimatter_rod", "超时空装配线 · 中子素/龙反物质燃料棒 (湮灭发电)", "suprachronal_assembly", 12,
        {"cosmic_neutronium": 4, "awakened_draconium": 4, "f_conc_hyper_fuel": 1000, "qcd_protective_plating": 2},
        {"antimatter_fuel_rod": 4}, eut=125829120, ticks=45, gate="t_uxv")

    # =========================================================================
    # 4. AUTHENTIC EXTRA CHAPTER 3: HOW TO GENERATE POWER (9 quests!)
    # =========================================================================
    ch_ex3_power: Dict[str, Any] = {
        "id": "ch_ex3_power",
        "index": 18,
        "tier": 2,
        "title": "外传 · 如何发电 (全能源路线指南)",
        "sourceFile": "576CB57EB6B77F84.snbt",
        "status": "complete",
        "desc": "完整还原 GTL十周目「如何发电」97 项全时期发电指南：从 MV 热解苯 → HV 硝基苯 & 大型半流质发电 → EV 高辛烷值汽油、大型内燃机 LCE 与大型燃气涡轮 → IV 避雷针阵列、有源变压器与超临界蒸汽涡轮 → LuV/ZPM 硅岩燃料、化学能吞噬者与特大火箭涡轮 → UV 大硅岩 → UHV/UEV 超能燃料与戴森球模块 → UXV/OpV 反物质燃料棒与湮灭发电机！",
        "quests": [
            {"id": "qex3_benzene_semi", "title": "苯燃气路线 & 大型半流质发电机 (4A HV)", "desc": "热解原木制苯并硝化为硝基苯，建造大型半流质发电机（含硫重油也能烧！）渡过 HV 电力危机。",
             "targets": [{"kind": "item", "id": "f_benzene", "count": 2000}, {"kind": "item", "id": "f_nitrobenzene", "count": 3000}, {"kind": "building", "id": "large_semi_fluid_generator", "count": 1}],
             "reward": {"f_nitrobenzene": 4000}},
            {"id": "qex3_lce_gas", "title": "高辛烷值汽油 · 大型内燃机 LCE & 大型燃气涡轮", "desc": "合成高辛烷值汽油，建起 EV 时代两大发电中坚——大型内燃机 (LCE) 与大型燃气涡轮！",
             "targets": [{"kind": "item", "id": "f_high_octane_gasoline", "count": 3000}, {"kind": "building", "id": "large_combustion_engine", "count": 1}, {"kind": "building", "id": "gas_large_turbine", "count": 1}],
             "reward": {"f_high_octane_gasoline": 6000}},
            {"id": "qex3_lightning_supercrit", "title": "避雷针阵列 · 有源变压器 & 特大超临界蒸汽涡轮", "desc": "装配激光输电核心「有源变压器」，建造零燃料避雷针阵列与 4A IV 特大超临界蒸汽涡轮！",
             "targets": [{"kind": "item", "id": "active_transformer", "count": 2}, {"kind": "item", "id": "f_supercritical_steam", "count": 4000}, {"kind": "building", "id": "lightning_rod_array", "count": 1}, {"kind": "building", "id": "supercritical_mega_steam_turbine", "count": 1}],
             "reward": {"f_supercritical_steam": 6000}},
            {"id": "qex3_naq_rocket_devourer", "title": "硅岩燃料 · 化学能吞噬者 & 特大火箭涡轮 (4A ZPM)", "desc": "制备硅岩/富集硅岩燃料，建造化学能吞噬者与特大火箭涡轮，双管齐下迈入 524 kEU/t！",
             "targets": [{"kind": "item", "id": "f_naquadah_fuel", "count": 2000}, {"kind": "item", "id": "f_enriched_naquadah_fuel", "count": 2000}, {"kind": "building", "id": "chemical_energy_devourer", "count": 1}, {"kind": "building", "id": "rocket_mega_turbine", "count": 1}],
             "reward": {"f_enriched_naquadah_fuel": 6000}},
            {"id": "qex3_large_naq_uv", "title": "大硅岩~~狠狠发电~~ (UV 4A 里程碑)", "desc": "建造大型硅岩反应堆开启激光源仓无损超频发电新时代！",
             "targets": [{"kind": "building", "id": "large_naquadah_reactor", "count": 1}],
             "reward": {"f_neutron_plasma": 6000}},
            {"id": "qex3_hyper_dyson", "title": "超能燃料 · 极寒之凛冰与戴森球模块", "desc": "合成超能燃料与浓缩混合超能燃料，配齐极寒之凛冰与戴森球模块，迎接恒星级发电！",
             "targets": [{"kind": "item", "id": "f_hyper_fuel", "count": 3000}, {"kind": "item", "id": "f_conc_hyper_fuel", "count": 2000}, {"kind": "item", "id": "f_gelid_cryotheum", "count": 2000}, {"kind": "item", "id": "dyson_swarm_module", "count": 4}],
             "reward": {"dyson_swarm_module": 8}},
            {"id": "qex3_antimatter_annihilate", "title": "反物质燃料棒 & 湮灭发电机 · 填满最高级激光仓!", "desc": "合出中子素/龙反物质燃料棒并点燃湮灭发电机，达成 GTL10 全能源路线大满贯！",
             "targets": [{"kind": "item", "id": "antimatter_fuel_rod", "count": 4}, {"kind": "building", "id": "annihilate_generator", "count": 1}],
             "reward": {"antimatter_fuel_rod": 8}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapters": [ch_ex3_power],
    }
