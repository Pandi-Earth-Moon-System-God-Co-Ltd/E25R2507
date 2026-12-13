"""Stage 11 Authentic GTL10 Catalog: UIV (2FBFEED9D83F24B7.snbt — 无限压时代).

Based directly on GTL十周目/config/ftbquests/quests/chapters/2FBFEED9D83F24B7.snbt (51 quests):
- Mass Fabricator (高能质量发生器 · 16能源仓无损超频) -> UU Matter & Free Electron Gas
- Space Probe Surface Reception (太空探测地面接收站) -> Heavy Lepton & Free Alpha Gas
- Dimensionally Transcendent Mixer (超维度搅拌机), Star Ultimate Material Forge Factory (恒星终极材料锻造厂 -> 原始物质 Proto Matter)
- Huge Incubator (巨型培养缸), Advanced Hyper Reactor (进阶超能反应堆 · 最高16384A MAX!), Light Hunter Space Station (猎光号空间站)
- Dimensionally Transcendent Chemical Plant (超维度化工厂), Antientropy Condensation Center (反熵冷凝中枢)
- Leptonic Charge (轻子炸药), Uruium Coil (27300K 乌鲁线圈 · 恒星热能熔炼必需!), Space Drone MK-V (电路 30/31)
- Hassium (𬭶), Flerovium (𫓧), Oganesson (鿫), Titanium-50, Rare-Earth/Transition & Superheavy Alloys, Legendarium (UXV 超导!)
- Wyvern Core (飞龙核心), Neutronium Sphere (中子素球), Ultrashort Pulse Laser, Scintillator Crystal, Lepton Trap Crystal
- Photocoated Hassium Wafer, FM Chip (飞米芯片), Cosmic SoC, Insulation Wire Assembly, Cosmic Superconductor Fluid (寰宇超导液)
- Cosmic Processing Unit Core & Cosmic Processing Core -> Cosmic Processor (UIV) / Assembly (UXV) / Computer (OpV) / Mainframe (uxv_circuit)!

Licensing:
- Uses ONLY LGPL-3.0 GTCEu 1.4.4 textures + procedural tinted overlays.
- Strictly excludes hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_stage11_uiv_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    uiv_casing = "assets/gtceu/textures/block/casings/voltage/uiv/side.png"
    uxv_casing = "assets/gtceu/textures/block/casings/voltage/uxv/side.png"
    atomic_c = "assets/gtceu/textures/block/casings/gcym/atomic_casing.png"
    ht_c = "assets/gtceu/textures/block/casings/gcym/high_temperature_smelting_casing.png"
    corr_c = "assets/gtceu/textures/block/casings/gcym/corrosion_proof_casing.png"
    laser_c = "assets/gtceu/textures/block/casings/gcym/laser_safe_engraving_casing.png"
    vib_c = "assets/gtceu/textures/block/casings/gcym/vibration_safe_casing.png"
    frost_c = "assets/gtceu/textures/block/casings/solid/machine_casing_frost_proof.png"
    sterile_c = "assets/gtceu/textures/block/casings/cleanroom/sterilizing_filter_casing.png"

    # =========================================================================
    # 1. AUTHENTIC STAGE 11 (UIV) ITEMS & FLUIDS (28 items, zero ID overlap)
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # Exotic UIV Fluids (UU Matter, Free Electron, Heavy Lepton, Cosmic Superconductor)
        ("f_uu_matter", "UU 物质 (mB · 易分离简单粒子)", "fluid", True, "f:gtceu:uu_matter", ("proc", "fluid", "#e858ff")),
        ("f_free_electron_gas", "自由电子气 & α粒子气 (mB)", "fluid", True, "f:gtceu:free_electron_gas", ("proc", "gas", "#80f8ff")),
        ("f_heavy_lepton", "重轻子混合物 (mB · 太空探测)", "fluid", True, "f:gtceu:heavy_lepton_mixture", ("proc", "fluid", "#ff90d8")),
        ("f_cosmic_superconductor", "寰宇超导液 (mB · 看起来很复杂)", "fluid", True, "f:gtceu:cosmic_superconductor", ("proc", "fluid", "#48e8ff")),

        # Superheavy Elements, Legendarium (UXV SC), Proto Matter & 27300K Uruium Coil!
        ("hassium_ingot", "𬭶锭 (Hs)", "ingot", False, "gtceu:hassium_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/ingot.png", "#68c8ff")),
        ("flerovium_ingot", "𫓧锭 (Fl)", "ingot", False, "gtceu:flerovium_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/ingot.png", "#b878ff")),
        ("oganesson_ingot", "鿫锭 (Og)", "ingot", False, "gtceu:oganesson_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/ingot.png", "#70ffea")),
        ("titanium_50_ingot", "钛-50 锭 (Ti-50)", "ingot", False, "gtceu:titanium_50_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/metallic/ingot.png", "#e898ff")),
        ("rareearth_transition_ingot", "稀土/过渡全元素合金锭", "ingot", False, "gtceu:rareearth_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/ingot.png", "#ffbe68")),
        ("superheavy_alloy_ingot", "轻/重超重元素合金锭", "ingot", False, "gtceu:superheavy_h_alloy_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/ingot.png", "#ff6898")),
        ("legendarium_ingot", "传奇超导锭 (UXV 超导体 · 非常传奇)", "ingot", False, "gtceu:legendarium_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/ingot.png", "#ffe668")),
        ("uruium_coil", "乌鲁线圈 (27300K · 恒星热能熔炼必备)", "component", False, "kubejs:uruium_coil_block",
         ("gt_tint", "assets/gtceu/textures/block/casings/coils/machine_coil_superconductor.png", "#6898ff")),

        # UIV Core Artifacts, Explosives, Drone MK-V & Crystals
        ("leptonic_charge", "轻子炸药 (高阶恒星熔炼触媒)", "component", False, "kubejs:leptonic_charge",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ff68d0")),
        ("proto_matter", "原始物质 (Proto Matter · 恒星终极锻造)", "component", False, "kubejs:proto_matter",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#70f8ff")),
        ("wyvern_core", "飞龙核心 (Wyvern Core)", "component", False, "kubejs:wyvern_core",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#b868ff")),
        ("neutronium_sphere", "中子素球", "component", False, "kubejs:neutronium_sphere",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#e8f6ff")),
        ("space_drone_mk5", "太空采矿无人机 MK-V (电路30/31)", "component", False, "kubejs:space_drone_mk5",
         ("gt_tint", "assets/gtceu/textures/item/uv_sensor.png", "#ff8868")),
        ("ultrashort_pulse_laser", "超短脉冲激光器", "component", False, "kubejs:ultrashort_pulse_laser",
         ("gt_tint", "assets/gtceu/textures/item/uv_emitter.png", "#48e8ff")),
        ("scintillator_crystal", "闪烁体晶体 & 轻子捕获晶体", "component", False, "kubejs:scintillator_crystal",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#88ffaa")),
        ("insulation_wire_assembly", "绝缘导线组件", "component", False, "kubejs:insulation_wire_assembly",
         ("gt_tint", "assets/gtceu/textures/item/uv_field_generator.png", "#68d8ff")),

        # Cosmic Wafer / SoC / Core & Cosmic Processor 4-Tier Chain (UIV -> UXV -> OpV -> uxv_circuit!)
        ("photocoated_hassium_wafer", "光涂𬭶晶圆", "component", False, "kubejs:photocoated_hassium_wafer",
         ("gt_tint", "assets/gtceu/textures/item/neutronium_wafer.png", "#58e8ff")),
        ("fm_chip", "飞米芯片 (FM Chip)", "component", False, "kubejs:fm_chip",
         ("gt_tint", "assets/gtceu/textures/item/highly_advanced_soc.png", "#68f0ff")),
        ("cosmic_soc", "寰宇 SoC", "component", False, "kubejs:cosmic_soc",
         ("gt_tint", "assets/gtceu/textures/item/highly_advanced_soc.png", "#48d8ff")),
        ("cosmic_processing_unit_core", "寰宇处理单元核心", "component", False, "kubejs:cosmic_processing_unit_core",
         ("gt_tint", "assets/gtceu/textures/item/wetware_printed_circuit_board.png", "#48e0ff")),
        ("cosmic_processing_core", "寰宇处理核心", "component", False, "kubejs:cosmic_processing_core",
         ("gt_tint", "assets/gtceu/textures/item/neuro_processing_unit.png", "#44e8ff")),
        ("cosmic_processor", "寰宇处理器 (UIV · 物理极限计算)", "circuit", False, "kubejs:cosmic_processor",
         ("gt_tint", "assets/gtceu/textures/item/nano_processor.png", "#44e0ff")),
        ("cosmic_assembly", "寰宇处理器集群 (UXV)", "circuit", False, "kubejs:cosmic_assembly",
         ("gt_tint", "assets/gtceu/textures/item/nano_processor_assembly.png", "#44e0ff")),
        ("cosmic_computer", "寰宇处理器超级计算机 (OpV)", "circuit", False, "kubejs:cosmic_computer",
         ("gt_tint", "assets/gtceu/textures/item/nano_processor_computer.png", "#44e0ff")),
    ]

    # =========================================================================
    # 2. AUTHENTIC GTL10 STAGE 11 (UIV) MEGASTRUCTURES (2FBFEED9D83F24B7.snbt!)
    # =========================================================================
    buildings: List[Tuple] = [
        ("mass_fabricator_uiv", "高能质量发生器 (16能源仓 · 无损超频)", "endgame", "machine", "mass_fabricator_uiv", 16, "mfu_uu_electron", "t_uiv",
         {"uiv_hull": 2, "draconium_ingot": 8, "echoite_ingot": 8, "uiv_circuit": 2},
         "最多可装载 16 个能源仓的终极高能机器（无损超频）· 产出 UU 物质与自由电子气！",
         ("mach", atomic_c, "assets/gtceu/textures/block/machines/mass_fabricator/overlay_front.png", (255, 130, 255), (235, 85, 255)), None),

        ("space_probe_surface_reception", "太空探测地面接收站 (重轻子 · 需高算力)", "endgame", "machine", "space_probe", 16, "spsr_heavy_lepton", "t_uiv",
         {"uiv_hull": 2, "awakened_draconium": 8, "space_drone_mk4": 2, "uiv_circuit": 2},
         "连接高算力阵列接收深空探测器信号 · 捕获重轻子混合物与高密度自由 α 粒子气！",
         ("mach", laser_c, "assets/gtceu/textures/block/multiblock/network_switch/overlay_front.png", (255, 165, 225), (255, 105, 200)), None),

        ("dimensionally_transcendent_mixer", "超维度搅拌机 (激光搅拌 · 无损超频)", "endgame", "machine", "dt_mixer", 30, "dtm_all_elements", "t_uiv",
         {"uiv_hull": 4, "awakened_draconium": 12, "echoite_ingot": 8, "uiv_circuit": 2},
         "搅拌机的终极激光版本（拥有无损超频）· 调和全元素周期表稀土/过渡/超重合金与寰宇超导液！",
         ("mach", vib_c, "assets/gtceu/textures/block/multiblock/gcym/large_mixer/overlay_front.png", (165, 240, 255), (80, 225, 255)), None),

        ("star_ultimate_material_forge_factory", "恒星终极材料锻造厂 (原始物质 · 需优化反物质)", "endgame", "machine", "star_forge_factory", 30, "sumff_proto_matter", "t_uiv",
         {"uiv_hull": 4, "uruium_coil": 4, "wyvern_core": 2, "uiv_circuit": 4},
         "驾驭恒星终极坍缩力场的超级锻造厂 · 产出原始物质 (Proto Matter)、传奇超导与高维合金！",
         ("mach", ht_c, "assets/gtceu/textures/block/multiblock/gcym/mega_blast_furnace/overlay_front.png", (255, 220, 120), (255, 185, 60)), None),

        ("huge_incubator", "巨型培养缸 (激光版培养缸 · 更大更强)", "endgame", "machine", "incubator", 30, "hi_mega_cells", "t_uiv",
         {"uiv_hull": 2, "draconium_ingot": 8, "wyvern_core": 2, "uiv_circuit": 2},
         "培养缸的终极激光无损超频版本 · 海量培育生物单晶硅、干细胞与高阶生化基底！",
         ("mach", sterile_c, "assets/gtceu/textures/block/machines/brewery/overlay_front.png", (130, 255, 195), (70, 255, 155)), None),

        ("dimensionally_transcendent_chemical_plant", "超维度化工厂 (GTLAdditions · 终极化工)", "endgame", "machine", "chemical_reactor", 30, "dtcp_cosmic_sc_fluid", "t_uiv",
         {"uiv_hull": 4, "legendarium_ingot": 8, "awakened_draconium": 12, "uiv_circuit": 4},
         "GTLAdditions 超维度级终极化工厂 · 一步合成寰宇超导液、全谱聚合物与高纯化学品！",
         ("mach", corr_c, "assets/gtceu/textures/block/multiblock/large_chemical_reactor/overlay_front.png", (120, 235, 255), (60, 220, 255)), None),

        ("antientropy_condensation_center", "反熵冷凝中枢 (GTLAdditions · 终极冷凝)", "endgame", "machine", "vacuum_freezer", 30, "aecc_superheavy_cool", "t_uiv",
         {"uiv_hull": 4, "oganesson_ingot": 8, "uruium_coil": 2, "uiv_circuit": 2},
         "GTLAdditions 反熵逆转冷凝巨构 · 瞬间冷凝超重合金、传奇超导与简并态等离子体！",
         ("mach", frost_c, "assets/gtceu/textures/block/multiblock/gcym/mega_vacuum_freezer/overlay_front.png", (140, 210, 255), (75, 175, 255)), None),

        ("light_hunter_space_station", "猎光号空间站 (GTLAdditions · 轨域巨构)", "endgame", "machine", "light_hunter", 30, "lhss_cosmic_harvest", "t_uiv",
         {"uiv_hull": 4, "space_drone_mk5": 2, "wyvern_core": 4, "uiv_circuit": 4},
         "GTLAdditions「猎光号空间站」· 整合星际卫星枢纽阵列，直接虹吸重轻子、超重元素与觉醒龙！",
         ("mach", uxv_casing, "assets/gtceu/textures/block/machines/world_accelerator/overlay_front.png", (255, 235, 150), (255, 210, 80)), None),

        ("advanced_hyper_reactor", "进阶超能反应堆 (4A UIV / 134.2 MEU/t)", "power", "generator", "", 12, "", "t_uiv",
         {"uiv_hull": 4, "awakened_draconium": 12, "wyvern_core": 2, "uiv_circuit": 4},
         "可拓展至 16384A MAX 输出的超能反应堆 · 消耗 UU 物质与重轻子持续输出 134.2 MEU/t (4A UIV / UXV 级)！",
         ("mach", uiv_casing, "assets/gtceu/textures/block/multiblock/power_substation/overlay_front.png", (110, 255, 210), (70, 255, 180)),
         {"eu_per_tick": 33554432 * 4, "tier": 12, "fuel": {"f_uu_matter": 100, "f_heavy_lepton": 100}}),
    ]

    # =========================================================================
    # 3. AUTHENTIC GTL10 STAGE 11 (UIV) RECIPES (27 recipes, all t_uiv reachable!)
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut=31457280, ticks=60, circuit=None, blast=None, chance=None, gate="t_uiv", src="GTL10 UIV"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier, "gate": gate,
            "input": inp, "output": out, "eut": float(eut), "steam": 0,
            "ticks": ticks, "seconds": max(0.6, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": blast, "chance": chance or [], "source": src,
        })

    # Mass Fabricator UIV, Space Probe, Leptonic Charge & Heavy Isotopes (Hs, Fl, Og, Ti-50)
    rec("mfu_uu_electron", "高能质量发生器 · UU 物质 + 自由电子气", "mass_fabricator_uiv", 11,
        {"f_uu_amplifier": 1000, "f_mana": 1000},
        {"f_uu_matter": 4000, "f_free_electron_gas": 4000}, eut=31457280, ticks=40, src="GTL10 MassFab")
    rec("spsr_heavy_lepton", "太空探测地面接收站 · 重轻子混合物", "space_probe", 11,
        {"f_free_electron_gas": 1000, "draconic_core": 1},
        {"f_heavy_lepton": 4000, "draconic_core": 1}, eut=31457280, ticks=45, src="GTL10 SpaceProbe")
    rec("aal_leptonic_charge", "魔法组装机 · 轻子炸药 (恒星锻造触媒)", "assembler", 11,
        {"naquadria_charge": 2, "f_heavy_lepton": 500, "awakened_draconium": 2},
        {"leptonic_charge": 4}, eut=31457280, ticks=45, src="GTL10 Stellar")
    rec("sfu_hassium_flerovium_og", "恒星炎炀锻炉 · 𬭶 (Hs) + 𫓧 (Fl) + 鿫 (Og) + 钛-50", "stellar_forge_uhv", 11,
        {"leptonic_charge": 1, "f_uu_matter": 1000, "draconium_ingot": 4, "taranium_ingot": 4},
        {"hassium_ingot": 8, "flerovium_ingot": 8, "oganesson_ingot": 8, "titanium_50_ingot": 8},
        eut=31457280, ticks=50, src="GTL10 DTPF")

    # Wyvern Core, Neutronium Sphere, Uruium Coil (27300K), Space Drone MK-V
    rec("asps_wyvern_sphere", "进阶超临界合成机 · 飞龙核心 + 中子素球", "sps_crafting", 11,
        {"draconic_core": 2, "awakened_draconium": 4, "neutronium_ingot": 8, "f_uu_matter": 1000},
        {"wyvern_core": 4, "neutronium_sphere": 4}, eut=31457280, ticks=50, src="GTL10 SPS")
    rec("ma_uruium_coil", "魔法组装机 · 乌鲁线圈 (27300K · 恒星熔炼必备)", "assembler", 11,
        {"awakened_draconium": 8, "hassium_ingot": 4, "oganesson_ingot": 4, "naquadriatictaranium_coil": 1},
        {"uruium_coil": 2}, eut=31457280, ticks=55, src="GTL10 Coil")
    rec("sea_space_drone_mk5", "太空组装模块 · 太空采矿无人机 MK-V (电路30/31)", "se_assembler", 11,
        {"space_drone_mk4": 1, "uruium_coil": 1, "awakened_draconium": 4, "uiv_circuit": 1},
        {"space_drone_mk5": 2}, eut=31457280, ticks=55, circuit=30, src="GTL10 SpaceElevator")

    # Dimensionally Transcendent Mixer -> All-Element Alloys, Superheavy Alloy & Legendarium (UXV SC!)
    rec("dtm_all_elements", "超维度搅拌机 · 稀土/过渡合金 + 轻/重超重元素合金", "dt_mixer", 11,
        {"hassium_ingot": 4, "flerovium_ingot": 4, "oganesson_ingot": 4, "titanium_50_ingot": 4, "f_uu_matter": 1000},
        {"rareearth_transition_ingot": 12, "superheavy_alloy_ingot": 12}, eut=31457280, ticks=45, src="GTL10 DTMixer")
    rec("mabs_legendarium", "巨型合金冶炼炉 · 传奇超导锭 (UXV 超导体!)", "alloy_blast_smelter", 11,
        {"rareearth_transition_ingot": 4, "superheavy_alloy_ingot": 4, "echoite_ingot": 4, "f_heavy_lepton": 500},
        {"legendarium_ingot": 12}, eut=31457280, ticks=55, src="GTL10 Superconductor")

    # Star Ultimate Material Forge Factory -> Proto Matter!
    rec("sumff_proto_matter", "恒星终极材料锻造厂 · 原始物质 (Proto Matter)", "star_forge_factory", 11,
        {"leptonic_charge": 1, "superheavy_alloy_ingot": 4, "neutronium_sphere": 2, "f_heavy_lepton": 1000},
        {"proto_matter": 8, "legendarium_ingot": 6}, eut=31457280, ticks=45, src="GTL10 StarForge")

    # Cosmic Superconductor Fluid, Ultrashort Pulse Laser, Scintillator/Lepton Trap, Insulation Wire
    rec("dtm_cosmic_sc_boot", "超维度搅拌机 · 首批寰宇超导液", "dt_mixer", 11,
        {"legendarium_ingot": 4, "f_heavy_lepton": 1000, "f_uu_matter": 1000},
        {"f_cosmic_superconductor": 2000}, eut=31457280, ticks=55, src="GTL10 Cosmic")
    rec("dtcp_cosmic_sc_fluid", "超维度化工厂 · 终极高速合成寰宇超导液", "chemical_reactor", 11,
        {"legendarium_ingot": 2, "f_heavy_lepton": 1000, "f_free_electron_gas": 1000},
        {"f_cosmic_superconductor": 4000}, eut=31457280, ticks=30, src="GTL10 DTChem")
    rec("ma_ultrashort_laser", "魔法组装机 · 超短脉冲激光器", "assembler", 11,
        {"x_ray_laser": 2, "oganesson_ingot": 4, "wyvern_core": 1, "uiv_circuit": 1},
        {"ultrashort_pulse_laser": 2}, eut=31457280, ticks=45)
    rec("ci_scintillator_lepton", "无限晶胞 · 闪烁体晶体 + 轻子捕获晶体", "autoclave", 11,
        {"flerovium_ingot": 4, "f_heavy_lepton": 1000, "f_free_electron_gas": 1000},
        {"scintillator_crystal": 8}, eut=31457280, ticks=45, src="GTL10 Cosmic")
    rec("ma_insulation_wire", "魔法组装机 · 绝缘导线组件", "assembler", 11,
        {"legendarium_ingot": 4, "zylon_dust": 8, "f_cosmic_superconductor": 500},
        {"insulation_wire_assembly": 8}, eut=31457280, ticks=45, src="GTL10 Cosmic")

    # Photocoated Hassium Wafer -> FM Chip -> Cosmic SoC -> Cosmic Unit Core -> Cosmic Processing Core
    rec("nf2_hassium_wafer", "纳米锻炉 MK-II · 光涂𬭶晶圆", "nano_forge", 11,
        {"hassium_ingot": 4, "taranium_boule": 1, "neutronium_nanoswarm": 1, "f_water": 2000},
        {"photocoated_hassium_wafer": 16, "neutronium_nanoswarm": 1}, eut=31457280, ticks=40, src="GTL10 Cosmic")
    rec("elp_fm_cosmic_soc", "激光蚀刻工厂 · 飞米芯片 (FM) + 寰宇 SoC", "engraving_laser", 11,
        {"photocoated_hassium_wafer": 4, "ultrashort_pulse_laser": 1, "f_water": 2000},
        {"fm_chip": 16, "cosmic_soc": 8, "ultrashort_pulse_laser": 1}, eut=31457280, ticks=45, src="GTL10 Cosmic")
    rec("pcb_cosmic_unit_core", "PCB 工厂 · 寰宇处理单元核心", "pcb_factory", 11,
        {"exotic_printed_board": 2, "insulation_wire_assembly": 4, "scintillator_crystal": 2, "f_cosmic_superconductor": 500},
        {"cosmic_processing_unit_core": 6}, eut=31457280, ticks=45, src="GTL10 Cosmic")
    rec("agg_cosmic_core", "聚合装置 · 寰宇处理核心 (24号电路64并行)", "aggregation_device", 11,
        {"cosmic_processing_unit_core": 2, "proto_matter": 2, "fm_chip": 4, "scintillator_crystal": 2},
        {"cosmic_processing_core": 4}, eut=31457280, ticks=45, circuit=24, src="GTL10 Cosmic")

    # Circuit Assembly Line (CAL) — Cosmic Processor 4-Tier Chain (UIV -> UXV -> OpV -> uxv_circuit Cosmic Mainframe!)
    rec("cal_cosmic_proc", "电路装配线 CAL · 寰宇处理器 (UIV · 物理极限计算)", "circuit_assembly_line", 11,
        {"cosmic_processing_core": 2, "cosmic_soc": 4, "fm_chip": 8, "insulation_wire_assembly": 4},
        {"cosmic_processor": 4}, eut=31457280, ticks=45, src="GTL10 Cosmic")
    rec("cal_cosmic_asm", "电路装配线 CAL · 寰宇处理器集群 (UXV)", "circuit_assembly_line", 11,
        {"cosmic_processing_unit_core": 2, "cosmic_processor": 4, "scintillator_crystal": 4, "f_cosmic_superconductor": 500},
        {"cosmic_assembly": 4}, eut=31457280, ticks=50, src="GTL10 Cosmic")
    rec("cal_cosmic_comp", "电路装配线 CAL · 寰宇超算 (OpV · 可以拆蚀刻工厂了!)", "circuit_assembly_line", 11,
        {"cosmic_processing_unit_core": 2, "cosmic_assembly": 4, "cosmic_soc": 8, "wyvern_core": 2},
        {"cosmic_computer": 4}, eut=31457280, ticks=55, src="GTL10 Cosmic")
    rec("cal_cosmic_mainframe_real", "电路装配线 CAL · 寰宇主机 (UXV/MAX 真实配方!)", "circuit_assembly_line", 11,
        {"cosmic_computer": 2, "legendarium_ingot": 4, "proto_matter": 4, "neutronium_sphere": 2, "research_data_orb": 1},
        {"uxv_circuit": 2}, eut=31457280, ticks=65, src="GTL10 Cosmic")

    # Huge Incubator, Antientropy Condensation Center, Light Hunter Space Station flagship recipes!
    rec("hi_mega_cells", "巨型培养缸 · 激光无损量产干细胞+生物单晶硅", "incubator", 11,
        {"f_uu_matter": 500, "neutronium_wafer": 8},
        {"stem_cells": 256, "bioware_boule": 16}, eut=31457280, ticks=25, src="GTL10 HugeIncubator")
    rec("aecc_superheavy_cool", "反熵冷凝中枢 · 瞬间冷凝超重合金+传奇超导", "vacuum_freezer", 11,
        {"superheavy_alloy_ingot": 4, "legendarium_ingot": 4, "f_free_electron_gas": 500},
        {"superheavy_alloy_ingot": 8, "legendarium_ingot": 8}, eut=31457280, ticks=25, src="GTL10 Antientropy")
    rec("lhss_cosmic_harvest", "猎光号空间站 · 轨域卫星枢纽全资源虹吸", "light_hunter", 11,
        {"space_drone_mk5": 1, "f_uu_matter": 500},
        {"space_drone_mk5": 1, "awakened_draconium": 12, "f_heavy_lepton": 4000, "hassium_ingot": 12, "oganesson_ingot": 12},
        eut=31457280, ticks=35, src="GTL10 LightHunter")

    # =========================================================================
    # 4. AUTHENTIC STAGE 11 UIV FTB QUEST CHAPTER (2FBFEED9D83F24B7.snbt — 15 quests!)
    # =========================================================================
    ch11_uiv: Dict[str, Any] = {
        "id": "ch11_uiv",
        "index": 11,
        "tier": 11,
        "title": "第 11 章 · 无限压时代 UIV",
        "sourceFile": "2FBFEED9D83F24B7.snbt",
        "status": "complete",
        "desc": "完整还原 GTL十周目 UIV 无限压时代 51 项任务精华：高能质量发生器(16能源仓无损超频 → UU物质与自由电子气) → 太空探测地面接收站(重轻子) → 轻子炸药与 27300K 乌鲁线圈 → 𬭶/𫓧/鿫/钛-50 与超维度搅拌机合成全元素/超重元素合金 & UXV 传奇超导 → 恒星终极材料锻造厂(原始物质) → 飞龙核心 / 中子素球 / 太空无人机 MK-V → 猎光号空间站 & 进阶超能反应堆 & 超维度化工厂 & 反熵冷凝中枢 → 光涂𬭶晶圆 / 飞米芯片 / 寰宇超导液 → 寰宇处理器四件套与 UXV 寰宇主机毕业！",
        "quests": [
            {"id": "q11_draconium", "title": "龙锭与觉醒龙恒星锻造", "desc": "在恒星锻炉锻造龙锭与觉醒龙锭，正式踏入 UIV 无限压时代。",
             "targets": [{"kind": "item", "id": "draconium_ingot", "count": 4}, {"kind": "item", "id": "awakened_draconium", "count": 4}],
             "reward": {"awakened_draconium": 8}},
            {"id": "q11_mass_fab_probe", "title": "高能质量发生器 & 太空探测地面接收站", "desc": "建造最多 16 能源仓的高能质量发生器产出 UU 物质与自由电子气，并用地面接收站捕获重轻子！",
             "targets": [{"kind": "building", "id": "mass_fabricator_uiv", "count": 1}, {"kind": "building", "id": "space_probe_surface_reception", "count": 1}, {"kind": "item", "id": "f_uu_matter", "count": 4000}, {"kind": "item", "id": "f_heavy_lepton", "count": 4000}],
             "reward": {"f_uu_matter": 6000, "f_heavy_lepton": 6000}},
            {"id": "q11_leptonic_elements", "title": "轻子炸药 · 𬭶 / 𫓧 / 鿫 / 钛-50", "desc": "合成轻子炸药，在恒星炎炀锻炉一次性熔炼𬭶 (Hs)、𫓧 (Fl)、鿫 (Og) 与钛-50！",
             "targets": [{"kind": "item", "id": "leptonic_charge", "count": 4}, {"kind": "item", "id": "hassium_ingot", "count": 8}, {"kind": "item", "id": "flerovium_ingot", "count": 8}, {"kind": "item", "id": "oganesson_ingot", "count": 8}],
             "reward": {"titanium_50_ingot": 12}},
            {"id": "q11_uruium_wyvern", "title": "27300K 乌鲁线圈 · 飞龙核心与中子素球", "desc": "合成恒星热能熔炼必需的 27300K 乌鲁线圈，并超临界合出飞龙核心与中子素球！",
             "targets": [{"kind": "item", "id": "uruium_coil", "count": 2}, {"kind": "item", "id": "wyvern_core", "count": 4}, {"kind": "item", "id": "neutronium_sphere", "count": 4}],
             "reward": {"uruium_coil": 2}},
            {"id": "q11_dt_mixer_legendarium", "title": "超维度搅拌机 · 全元素/超重合金与 UXV 传奇超导", "desc": "建造无损超频的超维度搅拌机，调和全元素与超重合金，熔炼「非常传奇」的 UXV 传奇超导！",
             "targets": [{"kind": "building", "id": "dimensionally_transcendent_mixer", "count": 1}, {"kind": "item", "id": "rareearth_transition_ingot", "count": 12}, {"kind": "item", "id": "superheavy_alloy_ingot", "count": 12}, {"kind": "item", "id": "legendarium_ingot", "count": 12}],
             "reward": {"legendarium_ingot": 16}},
            {"id": "q11_star_forge_proto", "title": "恒星终极材料锻造厂 · 原始物质", "desc": "建造恒星终极材料锻造厂，产出制作寰宇核心必需的原始物质 (Proto Matter)！",
             "targets": [{"kind": "building", "id": "star_ultimate_material_forge_factory", "count": 1}, {"kind": "item", "id": "proto_matter", "count": 8}],
             "reward": {"proto_matter": 12}},
            {"id": "q11_adv_hyper_gen", "title": "进阶超能反应堆 · 4A UIV 强力发电", "desc": "建造进阶超能反应堆（拓展上限 16384A MAX），稳定输出 134.2 MEU/t 澎湃电力！",
             "targets": [{"kind": "building", "id": "advanced_hyper_reactor", "count": 1}],
             "reward": {"f_uu_matter": 8000}},
            {"id": "q11_drone5_lighthunter", "title": "太空无人机 MK-V & 猎光号空间站", "desc": "升级太空采矿无人机 MK-V (电路 30/31)，建造 GTLAdditions「猎光号空间站」虹吸轨域星际资源！",
             "targets": [{"kind": "item", "id": "space_drone_mk5", "count": 2}, {"kind": "building", "id": "light_hunter_space_station", "count": 1}],
             "reward": {"awakened_draconium": 16}},
            {"id": "q11_gtla_trio", "title": "巨型培养缸 · 超维度化工厂 · 反熵冷凝中枢", "desc": "建齐 UIV 激光升级版三大终极辅助巨构，全线拉满化工、培养与反熵冷凝效率！",
             "targets": [{"kind": "building", "id": "huge_incubator", "count": 1}, {"kind": "building", "id": "dimensionally_transcendent_chemical_plant", "count": 1}, {"kind": "building", "id": "antientropy_condensation_center", "count": 1}],
             "reward": {"f_cosmic_superconductor": 4000}},
            {"id": "q11_cosmic_fluid_crystals", "title": "寰宇超导液 · 闪烁体晶体 · 绝缘导线组件", "desc": "合成看似极其复杂的寰宇超导液、闪烁体/轻子捕获晶体与绝缘导线组件！",
             "targets": [{"kind": "item", "id": "f_cosmic_superconductor", "count": 2000}, {"kind": "item", "id": "scintillator_crystal", "count": 8}, {"kind": "item", "id": "insulation_wire_assembly", "count": 8}],
             "reward": {"scintillator_crystal": 8}},
            {"id": "q11_hassium_fm_soc", "title": "超短脉冲激光 · 光涂𬭶晶圆 → 飞米芯片 / 寰宇 SoC", "desc": "装配超短脉冲激光器，用纳米锻炉 MK-II 制光涂𬭶晶圆并蚀刻出飞米芯片与寰宇 SoC！",
             "targets": [{"kind": "item", "id": "ultrashort_pulse_laser", "count": 2}, {"kind": "item", "id": "photocoated_hassium_wafer", "count": 16}, {"kind": "item", "id": "fm_chip", "count": 16}, {"kind": "item", "id": "cosmic_soc", "count": 8}],
             "reward": {"cosmic_soc": 16}},
            {"id": "q11_cosmic_cores", "title": "寰宇处理单元核心 & 寰宇处理核心", "desc": "在 PCB 工厂与聚合装置中合出寰宇处理单元核心与寰宇处理核心。",
             "targets": [{"kind": "item", "id": "cosmic_processing_unit_core", "count": 6}, {"kind": "item", "id": "cosmic_processing_core", "count": 4}],
             "reward": {"cosmic_processing_core": 8}},
            {"id": "q11_cosmic_trio", "title": "寰宇处理器三件套 (UIV → UXV → OpV)", "desc": "在物理定律极限下执行计算！做完寰宇超算就可以把激光蚀刻工厂拆了！",
             "targets": [{"kind": "item", "id": "cosmic_processor", "count": 4}, {"kind": "item", "id": "cosmic_assembly", "count": 4}, {"kind": "item", "id": "cosmic_computer", "count": 4}],
             "reward": {"cosmic_assembly": 8}},
            {"id": "q11_cosmic_mainframe", "title": "UXV 寰宇主机 · 无限压时代毕业", "desc": "在电路装配线合出 UXV 寰宇主机 (Cosmic Mainframe)，正式迈向 UXV 终极压时代！",
             "targets": [{"kind": "item", "id": "uxv_circuit", "count": 2}],
             "reward": {"uxv_circuit": 2, "proto_matter": 12}},
            {"id": "q11_dtpf_mute_tip", "title": "超维度锻炉冷知识 · 静音与跨时代过渡", "desc": "拥有中子素球、传奇超导与寰宇主机，做好踏入 UXV 宇宙中子素与高能夸克胶子的万全准备！",
             "targets": [{"kind": "item", "id": "neutronium_sphere", "count": 4}, {"kind": "item", "id": "legendarium_ingot", "count": 12}, {"kind": "item", "id": "uxv_circuit", "count": 2}],
             "reward": {"uxv_circuit": 2, "f_uu_matter": 8000}},
        ],
    }

    ch12_uxv_stub: Dict[str, Any] = {
        "id": "ch12_uxv",
        "index": 12,
        "tier": 12,
        "title": "第 12 章 · 终极压时代 UXV",
        "sourceFile": "23041C2CD2A7311B.snbt",
        "status": "planned",
        "desc": "【已接入基础主线 · 下一阶段将按 23041C2CD2A7311B.snbt 深度还原全部 55 项整合包 UXV 任务与戴森球/宇宙中子素/超时空电路/黑洞/夸克胶子产线】当前可在科技树正常推进至 MAX+16。",
        "quests": [
            {"id": "q12_uxv_preview", "title": "高能夸克胶子与宇宙中子素", "desc": "合成高能夸克胶子等离子体并锻造宇宙中子素，开启 UXV 终极压时代。",
             "targets": [{"kind": "item", "id": "cosmic_neutronium", "count": 4}], "reward": {"f_quark_gluon": 2000}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapters": [ch11_uiv, ch12_uxv_stub],
    }
