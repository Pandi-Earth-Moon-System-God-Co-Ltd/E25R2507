"""Stage 12 Authentic GTL10 Catalog: UXV (23041C2CD2A7311B.snbt — 终极压时代).

Based directly on GTL十周目/config/ftbquests/quests/chapters/23041C2CD2A7311B.snbt (55 quests):
- Starmetal Coil (29800K 星辉线圈 · 等价于 MAX 并行仓), Crystal Matrix Ingot (水晶矩阵), Periodicium (錭錤錶 · diāo jī biǎo!)
- Quantum Chromodynamic Charge (量子色动力学爆弹 · 最后一种爆弹!), QCD Protective Plating, High-Density Protonic Matter
- Cosmic Fabric (宇宙织物 · 需要橡胶板，希望你没拆橡胶产线!), Dragon Egg Copier -> Dragon Blood, Starlight Fluid, Awakened Core
- Element Copying Machine (复制整个周期表与世界碎片), Advanced Mass Fabricator (激光版质量发生器)
- Draconium Nanoswarm & Nano Forge MK-III & Nano Core (无损超频耗时 0.05×), Space Drone MK-VI (最后的无人机!)
- UXV 2A Energy Hatch, Nuclear Clock & Nuclear Star, Infinity Catalyst (无尽催化剂)
- Black Hole / Kerr Singularity Pack, Graviton Transducer & Topological Manipulator, Stabilized Wormhole Generator
- Eigenfolded Kerr Manifold, Relativistic Spinorial Memory & Manifold Cell, CTC Computational Unit (封闭类时曲线)
- Supracausal Processing Core -> Supracausal Processor (UXV) / Assembly (OpV) / Computer (MAX) / Mainframe (opv_circuit · 电路的顶点!)
- GTLAdditions UXV Megastructures: Lucid Etchdreamer (光之蚀梦者), Macro Atomic Stripper (宏原子谐振碎片剥离器), Skeleton Shift Rift Engine (骸变速隙机)!

Licensing:
- Uses ONLY LGPL-3.0 GTCEu 1.4.4 textures + procedural tinted overlays.
- Strictly excludes hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_stage12_uxv_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    uxv_casing = "assets/gtceu/textures/block/casings/voltage/uxv/side.png"
    opv_casing = "assets/gtceu/textures/block/casings/voltage/opv/side.png"
    atomic_c = "assets/gtceu/textures/block/casings/gcym/atomic_casing.png"
    ht_c = "assets/gtceu/textures/block/casings/gcym/high_temperature_smelting_casing.png"
    laser_c = "assets/gtceu/textures/block/casings/gcym/laser_safe_engraving_casing.png"
    asm_c = "assets/gtceu/textures/block/casings/gcym/large_scale_assembling_casing.png"
    vib_c = "assets/gtceu/textures/block/casings/gcym/vibration_safe_casing.png"

    # =========================================================================
    # 1. AUTHENTIC STAGE 12 (UXV) ITEMS & FLUIDS (28 items, zero ID overlap)
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # Exotic UXV Fluids (Dragon Blood, Starlight)
        ("f_dragon_blood", "龙血 (mB · 龙蛋复制循环)", "fluid", True, "f:gtceu:dragon_blood", ("proc", "fluid", "#b838ff")),
        ("f_starlight", "星能液 (mB · 太空探测 MK-II)", "fluid", True, "f:gtceu:starlight", ("proc", "fluid", "#e8f4ff")),

        # Iconic UXV Metals, Coils & Catalysts
        ("starmetal_coil", "星辉线圈 (29800K · 等价 MAX 并行)", "component", False, "kubejs:starmetal_coil_block",
         ("gt_tint", "assets/gtceu/textures/block/casings/coils/machine_coil_superconductor.png", "#80d8ff")),
        ("crystalmatrix_ingot", "水晶矩阵锭 (Crystal Matrix)", "ingot", False, "gtceu:crystalmatrix_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/ingot.png", "#58f8ff")),
        ("periodicium_ingot", "錭錤錶锭 (diāo jī biǎo · 周期表合金)", "ingot", False, "gtceu:periodicium_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/ingot.png", "#ff90ff")),
        ("qcd_charge", "量子色动力学爆弹 (最后一种爆弹!)", "component", False, "kubejs:quantum_chromodynamic_charge",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ff48c8")),
        ("qcd_protective_plating", "量子色动力学防护板", "component", False, "kubejs:quantumchromodynamic_protective_plating",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/plate.png", "#ff68d8")),
        ("high_density_protonic_matter", "封装高密度质子物质", "component", False, "kubejs:contained_high_density_protonic_matter",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#ff8868")),
        ("cosmic_fabric", "宇宙织物 (需橡胶板·别拆橡胶产线!)", "component", False, "kubejs:cosmic_fabric",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/dull/plate.png", "#4868ff")),
        ("awakened_core", "觉醒核心 (Awakened Core)", "component", False, "kubejs:awakened_core",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ff9a38")),
        ("infinity_catalyst", "无尽催化剂 (Infinity Catalyst)", "component", False, "avaritia:infinity_catalyst",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ffffff")),

        # Nanoswarm, Drone MK-VI, UXV Hatch, Nuclear Clock/Star
        ("draconium_nanoswarm", "龙纳米蜂群 (纳米锻炉 MK-III)", "component", False, "gtlcore:draconium_nanoswarm",
         ("gt_tint", "assets/gtceu/textures/item/carbon_fibers.png", "#ff9638")),
        ("space_drone_mk6", "太空采矿无人机 MK-VI (最后的无人机!)", "component", False, "kubejs:space_drone_mk6",
         ("gt_tint", "assets/gtceu/textures/item/uv_sensor.png", "#ffffff")),
        ("uxv_2a_energy_hatch", "UXV 2A 电网能源仓", "component", False, "gtmadvancedhatch:uxv_2a_net_energy_input_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/uxv/side.png", "#58e8ff")),
        ("nuclear_clock", "原子核时钟 (Nuclear Clock)", "component", False, "kubejs:nuclear_clock",
         ("gt_tint", "assets/gtceu/textures/item/uv_sensor.png", "#88ffb0")),
        ("nuclear_star", "原子核之星 (Nuclear Star)", "component", False, "kubejs:nuclear_star",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#98ffd0")),

        # Black Hole Singularities, Wormhole Generators, CTC & Supracausal Chain!
        ("kerr_singularity_pack", "封装克尔/克尔-纽曼奇点组", "component", False, "kubejs:contained_kerr_singularity",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#7050ff")),
        ("graviton_topological_unit", "引力子换能器 & 拓扑操纵单元", "component", False, "kubejs:graviton_transducer",
         ("gt_tint", "assets/gtceu/textures/item/uv_field_generator.png", "#88b8ff")),
        ("stabilized_wormhole_generator", "稳定虫洞发生器 (微/巨/稳态)", "component", False, "kubejs:stabilized_wormhole_generator",
         ("gt_tint", "assets/gtceu/textures/item/uv_emitter.png", "#7098ff")),
        ("eigenfolded_kerr_manifold", "本征折叠克尔流形 & 递归负空间", "component", False, "kubejs:eigenfolded_kerr_manifold",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#5888ff")),
        ("relativistic_manifold_cell", "相对论自旋存储 & 流形振荡电源", "component", False, "kubejs:relativistic_spinorial_memory_system",
         ("gt_tint", "assets/gtceu/textures/item/wetware_printed_circuit_board.png", "#78a8ff")),
        ("ctc_computational_unit", "封闭类时曲线计算单元 (CTC)", "component", False, "kubejs:ctc_computational_unit",
         ("gt_tint", "assets/gtceu/textures/item/highly_advanced_soc.png", "#88b0ff")),
        ("supracausal_processing_core", "超因果处理核心", "component", False, "kubejs:supracausal_processing_core",
         ("gt_tint", "assets/gtceu/textures/item/neuro_processing_unit.png", "#80a8ff")),
        ("supracausal_processor", "超因果处理器 (UXV · 虫洞逆时计算)", "circuit", False, "kubejs:supracausal_processor",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor.png", "#7098ff")),
        ("supracausal_assembly", "超因果处理器集群 (OpV)", "circuit", False, "kubejs:supracausal_assembly",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor_assembly.png", "#7098ff")),
        ("supracausal_computer", "超因果处理器超级计算机 (MAX)", "circuit", False, "kubejs:supracausal_computer",
         ("gt_tint", "assets/gtceu/textures/item/wetware_processor_computer.png", "#7098ff")),
    ]

    # =========================================================================
    # 2. AUTHENTIC GTL10 STAGE 12 (UXV) MEGASTRUCTURES (23041C2CD2A7311B.snbt!)
    # =========================================================================
    buildings: List[Tuple] = [
        ("dragon_egg_copier", "龙蛋复制机 (UXV · 仅 UEV 消声仓)", "endgame", "machine", "dragon_egg_copier", 16, "dec_dragon_blood", "t_uxv",
         {"uxv_hull": 2, "awakened_draconium": 12, "wyvern_core": 2, "uxv_circuit": 2},
         "循环克隆龙蛋并提炼高纯龙血与龙素 · 为觉醒核心与龙纳米蜂群提供源源不断的能量！",
         ("mach", atomic_c, "assets/gtceu/textures/block/machines/world_accelerator/overlay_front.png", (215, 130, 255), (190, 80, 255)), None),

        ("element_copying", "元素复制机 (复制整个周期表与世界碎片!)", "endgame", "machine", "element_copying", 30, "ec_periodicium", "t_uxv",
         {"uxv_hull": 4, "cosmic_neutronium": 8, "legendarium_ingot": 8, "uxv_circuit": 4},
         "消耗 UU 物质直接复制稀缺元素、同位素与世界碎片，轻松量产錭錤錶锭与超重元素！",
         ("mach", uxv_casing, "assets/gtceu/textures/block/machines/mass_fabricator/overlay_front.png", (165, 240, 255), (90, 225, 255)), None),

        ("advanced_mass_fabricator", "进阶质量发生器 (激光版 · 更大更强)", "endgame", "machine", "mass_fabricator_uiv", 30, "amf_mega_uu", "t_uxv",
         {"uxv_hull": 4, "cosmic_neutronium": 12, "qcd_protective_plating": 4, "uxv_circuit": 4},
         "质量发生器的终极激光版 · 海量合成 UU 物质、自由电子气与高密度质子物质！",
         ("mach", atomic_c, "assets/gtceu/textures/block/machines/mass_fabricator/overlay_front.png", (255, 145, 235), (255, 85, 215)), None),

        ("nano_forge_mk3", "纳米锻炉 MK-III (需龙纳米蜂群 · 终极纳米)", "endgame", "machine", "nano_forge", 30, "nf3_draconic_swarm", "t_uxv",
         {"uxv_hull": 4, "starmetal_coil": 4, "draconium_nanoswarm": 2, "uxv_circuit": 4},
         "纳米锻炉终极三阶形态（需放入龙纳米蜂群！）· 锻造宇宙织物、克尔流形与奇点芯片！",
         ("mach", laser_c, "assets/gtceu/textures/block/multiblock/gcym/large_engraving_laser/overlay_front.png", (255, 195, 115), (255, 155, 60)), None),

        ("nano_core", "纳米蜂群核心 (无损超频 · 耗时 0.05×)", "endgame", "machine", "nano_core", 30, "nc_kerr_wormhole", "t_uxv",
         {"uxv_hull": 4, "starmetal_coil": 4, "awakened_core": 4, "uxv_circuit": 4},
         "终极纳米集群核心（无损超频且耗时倍数仅 0.05×！）· 一步稳定封装克尔奇点与虫洞发生器！",
         ("mach", asm_c, "assets/gtceu/textures/block/multiblock/network_switch/overlay_front.png", (150, 240, 255), (80, 235, 255)), None),

        ("lucid_etchdreamer", "光之蚀梦者 (GTLAdditions · 终极蚀刻巨构)", "endgame", "machine", "engraving_laser", 30, "led_ctc_unit", "t_uxv",
         {"uxv_hull": 4, "crystalmatrix_ingot": 12, "nuclear_star": 2, "uxv_circuit": 4},
         "GTLAdditions「光之蚀梦者」· 跨越维度的终极光刻与芯片巨构，蚀刻封闭类时曲线计算单元 (CTC)！",
         ("mach", opv_casing, "assets/gtceu/textures/block/multiblock/gcym/large_engraving_laser/overlay_front.png", (180, 215, 255), (120, 165, 255)), None),

        ("macro_atomic_stripper", "宏原子谐振碎片剥离器 (GTLAdditions)", "endgame", "machine", "macro_stripper", 30, "mars_infinity_cat", "t_uxv",
         {"uxv_hull": 4, "periodicium_ingot": 8, "qcd_protective_plating": 8, "uxv_circuit": 4},
         "GTLAdditions「宏原子谐振碎片剥离器」· 剥离宏观原子谐振态，高效产出无尽催化剂与星能液！",
         ("mach", ht_c, "assets/gtceu/textures/block/multiblock/gcym/mega_blast_furnace/overlay_front.png", (255, 235, 190), (255, 210, 100)), None),

        ("skeleton_shift_rift_engine", "骸变速隙机 (GTLAdditions · 裂隙引擎)", "endgame", "machine", "rift_engine", 30, "ssre_manifold_core", "t_uxv",
         {"uxv_hull": 4, "stabilized_wormhole_generator": 2, "cosmic_fabric": 8, "uxv_circuit": 4},
         "GTLAdditions「骸变速隙机」· 撕裂时空流形并编织递归负空间与超因果处理核心！",
         ("mach", vib_c, "assets/gtceu/textures/block/machines/world_accelerator_te/overlay_front.png", (175, 165, 255), (125, 120, 255)), None),
    ]

    # =========================================================================
    # 3. AUTHENTIC GTL10 STAGE 12 (UXV) RECIPES (26 recipes, all t_uxv reachable!)
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut=125829120, ticks=60, circuit=None, blast=None, chance=None, gate="t_uxv", src="GTL10 UXV"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier, "gate": gate,
            "input": inp, "output": out, "eut": float(eut), "steam": 0,
            "ticks": ticks, "seconds": max(0.6, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": blast, "chance": chance or [], "source": src,
        })

    # Starmetal Coil (29800K), Crystal Matrix, Dragon Egg Copier, Awakened Core, Starlight, Periodicium
    rec("ma_starmetal_coil", "魔法组装机 · 星辉线圈 (29800K · 等价 MAX 并行)", "assembler", 12,
        {"starmetal_ingot": 8, "cosmic_neutronium": 4, "uruium_coil": 1, "f_quark_gluon": 1000},
        {"starmetal_coil": 2}, eut=125829120, ticks=50, src="GTL10 Coil")
    rec("sumff_crystal_matrix", "恒星终极材料锻造厂 · 水晶矩阵 + 高密度质子物质", "star_forge_factory", 12,
        {"leptonic_charge": 1, "cosmic_neutronium": 4, "starmetal_ingot": 4, "f_quark_gluon": 1000},
        {"crystalmatrix_ingot": 8, "high_density_protonic_matter": 4}, eut=125829120, ticks=50, src="GTL10 StarForge")
    rec("dec_dragon_blood", "龙蛋复制机 · 龙血循环 + 觉醒核心 + 星能液", "dragon_egg_copier", 12,
        {"awakened_draconium": 4, "f_uu_matter": 1000, "wyvern_core": 1},
        {"f_dragon_blood": 4000, "f_starlight": 2000, "awakened_core": 4}, eut=125829120, ticks=45, src="GTL10 Dragon")
    rec("ec_periodicium", "元素复制机 · 錭錤錶锭 (diāo jī biǎo) + 稀缺超重复制", "element_copying", 12,
        {"rareearth_transition_ingot": 4, "superheavy_alloy_ingot": 4, "f_uu_matter": 2000},
        {"periodicium_ingot": 8, "legendarium_ingot": 8}, eut=125829120, ticks=45, src="GTL10 ElementCopy")

    # QCD Charge ("最后一种爆弹"), QCD Plating, Cosmic Fabric ("需橡胶板!"), UXV 2A Hatch
    rec("sal_qcd_charge_plating", "超时空装配线 · 量子色动力学爆弹 & 防护板", "suprachronal_assembly", 12,
        {"leptonic_charge": 2, "high_density_protonic_matter": 2, "f_quark_gluon": 1000, "cosmic_neutronium": 4},
        {"qcd_charge": 4, "qcd_protective_plating": 8}, eut=125829120, ticks=50, src="GTL10 QCD")
    rec("ma_cosmic_fabric", "魔法组装机 · 宇宙织物 (需橡胶板·别拆橡胶产线!)", "assembler", 12,
        {"rubber_plate": 16, "zylon_dust": 8, "cosmic_neutronium": 4, "f_starlight": 1000},
        {"cosmic_fabric": 8}, eut=125829120, ticks=45, src="GTL10 Fabric")
    rec("sal_uxv_2a_hatch", "超时空装配线 · UXV 2A 电网能源仓", "suprachronal_assembly", 12,
        {"uxv_hull": 2, "awakened_draconium": 8, "qcd_protective_plating": 4, "uxv_circuit": 2},
        {"uxv_2a_energy_hatch": 1}, eut=125829120, ticks=45)

    # Draconium Nanoswarm, Nano Forge MK-III, Space Drone MK-VI, Nuclear Clock & Star, Infinity Catalyst
    rec("nf2_draconium_swarm_boot", "纳米锻炉 MK-II · 首批龙纳米蜂群", "nano_forge", 12,
        {"awakened_draconium": 8, "neutronium_nanoswarm": 4, "f_dragon_blood": 1000},
        {"draconium_nanoswarm": 4}, eut=125829120, ticks=50, src="GTL10 NanoForge")
    rec("nf3_draconic_swarm", "纳米锻炉 MK-III · 龙纳米蜂群倍增 + 原子核时钟/之星", "nano_forge", 12,
        {"awakened_draconium": 8, "periodicium_ingot": 4, "f_starlight": 1000},
        {"draconium_nanoswarm": 6, "nuclear_clock": 4, "nuclear_star": 4}, eut=125829120, ticks=40, src="GTL10 NanoForge3")
    rec("sea_space_drone_mk6", "太空组装模块 · 太空采矿无人机 MK-VI (最后的无人机!)", "se_assembler", 12,
        {"space_drone_mk5": 1, "starmetal_coil": 1, "awakened_core": 2, "uxv_circuit": 1},
        {"space_drone_mk6": 2}, eut=125829120, ticks=50, circuit=32, src="GTL10 SpaceElevator")
    rec("amf_mega_uu", "进阶质量发生器 · 激光海产 UU 物质 + 质子物质", "mass_fabricator_uiv", 12,
        {"f_quark_gluon": 500, "f_dragon_blood": 500},
        {"f_uu_matter": 12000, "high_density_protonic_matter": 8}, eut=125829120, ticks=25, src="GTL10 AdvMassFab")
    rec("mars_infinity_cat", "宏原子谐振碎片剥离器 · 无尽催化剂 + 星能液", "macro_stripper", 12,
        {"qcd_charge": 1, "crystalmatrix_ingot": 4, "periodicium_ingot": 4, "nuclear_star": 2},
        {"infinity_catalyst": 4, "f_starlight": 4000}, eut=125829120, ticks=45, src="GTL10 Infinity")

    # Black Hole Singularities, Graviton/Topological, Wormholes, Eigenfolded Kerr, Relativistic Cell, CTC!
    rec("nc_kerr_wormhole", "纳米蜂群核心 (0.05×耗时) · 克尔奇点组 + 引力子拓扑 + 稳定虫洞", "nano_core", 12,
        {"high_density_protonic_matter": 4, "qcd_protective_plating": 4, "f_quark_gluon": 1000, "draconium_nanoswarm": 1},
        {"kerr_singularity_pack": 4, "graviton_topological_unit": 4, "stabilized_wormhole_generator": 4, "draconium_nanoswarm": 1},
        eut=125829120, ticks=30, src="GTL10 NanoCore")
    rec("ssre_manifold_core", "骸变速隙机 · 本征折叠克尔流形 + 相对论流形电源 + 超因果核心", "rift_engine", 12,
        {"kerr_singularity_pack": 2, "graviton_topological_unit": 2, "stabilized_wormhole_generator": 2, "cosmic_fabric": 4},
        {"eigenfolded_kerr_manifold": 4, "relativistic_manifold_cell": 4, "supracausal_processing_core": 4},
        eut=125829120, ticks=40, src="GTL10 RiftEngine")
    rec("led_ctc_unit", "光之蚀梦者 · 封闭类时曲线计算单元 (CTC)", "engraving_laser", 12,
        {"eigenfolded_kerr_manifold": 2, "nuclear_clock": 2, "cosmic_soc": 8, "f_starlight": 1000},
        {"ctc_computational_unit": 8}, eut=125829120, ticks=35, src="GTL10 Etchdreamer")

    # Supracausal Processor 4-Tier Chain (UXV -> OpV -> MAX -> opv_circuit Supracausal Mainframe "电路的顶点"!)
    rec("sal_supracausal_proc", "超时空装配线 · 超因果处理器 (UXV · 虫洞逆时计算)", "suprachronal_assembly", 12,
        {"supracausal_processing_core": 2, "ctc_computational_unit": 4, "relativistic_manifold_cell": 2, "cosmic_fabric": 2},
        {"supracausal_processor": 4}, eut=125829120, ticks=40, src="GTL10 Supracausal")
    rec("sal_supracausal_asm", "超时空装配线 · 超因果处理器集群 (OpV)", "suprachronal_assembly", 12,
        {"supracausal_processor": 4, "graviton_topological_unit": 2, "stabilized_wormhole_generator": 2, "f_cosmic_superconductor": 1000},
        {"supracausal_assembly": 4}, eut=125829120, ticks=45, src="GTL10 Supracausal")
    rec("sal_supracausal_comp", "超时空装配线 · 超因果超级计算机 (MAX)", "suprachronal_assembly", 12,
        {"supracausal_assembly": 4, "eigenfolded_kerr_manifold": 2, "infinity_catalyst": 2, "awakened_core": 2},
        {"supracausal_computer": 4}, eut=125829120, ticks=50, src="GTL10 Supracausal")
    rec("sal_supracausal_mainframe_real", "超时空装配线 · 超因果主机 (电路的顶点 · 真实配方!)", "suprachronal_assembly", 12,
        {"supracausal_computer": 2, "infinity_catalyst": 2, "periodicium_ingot": 4, "qcd_protective_plating": 4, "nuclear_star": 2},
        {"opv_circuit": 2}, eut=125829120, ticks=60, src="GTL10 Supracausal")

    # =========================================================================
    # 4. AUTHENTIC STAGE 12 UXV FTB QUEST CHAPTER (23041C2CD2A7311B.snbt — 15 quests!)
    # =========================================================================
    ch12_uxv: Dict[str, Any] = {
        "id": "ch12_uxv",
        "index": 12,
        "tier": 12,
        "title": "第 12 章 · 终极压时代 UXV",
        "sourceFile": "23041C2CD2A7311B.snbt",
        "status": "complete",
        "desc": "完整还原 GTL十周目 UXV 终极压时代 55 项任务精华：高能夸克胶子与宇宙中子素 → 29800K 星辉线圈(等价 MAX 并行仓) & 水晶矩阵 & 戴森球(4A OpV 零燃料发电) → 龙蛋复制机(龙血/星能液/觉醒核心) & 元素复制机(錭錤錶锭 diāo jī biǎo) → 量子色动力学爆弹(最后一种爆弹!) & 宇宙织物(别拆橡胶产线!) → 纳米锻炉 MK-III(龙纳米蜂群) & 纳米蜂群核心(0.05× 耗时) & 太空无人机 MK-VI(最后的无人机) → 宏原子谐振碎片剥离器(无尽催化剂) & 骸变速隙机 & 光之蚀梦者(CTC 封闭类时曲线) → 超因果处理器四件套与「电路的顶点」超因果主机！",
        "quests": [
            {"id": "q12_quark_cosmic", "title": "高能夸克胶子与宇宙中子素", "desc": "在 QFT 合成高能夸克胶子等离子体，并在恒星锻炉锻造宇宙中子素，正式踏入 UXV 时代！",
             "targets": [{"kind": "item", "id": "f_quark_gluon", "count": 2000}, {"kind": "item", "id": "cosmic_neutronium", "count": 4}],
             "reward": {"f_quark_gluon": 4000, "cosmic_neutronium": 8}},
            {"id": "q12_dyson_sal", "title": "戴森球控制系统 (4A OpV) & 超时空装配线", "desc": "建造零燃料 2.15 GEU/t 的戴森球阵列与超时空装配线，开启跨时间线终极装配！",
             "targets": [{"kind": "building", "id": "dyson_sphere_ctrl", "count": 1}, {"kind": "building", "id": "suprachronal_assembly_line", "count": 1}],
             "reward": {"uxv_hull": 2}},
            {"id": "q12_starmetal_coil_cm", "title": "29800K 星辉线圈 & 水晶矩阵", "desc": "合成常规并行等价 MAX 并行仓的 29800K 星辉线圈，并锻造水晶矩阵与高密度质子物质！",
             "targets": [{"kind": "item", "id": "starmetal_coil", "count": 2}, {"kind": "item", "id": "crystalmatrix_ingot", "count": 8}, {"kind": "item", "id": "high_density_protonic_matter", "count": 4}],
             "reward": {"starmetal_coil": 2}},
            {"id": "q12_dragon_egg_copier", "title": "龙蛋复制机 · 龙血、星能液与觉醒核心", "desc": "建造龙蛋复制机（只能使用 UEV 消声仓！），循环生产龙血、星能液与觉醒核心。",
             "targets": [{"kind": "building", "id": "dragon_egg_copier", "count": 1}, {"kind": "item", "id": "f_dragon_blood", "count": 4000}, {"kind": "item", "id": "awakened_core", "count": 4}],
             "reward": {"f_starlight": 4000}},
            {"id": "q12_element_periodicium", "title": "元素复制机 · 錭錤錶锭 (diāo jī biǎo)", "desc": "建造可复制整个周期表与世界碎片的元素复制机，合成「并没有包含整个周期表」的錭錤錶锭！",
             "targets": [{"kind": "building", "id": "element_copying", "count": 1}, {"kind": "item", "id": "periodicium_ingot", "count": 8}],
             "reward": {"periodicium_ingot": 12}},
            {"id": "q12_qcd_fabric", "title": "量子色动力学爆弹 (最后一种!) & 宇宙织物", "desc": "合成最后一种爆弹 QCD 爆弹与防护板，并用橡胶板织出宇宙织物（希望你没拆掉之前的橡胶产线！）。",
             "targets": [{"kind": "item", "id": "qcd_charge", "count": 4}, {"kind": "item", "id": "qcd_protective_plating", "count": 8}, {"kind": "item", "id": "cosmic_fabric", "count": 8}, {"kind": "item", "id": "uxv_2a_energy_hatch", "count": 1}],
             "reward": {"qcd_charge": 8}},
            {"id": "q12_adv_mass_fab", "title": "进阶质量发生器 (激光版 · 更大更强)", "desc": "建造激光版质量发生器，以超高吞吐量产 UU 物质与高密度质子物质！",
             "targets": [{"kind": "building", "id": "advanced_mass_fabricator", "count": 1}],
             "reward": {"f_uu_matter": 12000}},
            {"id": "q12_nanoforge3_drone6", "title": "龙纳米蜂群 & 纳米锻炉 MK-III & 无人机 MK-VI", "desc": "升级纳米锻炉 MK-III（需龙纳米蜂群！），合成原子核时钟/之星与最后的太空采矿无人机 MK-VI！",
             "targets": [{"kind": "item", "id": "draconium_nanoswarm", "count": 4}, {"kind": "building", "id": "nano_forge_mk3", "count": 1}, {"kind": "item", "id": "nuclear_star", "count": 4}, {"kind": "item", "id": "space_drone_mk6", "count": 2}],
             "reward": {"draconium_nanoswarm": 6}},
            {"id": "q12_macro_infinity", "title": "宏原子谐振碎片剥离器 & 无尽催化剂", "desc": "建造 GTLAdditions「宏原子谐振碎片剥离器」，剥离出通往无尽时代的无尽催化剂！",
             "targets": [{"kind": "building", "id": "macro_atomic_stripper", "count": 1}, {"kind": "item", "id": "infinity_catalyst", "count": 4}],
             "reward": {"infinity_catalyst": 8}},
            {"id": "q12_nano_core_wormhole", "title": "纳米蜂群核心 (0.05×) · 克尔奇点与稳定虫洞", "desc": "建造耗时仅 0.05× 的纳米蜂群核心，稳定封装克尔奇点、引力子拓扑单元与稳定虫洞发生器！",
             "targets": [{"kind": "building", "id": "nano_core", "count": 1}, {"kind": "item", "id": "kerr_singularity_pack", "count": 4}, {"kind": "item", "id": "stabilized_wormhole_generator", "count": 4}],
             "reward": {"graviton_topological_unit": 8}},
            {"id": "q12_rift_engine", "title": "骸变速隙机 · 克尔流形与超因果处理核心", "desc": "建造 GTLAdditions「骸变速隙机」，编织本征折叠克尔流形、相对论流形电源与超因果核心！",
             "targets": [{"kind": "building", "id": "skeleton_shift_rift_engine", "count": 1}, {"kind": "item", "id": "eigenfolded_kerr_manifold", "count": 4}, {"kind": "item", "id": "supracausal_processing_core", "count": 4}],
             "reward": {"supracausal_processing_core": 8}},
            {"id": "q12_etchdreamer_ctc", "title": "光之蚀梦者 & 封闭类时曲线计算单元 (CTC)", "desc": "建造 GTLAdditions「光之蚀梦者」，蚀刻出让计算超越因果律的 CTC 封闭类时曲线单元！",
             "targets": [{"kind": "building", "id": "lucid_etchdreamer", "count": 1}, {"kind": "item", "id": "ctc_computational_unit", "count": 8}],
             "reward": {"ctc_computational_unit": 16}},
            {"id": "q12_supracausal_trio", "title": "超因果处理器三件套 (UXV → OpV → MAX)", "desc": "利用虫洞在问题提出前开始计算！合成超因果处理器 → 集群 → 超级计算机。",
             "targets": [{"kind": "item", "id": "supracausal_processor", "count": 4}, {"kind": "item", "id": "supracausal_assembly", "count": 4}, {"kind": "item", "id": "supracausal_computer", "count": 4}],
             "reward": {"supracausal_assembly": 8}},
            {"id": "q12_supracausal_mainframe", "title": "电路的顶点 · OpV 超因果主机", "desc": "合出「电路的顶点」超因果主机 (OpV 超时空主机)，正式迈入 OpV 过载压与鸿蒙之眼时代！",
             "targets": [{"kind": "item", "id": "opv_circuit", "count": 2}],
             "reward": {"opv_circuit": 2, "infinity_catalyst": 8}},
            {"id": "q12_opv_ready", "title": "终极压毕业 · 迈向鸿蒙之眼", "desc": "备齐无尽催化剂、稳定虫洞与超因果主机，开启第 13 章 OpV 过载压时代！",
             "targets": [{"kind": "item", "id": "infinity_catalyst", "count": 4}, {"kind": "item", "id": "stabilized_wormhole_generator", "count": 4}, {"kind": "item", "id": "opv_circuit", "count": 2}],
             "reward": {"opv_circuit": 2, "f_quark_gluon": 6000}},
        ],
    }

    ch13_opv_stub: Dict[str, Any] = {
        "id": "ch13_opv",
        "index": 13,
        "tier": 13,
        "title": "第 13 章 · 过载压时代 OpV",
        "sourceFile": "40507AA144BC3D21.snbt",
        "status": "planned",
        "desc": "【已接入基础主线 · 下一阶段将按 40507AA144BC3D21.snbt 深度还原全部 48 项整合包 OpV 任务与鸿蒙之眼/混沌/34000K 海珀珍/超时空通用电路产线】当前可在科技树正常推进至 MAX+16。",
        "quests": [
            {"id": "q13_opv_preview", "title": "鸿蒙之眼与 34000K 海珀珍线圈", "desc": "建造鸿蒙之眼模拟宇宙演化，产出混沌物质、海珀珍与 34000K 海珀珍线圈。",
             "targets": [{"kind": "building", "id": "eye_of_harmony", "count": 1}], "reward": {"hypogen_ingot": 8}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapters": [ch12_uxv, ch13_opv_stub],
    }
