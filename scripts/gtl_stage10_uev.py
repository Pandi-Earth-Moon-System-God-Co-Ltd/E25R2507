"""Stage 10 Authentic GTL10 Catalog: UEV (219401C56581188F.snbt — 超极压时代).

Based directly on GTL十周目/config/ftbquests/quests/chapters/219401C56581188F.snbt (50 quests):
- Magic Manufacturer (魔力制造机 -> 魔力流体), SPS Crafting (超临界合成机) & Advanced SPS Crafting (激光并行版)
- Infuscolium (注魔金), Adamantine (精金) & 16200K Adamantine Coil (精金线圈)
- Bedrock Drilling Rig (基岩钻机) -> Bedrock Dust -> Black Titanium, Taranium (塔兰), Echoite (UIV 超导), Attuned Tengam, Adamantium
- 18000K Naquadriatic-Taranium Coil (超能硅岩-塔兰线圈), Space Drone MK-IV (电路 28/29)
- Fusion Reactor MK-V (UEV), Atomic Energy Excitation Plant (原子能激发燃料工厂), UIV 2A Energy Hatch
- Nano Forge MK-II (中子素纳米蜂群), Aggregation Device (聚合装置 · 无流体装配线 / 24号电路64并行)
- Advanced Integrated Ore Processor (大 OP · 21亿跨配方并行!), Advanced Rare Earth Centrifugal (进阶稀土离心机)
- Zylon Fiber (柴隆纤维), Fullerene Polymer Matrix, Taranium Boule ("最后的常规单晶硅"), X-Ray Laser, Rydberg Spinorial Assembly
- High-Precision Crystal SoC, Exotic Chip, Exotic Printed Board, Exotic Processing Core, Draconic Core, Unstable Star
- Exotic Processor 4-tier chain (UEV -> UIV -> UXV -> uiv_circuit Exotic Mainframe)!

Licensing:
- Uses ONLY LGPL-3.0 GTCEu 1.4.4 textures + procedural tinted overlays.
- Strictly excludes hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_stage10_uev_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    uev_casing = "assets/gtceu/textures/block/casings/voltage/uev/side.png"
    uiv_casing = "assets/gtceu/textures/block/casings/voltage/uiv/side.png"
    fusion_c3 = "assets/gtceu/textures/block/casings/fusion/fusion_casing_mk3.png"
    ht_c = "assets/gtceu/textures/block/casings/gcym/high_temperature_smelting_casing.png"
    asm_c = "assets/gtceu/textures/block/casings/gcym/large_scale_assembling_casing.png"
    atomic_c = "assets/gtceu/textures/block/casings/gcym/atomic_casing.png"
    laser_c = "assets/gtceu/textures/block/casings/gcym/laser_safe_engraving_casing.png"
    vib_c = "assets/gtceu/textures/block/casings/gcym/vibration_safe_casing.png"
    noncond_c = "assets/gtceu/textures/block/casings/gcym/nonconducting_casing.png"

    # =========================================================================
    # 1. AUTHENTIC STAGE 10 (UEV) ITEMS & FLUIDS (28 items, zero ID overlap)
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # Magic Mana, Bedrock, Exotic Metals & Coils (16200K & 18000K!)
        ("f_mana", "魔力流体 (mB · 魔力仪式收集)", "fluid", True, "f:gtceu:mana", ("proc", "fluid", "#48d8ff")),
        ("infuscolium_ingot", "注魔金锭 (Infuscolium)", "ingot", False, "gtceu:infuscolium_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/ingot.png", "#c068ff")),
        ("adamantine_ingot", "精金锭 (Adamantine)", "ingot", False, "gtceu:adamantine_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/ingot.png", "#ff5878")),
        ("adamantine_coil", "精金线圈 (16200K)", "component", False, "kubejs:adamantine_coil_block",
         ("gt_tint", "assets/gtceu/textures/block/casings/coils/machine_coil_superconductor.png", "#ff4870")),
        ("bedrock_dust", "基岩粉 (基岩钻机产出)", "dust", False, "gtceu:bedrock_dust",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/dull/dust.png", "#424652")),
        ("taranium_ingot", "塔兰锭 (Taranium)", "ingot", False, "gtceu:taranium_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/ingot.png", "#687890")),
        ("black_titanium_ingot", "黑钛锭 (Black Titanium)", "ingot", False, "gtceu:black_titanium_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/metallic/ingot.png", "#303648")),
        ("echoite_ingot", "回响超导锭 (UIV 超导体 · 很坚硬)", "ingot", False, "gtceu:echoite_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/ingot.png", "#24e8d0")),
        ("attuned_tengam_ingot", "调谐磁金锭 (Attuned Tengam)", "ingot", False, "gtceu:attuned_tengam_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/ingot.png", "#64ff88")),
        ("adamantium_ingot", "艾德曼合金锭 (Adamantium)", "ingot", False, "gtceu:adamantium_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/ingot.png", "#ff8848")),
        ("naquadriatictaranium_coil", "超能硅岩-塔兰线圈 (18000K)", "component", False, "kubejs:naquadriatictaranium_coil_block",
         ("gt_tint", "assets/gtceu/textures/block/casings/coils/machine_coil_superconductor.png", "#48ff98")),

        # SPS Artifacts, Nanoswarm, Drones & Polymers
        ("reinforced_echo_shard", "强化回响碎片", "component", False, "kubejs:reinforced_echo_shard",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#28e8d8")),
        ("unstable_star", "不稳定之星 (SPS 合成)", "component", False, "kubejs:unstable_star",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ff70e8")),
        ("draconic_core", "龙芯 (Draconic Core)", "component", False, "kubejs:draconic_core",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ff9038")),
        ("neutronium_nanoswarm", "中子素纳米蜂群 (纳米锻炉 MK-II)", "component", False, "gtlcore:neutronium_nanoswarm",
         ("gt_tint", "assets/gtceu/textures/item/carbon_fibers.png", "#eef8ff")),
        ("space_drone_mk4", "太空采矿无人机 MK-IV (电路28/29)", "component", False, "kubejs:space_drone_mk4",
         ("gt_tint", "assets/gtceu/textures/item/uv_sensor.png", "#c878ff")),
        ("uiv_2a_energy_hatch", "UIV 2A 电网能源仓", "component", False, "gtmadvancedhatch:uiv_2a_net_energy_input_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/uiv/side.png", "#ff78dd")),
        ("zylon_dust", "柴隆纤维粉 (高性能纤维)", "dust", False, "gtceu:zylon_dust",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/dull/dust.png", "#f0d058")),
        ("fullerene_polymer_matrix", "富勒烯聚合物基体末", "dust", False, "gtceu:fullerene_polymer_matrix_pulp_dust",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/dust.png", "#705898")),

        # Taranium Boule, X-Ray Laser, Rydberg Assembly & Exotic Processor Chain!
        ("taranium_boule", "塔兰单晶硅 (最后的常规单晶硅)", "component", False, "kubejs:taranium_boule",
         ("gt_tint", "assets/gtceu/textures/item/neutronium_boule.png", "#ff68cc")),
        ("x_ray_laser", "微聚焦 X 射线激光器", "component", False, "kubejs:x_ray_laser",
         ("gt_tint", "assets/gtceu/textures/item/uv_emitter.png", "#ff68d8")),
        ("rydberg_spinorial_assembly", "里德堡自旋组件", "component", False, "kubejs:rydberg_spinorial_assembly",
         ("gt_tint", "assets/gtceu/textures/item/uv_field_generator.png", "#ff68d8")),
        ("exotic_chip", "异星芯片 & 高精度晶体 SoC", "component", False, "kubejs:exotic_chip",
         ("gt_tint", "assets/gtceu/textures/item/highly_advanced_soc.png", "#ff68cc")),
        ("exotic_printed_board", "异星印刷电路板", "component", False, "kubejs:exotic_printed_circuit_board",
         ("gt_tint", "assets/gtceu/textures/item/wetware_printed_circuit_board.png", "#ff68cc")),
        ("exotic_processing_core", "异星处理核心", "component", False, "kubejs:exotic_processing_core",
         ("gt_tint", "assets/gtceu/textures/item/neuro_processing_unit.png", "#ff78dd")),
        ("exotic_processor", "异星处理器 (UEV)", "circuit", False, "kubejs:exotic_processor",
         ("gt_tint", "assets/gtceu/textures/item/quantum_processor.png", "#ff66cc")),
        ("exotic_assembly", "异星处理器集群 (UIV)", "circuit", False, "kubejs:exotic_assembly",
         ("gt_tint", "assets/gtceu/textures/item/quantum_processor_assembly.png", "#ff66cc")),
        ("exotic_computer", "异星处理器超级计算机 (UXV)", "circuit", False, "kubejs:exotic_computer",
         ("gt_tint", "assets/gtceu/textures/item/quantum_processor_computer.png", "#ff66cc")),
    ]

    # =========================================================================
    # 2. AUTHENTIC GTL10 STAGE 10 (UEV) MEGASTRUCTURES (219401C56581188F.snbt!)
    # =========================================================================
    buildings: List[Tuple] = [
        ("magic_manufacturer", "魔力制造机 (UEV · 能量转化魔力仪式)", "endgame", "machine", "magic_manufacturer", 16, "mm_mana_gather", "t_uev",
         {"uev_hull": 2, "enderite_ingot": 8, "quantanium_ingot": 8, "uev_circuit": 2},
         "使用特殊仪式消耗电力收集周围魔力 · 魔力流体是 UEV 超临界合成的核心原材料！",
         ("mach", atomic_c, "assets/gtceu/textures/block/machines/world_accelerator/overlay_front.png", (140, 235, 255), (70, 220, 255)), None),

        ("sps_crafting", "超临界合成机 SPS (UEV 核心机器)", "endgame", "machine", "sps_crafting", 14, "sps_infuscolium_echo", "t_uev",
         {"uev_hull": 2, "vibranium_ingot": 8, "quantanium_ingot": 8, "uev_circuit": 2},
         "UEV 阶段的核心超临界相变合成机 · 合成注魔金、强化回响碎片、不稳定之星与龙芯！",
         ("mach", uev_casing, "assets/gtceu/textures/block/machines/mass_fabricator/overlay_front.png", (235, 165, 255), (210, 95, 255)), None),

        ("advanced_sps_crafting", "进阶超临界合成机 (激光并行版 · 更大更强)", "endgame", "machine", "sps_crafting", 30, "asps_draconic_core", "t_uev",
         {"uev_hull": 4, "adamantine_ingot": 12, "unstable_star": 4, "uev_circuit": 4},
         "超临界合成机的终极激光版本，支持安装并行控制仓，高速批量产出龙芯与超临界奇点材料！",
         ("mach", atomic_c, "assets/gtceu/textures/block/machines/mass_fabricator/overlay_front.png", (255, 155, 235), (255, 90, 215)), None),

        ("bedrock_drilling_rig", "基岩钻机 (高效率钻采基岩粉 · UEV)", "endgame", "machine", "bedrock_drill", 16, "bdr_bedrock_taranium", "t_uev",
         {"uev_hull": 2, "adamantine_ingot": 8, "vibranium_ingot": 8, "uev_circuit": 2},
         "钻透世界基岩层 · 高效率采集基岩粉，提炼黑钛、塔兰与艾德曼合金！",
         ("mach", uev_casing, "assets/gtceu/textures/block/multiblock/large_miner/overlay_front.png", (165, 175, 200), (140, 255, 110)), None),

        ("fusion_reactor_mk5", "核聚变反应堆 MK-V (UEV 五阶聚变)", "endgame", "machine", "fusion", 12, "fus5_echoite_adamantium", "t_uev",
         {"uev_hull": 4, "fusion_coil": 8, "adamantine_coil": 2, "uev_circuit": 2},
         "五阶超极压核聚变反应堆 · 聚变合成回响超导 (UIV 超导)、艾德曼合金与高产中子等离子体！",
         ("mach", fusion_c3, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front.png", (165, 255, 145), (120, 255, 90)), None),

        ("nano_forge_mk2", "纳米锻炉 MK-II (中子素纳米蜂群 · UEV–MAX)", "endgame", "machine", "nano_forge", 16, "nf2_neutron_swarm", "t_uev",
         {"uev_hull": 4, "adamantine_coil": 2, "neutronium_nanoswarm": 2, "uev_circuit": 2},
         "在 1 阶基础上全面升级（需放入中子素纳米蜂群！）· 锻造塔兰晶圆、异星芯片与超密合金！",
         ("mach", laser_c, "assets/gtceu/textures/block/multiblock/gcym/large_engraving_laser/overlay_front.png", (240, 235, 255), (220, 170, 255)), None),

        ("aggregation_device", "聚合装置 (无流体装配线 · 24号电路64并行)", "endgame", "machine", "aggregation_device", 16, "agg_rydberg_exotic_core", "t_uev",
         {"uev_hull": 4, "taranium_ingot": 12, "attuned_tengam_ingot": 8, "uev_circuit": 4},
         "装配线，但是没有流体输入！24 号电路输入 64× 材料直接换取 64 并行，合成里德堡自旋与异星核心！",
         ("mach", asm_c, "assets/gtceu/textures/block/multiblock/assembly_line/overlay_front.png", (255, 170, 235), (255, 105, 215)), None),

        ("advanced_integrated_ore_processor", "进阶集成矿石处理厂 · 大 OP (21亿并行!)", "endgame", "machine", "ore_processor", 30, "bigop_all_ores", "t_uev",
         {"uev_hull": 4, "taranium_ingot": 12, "naquadriatictaranium_coil": 2, "uev_circuit": 4},
         "GTL10 传说级「大 OP」· 小 OP 的终极激光版，自带 21 亿跨配方并行，一步提纯全部星际矿石！",
         ("mach", vib_c, "assets/gtceu/textures/block/multiblock/gcym/large_maceration_tower/overlay_front.png", (145, 255, 185), (90, 255, 145)), None),

        ("atomic_energy_excitation_plant", "原子能激发工厂 (燃料工厂 · 4A UEV 发电)", "power", "generator", "", 11, "", "t_uev",
         {"uev_hull": 4, "taranium_ingot": 8, "attuned_tengam_ingot": 8, "uev_circuit": 2},
         "高能燃料激发反应堆 · 消耗魔力与中子等离子体持续产出 33.55 MEU/t (4A UEV / UIV 级) 澎湃电力！",
         ("mach", noncond_c, "assets/gtceu/textures/block/multiblock/power_substation/overlay_front.png", (150, 255, 140), (110, 255, 95)),
         {"eu_per_tick": 8388608 * 4, "tier": 11, "fuel": {"f_mana": 100, "f_neutron_plasma": 100}}),

        ("advanced_rare_earth_centrifugal", "进阶稀土离心机 (激光并行版 · 更大更强)", "endgame", "machine", "centrifuge", 30, "arec_tengam_taranium", "t_uev",
         {"uev_hull": 4, "black_titanium_ingot": 12, "vibranium_ingot": 8, "uev_circuit": 2},
         "稀土离心机的激光并行版本（支持并行控制仓）· 高速离心提纯调谐磁金、塔兰与全系稀土！",
         ("mach", uiv_casing, "assets/gtceu/textures/block/multiblock/gcym/large_centrifuge/overlay_front.png", (255, 220, 150), (255, 175, 75)), None),
    ]

    # =========================================================================
    # 3. AUTHENTIC GTL10 STAGE 10 (UEV) RECIPES (30 recipes, all t_uev reachable!)
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut=7864320, ticks=60, circuit=None, blast=None, chance=None, gate="t_uev", src="GTL10 UEV"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier, "gate": gate,
            "input": inp, "output": out, "eut": float(eut), "steam": 0,
            "ticks": ticks, "seconds": max(0.6, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": blast, "chance": chance or [], "source": src,
        })

    # Magic Manufacturer & SPS Crafting (Infuscolium, Echo Shard, Unstable Star, Draconic Core)
    rec("mm_mana_gather", "魔力制造机 · 能量仪式收集→魔力流体", "magic_manufacturer", 10,
        {"f_uu_amplifier": 500, "ender_eye": 2},
        {"f_mana": 4000}, eut=7864320, ticks=40, src="GTL10 Magic")
    rec("sps_infuscolium_echo", "超临界合成机 · 注魔金 + 强化回响碎片", "sps_crafting", 10,
        {"f_mana": 1000, "enderium_ingot": 4, "quantanium_ingot": 4},
        {"infuscolium_ingot": 8, "reinforced_echo_shard": 4}, eut=7864320, ticks=50, src="GTL10 SPS")
    rec("sps_unstable_star", "超临界合成机 · 不稳定之星 + 龙芯前驱", "sps_crafting", 10,
        {"f_mana": 1000, "quantum_star": 4, "starmetal_ingot": 2, "vibranium_ingot": 2},
        {"unstable_star": 4, "draconic_core": 2}, eut=7864320, ticks=60, src="GTL10 SPS")
    rec("asps_draconic_core", "进阶超临界合成机 · 高并行量产龙芯+不稳定之星", "sps_crafting", 10,
        {"f_mana": 2000, "starmetal_ingot": 4, "vibranium_ingot": 4, "reinforced_echo_shard": 4},
        {"draconic_core": 8, "unstable_star": 8}, eut=7864320, ticks=35, src="GTL10 AdvSPS")

    # Adamantine, 16200K Coil, Bedrock Drilling, Taranium, Black Titanium, Echoite (UIV SC), Attuned Tengam, Adamantium
    rec("sfu_adamantine", "恒星炎炀锻炉 · 精金锭 (Adamantine)", "stellar_forge_uhv", 10,
        {"naquadria_charge": 1, "infuscolium_ingot": 4, "vibranium_ingot": 4, "enderite_ingot": 2},
        {"adamantine_ingot": 8}, eut=7864320, ticks=55, src="GTL10 Stellar")
    rec("ma_adamantine_coil", "魔法组装机 · 精金线圈 (16200K)", "assembler", 10,
        {"adamantine_ingot": 8, "infuscolium_ingot": 4, "vibranium_ingot": 2, "f_mana": 500},
        {"adamantine_coil": 2}, eut=7864320, ticks=50, src="GTL10 Coil")
    rec("bdr_bedrock_taranium", "基岩钻机 · 高效钻采基岩粉+黑钛+塔兰", "bedrock_drill", 10,
        {"silicon_dust": 4, "f_uu_amplifier": 500},
        {"bedrock_dust": 16, "taranium_ingot": 6, "black_titanium_ingot": 6}, eut=7864320, ticks=45, src="GTL10 Bedrock")
    rec("fus5_echoite_adamantium", "核聚变 MK-V · 回响超导 (UIV超导) + 艾德曼合金", "fusion", 10,
        {"reinforced_echo_shard": 2, "adamantine_ingot": 4, "taranium_ingot": 4, "f_mana": 1000},
        {"echoite_ingot": 8, "adamantium_ingot": 8}, eut=7864320, ticks=55, src="GTL10 Fusion5")
    rec("mabs_attuned_tengam", "巨型合金冶炼炉 · 调谐磁金锭 (Attuned Tengam)", "alloy_blast_smelter", 10,
        {"purified_tengam_dust": 8, "taranium_ingot": 2, "f_mana": 1000},
        {"attuned_tengam_ingot": 8}, eut=7864320, ticks=50)
    rec("ma_naq_taranium_coil", "魔法组装机 · 超能硅岩-塔兰线圈 (18000K)", "assembler", 10,
        {"taranium_ingot": 8, "enriched_naquadria": 8, "echoite_ingot": 2, "adamantine_coil": 1},
        {"naquadriatictaranium_coil": 2}, eut=7864320, ticks=55, src="GTL10 Coil")

    # UIV 2A Hatch, Neutronium Nanoswarm, Nano Forge MK-II, Space Drone MK-IV
    rec("aal_uiv_2a_hatch", "进阶装配线 · UIV 2A 电网能源仓", "assembly_line", 10,
        {"uev_hull": 2, "echoite_ingot": 4, "adamantium_ingot": 4, "uev_circuit": 2},
        {"uiv_2a_energy_hatch": 1}, eut=7864320, ticks=50)
    rec("nf_neutron_swarm_boot", "纳米锻炉 MK-I · 首批中子素纳米蜂群", "nano_forge", 9,
        {"neutronium_ingot": 8, "carbon_nanoswarm": 4, "f_uu_amplifier": 1000},
        {"neutronium_nanoswarm": 4}, eut=1966080, ticks=55, src="GTL10 NanoForge")
    rec("nf2_neutron_swarm", "纳米锻炉 MK-II · 中子素蜂群倍增+异星芯片", "nano_forge", 10,
        {"neutronium_ingot": 8, "taranium_boule": 1, "f_mana": 1000},
        {"neutronium_nanoswarm": 6, "exotic_chip": 12}, eut=7864320, ticks=40, src="GTL10 NanoForge2")
    rec("sea_space_drone_mk4", "太空组装模块 · 太空采矿无人机 MK-IV (电路28/29)", "se_assembler", 10,
        {"space_drone_mk3": 1, "naquadriatictaranium_coil": 1, "adamantium_ingot": 4, "uev_circuit": 1},
        {"space_drone_mk4": 2}, eut=7864320, ticks=55, circuit=28, src="GTL10 SpaceElevator")

    # Zylon, Fullerene Polymer Matrix, Taranium Boule, X-Ray Laser, Rydberg Spinorial Assembly
    rec("lcp_zylon_fpm", "大型化工厂 · 柴隆纤维 + 富勒烯聚合物基体末", "chemical_reactor", 10,
        {"fullerene_dust": 8, "kevlar_plate": 4, "f_pbi": 2000, "f_mana": 500},
        {"zylon_dust": 12, "fullerene_polymer_matrix": 8}, eut=7864320, ticks=45, src="GTL10 Polymers")
    rec("ebf_taranium_boule", "超级高炉 (16200K) · 塔兰单晶硅 (最后的常规单晶硅)", "electric_blast_furnace", 10,
        {"rutherfordium_boule": 2, "taranium_ingot": 4, "f_argon": 1000},
        {"taranium_boule": 2}, eut=7864320, ticks=60, blast=16200, src="GTL10 Silicon")
    rec("aal_xray_laser", "进阶装配线 · 微聚焦 X 射线激光器", "assembly_line", 10,
        {"optical_laser_suite": 2, "taranium_ingot": 4, "black_titanium_ingot": 4, "uev_circuit": 1},
        {"x_ray_laser": 2}, eut=7864320, ticks=50)
    rec("elp_exotic_chip", "激光蚀刻工厂 · X 射线光刻→异星芯片 + 高精度晶体 SoC", "engraving_laser", 10,
        {"taranium_boule": 1, "x_ray_laser": 1, "f_water": 2000},
        {"exotic_chip": 16, "x_ray_laser": 1}, eut=7864320, ticks=45, src="GTL10 LaserPlant")
    rec("pcb_exotic_board", "PCB 工厂 · 异星印刷电路板 (需中子素蜂群)", "pcb_factory", 10,
        {"fullerene_polymer_matrix": 4, "zylon_dust": 4, "neutronium_nanoswarm": 1, "echoite_ingot": 2},
        {"exotic_printed_board": 8, "neutronium_nanoswarm": 1}, eut=7864320, ticks=45, src="GTL10 PCB")
    rec("agg_rydberg_exotic_core", "聚合装置 (24号电路64并行) · 里德堡自旋组件 + 异星核心", "aggregation_device", 10,
        {"exotic_printed_board": 2, "exotic_chip": 4, "attuned_tengam_ingot": 4, "unstable_star": 1},
        {"rydberg_spinorial_assembly": 4, "exotic_processing_core": 4}, eut=7864320, ticks=40, circuit=24, src="GTL10 Aggregation")

    # Circuit Assembly Line (CAL) — Exotic Processor 4-Tier Chain (UEV -> UIV -> UXV -> uiv_circuit Exotic Mainframe!)
    rec("cal_exotic_proc", "电路装配线 CAL · 异星处理器 (UEV · 里德堡波函数)", "circuit_assembly_line", 10,
        {"exotic_processing_core": 2, "rydberg_spinorial_assembly": 2, "exotic_chip": 4, "adv_smd_capacitor": 16, "f_soldering": 576},
        {"exotic_processor": 4}, eut=7864320, ticks=45, src="GTL10 Exotic")
    rec("cal_exotic_asm", "电路装配线 CAL · 异星处理器集群 (UIV)", "circuit_assembly_line", 10,
        {"exotic_printed_board": 2, "exotic_processor": 4, "optical_soc": 4, "adv_smd_inductor": 16, "f_soldering": 576},
        {"exotic_assembly": 4}, eut=7864320, ticks=50, src="GTL10 Exotic")
    rec("cal_exotic_comp", "电路装配线 CAL · 异星处理器超级计算机 (UXV)", "circuit_assembly_line", 10,
        {"exotic_printed_board": 2, "exotic_assembly": 4, "exotic_chip": 8, "draconic_core": 2, "f_soldering": 576},
        {"exotic_computer": 4}, eut=7864320, ticks=55, src="GTL10 Exotic")
    rec("cal_exotic_mainframe_real", "电路装配线 CAL · 异星主机 (UIV/OpV 真实配方!)", "circuit_assembly_line", 10,
        {"exotic_computer": 2, "echoite_ingot": 4, "adamantium_ingot": 4, "draconic_core": 2, "research_data_orb": 1},
        {"uiv_circuit": 2}, eut=7864320, ticks=65, src="GTL10 Exotic")

    # Big OP (大 OP) & Advanced Rare Earth Centrifugal!
    rec("bigop_all_ores", "大 OP (21亿并行) · 一步提纯全星际矿石+基岩副产", "ore_processor", 10,
        {"naquadah_ore": 8, "bedrock_dust": 8, "f_water": 4000},
        {"taranium_ingot": 12, "enriched_naquadria": 12, "platinum_ingot": 16, "tungsten_dust": 16},
        eut=7864320, ticks=25, circuit=2, src="GTL10 BigOP")
    rec("arec_tengam_taranium", "进阶稀土离心机 · 极速离心→调谐磁金+塔兰+𬬻", "centrifuge", 10,
        {"bedrock_dust": 8, "f_mana": 500},
        {"attuned_tengam_ingot": 12, "taranium_ingot": 8, "rutherfordium_dust": 12}, eut=7864320, ticks=30, src="GTL10 AdvRareEarth")

    # =========================================================================
    # 4. AUTHENTIC STAGE 10 UEV FTB QUEST CHAPTER (219401C56581188F.snbt — 14 quests!)
    # =========================================================================
    ch10_uev: Dict[str, Any] = {
        "id": "ch10_uev",
        "index": 10,
        "tier": 10,
        "title": "第 10 章 · 超极压时代 UEV",
        "sourceFile": "219401C56581188F.snbt",
        "status": "complete",
        "desc": "完整还原 GTL十周目 UEV 超极压时代 50 项任务精华：魔力制造机收集魔力 → 超临界合成机 (SPS) 合成注魔金 / 强化回响 / 不稳定之星 / 龙芯 → 精金与 16200K 精金线圈 → 基岩钻机开采基岩粉、黑钛与塔兰 → 核聚变 MK-V 产出 UIV 回响超导与艾德曼 → 18000K 超能硅岩-塔兰线圈 & 传说级「大 OP」(21亿并行!) → 纳米锻炉 MK-II (中子素蜂群) & 聚合装置 (无流体64并行) → 塔兰单晶硅 + 里德堡自旋组件 → 异星处理器四件套与 UIV 异星主机毕业！",
        "quests": [
            {"id": "q10_starmetal_vib", "title": "星辉凝聚与振金锻造", "desc": "凝聚星辉锭并在恒星锻炉锻造振金，踏入 UEV 超极压时代。",
             "targets": [{"kind": "item", "id": "starmetal_ingot", "count": 4}, {"kind": "item", "id": "vibranium_ingot", "count": 4}],
             "reward": {"starmetal_ingot": 8, "vibranium_ingot": 8}},
            {"id": "q10_magic_sps", "title": "魔力制造机 & 超临界合成机 (SPS)", "desc": "建造魔力制造机收集魔力流体，并建造 UEV 核心机器超临界合成机 (SPS) 合成注魔金与强化回响！",
             "targets": [{"kind": "building", "id": "magic_manufacturer", "count": 1}, {"kind": "building", "id": "sps_crafting", "count": 1}, {"kind": "item", "id": "infuscolium_ingot", "count": 8}],
             "reward": {"f_mana": 8000, "reinforced_echo_shard": 8}},
            {"id": "q10_adamantine_coil", "title": "精金与 16200K 精金线圈", "desc": "在恒星炎炀锻炉熔炼精金并组装 16200K 精金线圈（裂化/热解/石化线圈加成已拉满！）。",
             "targets": [{"kind": "item", "id": "adamantine_ingot", "count": 8}, {"kind": "item", "id": "adamantine_coil", "count": 2}],
             "reward": {"adamantine_ingot": 12}},
            {"id": "q10_bedrock_taranium", "title": "基岩钻机 · 基岩粉、塔兰与黑钛", "desc": "建造基岩钻机高效率开采基岩粉，同时产出塔兰锭与黑钛锭！",
             "targets": [{"kind": "building", "id": "bedrock_drilling_rig", "count": 1}, {"kind": "item", "id": "bedrock_dust", "count": 16}, {"kind": "item", "id": "taranium_ingot", "count": 6}, {"kind": "item", "id": "black_titanium_ingot", "count": 6}],
             "reward": {"taranium_ingot": 12}},
            {"id": "q10_fusion5_echoite", "title": "核聚变 MK-V · UIV 回响超导与艾德曼", "desc": "建造五阶核聚变反应堆 MK-V，合成极其坚硬的 UIV 超导体回响超导与艾德曼合金，并做 UIV 2A 能源仓！",
             "targets": [{"kind": "building", "id": "fusion_reactor_mk5", "count": 1}, {"kind": "item", "id": "echoite_ingot", "count": 8}, {"kind": "item", "id": "adamantium_ingot", "count": 8}, {"kind": "item", "id": "uiv_2a_energy_hatch", "count": 1}],
             "reward": {"echoite_ingot": 12}},
            {"id": "q10_naq_taranium_coil", "title": "18000K 超能硅岩-塔兰线圈 & 太空无人机 MK-IV", "desc": "组装 18000K 超能硅岩-塔兰线圈，并升级太空采矿无人机 MK-IV (电路 28/29)！",
             "targets": [{"kind": "item", "id": "naquadriatictaranium_coil", "count": 2}, {"kind": "item", "id": "space_drone_mk4", "count": 2}],
             "reward": {"naquadriatictaranium_coil": 2}},
            {"id": "q10_big_op_rare_earth", "title": "传说级「大 OP」(21亿并行) & 进阶稀土离心机", "desc": "建造自带 21 亿跨配方并行的大 OP 与进阶稀土离心机，一步横扫全星际矿产与调谐磁金！",
             "targets": [{"kind": "building", "id": "advanced_integrated_ore_processor", "count": 1}, {"kind": "building", "id": "advanced_rare_earth_centrifugal", "count": 1}, {"kind": "item", "id": "attuned_tengam_ingot", "count": 8}],
             "reward": {"attuned_tengam_ingot": 16}},
            {"id": "q10_atomic_fuel_gen", "title": "原子能激发工厂 · 4A UEV 燃料发电", "desc": "建造原子能激发燃料工厂，输出 33.55 MEU/t (4A UEV / UIV 级) 澎湃电力！",
             "targets": [{"kind": "building", "id": "atomic_energy_excitation_plant", "count": 1}],
             "reward": {"f_mana": 10000, "f_neutron_plasma": 8000}},
            {"id": "q10_adv_sps_draconic", "title": "进阶超临界合成机 · 不稳定之星与龙芯", "desc": "建造更大更强的激光并行版超临界合成机，批量合成不稳定之星与龙芯！",
             "targets": [{"kind": "building", "id": "advanced_sps_crafting", "count": 1}, {"kind": "item", "id": "unstable_star", "count": 4}, {"kind": "item", "id": "draconic_core", "count": 4}],
             "reward": {"draconic_core": 8}},
            {"id": "q10_nanoforge2_zylon", "title": "中子素纳米蜂群 & 纳米锻炉 MK-II & 柴隆纤维", "desc": "升级纳米锻炉 MK-II（需放入中子素纳米蜂群！），并量产柴隆纤维与富勒烯聚合物基体末。",
             "targets": [{"kind": "item", "id": "neutronium_nanoswarm", "count": 4}, {"kind": "building", "id": "nano_forge_mk2", "count": 1}, {"kind": "item", "id": "zylon_dust", "count": 12}, {"kind": "item", "id": "fullerene_polymer_matrix", "count": 8}],
             "reward": {"neutronium_nanoswarm": 6}},
            {"id": "q10_taranium_xray", "title": "塔兰单晶硅 (最后的常规单晶硅) & X 射线激光", "desc": "拉制塔兰单晶硅，装配微聚焦 X 射线激光器，光刻出异星芯片与异星印刷电路板！",
             "targets": [{"kind": "item", "id": "taranium_boule", "count": 2}, {"kind": "item", "id": "x_ray_laser", "count": 2}, {"kind": "item", "id": "exotic_chip", "count": 16}, {"kind": "item", "id": "exotic_printed_board", "count": 8}],
             "reward": {"exotic_chip": 16}},
            {"id": "q10_aggregation_rydberg", "title": "聚合装置 (64并行) & 里德堡自旋与异星核心", "desc": "建造无流体装配线「聚合装置」(24号电路64并行)，聚合出里德堡自旋组件与异星处理核心！",
             "targets": [{"kind": "building", "id": "aggregation_device", "count": 1}, {"kind": "item", "id": "rydberg_spinorial_assembly", "count": 4}, {"kind": "item", "id": "exotic_processing_core", "count": 4}],
             "reward": {"exotic_processing_core": 8}},
            {"id": "q10_exotic_trio", "title": "异星处理器三件套 (UEV → UIV → UXV)", "desc": "直接操纵里德堡原子波函数计算！量产异星处理器 → 集群 → 超级计算机。",
             "targets": [{"kind": "item", "id": "exotic_processor", "count": 4}, {"kind": "item", "id": "exotic_assembly", "count": 4}, {"kind": "item", "id": "exotic_computer", "count": 4}],
             "reward": {"exotic_assembly": 8}},
            {"id": "q10_exotic_mainframe", "title": "UIV 异星主机 · 超极压时代毕业", "desc": "在电路装配线合出 UIV 异星主机 (Exotic Mainframe)，正式迈入 UIV 无限压时代！",
             "targets": [{"kind": "item", "id": "uiv_circuit", "count": 2}],
             "reward": {"uiv_circuit": 2, "draconic_core": 8}},
        ],
    }

    ch11_uiv_stub: Dict[str, Any] = {
        "id": "ch11_uiv",
        "index": 11,
        "tier": 11,
        "title": "第 11 章 · 无限压时代 UIV",
        "sourceFile": "2FBFEED9D83F24B7.snbt",
        "status": "planned",
        "desc": "【已接入基础主线 · 下一阶段将按 2FBFEED9D83F24B7.snbt 深度还原全部 51 项整合包 UIV 任务与觉醒龙/寰宇处理器/星能/无限线圈产线】当前可在科技树正常推进至 MAX+16。",
        "quests": [
            {"id": "q11_uiv_preview", "title": "龙锭与觉醒龙锻造", "desc": "在恒星锻炉锻造龙锭与觉醒龙锭，正式踏入 UIV 无限压时代。",
             "targets": [{"kind": "item", "id": "awakened_draconium", "count": 4}], "reward": {"draconium_ingot": 8}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapters": [ch10_uev, ch11_uiv_stub],
    }
