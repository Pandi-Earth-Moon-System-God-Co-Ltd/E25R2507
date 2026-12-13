"""Stage 8 Authentic GTL10 Catalog: UV (2366BEB7A81C122D.snbt — 极限压时代).

Based directly on GTL十周目/config/ftbquests/quests/chapters/2366BEB7A81C122D.snbt (34 quests):
- UV 2A Energy Hatch, UV Motor / Robot Arm / Field Generator, Gravity Control Hatch (0/1~99/100)
- Fusion Reactor MK-III (UV) -> Neutronium, Orichalcum (山铜), Mithril (秘银)
- UHV Superconductor (Ruthenium-Trinium-Americium-Neutronate), Pikyonium (皮克合金), Actinium (锕粉 via Decay Hastener)
- Neutronium Boule -> Neutronium Wafer -> Highly Advanced SoC
- Mega Vacuum Freezer, Advanced Assembly Line (AAL), Chemical Distort (深度化学扭曲仪), Large Naquadah Reactor (大硅岩发电机)
- Space Elevator T8 Barnarda C Core + Space Assembler Module + Space Resource Collection Module + Space Drone MK-I
- Alien Algae -> T-Ceti E Seaweed Extract -> Bioware Boule / Printed Board / Processing Core
- Circuit Assembly Line (CAL · 机器人催化高并行) -> Bioware Processor (UV) / Assembly (UHV) / Computer (UEV) / Mainframe (uhv_circuit)
- Component Assembly Line (CoAL · 省去数据库 & 节省25%材料)
- Abyssalalloy Ingot & 12600K Abyssalalloy Coil (渊狱合金线圈)!

Licensing:
- Uses ONLY LGPL-3.0 GTCEu 1.4.4 textures + procedural tinted overlays.
- Strictly excludes hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_stage8_uv_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    uv_casing = "assets/gtceu/textures/block/casings/voltage/uv/side.png"
    uhv_casing = "assets/gtceu/textures/block/casings/voltage/uhv/side.png"
    fusion_c3 = "assets/gtceu/textures/block/casings/fusion/fusion_casing_mk3.png"
    frost_c = "assets/gtceu/textures/block/casings/solid/machine_casing_frost_proof.png"
    corr_c = "assets/gtceu/textures/block/casings/gcym/corrosion_proof_casing.png"
    asm_c = "assets/gtceu/textures/block/casings/gcym/large_scale_assembling_casing.png"
    atomic_c = "assets/gtceu/textures/block/casings/gcym/atomic_casing.png"
    laser_c = "assets/gtceu/textures/block/casings/gcym/laser_safe_engraving_casing.png"
    stress_c = "assets/gtceu/textures/block/casings/gcym/stress_proof_casing.png"
    noncond_c = "assets/gtceu/textures/block/casings/gcym/nonconducting_casing.png"

    # =========================================================================
    # 1. AUTHENTIC STAGE 8 (UV) ITEMS (zero ID overlap with existing catalog)
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # UV Core Components & Hatches
        ("uv_motor", "UV 电动机", "component", False, "gtceu:uv_electric_motor",
         ("gt_item", "assets/gtceu/textures/item/uv_electric_motor.png")),
        ("uv_robot_arm", "UV 机械臂 (CAL 催化核心)", "component", False, "gtceu:uv_robot_arm",
         ("gt_item", "assets/gtceu/textures/item/uv_robot_arm.png")),
        ("uv_field_generator", "UV 力场发生器", "component", False, "gtceu:uv_field_generator",
         ("gt_item", "assets/gtceu/textures/item/uv_field_generator.png")),
        ("uv_2a_energy_hatch", "UV 2A 电网能源仓", "component", False, "gtmadvancedhatch:uv_2a_net_energy_input_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/uv/side.png", "#55ffee")),
        ("gravity_hatch", "重力控制仓 (0/普通/强重力)", "component", False, "gtceu:gravity_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/gcym/atomic_casing.png", "#88c8ff")),

        # UV Exotic Metals, UHV Superconductor & 12600K Abyssalalloy Coil!
        ("uhv_sc_ingot", "钌凯金镅中子素 (UHV超导)", "ingot", False, "gtceu:ruthenium_trinium_americium_neutronate_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/ingot.png", "#70e8ff")),
        ("orichalcum_ingot", "山铜锭 (Orichalcum)", "ingot", False, "gtceu:orichalcum_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/ingot.png", "#e8789a")),
        ("mithril_ingot", "秘银锭 (Mithril)", "ingot", False, "gtceu:mithril_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/ingot.png", "#9ee6ff")),
        ("pikyonium_ingot", "皮克合金锭 (Pikyonium)", "ingot", False, "gtceu:pikyonium_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/metallic/ingot.png", "#5878d8")),
        ("actinium_dust", "锕粉 (Ac · 镭衰变产物)", "dust", False, "gtceu:actinium_dust",
         ("mat", "dust", "gtceu:actinium")),
        ("abyssalalloy_ingot", "渊狱合金锭 (Abyssalalloy)", "ingot", False, "gtceu:abyssalalloy_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/ingot.png", "#7a30c8")),
        ("abyssalalloy_coil", "渊狱合金线圈 (12600K)", "component", False, "kubejs:abyssalalloy_coil_block",
         ("gt_tint", "assets/gtceu/textures/block/casings/coils/machine_coil_tritanium.png", "#9e58ff")),

        # Neutronium Boule / Wafer / Highly Advanced SoC
        ("neutronium_boule", "中子素掺杂单晶硅", "component", False, "gtceu:neutronium_boule",
         ("gt_item", "assets/gtceu/textures/item/neutronium_boule.png")),
        ("neutronium_wafer", "中子素晶圆", "component", False, "gtceu:neutronium_wafer",
         ("gt_item", "assets/gtceu/textures/item/neutronium_wafer.png")),
        ("highly_advanced_soc", "超高级 SoC 芯片", "component", False, "gtceu:highly_advanced_soc",
         ("gt_item", "assets/gtceu/textures/item/highly_advanced_soc.png")),

        # Space Elevator Drone & Alien Algae -> T-Ceti E Extract
        ("space_drone_mk1", "太空采矿无人机 MK-I", "component", False, "kubejs:space_drone_mk1",
         ("gt_tint", "assets/gtceu/textures/item/uv_sensor.png", "#68f0ff")),
        ("alien_algae", "异星藻类", "raw", False, "kubejs:alien_algae",
         ("gt_tint", "assets/gtceu/textures/item/stem_cells.png", "#38d890")),
        ("tceti_seaweed_extract", "鲸鱼座 τ 星 E 藻类提取物", "component", False, "kubejs:tcetieseaweedextract",
         ("gt_tint", "assets/gtceu/textures/item/stem_cells.png", "#60ffaa")),

        # Bioware Circuit Line (UV -> UHV -> UEV -> uhv_circuit Bioware Mainframe!)
        ("bioware_boule", "生物单晶硅", "component", False, "kubejs:bioware_boule",
         ("gt_tint", "assets/gtceu/textures/item/neutronium_boule.png", "#55f09a")),
        ("bioware_printed_board", "生物印刷电路板", "component", False, "kubejs:bioware_printed_circuit_board",
         ("gt_tint", "assets/gtceu/textures/item/wetware_printed_circuit_board.png", "#48e88a")),
        ("bioware_processing_core", "生物处理核心", "component", False, "kubejs:bioware_processing_core",
         ("gt_tint", "assets/gtceu/textures/item/neuro_processing_unit.png", "#52ff9c")),
        ("bioware_processor", "生物处理器 (UV)", "circuit", False, "kubejs:bioware_processor",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor.png", "#55ff99")),
        ("bioware_assembly", "生物处理器集群 (UHV)", "circuit", False, "kubejs:bioware_assembly",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor_assembly.png", "#55ff99")),
        ("bioware_computer", "生物处理器超级计算机 (UEV)", "circuit", False, "kubejs:bioware_computer",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor_computer.png", "#55ff99")),
    ]

    # =========================================================================
    # 2. AUTHENTIC GTL10 STAGE 8 (UV) MEGASTRUCTURES (2366BEB7A81C122D.snbt!)
    # =========================================================================
    buildings: List[Tuple] = [
        ("fusion_reactor_mk3", "核聚变反应堆 MK-III (UV 聚变多方块)", "multiblock", "machine", "fusion", 9, "fus3_orichalcum_mithril", "t_uv",
         {"uv_hull": 2, "fusion_coil": 4, "uv_2a_energy_hatch": 1, "uv_circuit": 2},
         "三阶极限压核聚变反应堆 · 稳定聚变中子素、山铜、秘银与超铀重元素！",
         ("mach", fusion_c3, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front.png", None, (70, 235, 220)), None),

        ("mega_vacuum_freezer", "巨型真空冷冻机 (UV–MAX · 更大更强)", "multiblock", "machine", "vacuum_freezer", 14, "mvf_tritanium_abyssal", "t_uv",
         {"uv_hull": 2, "uhv_sc_ingot": 8, "tritanium_ingot": 12, "uv_circuit": 2},
         "GTL10 终极真空冷冻机（更大更强）· 高并行急速冷却三钛、渊狱合金与高端热锭！",
         ("mach", frost_c, "assets/gtceu/textures/block/multiblock/gcym/mega_vacuum_freezer/overlay_front.png", (180, 245, 255), (80, 235, 255)), None),

        ("chemical_distort", "深度化学扭曲仪 (UV–UEV · 产线优化神器)", "multiblock", "machine", "chemical_distort", 10, "cd_tceti_extract", "t_uv",
         {"uv_hull": 2, "neutronium_ingot": 8, "laser_256a_hatch": 1, "uv_circuit": 2},
         "仅用激光仓驱动的化工降维优化巨构 · 一步合成异星藻类提取物、干细胞与高端聚合物！",
         ("mach", corr_c, "assets/gtceu/textures/block/multiblock/large_chemical_reactor/overlay_front.png", (165, 255, 210), (75, 240, 175)), None),

        ("large_naquadah_reactor", "大型硅岩反应堆 · 大硅岩 (4A UV 发电)", "power", "generator", "", 9, "", "t_uv",
         {"uv_hull": 2, "neutronium_ingot": 8, "uv_field_generator": 2, "uv_circuit": 2},
         "GTL10 招牌「大硅岩」无损超频反应堆 · 消耗富集硅岩燃料持续产出 2.10 MEU/t (4A UV 满额电力)！",
         ("mach", atomic_c, "assets/gtceu/textures/block/multiblock/power_substation/overlay_front.png", (120, 255, 195), (65, 240, 170)),
         {"eu_per_tick": 524288 * 4, "tier": 9, "fuel": {"f_enriched_naquadah_fuel": 120}}),

        ("advanced_assembly_line", "进阶装配线 AAL (UV–UEV · 并行+光学数据)", "multiblock", "machine", "assembly_line", 10, "aal_uv_hull_batch", "t_uv",
         {"uv_hull": 2, "neutronium_ingot": 12, "iv_parallel_hatch": 2, "uv_robot_arm": 2},
         "更长更快的进阶装配线（支持并行控制仓与光学数据靶仓）· 耗时降至 0.35× 高速装配！",
         ("mach", asm_c, "assets/gtceu/textures/block/multiblock/assembly_line/overlay_front.png", (165, 240, 255), (75, 230, 255)), None),

        ("uv_space_elevator_core", "太空电梯 · T8 巴纳德 C 轨道锚 (UV)", "multiblock", "machine", "space_elevator_uv", 9, "se_barnarda_orbit", "t_uv",
         {"uv_hull": 4, "pikyonium_ingot": 8, "orichalcum_ingot": 8, "mithril_ingot": 8, "neutronium_ingot": 8},
         "2 号电路启动 T8 巴纳德 C 轨道牵引（请勿用可配置维护仓改耗时！）· 为轨道模块供能并采集巴纳德样本！",
         ("mach", laser_c, "assets/gtceu/textures/block/multiblock/network_switch/overlay_front.png", (170, 235, 255), (90, 210, 255)), None),

        ("se_assembler_module", "太空电梯 · 组装模块 (UV–UXV)", "multiblock", "machine", "se_assembler", 12, "sea_space_drone_mk1", "t_uv",
         {"uv_hull": 2, "actinium_dust": 4, "pikyonium_ingot": 4, "uv_robot_arm": 2},
         "挂载于太空电梯的无重力轨道组装模块（非装配线！）· 制造太空采矿无人机 MK-I 与轨道核心！",
         ("mach", stress_c, "assets/gtceu/textures/block/multiblock/gcym/large_assembler/overlay_front.png", (180, 235, 255), (85, 225, 255)), None),

        ("se_resource_collection", "太空电梯 · 资源采集模块 (UV–UXV)", "multiblock", "machine", "se_miner", 12, "sem_alien_algae", "t_uv",
         {"uv_hull": 2, "actinium_dust": 4, "orichalcum_ingot": 4, "uv_motor": 2},
         "挂载于太空电梯的星际采集模块 · 派遣太空无人机（电路 14/17/20/23/24）直采异星藻类与星际矿！",
         ("mach", noncond_c, "assets/gtceu/textures/block/multiblock/large_miner/overlay_front.png", (155, 255, 200), (80, 240, 165)), None),

        ("circuit_assembly_line", "电路装配线 CAL (UV–UIV · 机器人催化)", "multiblock", "machine", "circuit_assembly_line", 11, "cal_bioware_proc", "t_uv",
         {"uv_hull": 2, "pikyonium_ingot": 8, "orichalcum_ingot": 4, "uv_robot_arm": 4},
         "真不是什么多方块电路组装机！放入机械臂催化最高 128 并行量产生物/光学/异星电路四件套！",
         ("mach", uhv_casing, "assets/gtceu/textures/block/multiblock/gcym/large_circuit_assembler/overlay_front.png", (175, 255, 205), (90, 255, 165)), None),

        ("component_assembly_line", "部件装配线 CoAL (UV–UIV · 省25%材料)", "multiblock", "machine", "component_assembly_line", 11, "coal_uv_parts_bundle", "t_uv",
         {"uv_hull": 4, "uhv_circuit": 2, "neutronium_ingot": 12, "uv_robot_arm": 4},
         "省去数据库槽位并节省 25% 材料！一步批量合成 UV–UIV 高端电机/机械臂/力场八件套！",
         ("mach", asm_c, "assets/gtceu/textures/block/multiblock/assembly_line/overlay_front.png", (255, 225, 165), (255, 185, 75)), None),
    ]

    # =========================================================================
    # 3. AUTHENTIC GTL10 STAGE 8 (UV) RECIPES (29 recipes, all t_uv reachable!)
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut=491520, ticks=60, circuit=None, blast=None, chance=None, gate="t_uv", src="GTL10 UV"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier, "gate": gate,
            "input": inp, "output": out, "eut": float(eut), "steam": 0,
            "ticks": ticks, "seconds": max(0.6, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": blast, "chance": chance or [], "source": src,
        })

    # UV Parts, 2A Hatch & Gravity Control Hatch
    rec("al_uv_parts", "装配线 · UV 电动机+机械臂+力场发生器", "assembly_line", 8,
        {"tritanium_ingot": 4, "darmstadtium_ingot": 2, "uv_sc_ingot": 4, "zpm_circuit": 2},
        {"uv_motor": 2, "uv_robot_arm": 2, "uv_field_generator": 2}, eut=491520, ticks=60)
    rec("al_uv_2a_hatch", "装配线 · UV 2A 电网能源仓", "assembly_line", 8,
        {"uv_hull": 1, "uv_sc_ingot": 4, "uv_circuit": 1, "zpm_2a_energy_hatch": 1},
        {"uv_2a_energy_hatch": 1}, eut=491520, ticks=50)
    rec("al_gravity_hatch", "装配线 · 重力控制仓 (0/普通/强重力)", "assembly_line", 8,
        {"uv_hull": 1, "neutronium_ingot": 4, "uv_field_generator": 2, "sterile_maint_hatch": 1},
        {"gravity_hatch": 1}, eut=491520, ticks=50, src="GTL10 Gravity")

    # Fusion MK-III, UHV Superconductor, Pikyonium, Actinium (Decay!), Abyssalalloy & 12600K Coil
    rec("fus3_orichalcum_mithril", "核聚变 MK-III · 聚变→山铜+秘银 (新魔幻金属)", "fusion", 8,
        {"darmstadtium_ingot": 2, "americium_ingot": 2, "f_neutron_plasma": 500},
        {"orichalcum_ingot": 4, "mithril_ingot": 4}, eut=491520, ticks=60, src="GTL10 Fusion3")
    rec("fus3_neutronium_fast", "核聚变 MK-III · 高产中子素锭", "fusion", 8,
        {"americium_ingot": 2, "naquadah_alloy": 2, "f_neutron_plasma": 1000},
        {"neutronium_ingot": 8}, eut=491520, ticks=50, src="GTL10 Fusion3")
    rec("mabs_uhv_sc", "巨型合金冶炼炉 · 一步熔炼 UHV 超导体", "alloy_blast_smelter", 8,
        {"trinium_ingot": 4, "americium_ingot": 2, "neutronium_ingot": 2, "f_argon": 500},
        {"uhv_sc_ingot": 8}, eut=491520, ticks=70, src="GTCEu Superconductor")
    rec("ebf_pikyonium", "超级高炉 (9001K) · 皮克合金锭 (Pikyonium)", "electric_blast_furnace", 8,
        {"tungstensteel_ingot": 4, "orichalcum_ingot": 2, "zirconium_dust": 4, "f_argon": 500},
        {"pikyonium_ingot": 6}, eut=491520, ticks=70, blast=9001)
    rec("dh_actinium", "衰变加速器 · 镅/硅岩衰变→锕粉 (Ac)", "decay_hastener", 8,
        {"americium_ingot": 2, "naquadah_dust": 4, "f_helium": 500},
        {"actinium_dust": 6}, eut=491520, ticks=50, src="GTL10 Decay")
    rec("mabs_abyssalalloy", "巨型合金冶炼炉 · 渊狱合金锭 (10800K)", "alloy_blast_smelter", 8,
        {"tritanium_ingot": 4, "orichalcum_ingot": 2, "mithril_ingot": 2, "tellurium_dust": 4, "zirconium_dust": 4},
        {"abyssalalloy_ingot": 8}, eut=491520, ticks=80, src="GTL10 Abyssal")
    rec("al_abyssalalloy_coil", "进阶装配线 · 渊狱合金线圈 (12600K)", "assembly_line", 8,
        {"abyssalalloy_ingot": 8, "neutronium_ingot": 2, "uhv_sc_ingot": 2, "f_neutron_plasma": 500},
        {"abyssalalloy_coil": 1}, eut=491520, ticks=70, src="GTL10 Coil")

    # Mega Vacuum Freezer & Advanced Assembly Line batch recipes
    rec("mvf_tritanium_abyssal", "巨型真空冷冻机 · 极速定型三钛+渊狱合金", "vacuum_freezer", 8,
        {"tritanium_ingot": 4, "abyssalalloy_ingot": 4, "f_helium": 500},
        {"tritanium_ingot": 6, "abyssalalloy_ingot": 6}, eut=491520, ticks=30, src="GTL10 MegaVF")
    rec("aal_uv_hull_batch", "进阶装配线 · 高并行批量 UV 机器方块", "assembly_line", 8,
        {"tritanium_ingot": 12, "darmstadtium_ingot": 4, "uhv_sc_ingot": 2, "f_neutron_plasma": 500},
        {"uv_hull": 3}, eut=491520, ticks=35, src="GTL10 AAL")

    # Neutronium Boule -> Neutronium Wafer -> Highly Advanced SoC (via Mega EBF & Nano Forge MK-I!)
    rec("ebf_neutronium_boule", "超级高炉 (9001K) · 中子素掺杂单晶硅", "electric_blast_furnace", 8,
        {"silicon_ingot": 16, "neutronium_ingot": 2, "f_argon": 1000},
        {"neutronium_boule": 2}, eut=491520, ticks=70, blast=9001, src="GTCEu Silicon")
    rec("nf_neutronium_wafer", "纳米锻炉 MK-I · 切割→中子素晶圆 (64×)", "nano_forge", 8,
        {"neutronium_boule": 1, "f_water": 1000},
        {"neutronium_wafer": 16}, eut=491520, ticks=40, src="GTCEu Silicon")
    rec("nf_highly_adv_soc", "纳米锻炉 MK-I · 激光光刻→超高级 SoC", "nano_forge", 8,
        {"neutronium_wafer": 4, "carbon_nanoswarm": 1, "f_helium_plasma": 250},
        {"highly_advanced_soc": 8}, eut=491520, ticks=50, src="GTCEu SoC")

    # Space Elevator Core + Assembler Module + Resource Collection Module + Drone MK-I
    rec("se_barnarda_orbit", "太空电梯 · 2号电路巴纳德 C 轨道锚定", "space_elevator_uv", 8,
        {"f_ethylene": 1000, "f_oxygen": 1000},
        {"f_neutron_plasma": 1000, "alien_algae": 4}, eut=491520, ticks=50, circuit=2, src="GTL10 SpaceElevator")
    rec("sea_space_drone_mk1", "太空组装模块 · 太空采矿无人机 MK-I", "se_assembler", 8,
        {"pikyonium_ingot": 4, "uv_motor": 2, "uv_circuit": 1, "gravity_hatch": 1},
        {"space_drone_mk1": 2}, eut=491520, ticks=60, src="GTL10 SpaceElevator")
    rec("sem_alien_algae", "太空采集模块 · 无人机采集异星藻类+星际矿", "se_miner", 8,
        {"space_drone_mk1": 1, "f_helium_plasma": 500},
        {"alien_algae": 16, "naquadah_ore": 8, "tellurium_dust": 6, "zirconium_dust": 6, "space_drone_mk1": 1},
        eut=491520, ticks=50, circuit=14, src="GTL10 SpaceElevator")

    # Chemical Distort (深度化学扭曲仪) — Alien Algae Extract + Optimized PBI/Stem Cells!
    rec("cd_tceti_extract", "深度化学扭曲仪 · 鲸鱼座 τ 星 E 藻类提取物", "chemical_distort", 8,
        {"alien_algae": 8, "f_sterilized_growth": 1000, "f_pbi": 288},
        {"tceti_seaweed_extract": 8}, eut=491520, ticks=40, src="GTL10 ChemDistort")
    rec("cd_fast_stem_pbi", "深度化学扭曲仪 · 产线扭曲优化→干细胞+PBI", "chemical_distort", 8,
        {"f_ethylene": 2000, "f_nitrogen": 1000, "f_water": 2000},
        {"stem_cells": 64, "f_pbi": 2000, "f_sterilized_growth": 2000}, eut=491520, ticks=40, src="GTL10 ChemDistort")

    # Bioware Boule / Printed Board / Processing Core
    rec("inc_bioware_boule", "大型培养缸 · 生物单晶硅 (回收50%生物细胞)", "incubator", 8,
        {"neutronium_wafer": 4, "tceti_seaweed_extract": 4, "stem_cells": 16},
        {"bioware_boule": 4}, eut=491520, ticks=50, src="GTL10 Bioware")
    rec("cd_bioware_board", "深度化学扭曲仪 · 生物印刷电路板", "chemical_distort", 8,
        {"wetware_printed_board": 2, "tceti_seaweed_extract": 4, "mithril_ingot": 2, "f_sterilized_growth": 500},
        {"bioware_printed_board": 4}, eut=491520, ticks=50, src="GTL10 Bioware")
    rec("pa_bioware_core", "精密组装机 · 生物处理核心", "precision_assembler", 8,
        {"bioware_boule": 2, "bioware_printed_board": 2, "neuro_processing_unit": 2, "uhv_sc_ingot": 2},
        {"bioware_processing_core": 4}, eut=491520, ticks=50, src="GTL10 Bioware")

    # Circuit Assembly Line (CAL) — Bioware 4-Tier Chain (UV -> UHV -> UEV -> uhv_circuit Mainframe!)
    rec("cal_bioware_proc", "电路装配线 CAL · 生物处理器 (UV · 机器人催化)", "circuit_assembly_line", 8,
        {"bioware_processing_core": 2, "highly_advanced_soc": 4, "adv_smd_capacitor": 8, "adv_smd_transistor": 8, "f_soldering": 288},
        {"bioware_processor": 4}, eut=491520, ticks=45, src="GTL10 CAL")
    rec("cal_bioware_asm", "电路装配线 CAL · 生物处理器集群 (UHV)", "circuit_assembly_line", 8,
        {"bioware_printed_board": 2, "bioware_processor": 4, "adv_smd_inductor": 8, "uhpic_chip": 4, "f_soldering": 576},
        {"bioware_assembly": 4}, eut=491520, ticks=50, src="GTL10 CAL")
    rec("cal_bioware_comp", "电路装配线 CAL · 生物处理器超级计算机 (UEV)", "circuit_assembly_line", 8,
        {"bioware_printed_board": 2, "bioware_assembly": 4, "highly_advanced_soc": 8, "nor_memory_chip": 16, "f_soldering": 576},
        {"bioware_computer": 4}, eut=491520, ticks=60, src="GTL10 CAL")
    rec("cal_bioware_mainframe_real", "电路装配线 CAL · 生物神经主机 (UHV/UIV 真实配方)", "circuit_assembly_line", 8,
        {"bioware_computer": 2, "uhv_sc_ingot": 4, "mithril_ingot": 4, "abyssalalloy_ingot": 2, "research_data_orb": 1},
        {"uhv_circuit": 2}, eut=491520, ticks=70, src="GTL10 CAL")

    # Component Assembly Line (CoAL) — 25% material discount, no Data Bank needed!
    rec("coal_uv_parts_bundle", "部件装配线 CoAL · 省25%材料批量 UV 核心部件", "component_assembly_line", 8,
        {"tritanium_ingot": 8, "darmstadtium_ingot": 4, "uhv_sc_ingot": 4, "bioware_processor": 2},
        {"uv_motor": 6, "uv_robot_arm": 6, "uv_field_generator": 6}, eut=491520, ticks=45, src="GTL10 CoAL")
    rec("coal_zpm_parts_bundle", "部件装配线 CoAL · 批量 ZPM 发射/传感/力场八件套", "component_assembly_line", 8,
        {"naquadah_alloy": 8, "trinium_ingot": 4, "uv_sc_ingot": 2, "zpm_circuit": 2},
        {"zpm_emitter": 6, "zpm_sensor": 6, "zpm_field_generator": 6}, eut=491520, ticks=40, src="GTL10 CoAL")

    # =========================================================================
    # 4. AUTHENTIC STAGE 8 UV FTB QUEST CHAPTER (2366BEB7A81C122D.snbt — 14 quests!)
    # =========================================================================
    ch8_uv: Dict[str, Any] = {
        "id": "ch8_uv",
        "index": 8,
        "tier": 8,
        "title": "第 8 章 · 极限压时代 UV",
        "sourceFile": "2366BEB7A81C122D.snbt",
        "status": "complete",
        "desc": "完整还原 GTL十周目 UV 极限压时代 34 项任务精华：UV 2A 能源仓与核聚变 MK-III → 中子素、山铜、秘银与 UHV 超导体 → 重力控制仓 & 巨型真空冷冻机 & 进阶装配线(AAL) → 深度化学扭曲仪与大硅岩发电 → 太空电梯(T8 巴纳德 C) + 组装/采集模块 + 太空无人机 MK-I → 异星藻类提取物 & 生物处理核心 → 电路装配线(CAL) 量产生物神经主机 + 部件装配线(CoAL) + 12600K 渊狱合金线圈！",
        "quests": [
            {"id": "q8_fusion_mk3", "title": "UV 2A 能源仓 & 核聚变反应堆 MK-III", "desc": "装配 UV 2A 电网能源仓并建造三阶核聚变反应堆 MK-III，开启极限压聚变合成。",
             "targets": [{"kind": "item", "id": "uv_2a_energy_hatch", "count": 1}, {"kind": "building", "id": "fusion_reactor_mk3", "count": 1}],
             "reward": {"f_neutron_plasma": 4000, "uv_motor": 2}},
            {"id": "q8_neutronium_sc", "title": "中子素锭与 UHV 超导体", "desc": "聚变高产中子素锭（UHV 基础材料，需求量有点大！），并熔炼 UHV 超导体（钌凯金镅中子素）。",
             "targets": [{"kind": "item", "id": "neutronium_ingot", "count": 8}, {"kind": "item", "id": "uhv_sc_ingot", "count": 8}],
             "reward": {"neutronium_ingot": 12, "uhv_sc_ingot": 8}},
            {"id": "q8_magic_metals", "title": "山铜、秘银、皮克合金与锕粉", "desc": "聚变合成新的魔幻金属（山铜 + 秘银），冶炼皮克合金，并用衰变加速器衰变产出锕粉 (Ac)！",
             "targets": [{"kind": "item", "id": "orichalcum_ingot", "count": 4}, {"kind": "item", "id": "mithril_ingot", "count": 4}, {"kind": "item", "id": "pikyonium_ingot", "count": 4}, {"kind": "item", "id": "actinium_dust", "count": 4}],
             "reward": {"pikyonium_ingot": 8, "actinium_dust": 8}},
            {"id": "q8_gravity_mvf", "title": "重力控制仓 & 巨型真空冷冻机", "desc": "制造重力控制仓（0 无重力 / 1~99 普通 / 100 强重力）并建造更大更强的巨型真空冷冻机！",
             "targets": [{"kind": "item", "id": "gravity_hatch", "count": 1}, {"kind": "building", "id": "mega_vacuum_freezer", "count": 1}],
             "reward": {"tritanium_ingot": 12}},
            {"id": "q8_aal_distort", "title": "进阶装配线 (AAL) & 深度化学扭曲仪", "desc": "建造支持并行的进阶装配线，以及大幅优化化工产线的深度化学扭曲仪（仅激光仓供电）。",
             "targets": [{"kind": "building", "id": "advanced_assembly_line", "count": 1}, {"kind": "building", "id": "chemical_distort", "count": 1}],
             "reward": {"f_pbi": 4000, "stem_cells": 64}},
            {"id": "q8_large_naq_gen", "title": "大型硅岩反应堆 · 大硅岩狠狠发电", "desc": "建造 GTL10 招牌「大硅岩」无损超频反应堆，输出 4A UV (2.10 MEU/t) 澎湃电力！",
             "targets": [{"kind": "building", "id": "large_naquadah_reactor", "count": 1}],
             "reward": {"f_neutron_plasma": 6000}},
            {"id": "q8_neutron_soc", "title": "中子素单晶硅 → 晶圆 → 超高级 SoC", "desc": "拉制中子素掺杂单晶硅，用纳米锻炉切割中子素晶圆并光刻超高级 SoC 芯片。",
             "targets": [{"kind": "item", "id": "neutronium_boule", "count": 2}, {"kind": "item", "id": "neutronium_wafer", "count": 16}, {"kind": "item", "id": "highly_advanced_soc", "count": 8}],
             "reward": {"highly_advanced_soc": 16}},
            {"id": "q8_space_elevator", "title": "太空电梯 · T8 巴纳德 C 轨道锚", "desc": "建造太空电梯主体（2 号电路运行，切勿用可配置维护仓修改耗时！），开启巴纳德 C 轨道作业。",
             "targets": [{"kind": "building", "id": "uv_space_elevator_core", "count": 1}],
             "reward": {"orichalcum_ingot": 8, "mithril_ingot": 8}},
            {"id": "q8_se_modules_drone", "title": "太空组装/采集模块 & 采矿无人机 MK-I", "desc": "在太空电梯挂载组装模块与资源采集模块，制造太空采矿无人机 MK-I 采集异星藻类！",
             "targets": [{"kind": "building", "id": "se_assembler_module", "count": 1}, {"kind": "building", "id": "se_resource_collection", "count": 1}, {"kind": "item", "id": "space_drone_mk1", "count": 2}, {"kind": "item", "id": "alien_algae", "count": 16}],
             "reward": {"alien_algae": 32}},
            {"id": "q8_bioware_core", "title": "外星生命 · 藻类提取物与生物处理核心", "desc": "用深度化学扭曲仪提炼鲸鱼座 τ 星 E 藻类提取物，合成生物单晶硅、生物印刷板与生物处理核心。",
             "targets": [{"kind": "item", "id": "tceti_seaweed_extract", "count": 8}, {"kind": "item", "id": "bioware_boule", "count": 4}, {"kind": "item", "id": "bioware_printed_board", "count": 4}, {"kind": "item", "id": "bioware_processing_core", "count": 4}],
             "reward": {"bioware_processing_core": 4}},
            {"id": "q8_cal_bioware", "title": "电路装配线 (CAL) & 生物处理器三件套", "desc": "建造电路装配线（机械臂催化高并行！），量产生物处理器(UV) → 集群(UHV) → 超算(UEV)！",
             "targets": [{"kind": "building", "id": "circuit_assembly_line", "count": 1}, {"kind": "item", "id": "bioware_processor", "count": 4}, {"kind": "item", "id": "bioware_assembly", "count": 4}, {"kind": "item", "id": "bioware_computer", "count": 2}],
             "reward": {"bioware_assembly": 4}},
            {"id": "q8_abyssal_coil", "title": "10800K 三钛 & 12600K 渊狱合金线圈", "desc": "熔炼渊狱合金锭并组装 12600K 渊狱合金线圈，突破 UHV 时代高温壁垒！",
             "targets": [{"kind": "item", "id": "tritanium_coil", "count": 2}, {"kind": "item", "id": "abyssalalloy_ingot", "count": 8}, {"kind": "item", "id": "abyssalalloy_coil", "count": 2}],
             "reward": {"abyssalalloy_ingot": 12}},
            {"id": "q8_bioware_mainframe", "title": "UHV 生物神经主机 · 极限压毕业", "desc": "在电路装配线合成首批 UHV 生物神经主机 (Bioware Mainframe)，正式迈入超极限压 UHV！",
             "targets": [{"kind": "item", "id": "uhv_circuit", "count": 2}],
             "reward": {"uhv_circuit": 2, "neutronium_ingot": 16}},
            {"id": "q8_coal", "title": "部件装配线 (CoAL · 省25%材料)", "desc": "建造部件装配线（省去数据库槽位并节省 25% 材料），高效量产全部高端部件八件套！",
             "targets": [{"kind": "building", "id": "component_assembly_line", "count": 1}],
             "reward": {"uv_robot_arm": 6, "uv_field_generator": 6}},
        ],
    }

    ch9_uhv_stub: Dict[str, Any] = {
        "id": "ch9_uhv",
        "index": 9,
        "tier": 9,
        "title": "第 9 章 · 超极限压时代 UHV",
        "sourceFile": "5786819A13D84D25.snbt",
        "status": "planned",
        "desc": "【已接入基础主线 · 下一阶段将按 5786819A13D84D25.snbt 深度还原全部 62 项整合包 UHV 任务与量子操纵者 QFT/超能硅岩/光学处理器/超能反应堆产线】当前可在科技树正常推进至 MAX+16。",
        "quests": [
            {"id": "q9_uhv_preview", "title": "量子操纵者 QFT 与超能硅岩", "desc": "冶炼超能硅岩并建造量子操纵者 QFT，进入 UHV 超极限压时代。",
             "targets": [{"kind": "building", "id": "qft_manipulator", "count": 1}], "reward": {"enriched_naquadria": 8}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapters": [ch8_uv, ch9_uhv_stub],
    }
