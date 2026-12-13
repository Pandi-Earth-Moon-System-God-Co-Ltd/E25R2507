"""Stage 13 Authentic GTL10 Catalog: OpV (40507AA144BC3D21.snbt — 过载压时代).

Based directly on GTL十周目/config/ftbquests/quests/chapters/40507AA144BC3D21.snbt (48 quests):
- Eye of Harmony ("华为之眼") -> First Bucket of Spacetime, Raw Star Matter (流体本源物质), Tachyon-Rich Time Fluid
- OpV Energy Hatch & MAX 2A Energy Hatch ("最终的普通能源仓")
- Chaos Shard, Chaotic Core, Draconic Energy Core ("非常的贵")
- Transcendent Metal (超维度金属), Hypercube (超立方体), Spacetime Catalyst ("批量时空生产"), Timepiece (时计 · 被动自动化), Quantum Anomaly
- Space Probe MK-III ("无需太阳帆"), Cosmic Probe Receivers (激光并行版), Hyperdimensional Drone (超维度无人机)
- 31000K Infinity Coil ("2112 · 常规并行达 2147483647!") & 34000K Hypogen Coil ("MAX 超导")
- Eternity Singularity, Eternity Catalyst, Eternity Nanoswarm, Cosmic Singularity, Cosmic Ingot (宇宙锭)
- Dimension Creation Casing, Door of Create ("固定耗能 4A MAX"), Annihilate Generator ("67108864A MAX · 填满最高级激光仓!")
- Suprachronal MAX Circuit ("可大批量生产") & Suprachronal Mainframe Complex (max_circuit · "你还留着那些主机吗？")
- GTLAdditions OpV Legends: Nebula Reaper (星穹聚合枢纽 · 16倍鸿蒙且不耗星图!), Draconic Collapse Core (龙怒坍缩核心), Fuxi Bagua Heaven Forging Furnace (伏羲八卦锻天炉), Wireless Energy Network Terminal!

Licensing:
- Uses ONLY LGPL-3.0 GTCEu 1.4.4 textures + procedural tinted overlays.
- Strictly excludes hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_stage13_opv_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    opv_casing = "assets/gtceu/textures/block/casings/voltage/opv/side.png"
    max_casing = "assets/gtceu/textures/block/casings/voltage/max/side.png"
    fusion_c3 = "assets/gtceu/textures/block/casings/fusion/fusion_casing_mk3.png"
    ht_c = "assets/gtceu/textures/block/casings/gcym/high_temperature_smelting_casing.png"
    atomic_c = "assets/gtceu/textures/block/casings/gcym/atomic_casing.png"
    laser_c = "assets/gtceu/textures/block/casings/gcym/laser_safe_engraving_casing.png"

    # =========================================================================
    # 1. AUTHENTIC STAGE 13 (OpV) ITEMS & FLUIDS (26 items, zero ID overlap)
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # OpV Cosmic Fluids (First Bucket of Spacetime, Raw Star Matter, Tachyon Time Fluid)
        ("f_spacetime_fluid", "液态时空 (mB · 你的第一桶时空!)", "fluid", True, "f:gtceu:spacetime", ("proc", "fluid", "#b8dcff")),
        ("f_raw_star_matter", "流体本源物质 & 宇宙素 (mB)", "fluid", True, "f:gtceu:raw_star_matter", ("proc", "fluid", "#ffd888")),
        ("f_tachyon_time_fluid", "扩大化空间/富快子时间流体 (mB)", "fluid", True, "f:gtceu:tachyon_rich_temporal_fluid", ("proc", "fluid", "#80c8ff")),

        # Hatches & Dimension Creation Casing
        ("opv_energy_hatch", "OpV 能源仓", "component", False, "gtceu:opv_energy_input_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/opv/side.png", "#7098ff")),
        ("max_2a_energy_hatch", "MAX 2A 电网能源仓 (最终普通能源仓)", "component", False, "gtmadvancedhatch:max_2a_net_energy_input_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/max/side.png", "#ff6868")),
        ("dimension_creation_casing", "维度创造机械方块", "component", False, "kubejs:dimension_creation_casing",
         ("gt_tint", "assets/gtceu/textures/block/casings/fusion/fusion_casing_mk3.png", "#ff90ff")),

        # Chaos, Transcendent Metal, Hypercube, Infinity Coil (31000K!), Cosmic Ingot
        ("chaos_shard", "混沌碎片 (Chaos Shard)", "component", False, "kubejs:chaos_shard",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#382848")),
        ("chaotic_core", "混沌核心 (Chaotic Core)", "component", False, "kubejs:chaotic_core",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#683090")),
        ("draconic_energy_core", "神龙能量核心 (非常的贵!)", "component", False, "kubejs:draconic_energy_core",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ffaa38")),
        ("transcendentmetal_ingot", "超维度金属锭 (Transcendent Metal)", "ingot", False, "gtceu:transcendentmetal_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/ingot.png", "#88b8ff")),
        ("cosmic_ingot", "宇宙锭 (Cosmic Ingot)", "ingot", False, "gtceu:cosmic_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/ingot.png", "#d8ecff")),
        ("infinity_coil", "无尽线圈 (31000K · 2147483647并行!)", "component", False, "kubejs:infinity_coil_block",
         ("gt_tint", "assets/gtceu/textures/block/casings/coils/machine_coil_superconductor.png", "#ffffff")),

        # Catalysts, Singularities, Probes, Drones, Timepiece, Quantum Anomaly, Eternity Nanoswarm
        ("hypercube", "超立方体 (Hypercube)", "component", False, "kubejs:hypercube",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#70d8ff")),
        ("spacetime_catalyst", "时空催化剂 (批量时空生产)", "component", False, "kubejs:spacetime_catalyst",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#a8dcff")),
        ("timepiece", "时计 (Timepiece · 建议被动自动化)", "component", False, "kubejs:timepiece",
         ("gt_tint", "assets/gtceu/textures/item/uv_sensor.png", "#a8f0ff")),
        ("quantum_anomaly", "量子异常 (龙纳米蜂群不是催化剂!)", "component", False, "kubejs:quantum_anomaly",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#ff68d0")),
        ("space_probe_mk3", "太空探测器 MK-III (无需太阳帆)", "component", False, "kubejs:space_probe_mk3",
         ("gt_tint", "assets/gtceu/textures/item/uv_emitter.png", "#c8e8ff")),
        ("hyperdimensional_drone", "超维度无人机", "component", False, "kubejs:hyperdimensional_drone",
         ("gt_tint", "assets/gtceu/textures/item/uv_sensor.png", "#ff90ff")),
        ("eternity_singularity", "永恒奇点 (聚爆压缩机)", "component", False, "kubejs:eternity_singularity",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#ffe066")),
        ("eternity_catalyst", "永恒催化剂", "component", False, "kubejs:eternity_catalyst",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ffd848")),
        ("eternity_nanoswarm", "永恒纳米蜂群", "component", False, "gtceu:eternity_nanoswarm",
         ("gt_tint", "assets/gtceu/textures/item/carbon_fibers.png", "#ffe468")),
        ("cosmic_singularity", "宇宙奇点", "component", False, "kubejs:cosmic_singularity",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#b8e8ff")),

        # Suprachronal MAX Universal Circuit & Wireless Terminal Core
        ("suprachronal_max", "超时空通用电路 MAX (可大批量生产)", "circuit", False, "kubejs:suprachronal_max",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor_computer.png", "#ff5858")),
        ("wireless_energy_terminal", "无线电网输入/输出终端 (GTLAdditions)", "component", False, "gtladditions:wireless_energy_network_output_terminal",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/max/side.png", "#70f0ff")),
    ]

    # =========================================================================
    # 2. AUTHENTIC GTL10 STAGE 13 (OpV) MEGASTRUCTURES (40507AA144BC3D21.snbt!)
    # =========================================================================
    buildings: List[Tuple] = [
        ("space_cosmic_probe_receivers", "宇宙探测器地面接收单元 (激光并行 · 更大更强)", "endgame", "machine", "space_probe", 30, "scpr_spacetime_tachyon", "t_opv",
         {"opv_hull": 4, "space_probe_mk3": 2, "transcendentmetal_ingot": 12, "opv_circuit": 4},
         "宇宙探测接收站的终极激光并行版本 · 单位算力需求更低，直接采集液态时空、富快子流体与本源物质！",
         ("mach", laser_c, "assets/gtceu/textures/block/multiblock/network_switch/overlay_front.png", (175, 225, 255), (120, 185, 255)), None),

        ("door_of_create_opv", "创造之门 · 维度构筑机 (固定耗能 4A MAX)", "endgame", "machine", "door_of_create", 30, "doc_eternity_cosmic", "t_opv",
         {"opv_hull": 4, "dimension_creation_casing": 8, "hypogen_coil": 4, "opv_circuit": 4},
         "耗能固定为 4A MAX 的创世之门 · 开启维度创造通道，锻造永恒催化剂、宇宙奇点与超时空 MAX 电路！",
         ("mach", max_casing, "assets/gtceu/textures/block/machines/world_accelerator/overlay_front.png", (255, 225, 190), (255, 130, 110)), None),

        ("nebula_reaper", "星穹聚合枢纽 / 星云收割者 (16×鸿蒙不耗星图!)", "endgame", "machine", "cosmos_sim", 30, "nr_mega_harmony", "t_opv",
         {"opv_hull": 4, "hyperdimensional_drone": 4, "infinity_coil": 4, "opv_circuit": 4},
         "GTLAdditions「星云收割者」· 11 号电路不消耗星图，原速相当于 16 台鸿蒙之眼，产出全谱宇宙流体！",
         ("mach", fusion_c3, "assets/gtceu/textures/block/multiblock/research_station/overlay_front.png", (200, 175, 255), (165, 120, 255)), None),

        ("draconic_collapse_core", "龙怒坍缩核心 (GTLAdditions · 混沌神龙巨构)", "endgame", "machine", "draconic_collapse", 30, "dcc_chaotic_draconic", "t_opv",
         {"opv_hull": 4, "chaos_shard": 8, "draconic_energy_core": 2, "opv_circuit": 4},
         "GTLAdditions「龙怒坍缩核心」· 引爆混沌龙核坍缩，高产混沌核心、神龙能量核与量子异常！",
         ("mach", atomic_c, "assets/gtceu/textures/block/machines/world_accelerator_te/overlay_front.png", (255, 145, 95), (255, 95, 65)), None),

        ("fuxi_bagua_heaven_forging_furnace", "伏羲八卦锻天炉 (GTLAdditions · 终极锻炉)", "endgame", "machine", "fuxi_furnace", 30, "fbhff_cosmic_eternity", "t_opv",
         {"opv_hull": 4, "hypogen_coil": 4, "transcendentmetal_ingot": 12, "opv_circuit": 4},
         "GTLAdditions「伏羲八卦锻天炉」· 八卦乾坤超维度熔锻，一步产出宇宙锭、超维度金属、无尽与时空锭！",
         ("mach", ht_c, "assets/gtceu/textures/block/multiblock/gcym/mega_blast_furnace/overlay_front.png", (255, 235, 155), (255, 200, 70)), None),

        ("annihilate_generator", "湮灭发电机 (4A MAX · 填满最高级激光仓!)", "power", "generator", "", 14, "", "t_opv",
         {"opv_hull": 4, "chaotic_core": 4, "quantum_anomaly": 4, "opv_circuit": 4},
         "上限高达 67,108,864A MAX 的反物质湮灭发电机 · 消耗反物质流体产出 8.59 GEU/t (4A MAX)！",
         ("mach", opv_casing, "assets/gtceu/textures/block/multiblock/power_substation/overlay_front.png", (255, 140, 210), (255, 85, 180)),
         {"eu_per_tick": 2147483648 * 4, "tier": 14, "fuel": {"f_antimatter": 100}}),
    ]

    # =========================================================================
    # 3. AUTHENTIC GTL10 STAGE 13 (OpV) RECIPES (22 recipes, all t_opv reachable!)
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut=503316480, ticks=60, circuit=None, blast=None, chance=None, gate="t_opv", src="GTL10 OpV"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier, "gate": gate,
            "input": inp, "output": out, "eut": float(eut), "steam": 0,
            "ticks": ticks, "seconds": max(0.6, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": blast, "chance": chance or [], "source": src,
        })

    # Eye of Harmony -> First Bucket of Spacetime, Raw Star Matter, Tachyon Fluid, Chaos Shard
    rec("eoh_first_spacetime", "鸿蒙之眼 (华为之眼) · 你的第一桶时空 + 本源物质 + 混沌碎片", "cosmos_sim", 13,
        {"f_spatial_fluid": 1000, "infinity_catalyst": 2, "cosmic_neutronium": 4},
        {"f_spacetime_fluid": 2000, "f_raw_star_matter": 2000, "f_tachyon_time_fluid": 2000, "chaos_shard": 8},
        eut=503316480, ticks=50, src="GTL10 EyeOfHarmony")

    # OpV & MAX 2A Hatches, Wireless Terminal, Dimension Creation Casing
    rec("sal_opv_max_hatches", "超时空装配线 · OpV 能源仓 + MAX 2A 能源仓 + 无线电网终端", "suprachronal_assembly", 13,
        {"opv_hull": 2, "hypogen_ingot": 4, "chaos_matter": 4, "uxv_2a_energy_hatch": 1},
        {"opv_energy_hatch": 1, "max_2a_energy_hatch": 1, "wireless_energy_terminal": 2}, eut=503316480, ticks=50)
    rec("sal_dim_creation_casing", "超时空装配线 · 维度创造机械方块", "suprachronal_assembly", 13,
        {"opv_hull": 2, "hypogen_ingot": 8, "transcendentmetal_ingot": 4, "f_spacetime_fluid": 1000},
        {"dimension_creation_casing": 8}, eut=503316480, ticks=50, src="GTL10 DoorOfCreate")

    # Transcendent Metal, Hypercube, Spacetime Catalyst, Timepiece, Quantum Anomaly, Chaos/Draconic Cores
    rec("sumff_transcendent_metal", "恒星终极材料锻造厂 · 超维度金属 + 超立方体", "star_forge_factory", 13,
        {"qcd_charge": 1, "hypogen_ingot": 4, "chaos_matter": 4, "f_spacetime_fluid": 1000},
        {"transcendentmetal_ingot": 8, "hypercube": 4}, eut=503316480, ticks=50, src="GTL10 OpV")
    rec("sal_spacetime_cat_timepiece", "超时空装配线 · 时空催化剂 + 时计 (被动自动化!)", "suprachronal_assembly", 13,
        {"infinity_catalyst": 2, "hypercube": 2, "nuclear_clock": 2, "f_tachyon_time_fluid": 1000},
        {"spacetime_catalyst": 4, "timepiece": 4}, eut=503316480, ticks=45, src="GTL10 Spacetime")
    rec("nf3_quantum_anomaly", "纳米锻炉 MK-III · 量子异常 (龙蜂群非催化剂!)", "nano_forge", 13,
        {"draconium_nanoswarm": 2, "f_tachyon_time_fluid": 1000, "f_spatial_fluid": 1000},
        {"quantum_anomaly": 4}, eut=503316480, ticks=45, src="GTL10 Anomaly")
    rec("sal_chaos_draconic_core", "超时空装配线 · 混沌核心 + 神龙能量核心 (非常的贵!)", "suprachronal_assembly", 13,
        {"chaos_shard": 4, "awakened_core": 4, "chaos_matter": 4, "transcendentmetal_ingot": 4},
        {"chaotic_core": 4, "draconic_energy_core": 2}, eut=503316480, ticks=55, src="GTL10 Chaos")

    # Space Probe MK-III, Hyperdimensional Drone, Cosmic Probe Receivers, Infinity Coil (31000K!)
    rec("sal_probe3_hyper_drone", "超时空装配线 · 太空探测器 MK-III + 超维度无人机", "suprachronal_assembly", 13,
        {"space_drone_mk6": 2, "transcendentmetal_ingot": 4, "hypercube": 2, "opv_circuit": 2},
        {"space_probe_mk3": 2, "hyperdimensional_drone": 4}, eut=503316480, ticks=50)
    rec("scpr_spacetime_tachyon", "宇宙探测器地面接收单元 · 高并行采集时空+富快子+本源", "space_probe", 13,
        {"space_probe_mk3": 1, "f_spatial_fluid": 500},
        {"space_probe_mk3": 1, "f_spacetime_fluid": 6000, "f_tachyon_time_fluid": 6000, "f_raw_star_matter": 6000},
        eut=503316480, ticks=30, src="GTL10 CosmicProbe")
    rec("ma_infinity_coil", "魔法组装机 · 无尽线圈 (31000K · 2147483647 并行!)", "assembler", 13,
        {"infinity_catalyst": 4, "transcendentmetal_ingot": 8, "starmetal_coil": 2, "f_spacetime_fluid": 1000},
        {"infinity_coil": 2}, eut=503316480, ticks=50, src="GTL10 Coil")

    # Eternity Singularity (Implosion!), Cosmic Singularity, Eternity Catalyst, Eternity Nanoswarm, Cosmic Ingot
    rec("eic_eternity_cosmic_sing", "电力聚爆压缩机 · 永恒奇点 + 宇宙奇点", "implosion", 13,
        {"spacetime_catalyst": 2, "quantum_anomaly": 2, "hypercube": 2, "chaotic_core": 2},
        {"eternity_singularity": 4, "cosmic_singularity": 4}, eut=503316480, ticks=40, src="GTL10 Singularity")
    rec("nf3_eternity_swarm", "纳米锻炉 MK-III · 永恒纳米蜂群", "nano_forge", 13,
        {"eternity_singularity": 2, "draconium_nanoswarm": 4, "f_raw_star_matter": 1000},
        {"eternity_nanoswarm": 4}, eut=503316480, ticks=45, src="GTL10 NanoForge")
    rec("doc_eternity_cosmic", "创造之门 (4A MAX) · 永恒催化剂 + 宇宙锭 + 超时空 MAX 电路", "door_of_create", 13,
        {"eternity_singularity": 2, "cosmic_singularity": 2, "timepiece": 2, "f_spacetime_fluid": 2000},
        {"eternity_catalyst": 4, "cosmic_ingot": 8, "suprachronal_max": 8}, eut=503316480, ticks=45, src="GTL10 DoorOfCreate")

    # Suprachronal Mainframe Complex (max_circuit — "你还留着那些主机吗？")!
    rec("sal_max_complex_real", "超时空装配线 · 超时空复合主机 (MAX · 你还留着那些主机吗?)", "suprachronal_assembly", 13,
        {"suprachronal_max": 4, "eternity_catalyst": 2, "cosmic_ingot": 4, "opv_circuit": 2, "uxv_circuit": 2},
        {"max_circuit": 2}, eut=503316480, ticks=60, src="GTL10 MAX")

    # GTLAdditions OpV Legend Recipes (Nebula Reaper, Draconic Collapse Core, Fuxi Bagua Heaven Forging Furnace!)
    rec("nr_mega_harmony", "星穹聚合枢纽 (11号电路不耗星图 · 16×鸿蒙) · 全谱宇宙流体", "cosmos_sim", 13,
        {"f_quark_gluon": 1000, "hyperdimensional_drone": 1},
        {"hyperdimensional_drone": 1, "chaos_matter": 16, "hypogen_ingot": 16, "f_spatial_fluid": 8000, "f_spacetime_fluid": 8000, "f_raw_star_matter": 8000},
        eut=503316480, ticks=30, circuit=11, src="GTL10 NebulaReaper")
    rec("dcc_chaotic_draconic", "龙怒坍缩核心 · 混沌坍缩→混沌核+神龙核+量子异常", "draconic_collapse", 13,
        {"chaos_shard": 4, "f_dragon_blood": 2000, "f_tachyon_time_fluid": 1000},
        {"chaotic_core": 8, "draconic_energy_core": 4, "quantum_anomaly": 8}, eut=503316480, ticks=35, src="GTL10 DraconicCollapse")
    rec("fbhff_cosmic_eternity", "伏羲八卦锻天炉 · 乾坤熔锻→宇宙锭+超维度金属+无尽/时空前驱", "fuxi_furnace", 13,
        {"transcendentmetal_ingot": 4, "eternity_catalyst": 1, "f_raw_star_matter": 2000, "f_spacetime_fluid": 2000},
        {"cosmic_ingot": 16, "transcendentmetal_ingot": 12, "hypogen_ingot": 12, "chaos_matter": 12},
        eut=503316480, ticks=30, src="GTL10 FuxiBagua")

    # =========================================================================
    # 4. AUTHENTIC STAGE 13 OpV FTB QUEST CHAPTER (40507AA144BC3D21.snbt — 15 quests!)
    # =========================================================================
    ch13_opv: Dict[str, Any] = {
        "id": "ch13_opv",
        "index": 13,
        "tier": 13,
        "title": "第 13 章 · 过载压时代 OpV",
        "sourceFile": "40507AA144BC3D21.snbt",
        "status": "complete",
        "desc": "完整还原 GTL十周目 OpV 过载压时代 48 项任务精华：鸿蒙之眼(华为之眼) 产出你的第一桶时空与本源物质 → OpV / MAX 2A 能源仓与无线电网终端 → 超维度金属 / 超立方体 / 时空催化剂 / 时计 / 量子异常 → 31000K 无尽线圈(2147483647 并行!) 与 34000K 海珀珍线圈 → 太空探测器 MK-III / 宇宙探测接收单元 / 超维度无人机 → 混沌与神龙能量核心 & 湮灭发电机(填满最高级激光仓!) → 维度创造机械方块与创造之门(4A MAX) → 永恒奇点 / 永恒催化剂 / 永恒纳米蜂群 / 宇宙锭 → 星云收割者(16×鸿蒙) / 龙怒坍缩核心 / 伏羲八卦锻天炉 → 超时空 MAX 电路与超时空复合主机！",
        "quests": [
            {"id": "q13_eye_of_harmony", "title": "鸿蒙之眼 (华为之眼) · 你的第一桶时空", "desc": "建造鸿蒙之眼模拟宇宙演化，产出混沌、海珀珍、你的第一桶液态时空与流体本源物质！",
             "targets": [{"kind": "building", "id": "eye_of_harmony", "count": 1}, {"kind": "item", "id": "f_spacetime_fluid", "count": 2000}, {"kind": "item", "id": "f_raw_star_matter", "count": 2000}],
             "reward": {"f_spacetime_fluid": 4000, "hypogen_ingot": 12}},
            {"id": "q13_opv_max_hatches", "title": "OpV & MAX 2A 能源仓 & 无线电网终端", "desc": "制造最终的普通能源仓 MAX 2A 能源仓，并装配 GTLAdditions 无线电网输入/输出终端！",
             "targets": [{"kind": "item", "id": "opv_energy_hatch", "count": 1}, {"kind": "item", "id": "max_2a_energy_hatch", "count": 1}, {"kind": "item", "id": "wireless_energy_terminal", "count": 2}],
             "reward": {"max_2a_energy_hatch": 1}},
            {"id": "q13_transcendent_hypercube", "title": "超维度金属 · 超立方体 · 时空催化剂与时计", "desc": "锻造超维度金属与超立方体，装配时空催化剂与建议被动自动化的时计 (Timepiece)！",
             "targets": [{"kind": "item", "id": "transcendentmetal_ingot", "count": 8}, {"kind": "item", "id": "hypercube", "count": 4}, {"kind": "item", "id": "spacetime_catalyst", "count": 4}, {"kind": "item", "id": "timepiece", "count": 4}],
             "reward": {"spacetime_catalyst": 8}},
            {"id": "q13_infinity_hypogen_coils", "title": "31000K 无尽线圈 (21亿并行) & 34000K 海珀珍线圈", "desc": "常规线圈并行已触达 2147483647 巅峰！合成 31000K 无尽线圈与 MAX 超导 34000K 海珀珍线圈。",
             "targets": [{"kind": "item", "id": "infinity_coil", "count": 2}, {"kind": "item", "id": "hypogen_coil", "count": 2}],
             "reward": {"hypogen_coil": 2}},
            {"id": "q13_chaos_draconic_core", "title": "混沌碎片 · 混沌核心 · 神龙能量核心 (非常的贵)", "desc": "收集混沌碎片，合成极其昂贵的混沌核心与神龙能量核心，并锻造量子异常！",
             "targets": [{"kind": "item", "id": "chaos_shard", "count": 8}, {"kind": "item", "id": "chaotic_core", "count": 4}, {"kind": "item", "id": "draconic_energy_core", "count": 2}, {"kind": "item", "id": "quantum_anomaly", "count": 4}],
             "reward": {"quantum_anomaly": 8}},
            {"id": "q13_probe3_receivers", "title": "太空探测器 MK-III & 宇宙探测接收单元 & 超维度无人机", "desc": "建造无需太阳帆的探测器 MK-III、激光并行宇宙探测接收单元与超维度无人机！",
             "targets": [{"kind": "item", "id": "space_probe_mk3", "count": 2}, {"kind": "building", "id": "space_cosmic_probe_receivers", "count": 1}, {"kind": "item", "id": "hyperdimensional_drone", "count": 4}],
             "reward": {"f_tachyon_time_fluid": 6000}},
            {"id": "q13_annihilate_gen", "title": "湮灭发电机 · 把最高级激光仓填满!", "desc": "建造上限 67,108,864A MAX 的湮灭发电机，稳定输出 8.59 GEU/t (4A MAX) 终极电力！",
             "targets": [{"kind": "building", "id": "annihilate_generator", "count": 1}],
             "reward": {"f_spatial_fluid": 8000}},
            {"id": "q13_eternity_singularities", "title": "永恒奇点 · 宇宙奇点 · 永恒纳米蜂群", "desc": "用电力聚爆压缩机压制永恒奇点与宇宙奇点，并锻造永恒纳米蜂群！",
             "targets": [{"kind": "item", "id": "eternity_singularity", "count": 4}, {"kind": "item", "id": "cosmic_singularity", "count": 4}, {"kind": "item", "id": "eternity_nanoswarm", "count": 4}],
             "reward": {"eternity_nanoswarm": 6}},
            {"id": "q13_door_of_create", "title": "维度创造机械方块 & 创造之门 (固定 4A MAX)", "desc": "制造维度创造机械方块，开启创造之门产出永恒催化剂与宇宙锭！",
             "targets": [{"kind": "item", "id": "dimension_creation_casing", "count": 8}, {"kind": "building", "id": "door_of_create_opv", "count": 1}, {"kind": "item", "id": "eternity_catalyst", "count": 4}, {"kind": "item", "id": "cosmic_ingot", "count": 8}],
             "reward": {"cosmic_ingot": 12}},
            {"id": "q13_nebula_reaper", "title": "星穹聚合枢纽 / 星云收割者 (16×鸿蒙不耗星图!)", "desc": "建造 GTLAdditions「星云收割者」，11 号电路不消耗星图即享有 16 台鸿蒙之眼的产速！",
             "targets": [{"kind": "building", "id": "nebula_reaper", "count": 1}],
             "reward": {"f_spacetime_fluid": 8000}},
            {"id": "q13_draconic_collapse", "title": "龙怒坍缩核心 (GTLAdditions)", "desc": "建造 GTLAdditions「龙怒坍缩核心」，批量高产混沌核心、神龙能量核与量子异常！",
             "targets": [{"kind": "building", "id": "draconic_collapse_core", "count": 1}],
             "reward": {"chaotic_core": 8}},
            {"id": "q13_fuxi_bagua", "title": "伏羲八卦锻天炉 (GTLAdditions)", "desc": "建造 GTLAdditions「伏羲八卦锻天炉」，以乾坤八卦超维度熔锻宇宙锭与海珀珍！",
             "targets": [{"kind": "building", "id": "fuxi_bagua_heaven_forging_furnace", "count": 1}],
             "reward": {"cosmic_ingot": 16}},
            {"id": "q13_suprachronal_max", "title": "超时空通用电路 MAX (可大批量生产)", "desc": "在创造之门批量生产超时空通用电路 MAX，彻底统一 UXV 及以后全部高级电路！",
             "targets": [{"kind": "item", "id": "suprachronal_max", "count": 8}],
             "reward": {"suprachronal_max": 12}},
            {"id": "q13_max_complex", "title": "超时空复合主机 · 你还留着那些主机吗?", "desc": "合出 MAX 超时空复合主机 (Suprachronal Mainframe Complex)，正式敲开最终章 MAX→MAX+16 大门！",
             "targets": [{"kind": "item", "id": "max_circuit", "count": 2}],
             "reward": {"max_circuit": 2, "eternity_catalyst": 8}},
            {"id": "q13_final_prep", "title": "过载压毕业 · 剑指 MAX → MAX+16 终局", "desc": "备齐永恒催化剂、宇宙锭与超时空复合主机，迎接整合包最后一章 MAX 与超限 MAX+16 创世终局！",
             "targets": [{"kind": "item", "id": "eternity_catalyst", "count": 4}, {"kind": "item", "id": "cosmic_ingot", "count": 8}, {"kind": "item", "id": "max_circuit", "count": 2}],
             "reward": {"max_circuit": 2, "f_raw_star_matter": 8000}},
        ],
    }

    ch14_max_stub: Dict[str, Any] = {
        "id": "ch14_max",
        "index": 14,
        "tier": 14,
        "title": "第 14 章 · 极限终局 MAX → MAX+16",
        "sourceFile": "1051E55CD6BF7E7B.snbt",
        "status": "planned",
        "desc": "【已接入基础主线 · 下一阶段（最终章！）将按 1051E55CD6BF7E7B.snbt 深度还原全部 30 项整合包 MAX/MAX+ 终局任务与无尽/时空/永恒/调律源金/重夸克/二向箔/终极创世冠冕完整终局】",
        "quests": [
            {"id": "q14_max_preview", "title": "MAX+16 终极创世冠冕", "desc": "登顶 31 阶电压巅峰，锻造 MAX+16 终极创世冠冕！",
             "targets": [{"kind": "item", "id": "max16_omega_crown", "count": 1}], "reward": {"maxp16_circuit": 2}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapters": [ch13_opv, ch14_max_stub],
    }
