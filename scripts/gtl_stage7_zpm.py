"""Stage 7 (零点模块时代 ZPM: 12538B9410F2DEC5.snbt — 36 quests) Authentic GTL10 Expansion + FTB Quest Chapter.

Covers the entire GTL10 ZPM Era:
- Sterile Cleaning Maintenance Hatch (无菌超净维护仓)
- Large Incubator (大型培养缸) -> Stem Cells (干细胞) -> Neuro Processing Unit (神经处理器单元)
- Wetware Circuit Board -> Wetware Printed Circuit Board -> Wetware Processor (ZPM) -> Assembly (UV) -> Supercomputer (UHV) -> Mainframe!
- Fusion Coil (聚变线圈方块) + ZPM Emitter / Sensor / Field Generator / 2A Energy Hatch
- Americium (镅锭), UV Superconductor (富集硅岩凯金铕铿铀合金), Zirconium & Tellurium Dusts, Carbon Nanoswarm!
- Iconic GTL10 ZPM Megastructures:
  - Large Incubator (大型培养缸)
  - Decay Hastener (衰变加速器)
  - Super Particle Collider (超级粒子对撞机)
  - Nano Forge MK-I (纳米锻炉 MK-I · 碳纳米蜂群)
  - Electric Implosion Compressor (电力聚爆压缩机)
  - Large Void Miner (大型虚空采矿厂)
  - Integrated Ore Processor (集成矿石处理厂 · 小 OP)
  - Mega Alloy Blast Smelter (巨型合金冶炼炉 · 更大更强)

Strictly uses LGPL-3.0 GTCEu 1.4.4 textures + local MC vanilla icons.
Excludes hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_stage7_zpm_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    zpm_casing = "assets/gtceu/textures/block/casings/voltage/zpm/side.png"
    fusion_c2 = "assets/gtceu/textures/block/casings/fusion/fusion_casing_mk2.png"
    atomic_c = "assets/gtceu/textures/block/casings/gcym/atomic_casing.png"
    sterile_c = "assets/gtceu/textures/block/casings/cleanroom/sterilizing_filter_casing.png"
    ht_c = "assets/gtceu/textures/block/casings/gcym/high_temperature_smelting_casing.png"

    # =========================================================================
    # 1. AUTHENTIC GTL10 STAGE 7 (ZPM) ITEMS & FLUIDS
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # Sterile Cleanroom + Wetware Biology & Circuits!
        ("sterile_maint_hatch", "无菌超净维护仓", "component", False, "gtceu:sterile_cleaning_maintenance_hatch",
         ("gt_item", "assets/gtceu/textures/block/casings/cleanroom/sterilizing_filter_casing.png")),
        ("stem_cells", "干细胞", "component", False, "gtceu:stem_cells",
         ("gt_item", "assets/gtceu/textures/item/stem_cells.png")),
        ("neuro_processing_unit", "神经处理器单元", "circuit", False, "gtceu:neuro_processing_unit",
         ("gt_item", "assets/gtceu/textures/item/neuro_processing_unit.png")),
        ("wetware_board", "湿件电路基板", "circuit", False, "gtceu:wetware_circuit_board",
         ("gt_item", "assets/gtceu/textures/item/wetware_circuit_board.png")),
        ("wetware_printed_board", "湿件印刷电路板", "circuit", False, "gtceu:wetware_printed_circuit_board",
         ("gt_item", "assets/gtceu/textures/item/wetware_printed_circuit_board.png")),
        ("wetware_processor_assembly", "湿件处理器集群 (UV)", "circuit", False, "gtceu:wetware_processor_assembly",
         ("gt_item", "assets/gtceu/textures/item/wetware_processor_assembly.png")),
        ("wetware_processor_computer", "湿件处理器超级计算机 (UHV)", "circuit", False, "gtceu:wetware_processor_computer",
         ("gt_item", "assets/gtceu/textures/item/wetware_processor_computer.png")),

        # ZPM Components, Fusion Coil, Americium, UV Superconductor, Zr/Te & Carbon Nanoswarm!
        ("fusion_coil", "聚变线圈方块", "component", False, "gtceu:fusion_coil",
         ("gt_item", "assets/gtceu/textures/block/casings/fusion/fusion_coil.png")),
        ("zpm_emitter", "ZPM 发射器", "component", False, "gtceu:zpm_emitter",
         ("gt_item", "assets/gtceu/textures/item/zpm_emitter.png")),
        ("zpm_sensor", "ZPM 传感器", "component", False, "gtceu:zpm_sensor",
         ("gt_item", "assets/gtceu/textures/item/zpm_sensor.png")),
        ("zpm_field_generator", "ZPM 力场发生器", "component", False, "gtceu:zpm_field_generator",
         ("gt_item", "assets/gtceu/textures/item/zpm_field_generator.png")),
        ("zpm_2a_energy_hatch", "ZPM 2A 电网能源仓", "component", False, "gtmadvancedhatch:zpm_2a_net_energy_input_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/zpm/side.png", "#ff8888")),
        ("americium_ingot", "镅锭 (Am · 夜太美)", "ingot", False, "gtceu:americium_ingot", ("mat", "ingot", "gtceu:americium")),
        ("uv_sc_ingot", "富集硅岩凯金铕铿铀 (UV超导)", "ingot", False, "gtceu:enriched_naquadah_trinium_europium_duranide_ingot",
         ("mat", "ingot", "gtceu:enriched_naquadah_trinium_europium_duranide")),
        ("zirconium_dust", "锆粉 (Zr)", "dust", False, "gtceu:zirconium_dust", ("mat", "dust", "gtceu:zirconium")),
        ("tellurium_dust", "碲粉 (Te)", "dust", False, "gtceu:tellurium_dust", ("mat", "dust", "gtceu:tellurium")),
        ("carbon_nanoswarm", "碳纳米蜂群", "component", False, "gtlcore:carbon_nanoswarm",
         ("gt_tint", "assets/gtceu/textures/item/carbon_fibers.png", "#44f0ff")),
        ("f_sterilized_growth", "无菌生长培养基 (mB)", "fluid", True, "f:gtceu:sterilized_growth_medium", ("proc", "fluid", "#60d878")),
    ]

    # =========================================================================
    # 2. AUTHENTIC GTL10 STAGE 7 (ZPM) MEGASTRUCTURES (12538B9410F2DEC5.snbt!)
    # =========================================================================
    buildings: List[Tuple] = [
        ("large_incubator", "大型培养缸 (ZPM 湿件生化多方块)", "multiblock", "machine", "incubator", 8, "inc_stem_cells", "t_zpm",
         {"zpm_hull": 2, "sterile_maint_hatch": 1, "naquadah_alloy": 8, "zpm_emitter": 1},
         "GTL10 无菌生物培养多方块 · 培育无菌生长培养基、干细胞与神经处理器单元！",
         ("mach", sterile_c, "assets/gtceu/textures/block/machines/brewery/overlay_front.png", (175, 255, 200), (85, 240, 145)), None),

        ("decay_hastener", "衰变加速器 (ZPM–UV 核素多方块)", "multiblock", "machine", "decay_hastener", 9, "dh_americium", "t_zpm",
         {"zpm_hull": 2, "fusion_coil": 2, "naquadah_alloy": 8, "zpm_field_generator": 1},
         "加速超铀元素衰变与嬗变 · 稳定量产镅锭 (Am)、钚-239 与高纯氦/氩保护气！",
         ("mach", fusion_c2, "assets/gtceu/textures/block/multiblock/network_switch/overlay_front.png", (255, 195, 140), (255, 130, 85)), None),

        ("super_particle_collider", "超级粒子对撞机 (ZPM–UHV 多方块)", "multiblock", "machine", "particle_collider", 10, "spc_neutron_plasma", "t_zpm",
         {"zpm_hull": 2, "fusion_coil": 2, "laser_256a_hatch": 1, "zpm_field_generator": 1},
         "高能粒子对撞合成超铀元素、镅、中子等离子体与反物质前驱！",
         ("mach", atomic_c, "assets/gtceu/textures/block/multiblock/fusion_reactor/fusion/overlay_front.png", (255, 145, 185), (255, 95, 145)), None),

        ("nano_forge_mk1", "纳米锻炉 MK-I (碳纳米蜂群 · ZPM–UV)", "multiblock", "machine", "nano_forge", 9, "nf_carbon_swarm", "t_zpm",
         {"zpm_hull": 2, "trinium_coil": 2, "laser_256a_hatch": 1, "zpm_circuit": 2},
         "GTL10 招牌纳米锻炉（仅支持激光仓）· 锻造碳纳米蜂群、高密芯片与纳米级合金！",
         ("mach", zpm_casing, "assets/gtceu/textures/block/multiblock/gcym/large_engraving_laser/overlay_front.png", None, (100, 240, 255)), None),

        ("electric_implosion_compressor", "电力聚爆压缩机 (ZPM–MAX 多方块)", "multiblock", "machine", "implosion", 14, "eic_quantum_star", "t_zpm",
         {"zpm_hull": 2, "naquadah_alloy": 12, "neutron_reflector": 4, "zpm_circuit": 2},
         "纯电驱动无炸药聚爆压缩 · 一步极速压制量子之星、中子反射板与致密超导锭！",
         ("mach", zpm_casing, "assets/gtceu/textures/block/multiblock/implosion_compressor/overlay_front.png", None, (255, 115, 115)), None),

        ("large_void_miner", "大型虚空采矿厂 (ZPM 多方块)", "multiblock", "machine", "large_void_miner", 8, "lvm_zr_te_naq", "t_zpm",
         {"zpm_hull": 2, "naquadah_alloy": 12, "zpm_sensor": 2, "zpm_circuit": 2},
         "跨星系虚空钻探 · 源源不断采掘锆粉 (Zr)、碲粉 (Te)、硅岩矿与铂族矿！",
         ("mach", zpm_casing, "assets/gtceu/textures/block/multiblock/large_miner/overlay_front.png", None, (255, 175, 95)), None),

        ("integrated_ore_processor", "集成矿石处理厂 · 小 OP (ZPM 多方块)", "multiblock", "machine", "ore_processor", 8, "iop_mega_ores", "t_zpm",
         {"zpm_hull": 2, "naquadah_alloy": 12, "iv_parallel_hatch": 2, "zpm_circuit": 2},
         "GTL10 著名「小 OP」· 2 号电路通入水，一步到位 4× 粉碎提纯矿石并直出全套稀有副产！",
         ("mach", zpm_casing, "assets/gtceu/textures/block/multiblock/gcym/large_maceration_tower/overlay_front.png", None, (110, 240, 185)), None),

        ("mega_alloy_blast_smelter", "巨型合金冶炼炉 (ZPM–MAX+16 · 更大更强)", "multiblock", "machine", "alloy_blast_smelter", 30, "mabs_uv_sc", "t_zpm",
         {"zpm_hull": 2, "trinium_coil": 4, "naquadah_alloy": 12, "auto_config_maint_hatch": 1},
         "终极巨型合金冶炼炉（16× 超频兼容全部 ABS 配方）· 一步高速熔炼 UV 超导、硅岩合金与三钛！",
         ("mach", ht_c, "assets/gtceu/textures/block/multiblock/gcym/blast_alloy_smelter/overlay_front.png", (255, 180, 180), (255, 100, 100)), None),
    ]

    # =========================================================================
    # 3. AUTHENTIC GTL10 STAGE 7 (ZPM) RECIPES
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut=122880, ticks=60, circuit=None, blast=None, chance=None, gate="t_zpm", src="GTL10 ZPM"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier,
            "gate": gate, "input": inp, "output": out,
            "eut": float(eut), "steam": 0, "ticks": ticks,
            "seconds": max(0.8, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": blast,
            "chance": chance or [], "source": src,
        })

    # Sterile Maintenance Hatch + Fusion Coil + ZPM Components
    rec("al_sterile_hatch", "装配线 · 无菌超净维护仓", "assembly_line", 7,
        {"cleaning_maintenance_hatch": 1, "naquadah_alloy": 4, "zpm_emitter": 1, "f_pbi": 576},
        {"sterile_maint_hatch": 1}, eut=122880, ticks=60, src="GTCEu Cleanroom")
    rec("al_fusion_coil", "装配线 · 聚变线圈方块", "assembly_line", 7,
        {"superconducting_coil": 2, "naquadah_alloy": 4, "neutron_reflector": 2, "f_helium_plasma": 500},
        {"fusion_coil": 2}, eut=122880, ticks=60, src="GTCEu Fusion")
    rec("al_zpm_emitter", "装配线 · ZPM 发射器", "assembly_line", 7,
        {"naquadah_alloy": 4, "quantum_star": 4, "crystal_processor_assembly": 2, "ur_dinaquadide_ingot": 2},
        {"zpm_emitter": 1}, eut=122880, ticks=60)
    rec("al_zpm_sensor", "装配线 · ZPM 传感器", "assembly_line", 7,
        {"naquadah_alloy": 4, "quantum_star": 4, "crystal_processor_assembly": 1},
        {"zpm_sensor": 1}, eut=122880, ticks=60)
    rec("al_zpm_field_gen", "装配线 · ZPM 力场发生器", "assembly_line", 7,
        {"ur_dinaquadide_ingot": 4, "quantum_star": 4, "zpm_emitter": 2, "crystal_processor_assembly": 2},
        {"zpm_field_generator": 1}, eut=122880, ticks=70)
    rec("al_zpm_2a_hatch", "装配线 · ZPM 2A 电网能源仓", "assembly_line", 7,
        {"zpm_hull": 1, "uhpic_chip": 4, "zpm_circuit": 2, "ur_dinaquadide_ingot": 2},
        {"zpm_2a_energy_hatch": 1}, eut=122880, ticks=60)

    # Large Incubator -> Sterilized Growth Medium -> Stem Cells -> Neuro Unit -> Wetware 四件套!
    rec("cp_growth_medium", "化工厂 · 无菌生长培养基", "chemical_reactor", 7,
        {"f_water": 2000, "sticky_resin": 4, "f_pbi": 288}, {"f_sterilized_growth": 2000}, eut=65536, ticks=50)
    rec("inc_stem_cells", "大型培养缸 · 无菌培育→干细胞", "incubator", 7,
        {"f_sterilized_growth": 1000, "naquadah_dust": 1}, {"stem_cells": 32}, eut=122880, ticks=50, src="GTL10 Incubator")
    rec("inc_wetware_board", "大型培养缸 · 湿件电路基板 (非化反配方!)", "incubator", 7,
        {"multilayer_fiber_board": 2, "stem_cells": 16, "f_sterilized_growth": 500}, {"wetware_board": 2}, eut=122880, ticks=50, src="GTL10 ZPM")
    rec("cp_wetware_printed", "化工厂 · 湿件印刷电路板", "chemical_reactor", 7,
        {"wetware_board": 1, "europium_ingot": 1, "f_sulfuric_acid": 500}, {"wetware_printed_board": 1}, eut=65536, ticks=50)
    rec("pa_neuro_unit", "精密组装机 · 神经处理器单元", "precision_assembler", 7,
        {"wetware_printed_board": 1, "stem_cells": 16, "crystal_cpu": 1, "f_sterilized_growth": 250},
        {"neuro_processing_unit": 2}, eut=122880, ticks=50, src="GTCEu Wetware")

    rec("ca_wetware_proc", "大型电路组装 · 湿件处理器 (ZPM · 真实配方)", "circuit_assembler", 7,
        {"neuro_processing_unit": 1, "crystal_cpu": 1, "qbit_cpu_chip": 2, "adv_smd_capacitor": 8, "adv_smd_transistor": 8, "f_soldering": 288},
        {"zpm_circuit": 2}, eut=122880, ticks=50, src="GTCEu Wetware")
    rec("ca_wetware_asm", "大型电路组装 · 湿件处理器集群 (UV)", "circuit_assembler", 7,
        {"wetware_printed_board": 1, "zpm_circuit": 2, "adv_smd_inductor": 8, "adv_smd_capacitor": 12, "ram_chip": 16, "f_soldering": 576},
        {"wetware_processor_assembly": 2}, eut=122880, ticks=60, src="GTCEu Wetware")
    rec("ca_wetware_comp", "大型电路组装 · 湿件处理器超级计算机 (UHV)", "circuit_assembler", 7,
        {"wetware_printed_board": 2, "wetware_processor_assembly": 2, "uhpic_chip": 4, "nor_memory_chip": 16, "f_soldering": 576},
        {"wetware_processor_computer": 2}, eut=122880, ticks=80, src="GTCEu Wetware")
    rec("al_wetware_mainframe_real", "装配线 · 湿件处理器主机 (UV/UHV 真实配方)", "assembly_line", 7,
        {"trinium_ingot": 4, "wetware_processor_computer": 2, "adv_smd_diode": 16, "adv_smd_inductor": 16, "research_data_orb": 1},
        {"uv_circuit": 2}, eut=122880, ticks=90, src="GTCEu Wetware")

    # Decay Hastener, Super Particle Collider, Americium, UV Superconductor, Carbon Nanoswarm, Nano Forge
    rec("dh_americium", "衰变加速器 · 钚+铕嬗变→镅锭 (Am)", "decay_hastener", 7,
        {"plutonium_ingot": 2, "europium_ingot": 2, "f_helium": 500}, {"americium_ingot": 4}, eut=122880, ticks=60, src="GTL10 Decay")
    rec("spc_neutron_plasma", "超级粒子对撞机 · 对撞→中子等离子体+镅", "particle_collider", 7,
        {"f_helium_plasma": 1000, "enriched_naquadah_ingot": 2}, {"f_neutron_plasma": 1500, "americium_ingot": 2},
        eut=122880, ticks=50, src="GTL10 Collider")

    rec("mabs_uv_sc", "巨型合金冶炼炉 · 一步熔炼 UV 超导体", "alloy_blast_smelter", 7,
        {"enriched_naquadah_ingot": 4, "trinium_ingot": 3, "europium_ingot": 2, "duranium_ingot": 1, "f_argon": 500},
        {"uv_sc_ingot": 10}, eut=122880, ticks=70, src="GTCEu Superconductor")
    rec("ebf_uv_sc_alt", "电力高炉 (9001K) · 富集硅岩凯金铕铿铀 (UV超导)", "electric_blast_furnace", 7,
        {"enriched_naquadah_ingot": 2, "trinium_ingot": 2, "europium_ingot": 1, "duranium_ingot": 1},
        {"uv_sc_ingot": 6}, eut=122880, ticks=90, blast=9001, src="GTCEu Superconductor")

    rec("pa_carbon_swarm_boot", "精密组装机 · 首批碳纳米蜂群", "precision_assembler", 7,
        {"carbon_fibers": 16, "naquadah_alloy": 2, "zpm_circuit": 1}, {"carbon_nanoswarm": 2}, eut=122880, ticks=60)
    rec("nf_carbon_swarm", "纳米锻炉 MK-I · 碳纳米蜂群倍增+高产芯片", "nano_forge", 7,
        {"carbon_fibers": 16, "silicon_wafer": 8, "f_helium_plasma": 500},
        {"carbon_nanoswarm": 4, "uhpic_chip": 8, "qbit_cpu_chip": 16}, eut=122880, ticks=50, src="GTL10 NanoForge")

    # Electric Implosion, Large Void Miner, Integrated Ore Processor (小 OP)!
    rec("eic_quantum_star", "电力聚爆压缩机 · 极速聚爆量子之星+中子反射板", "implosion", 7,
        {"quantum_eye": 4, "tungsten_carbide_ingot": 4, "iridium_ingot": 2},
        {"quantum_star": 4, "neutron_reflector": 4}, eut=122880, ticks=30, src="GTCEu Implosion")
    rec("lvm_zr_te_naq", "大型虚空采矿厂 · 锆粉+碲粉+硅岩+铂族矿", "large_void_miner", 7,
        {"f_water": 2000}, {"zirconium_dust": 6, "tellurium_dust": 6, "naquadah_ore": 6, "platinum_ore": 6},
        eut=122880, ticks=60, src="GTL10 VoidMiner")
    rec("iop_mega_ores", "集成矿石处理厂 (小OP) · 2号电路水洗一步提纯", "ore_processor", 7,
        {"naquadah_ore": 4, "platinum_ore": 4, "tungstate_ore": 4, "f_water": 2000},
        {"naquadah_dust": 12, "platinum_ingot": 8, "tungsten_dust": 12, "samarium_dust": 6},
        eut=122880, ticks=50, circuit=2, src="GTL10 SmallOP")

    # =========================================================================
    # 4. AUTHENTIC STAGE 7 ZPM FTB QUEST CHAPTER (12538B9410F2DEC5.snbt — 13 quests!)
    # =========================================================================
    ch7_zpm: Dict[str, Any] = {
        "id": "ch7_zpm",
        "index": 7,
        "tier": 7,
        "title": "第 7 章 · 零点模块时代 ZPM",
        "sourceFile": "12538B9410F2DEC5.snbt",
        "status": "complete",
        "desc": "完整还原 GTL十周目 ZPM 时代 36 项任务精华：无菌超净维护仓 → 大型培养缸培育干细胞与神经处理器单元 → 湿件处理器四件套 (ZPM→UV/UHV 主机) → 聚变线圈 & 核聚变 MK-II → 衰变加速器(镅) & 超级粒子对撞机 → 碳纳米蜂群 & 纳米锻炉 MK-I → 电力聚爆压缩机 / 大型虚空采矿厂(锆与碲) / 集成矿石处理厂(小OP) / 巨型合金冶炼炉 → 9001K 凯金线圈与 UV 超导体！",
        "quests": [
            {"id": "q7_sterile", "title": "无菌超净维护仓 & ZPM 发射/力场", "desc": "升级无菌超净维护仓（向下兼容全部超净配方），并装配 ZPM 发射器与力场发生器。",
             "targets": [{"kind": "item", "id": "sterile_maint_hatch", "count": 1}, {"kind": "item", "id": "zpm_emitter", "count": 1}, {"kind": "item", "id": "zpm_field_generator", "count": 1}],
             "reward": {"zpm_sensor": 2, "zpm_2a_energy_hatch": 1}},
            {"id": "q7_incubator", "title": "大型培养缸 · 干细胞与湿件基板", "desc": "建造大型培养缸（湿件基板不再走化反！），培育无菌生长培养基与首批干细胞。",
             "targets": [{"kind": "building", "id": "large_incubator", "count": 1}, {"kind": "item", "id": "stem_cells", "count": 32}, {"kind": "item", "id": "wetware_board", "count": 2}],
             "reward": {"f_sterilized_growth": 4000, "stem_cells": 32}},
            {"id": "q7_neuro_wetware", "title": "神经处理器单元 & 湿件处理器四件套", "desc": "精密组装神经处理器单元，量产湿件处理器(ZPM) → 集群(UV) → 超算(UHV)！",
             "targets": [{"kind": "item", "id": "neuro_processing_unit", "count": 2}, {"kind": "item", "id": "zpm_circuit", "count": 2}, {"kind": "item", "id": "wetware_processor_assembly", "count": 2}, {"kind": "item", "id": "wetware_processor_computer", "count": 1}],
             "reward": {"wetware_processor_assembly": 2, "zpm_circuit": 4}},
            {"id": "q7_fusion_mk2", "title": "聚变线圈方块 & 核聚变 MK-II", "desc": "在装配线合成聚变线圈方块，升级建造核聚变反应堆 MK-II 产出中子等离子体！",
             "targets": [{"kind": "item", "id": "fusion_coil", "count": 2}, {"kind": "building", "id": "fusion_reactor_mk2", "count": 1}],
             "reward": {"f_neutron_plasma": 2000}},
            {"id": "q7_trinium_coil", "title": "凯金锭与 9001K 凯金线圈", "desc": "单步高炉冶炼凯金锭并组装 9001K 凯金线圈（在 EBF 面板一键升级 4 线圈！）。",
             "targets": [{"kind": "item", "id": "trinium_ingot", "count": 8}, {"kind": "item", "id": "trinium_coil", "count": 4}],
             "reward": {"trinium_ingot": 12}},
            {"id": "q7_decay_am", "title": "衰变加速器与镅锭 (夜太美~)", "desc": "建造衰变加速器（后续阶段依旧重要！），嬗变产出首批镅锭 (Am)。",
             "targets": [{"kind": "building", "id": "decay_hastener", "count": 1}, {"kind": "item", "id": "americium_ingot", "count": 4}],
             "reward": {"americium_ingot": 8}},
            {"id": "q7_collider", "title": "超级粒子对撞机", "desc": "建造超级粒子对撞机，产出超铀元素、镅与高产中子等离子体！",
             "targets": [{"kind": "building", "id": "super_particle_collider", "count": 1}],
             "reward": {"f_neutron_plasma": 3000}},
            {"id": "q7_nanoforge", "title": "碳纳米蜂群 & 纳米锻炉 MK-I", "desc": "合成碳纳米蜂群并建造纳米锻炉 MK-I（纳米激光蚀刻机确信！）。",
             "targets": [{"kind": "item", "id": "carbon_nanoswarm", "count": 2}, {"kind": "building", "id": "nano_forge_mk1", "count": 1}],
             "reward": {"carbon_nanoswarm": 4}},
            {"id": "q7_eic", "title": "电力聚爆压缩机", "desc": "无需炸药！建造电力聚爆压缩机一步压制量子之星与中子反射板。",
             "targets": [{"kind": "building", "id": "electric_implosion_compressor", "count": 1}],
             "reward": {"quantum_star": 8}},
            {"id": "q7_void_zr_te", "title": "大型虚空采矿厂 · 锆与碲", "desc": "建造大型虚空采矿厂，采集木卫三/虚空专属稀有矿——锆粉 (Zr) 与碲粉 (Te)！",
             "targets": [{"kind": "building", "id": "large_void_miner", "count": 1}, {"kind": "item", "id": "zirconium_dust", "count": 6}, {"kind": "item", "id": "tellurium_dust", "count": 6}],
             "reward": {"zirconium_dust": 12, "tellurium_dust": 12}},
            {"id": "q7_small_op", "title": "集成矿石处理厂 (小 OP)", "desc": "建造 GTL10 著名的「小 OP」，2 号电路加水一步完成全部矿石处理！",
             "targets": [{"kind": "building", "id": "integrated_ore_processor", "count": 1}],
             "reward": {"naquadah_dust": 24, "samarium_dust": 12}},
            {"id": "q7_mega_abs_sc", "title": "巨型合金冶炼炉 & UV 超导体", "desc": "建造更大更强的巨型合金冶炼炉，一步熔炼 UV 超导体（富集硅岩凯金铕铿铀）！",
             "targets": [{"kind": "building", "id": "mega_alloy_blast_smelter", "count": 1}, {"kind": "item", "id": "uv_sc_ingot", "count": 8}],
             "reward": {"uv_sc_ingot": 12}},
            {"id": "q7_uv_gate", "title": "UV 湿件主机 & 10800K 三钛前夜", "desc": "在装配线合出 UV 湿件处理器主机，正式完成第 7 章 ZPM 时代迈向 UV 极限压！",
             "targets": [{"kind": "item", "id": "uv_circuit", "count": 2}, {"kind": "item", "id": "zpm_2a_energy_hatch", "count": 1}],
             "reward": {"uv_circuit": 2, "f_neutron_plasma": 4000}},
        ],
    }

    ch8_uv_stub: Dict[str, Any] = {
        "id": "ch8_uv",
        "index": 8,
        "tier": 8,
        "title": "第 8 章 · 极限压时代 UV",
        "sourceFile": "2366BEB7A81C122D.snbt",
        "status": "planned",
        "desc": "【已接入基础主线 · 下一阶段将按 2366BEB7A81C122D.snbt 深度还原全部 34 项整合包 UV 任务与渊狱合金线圈/核聚变 MK-III/中子素/PCB 工厂产线】当前可在科技树正常推进至 MAX+16。",
        "quests": [
            {"id": "q8_uv_preview", "title": "中子素与三钛线圈 (10800K)", "desc": "聚变合成中子素，建造超级冶炼炉与 10800K 三钛线圈。",
             "targets": [{"kind": "item", "id": "tritanium_coil", "count": 2}], "reward": {"neutronium_ingot": 8}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapters": [ch7_zpm, ch8_uv_stub],
    }
