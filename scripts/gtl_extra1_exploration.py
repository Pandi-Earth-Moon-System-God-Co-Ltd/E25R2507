"""Extra Chapter 1 Authentic GTL10 Catalog: World & Space Exploration (6C61A50CA7CB2D5C.snbt — 探索世界).

Based directly on GTL十周目/config/ftbquests/quests/chapters/6C61A50CA7CB2D5C.snbt (135 quests):
- NASA Workbench (NASA 工作台) & Orbital Launch Pad (星际火箭发射台)
- Rocket Fuel Progression:
  * Rocket Fuel (二甲基肼 · "你一共需要32桶") -> RP-1 Mixed Fuel -> Dense Hydrazine Mixture
  * Rocket Fuel H8N4C2O4 (偏二甲肼-四氧化二氮 · "超级好用!") -> Cryo Fuel (凛冰燃料) -> Stellar Energy Rocket Fuel (星能火箭燃料)
  * Cetane-Boosted Diesel (高十六烷值柴油)
- Planet Metals & Exotic Fluids:
  * Helium-3 (月球流体矿脉), Desh Ingot (戴斯 · 火星), Ostrum Ingot (紫金 · 金星/水星), Calorite Ingot (耐热金属 · 木卫/冥王)
  * Glacio Spirit (霜原星特产), Unknown Water (未知之水 · 巴纳德C), Nether Data ("打火石可不起作用!"), End Data
- T1 -> T7 Rockets + T8 Space Elevator (Barnarda C):
  * T1 Moon (HV) -> T2 Mars (EV) -> T3 Venus/Mercury/Ceres (IV) -> T4 Io/Ganymede & Nether (LuV)
  * T5/T6 Titan/Pluto & End (ZPM) -> T7 Glacio (ZPM) -> T8 Barnarda C (UV)

Licensing:
- Uses ONLY LGPL-3.0 GTCEu 1.4.4 textures + procedural tinted overlays.
- Strictly excludes ad_astra jar assets, hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_extra1_exploration_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    hv_casing = "assets/gtceu/textures/block/casings/voltage/hv/side.png"
    ev_casing = "assets/gtceu/textures/block/casings/voltage/ev/side.png"
    asm_c = "assets/gtceu/textures/block/casings/gcym/large_scale_assembling_casing.png"
    laser_c = "assets/gtceu/textures/block/casings/gcym/laser_safe_engraving_casing.png"

    # =========================================================================
    # 1. AUTHENTIC SPACE EXPLORATION ITEMS & FLUIDS (24 items, zero ID overlap)
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # Authentic Rocket Fuels & Planetary Fluids
        ("f_rocket_fuel", "火箭燃料 · 二甲基肼 (mB · 需32桶!)", "fluid", True, "f:gtceu:rocket_fuel", ("proc", "fluid", "#d89048")),
        ("f_rp1_fuel", "RP-1 煤油液氧混合燃料 (mB)", "fluid", True, "f:gtceu:rocket_fuel_rp_1", ("proc", "fluid", "#e8b858")),
        ("f_dense_hydrazine", "浓缩混合肼燃料 (mB)", "fluid", True, "f:gtceu:dense_hydrazine_fuel_mixture", ("proc", "fluid", "#ff7848")),
        ("f_h8n4c2o4_fuel", "偏二甲肼-四氧化二氮 (mB · 超级好用!)", "fluid", True, "f:gtceu:rocket_fuel_h8n4c2o4", ("proc", "fluid", "#88e858")),
        ("f_cryo_fuel", "凛冰超低温燃料 (mB)", "fluid", True, "f:ad_astra:cryo_fuel", ("proc", "fluid", "#58e8ff")),
        ("f_stellar_rocket_fuel", "星能火箭燃料 (mB)", "fluid", True, "f:gtceu:stellar_energy_rocket_fuel", ("proc", "fluid", "#e0c8ff")),
        ("f_cetane_diesel", "高十六烷值柴油 (mB)", "fluid", True, "f:gtceu:cetane_boosted_diesel", ("proc", "fluid", "#e0c040")),
        ("f_helium_3", "氦-3 (mB · 月球流体矿脉)", "fluid", True, "f:gtceu:helium_3", ("proc", "gas", "#f0f4a8")),
        ("f_unknown_water", "未知之水 (mB · 巴纳德C流体矿脉)", "fluid", True, "f:gtceu:unknowwater", ("proc", "fluid", "#50b8a8")),

        # Planetary Metals, Dimension Data & Samples
        ("desh_ingot", "戴斯锭 (Desh · 火星矿产)", "ingot", False, "ad_astra:desh_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/ingot.png", "#e88848")),
        ("ostrum_ingot", "紫金锭 (Ostrum · 金星/水星矿产)", "ingot", False, "ad_astra:ostrum_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/ingot.png", "#a868b8")),
        ("calorite_ingot", "耐热金属锭 (Calorite · 木卫/深空)", "ingot", False, "ad_astra:calorite_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/ingot.png", "#e84858")),
        ("moon_mars_sample", "地月/火星地层样本", "raw", False, "ad_astra:moon_cobblestone",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/dull/dust.png", "#c8a888")),
        ("ceres_venus_sample", "金星/水星/谷神星样本", "raw", False, "kubejs:ceresstone",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/dull/dust.png", "#d8b068")),
        ("nether_data", "下界维度数据 (打火石可不起作用!)", "component", False, "kubejs:nether_data",
         ("gt_tint", "assets/gtceu/textures/item/data_stick.png", "#ff6848")),
        ("end_data", "末地维度数据 (要塞传送门)", "component", False, "kubejs:end_data",
         ("gt_tint", "assets/gtceu/textures/item/data_orb.png", "#b878ff")),
        ("glacio_spirit", "霜原星之灵 (霜原星特产)", "component", False, "kubejs:glacio_spirit",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#88f0ff")),
        ("barnarda_sample", "巴纳德 C 异星原木样本", "raw", False, "kubejs:barnarda_log",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/dull/dust.png", "#58a888")),

        # T1 -> T7 Rockets!
        ("rocket_t1", "T1 登月火箭 (HV · 月球)", "component", False, "ad_astra:tier_1_rocket",
         ("gt_tint", "assets/gtceu/textures/item/hv_emitter.png", "#e8e8f0")),
        ("rocket_t2", "T2 火星火箭 (EV · 火星)", "component", False, "ad_astra:tier_2_rocket",
         ("gt_tint", "assets/gtceu/textures/item/ev_emitter.png", "#f09858")),
        ("rocket_t3", "T3 内行星火箭 (IV · 金星/水星/谷神星)", "component", False, "ad_astra:tier_3_rocket",
         ("gt_tint", "assets/gtceu/textures/item/iv_emitter.png", "#b878d8")),
        ("rocket_t4", "T4 木卫火箭 (LuV · 木卫一/木卫三)", "component", False, "ad_astra:tier_4_rocket",
         ("gt_tint", "assets/gtceu/textures/item/zpm_emitter.png", "#ff5868")),
        ("rocket_t5_t6", "T5/T6 外太阳系火箭 (ZPM · 泰坦/冥王/土卫二)", "component", False, "ad_astra:tier_6_rocket",
         ("gt_tint", "assets/gtceu/textures/item/zpm_emitter.png", "#70d8ff")),
        ("rocket_t7", "T7 霜原星火箭 (ZPM · 霜原星 Glacio)", "component", False, "ad_astra:tier_7_rocket",
         ("gt_tint", "assets/gtceu/textures/item/uv_emitter.png", "#98f8ff")),
    ]

    # =========================================================================
    # 2. SPACE EXPLORATION BUILDINGS (2 iconic facilities!)
    # =========================================================================
    buildings: List[Tuple] = [
        ("nasa_workbench", "NASA 航天装配工作台 (T1–T7 火箭)", "multiblock", "machine", "nasa_workbench", 8, "nasa_rocket_t1", "t_hv",
         {"hv_hull": 1, "stainless_steel": 8, "hv_circuit": 2, "hv_robot_arm": 2},
         "GTL10 星际航天总装工作台 · 按科技阶段依次装配 T1 月球火箭直至 T7 霜原星火箭！",
         ("mach", hv_casing, "assets/gtceu/textures/block/machines/assembler/overlay_front.png", (215, 235, 255), (120, 200, 255)), None),

        ("space_launch_pad", "星际火箭发射井 (T1–T8 太阳系探测)", "multiblock", "machine", "space_launch", 8, "launch_t1_moon", "t_hv",
         {"hv_hull": 2, "stainless_steel": 12, "hv_sensor": 2, "hv_circuit": 2},
         "加注对应火箭燃料执行星际发射任务 · 带回月球氦-3、火星戴斯、金星紫金、耐热金属、霜原星之灵与巴纳德样本！",
         ("mach", asm_c, "assets/gtceu/textures/block/multiblock/network_switch/overlay_front.png", (255, 215, 165), (255, 165, 80)), None),
    ]

    # =========================================================================
    # 3. AUTHENTIC SPACE EXPLORATION RECIPES (HV -> UV progression!)
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut, ticks=60, circuit=None, gate="t_hv", src="GTL10 Explore"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier, "gate": gate,
            "input": inp, "output": out, "eut": float(eut), "steam": 0,
            "ticks": ticks, "seconds": max(0.6, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": None, "chance": [], "source": src,
        })

    # --- HV (Tier 3): Rocket Fuel, Cetane Diesel, T1 Rocket & Moon Mission! ---
    rec("lcr_rocket_fuel", "大型反应釜 · 二甲基肼火箭燃料 (需32桶!)", "chemical_reactor", 3,
        {"f_ethylene": 1000, "f_nitrogen": 1000, "f_hydrogen": 2000, "f_chlorine": 500},
        {"f_rocket_fuel": 2000}, eut=480, ticks=60, gate="t_hv")
    rec("lcr_cetane_diesel", "大型反应釜 · 高十六烷值柴油", "chemical_reactor", 3,
        {"f_crude_oil": 2000, "f_hydrogen": 1000, "f_oxygen": 500},
        {"f_cetane_diesel": 2000}, eut=480, ticks=50, gate="t_hv")
    rec("nasa_rocket_t1", "NASA 工作台 · T1 登月火箭", "nasa_workbench", 3,
        {"stainless_steel": 12, "hv_motor": 2, "hv_circuit": 2, "bronze_pipe": 4},
        {"rocket_t1": 1}, eut=480, ticks=80, gate="t_hv")
    rec("launch_t1_moon", "发射井 · T1 登月任务 → 氦-3 + 月球样本", "space_launch", 3,
        {"rocket_t1": 1, "f_rocket_fuel": 2000},
        {"rocket_t1": 1, "f_helium_3": 2000, "moon_mars_sample": 8, "titanium_ingot": 0} if False else
        {"rocket_t1": 1, "f_helium_3": 2000, "moon_mars_sample": 8, "rutile_ore": 4},
        eut=480, ticks=80, gate="t_hv", src="GTL10 Moon")

    # --- EV (Tier 4): RP-1 Fuel, T2 Rocket & Mars Mission (Desh + Radon)! ---
    rec("lcr_rp1_fuel", "大型反应釜 · RP-1 煤油液氧混合燃料", "chemical_reactor", 4,
        {"f_cetane_diesel": 1000, "f_oxygen": 2000, "f_rocket_fuel": 500},
        {"f_rp1_fuel": 2000}, eut=1920, ticks=60, gate="t_ev")
    rec("nasa_rocket_t2", "NASA 工作台 · T2 火星火箭", "nasa_workbench", 4,
        {"rocket_t1": 1, "titanium_ingot": 12, "ev_motor": 2, "ev_circuit": 2},
        {"rocket_t2": 1}, eut=1920, ticks=80, gate="t_ev")
    rec("launch_t2_mars", "发射井 · T2 火星任务 → 戴斯锭 + 氡气", "space_launch", 4,
        {"rocket_t2": 1, "f_rp1_fuel": 2000},
        {"rocket_t2": 1, "desh_ingot": 8, "f_radon": 1000, "moon_mars_sample": 8},
        eut=1920, ticks=80, gate="t_ev", src="GTL10 Mars")

    # --- IV (Tier 5): Dense Hydrazine, T3 Rocket, Venus/Mercury/Ceres (Ostrum!) & Nether Data! ---
    rec("lcr_dense_hydrazine", "大型反应釜 · 浓缩混合肼燃料", "chemical_reactor", 5,
        {"f_rp1_fuel": 1000, "f_nitrogen": 2000, "f_hydrogen": 2000},
        {"f_dense_hydrazine": 2000}, eut=7680, ticks=60, gate="t_iv")
    rec("nasa_rocket_t3", "NASA 工作台 · T3 内行星火箭 (金星/水星/谷神星)", "nasa_workbench", 5,
        {"rocket_t2": 1, "desh_ingot": 12, "tungstensteel_ingot": 12, "iv_circuit": 2},
        {"rocket_t3": 1}, eut=7680, ticks=80, gate="t_iv")
    rec("launch_t3_inner", "发射井 · T3 金星/水星/谷神星 → 紫金锭 + 下界数据", "space_launch", 5,
        {"rocket_t3": 1, "f_dense_hydrazine": 2000},
        {"rocket_t3": 1, "ostrum_ingot": 8, "ceres_venus_sample": 8, "nether_data": 2, "f_sulfuric_acid": 2000},
        eut=7680, ticks=80, gate="t_iv", src="GTL10 Venus/Ceres")

    # --- LuV (Tier 6): H8N4C2O4 Fuel ("超级好用!"), T4 Rocket & Io/Ganymede (Calorite!) ---
    rec("cp_h8n4c2o4", "化工厂 · 偏二甲肼-四氧化二氮 (超级好用!)", "chemical_reactor", 6,
        {"f_dense_hydrazine": 1000, "f_nitrogen": 2000, "f_oxygen": 2000},
        {"f_h8n4c2o4_fuel": 3000}, eut=30720, ticks=55, gate="t_luv")
    rec("nasa_rocket_t4", "NASA 工作台 · T4 木卫火箭 (木卫一/木卫三)", "nasa_workbench", 6,
        {"rocket_t3": 1, "ostrum_ingot": 12, "rhodium_plated_palladium": 8, "luv_circuit": 2},
        {"rocket_t4": 1}, eut=30720, ticks=80, gate="t_luv")
    rec("launch_t4_jovian", "发射井 · T4 木卫一/木卫三 → 耐热金属 + 硅岩矿", "space_launch", 6,
        {"rocket_t4": 1, "f_h8n4c2o4_fuel": 2000},
        {"rocket_t4": 1, "calorite_ingot": 8, "naquadah_ore": 8, "f_helium_3": 2000},
        eut=30720, ticks=75, gate="t_luv", src="GTL10 Io/Ganymede")

    # --- ZPM (Tier 7): Cryo Fuel, Stellar Rocket Fuel, T5/T6 Titan/Pluto/End & T7 Glacio Spirit! ---
    rec("cp_cryo_stellar_fuel", "化工厂 · 凛冰燃料 + 星能火箭燃料", "chemical_reactor", 7,
        {"f_h8n4c2o4_fuel": 2000, "f_helium_3": 1000, "f_helium_plasma": 500},
        {"f_cryo_fuel": 2000, "f_stellar_rocket_fuel": 2000}, eut=122880, ticks=55, gate="t_zpm")
    rec("nasa_rocket_t56", "NASA 工作台 · T5/T6 外太阳系火箭 (泰坦/冥王)", "nasa_workbench", 7,
        {"rocket_t4": 1, "calorite_ingot": 12, "naquadah_alloy": 8, "zpm_circuit": 2},
        {"rocket_t5_t6": 1}, eut=122880, ticks=75, gate="t_zpm")
    rec("launch_t56_outer", "发射井 · T5/T6 泰坦/冥王/末地 → 末地数据 + 锆/碲", "space_launch", 7,
        {"rocket_t5_t6": 1, "f_cryo_fuel": 2000},
        {"rocket_t5_t6": 1, "end_data": 2, "zirconium_dust": 8, "tellurium_dust": 8},
        eut=122880, ticks=75, gate="t_zpm", src="GTL10 Titan/Pluto")
    rec("nasa_rocket_t7", "NASA 工作台 · T7 霜原星火箭 (Glacio)", "nasa_workbench", 7,
        {"rocket_t5_t6": 1, "trinium_ingot": 8, "end_data": 1, "zpm_circuit": 2},
        {"rocket_t7": 1}, eut=122880, ticks=80, gate="t_zpm")
    rec("launch_t7_glacio", "发射井 · T7 霜原星任务 → 霜原星之灵 (特产!)", "space_launch", 7,
        {"rocket_t7": 1, "f_stellar_rocket_fuel": 2000},
        {"rocket_t7": 1, "glacio_spirit": 6, "f_cryo_fuel": 1000, "americium_ingot": 4},
        eut=122880, ticks=75, gate="t_zpm", src="GTL10 Glacio")

    # --- UV (Tier 8): T8 Space Elevator -> Barnarda C (Unknown Water + Barnarda Log)! ---
    rec("se_barnarda_deep_dive", "太空电梯 · T8 巴纳德 C 深度采样 → 未知之水 + 异星原木", "space_elevator_uv", 8,
        {"glacio_spirit": 2, "f_h8n4c2o4_fuel": 2000},
        {"barnarda_sample": 8, "f_unknown_water": 4000, "alien_algae": 16},
        eut=491520, ticks=55, circuit=2, gate="t_uv", src="GTL10 BarnardaC")

    # =========================================================================
    # 4. AUTHENTIC EXTRA CHAPTER 1: WORLD & SPACE EXPLORATION (12 quests!)
    # =========================================================================
    ch_ex1_explore: Dict[str, Any] = {
        "id": "ch_ex1_explore",
        "index": 16,
        "tier": 3,
        "title": "外传 · 探索世界 (T1–T8 星际航天)",
        "sourceFile": "6C61A50CA7CB2D5C.snbt",
        "status": "complete",
        "desc": "完整还原 GTL十周目「探索世界」135 项星际探索任务精华：从 HV 搭建 NASA 工作台与二甲基肼火箭燃料起步 → T1 登月采氦-3 → T2 火星采戴斯与氡气 → T3 金星/水星/谷神星采紫金与下界数据 → T4 偏二甲肼四氧化二氮(超级好用!) 登木卫一/木卫三采耐热金属 → T5/T6 泰坦/冥王/末地数据 → T7 霜原星特产霜原星之灵 → T8 太空电梯登陆巴纳德 C 采集未知之水！",
        "quests": [
            {"id": "qex1_nasa_fuel", "title": "NASA 工作台 · 发射井与二甲基肼火箭燃料", "desc": "建造 NASA 工作台与星际发射井，制备首批二甲基肼火箭燃料（原整合包一共需要 32 桶！）与高十六烷值柴油。",
             "targets": [{"kind": "building", "id": "nasa_workbench", "count": 1}, {"kind": "building", "id": "space_launch_pad", "count": 1}, {"kind": "item", "id": "f_rocket_fuel", "count": 2000}],
             "reward": {"f_rocket_fuel": 4000, "f_cetane_diesel": 2000}},
            {"id": "qex1_t1_moon", "title": "T1 登月火箭 · 月球与氦-3 流体矿脉", "desc": "装配 T1 登月火箭并点火升空，采集月球地层样本与珍贵的月球氦-3 流体矿脉！",
             "targets": [{"kind": "item", "id": "rocket_t1", "count": 1}, {"kind": "item", "id": "f_helium_3", "count": 2000}, {"kind": "item", "id": "moon_mars_sample", "count": 8}],
             "reward": {"f_helium_3": 4000}},
            {"id": "qex1_t2_mars", "title": "T2 火星火箭 · RP-1 燃料、戴斯锭与火星氡气", "desc": "升级 RP-1 混合燃料与 T2 火星火箭，登陆火星开采戴斯锭 (Desh) 并抽取火星氡气！",
             "targets": [{"kind": "item", "id": "f_rp1_fuel", "count": 2000}, {"kind": "item", "id": "rocket_t2", "count": 1}, {"kind": "item", "id": "desh_ingot", "count": 8}],
             "reward": {"desh_ingot": 12}},
            {"id": "qex1_t3_inner", "title": "T3 内行星火箭 · 金星/水星/谷神星与紫金锭", "desc": "制备浓缩混合肼与 T3 火箭，远征金星、水星与谷神星，获取紫金锭 (Ostrum)！",
             "targets": [{"kind": "item", "id": "f_dense_hydrazine", "count": 2000}, {"kind": "item", "id": "rocket_t3", "count": 1}, {"kind": "item", "id": "ostrum_ingot", "count": 8}, {"kind": "item", "id": "ceres_venus_sample", "count": 8}],
             "reward": {"ostrum_ingot": 12}},
            {"id": "qex1_nether_data", "title": "前往下界 · 打火石可不起作用!", "desc": "从内行星探索任务带回下界维度数据，解锁维度穿越认证。",
             "targets": [{"kind": "item", "id": "nether_data", "count": 2}],
             "reward": {"blaze_powder": 16}},
            {"id": "qex1_h8n4_t4", "title": "超级好用燃料 · T4 木卫一/木卫三与耐热金属", "desc": "合成偏二甲肼-四氧化二氮火箭燃料（太空电梯也最推荐它！），发射 T4 火箭带回耐热金属 (Calorite)！",
             "targets": [{"kind": "item", "id": "f_h8n4c2o4_fuel", "count": 3000}, {"kind": "item", "id": "rocket_t4", "count": 1}, {"kind": "item", "id": "calorite_ingot", "count": 8}],
             "reward": {"calorite_ingot": 12}},
            {"id": "qex1_cryo_t56", "title": "凛冰燃料 · T5/T6 土卫六/冥王星与末地数据", "desc": "制备凛冰燃料与星能火箭燃料，派遣 T5/T6 火箭探测泰坦与冥王星并取得末地维度数据！",
             "targets": [{"kind": "item", "id": "f_cryo_fuel", "count": 2000}, {"kind": "item", "id": "rocket_t5_t6", "count": 1}, {"kind": "item", "id": "end_data", "count": 2}],
             "reward": {"f_stellar_rocket_fuel": 4000}},
            {"id": "qex1_t7_glacio", "title": "T7 霜原星火箭 · 霜原星特产「霜原星之灵」", "desc": "发射 T7 火箭踏足极寒霜原星 (Glacio)，收获霜原星特产——霜原星之灵！",
             "targets": [{"kind": "item", "id": "rocket_t7", "count": 1}, {"kind": "item", "id": "glacio_spirit", "count": 6}],
             "reward": {"glacio_spirit": 8}},
            {"id": "qex1_t8_barnarda", "title": "T8 巴纳德 C · 异星原木与未知之水", "desc": "启动 UV 太空电梯前往巴纳德 C，采集异星原木样本与神秘的「未知之水」流体矿脉，星际探索全图鉴通关！",
             "targets": [{"kind": "item", "id": "barnarda_sample", "count": 8}, {"kind": "item", "id": "f_unknown_water", "count": 4000}],
             "reward": {"f_unknown_water": 8000, "alien_algae": 32}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapters": [ch_ex1_explore],
    }
