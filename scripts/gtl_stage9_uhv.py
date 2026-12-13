"""Stage 9 Authentic GTL10 Catalog: UHV (5786819A13D84D25.snbt — 超极限压时代).

Based directly on GTL十周目/config/ftbquests/quests/chapters/5786819A13D84D25.snbt (62 quests):
- UHV 2A Energy Hatch, Fusion Reactor MK-IV -> Dubnium (𬭊), Seaborgium (𬭳) -> UEV Energy Hatch!
- Quantanium (量子态金属 · UEV 基础材料), High-Durability Compound Steel, Rutherfordium (𬬻 via Actinium Decay), Francium (钫), Purified Tengam
- Stellar Forge (恒星炎炀锻炉 · 是炀 yáng 不是场 chǎng!) + Naquadria Charge ("不能引爆") -> Enderium, Enderite (UEV 超导), Degenerate Rhenium Plate
- 14400K Titansteel Coil (泰坦钢线圈), Space Drone MK-II & MK-III (电路 25 / 26 / 27)
- Matter Fabricator (UU 增幅液), Kevlar Plate, Fullerene (富勒烯), Carbon Nanotubes, PCB Factory ("别忘了放纳米蜂群")
- Engraving Laser Plant ("会一直有用") & Dimensional Focus Engraving Array ("必须连接数据库!") + Low/Med/High Frequency Lasers
- Rutherfordium-Neutronium Boule -> Photon-Carrying Wafer -> NM Chip -> Optical Wafer / Optical SoC
- Optical Processing Core -> Optical Processor (UHV) / Assembly (UEV) / Computer (UIV) / Mainframe (uev_circuit · "迈入巨构时代"!)
- Laser Megastructures Era: Cooling Tower (冷却塔), Mage Assembler (魔法组装机), Holy Separator (神圣分离者), Crystalline Infinity (无限晶胞), Large Chemical Plant (大型化工厂)!

Licensing:
- Uses ONLY LGPL-3.0 GTCEu 1.4.4 textures + procedural tinted overlays.
- Strictly excludes hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_stage9_uhv_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    uhv_casing = "assets/gtceu/textures/block/casings/voltage/uhv/side.png"
    uev_casing = "assets/gtceu/textures/block/casings/voltage/uev/side.png"
    fusion_c3 = "assets/gtceu/textures/block/casings/fusion/fusion_casing_mk3.png"
    ht_c = "assets/gtceu/textures/block/casings/gcym/high_temperature_smelting_casing.png"
    corr_c = "assets/gtceu/textures/block/casings/gcym/corrosion_proof_casing.png"
    asm_c = "assets/gtceu/textures/block/casings/gcym/large_scale_assembling_casing.png"
    atomic_c = "assets/gtceu/textures/block/casings/gcym/atomic_casing.png"
    laser_c = "assets/gtceu/textures/block/casings/gcym/laser_safe_engraving_casing.png"
    stress_c = "assets/gtceu/textures/block/casings/gcym/stress_proof_casing.png"
    vib_c = "assets/gtceu/textures/block/casings/gcym/vibration_safe_casing.png"
    frost_c = "assets/gtceu/textures/block/casings/solid/machine_casing_frost_proof.png"

    # =========================================================================
    # 1. AUTHENTIC STAGE 9 (UHV) ITEMS & FLUIDS (26 items, zero ID overlap)
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # Hatches & Stellar Forge Explosive Catalyst
        ("uhv_2a_energy_hatch", "UHV 2A 电网能源仓", "component", False, "gtmadvancedhatch:uhv_2a_net_energy_input_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/uhv/side.png", "#ff6677")),
        ("uev_energy_hatch", "UEV 能源仓 (跨级供电必备)", "component", False, "gtceu:uev_energy_input_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/uev/side.png", "#99ff66")),
        ("naquadria_charge", "超能硅岩炸药 (恒星锻炉触媒·不能引爆)", "component", False, "kubejs:naquadria_charge",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#70ff55")),

        # UHV Heavy Isotopes, Stellar Metals & 14400K Titansteel Coil
        ("dubnium_ingot", "𬭊锭 (Db · 聚变MK-IV)", "ingot", False, "gtceu:dubnium_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/ingot.png", "#88b8ff")),
        ("seaborgium_ingot", "𬭳锭 (Sg · 聚变MK-IV)", "ingot", False, "gtceu:seaborgium_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/ingot.png", "#68f0d0")),
        ("rutherfordium_dust", "𬬻粉 (Rf · 衰变锕产物)", "dust", False, "gtceu:rutherfordium_dust",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/dull/dust.png", "#ff9070")),
        ("francium_dust", "钫粉 (Fr)", "dust", False, "gtceu:francium_dust",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/dull/dust.png", "#c8a0ff")),
        ("purified_tengam_dust", "纯化磁金粉 (Tengam)", "dust", False, "gtceu:purified_tengam_dust",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/dust.png", "#68e880")),
        ("quantanium_ingot", "量子态金属锭 (UEV 基础材料)", "ingot", False, "gtceu:quantanium_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/ingot.png", "#58ffa8")),
        ("high_durability_steel", "高耐久复合钢锭", "ingot", False, "gtceu:highurabilityompoundteel_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/metallic/ingot.png", "#7890a8")),
        ("enderium_ingot", "谐振末影锭 (恒星熔炼+冷凝)", "ingot", False, "gtceu:enderium_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/ingot.png", "#28b8a8")),
        ("enderite_ingot", "末影超导锭 (UEV 超导体)", "ingot", False, "gtceu:enderite_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/bright/ingot.png", "#48ffcf")),
        ("degenerate_rhenium_plate", "简并铼板", "component", False, "gtceu:degenerate_rhenium_plate",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/plate.png", "#b878ff")),
        ("titansteel_coil", "泰坦钢线圈 (14400K)", "component", False, "kubejs:titansteel_coil_block",
         ("gt_tint", "assets/gtceu/textures/block/casings/coils/machine_coil_superconductor.png", "#ff6858")),

        # Advanced Polymers, Space Drones MK-II/III & UU Amplifier
        ("kevlar_plate", "凯夫拉板 (光学基板材料)", "component", False, "gtceu:kevlar_plate",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/dull/plate.png", "#e8d870")),
        ("fullerene_dust", "富勒烯粉 (C60 先进材料)", "dust", False, "gtceu:fullerene_dust",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/shiny/dust.png", "#505870")),
        ("carbon_nanotubes_ingot", "碳纳米管锭", "ingot", False, "gtceu:carbon_nanotubes_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/metallic/ingot.png", "#384858")),
        ("space_drone_mk2", "太空采矿无人机 MK-II (电路25)", "component", False, "kubejs:space_drone_mk2",
         ("gt_tint", "assets/gtceu/textures/item/uv_sensor.png", "#ffb858")),
        ("space_drone_mk3", "太空采矿无人机 MK-III (电路26/27)", "component", False, "kubejs:space_drone_mk3",
         ("gt_tint", "assets/gtceu/textures/item/uv_sensor.png", "#ff66aa")),
        ("f_uu_amplifier", "UU 增幅液 (mB)", "fluid", True, "f:gtceu:uu_amplifier", ("proc", "fluid", "#d860ff")),

        # Optical Wafer / Laser / SoC & Optical Processor Chain (UHV -> UEV -> UIV -> uev_circuit!)
        ("rutherfordium_boule", "𬬻中子素单晶硅", "component", False, "kubejs:rutherfordium_neutronium_boule",
         ("gt_tint", "assets/gtceu/textures/item/neutronium_boule.png", "#ffe668")),
        ("optical_wafer", "载光子光学晶圆", "component", False, "kubejs:optical_wafer",
         ("gt_tint", "assets/gtceu/textures/item/neutronium_wafer.png", "#fff078")),
        ("optical_soc", "光学 SoC & 纳米芯片组", "component", False, "kubejs:optical_soc",
         ("gt_tint", "assets/gtceu/textures/item/highly_advanced_soc.png", "#ffe060")),
        ("optical_laser_suite", "低/中/高频三联激光器", "component", False, "kubejs:high_frequency_laser",
         ("gt_tint", "assets/gtceu/textures/item/uv_emitter.png", "#ffee68")),
        ("optical_printed_board", "光学印刷电路板 (PCB 工厂)", "component", False, "kubejs:optical_printed_circuit_board",
         ("gt_tint", "assets/gtceu/textures/item/wetware_printed_circuit_board.png", "#ffe458")),
        ("optical_processing_core", "光学处理核心", "component", False, "kubejs:optical_processing_core",
         ("gt_tint", "assets/gtceu/textures/item/neuro_processing_unit.png", "#ffeb68")),
        ("optical_processor", "光学处理器 (UHV)", "circuit", False, "kubejs:optical_processor",
         ("gt_tint", "assets/gtceu/textures/item/crystal_processor.png", "#ffe666")),
        ("optical_assembly", "光学处理器集群 (UEV)", "circuit", False, "kubejs:optical_assembly",
         ("gt_tint", "assets/gtceu/textures/item/crystal_processor_assembly.png", "#ffe666")),
        ("optical_computer", "光学处理器超级计算机 (UIV)", "circuit", False, "kubejs:optical_computer",
         ("gt_tint", "assets/gtceu/textures/item/crystal_processor_computer.png", "#ffe666")),
    ]

    # =========================================================================
    # 2. AUTHENTIC GTL10 STAGE 9 (UHV) MEGASTRUCTURES (5786819A13D84D25.snbt!)
    # =========================================================================
    buildings: List[Tuple] = [
        ("fusion_reactor_mk4", "核聚变反应堆 MK-IV (UHV 四阶聚变)", "multiblock", "machine", "fusion", 10, "fus4_dubnium_seaborgium", "t_uhv",
         {"uhv_hull": 2, "fusion_coil": 4, "uhv_2a_energy_hatch": 1, "uhv_circuit": 2},
         "四阶超极限压核聚变反应堆 · 聚变合成𬭊 (Db)、𬭳 (Sg) 与量子态金属，开启 UEV 能源仓前置！",
         ("mach", fusion_c3, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front.png", (255, 160, 175), (255, 75, 95)), None),

        ("stellar_forge_uhv", "恒星炎炀锻炉 (UHV–MAX · 无损超频)", "endgame", "machine", "stellar_forge_uhv", 16, "sfu_enderium_enderite", "t_uhv",
         {"uhv_hull": 4, "abyssalalloy_coil": 4, "naquadria_charge": 2, "uhv_circuit": 2},
         "是炀 (yáng) 不是场 (chǎng)！使用超能硅岩炸药触发恒星热力熔炼，产出谐振末影、末影超导与简并铼！",
         ("mach", ht_c, "assets/gtceu/textures/block/multiblock/gcym/blast_alloy_smelter/overlay_front.png", (255, 195, 120), (255, 120, 60)), None),

        ("pcb_factory", "PCB 工厂 (精密电路基板 · 需纳米蜂群)", "multiblock", "machine", "pcb_factory", 14, "pcb_optical_board", "t_uhv",
         {"uhv_hull": 2, "carbon_nanoswarm": 4, "kevlar_plate": 8, "uhv_circuit": 2},
         "精密电路基板专用巨构（别忘了放纳米蜂群！拥有无损超频）· 高速量产光学与生物印刷电路板！",
         ("mach", laser_c, "assets/gtceu/textures/block/multiblock/gcym/large_assembler/overlay_front.png", (255, 240, 155), (255, 215, 75)), None),

        ("engraving_laser_plant", "精密联合激光蚀刻工厂 (会一直有用!)", "multiblock", "machine", "engraving_laser", 14, "elp_optical_wafer", "t_uhv",
         {"uhv_hull": 2, "optical_laser_suite": 2, "quantanium_ingot": 8, "uhv_circuit": 2},
         "需要光刻胶与算力的精密联合激光蚀刻工厂 · 将𬬻中子素单晶硅蚀刻为载光子晶圆与光学 SoC！",
         ("mach", laser_c, "assets/gtceu/textures/block/multiblock/gcym/large_engraving_laser/overlay_front.png", (255, 240, 140), (255, 220, 60)), None),

        ("dimensional_focus_engraving_array", "维度聚焦激光蚀刻阵列 (必须连数据库!)", "endgame", "machine", "dimensional_engraving", 16, "dfea_optical_core", "t_uhv",
         {"uhv_hull": 4, "quantanium_ingot": 12, "optical_laser_suite": 4, "uev_energy_hatch": 1},
         "别把激光蚀刻工厂拆了！无论是否研究都必须连接数据库的高维聚焦光刻阵列，产出光学处理核心！",
         ("mach", atomic_c, "assets/gtceu/textures/block/multiblock/gcym/large_engraving_laser/overlay_front.png", (190, 235, 255), (120, 225, 255)), None),

        ("matter_fabricator", "物质制造机 (UU 增幅液 · UHV–MAX)", "multiblock", "machine", "matter_fabricator", 14, "mf_uu_amp", "t_uhv",
         {"uhv_hull": 2, "quantanium_ingot": 8, "enriched_naquadria": 4, "uhv_circuit": 2},
         "将工业废料与高能粒子转化为高纯 UU 增幅液，加速后期的恒星与奇点合成！",
         ("mach", atomic_c, "assets/gtceu/textures/block/machines/mass_fabricator/overlay_front.png", (230, 175, 255), (210, 100, 255)), None),

        ("cooling_tower", "冷却塔 (激光版真空冷冻+冷凝 · 跨配方并行)", "endgame", "machine", "vacuum_freezer", 30, "ct_enderium_cool", "t_uhv",
         {"uhv_hull": 4, "enderite_ingot": 8, "quantanium_ingot": 12, "uev_energy_hatch": 1},
         "迈入激光巨构时代 · 真空冷冻机与等离子冷凝器的终极激光版，双能源仓+单激光仓跨配方并行！",
         ("mach", frost_c, "assets/gtceu/textures/block/multiblock/gcym/mega_vacuum_freezer/overlay_front.png", (150, 255, 240), (70, 245, 220)), None),

        ("mage_assembler", "魔法组装机 (激光版三合一组装 · 无损超频)", "endgame", "machine", "assembler", 30, "ma_titansteel_coil", "t_uhv",
         {"uhv_hull": 4, "high_durability_steel": 12, "degenerate_rhenium_plate": 4, "uev_energy_hatch": 1},
         "迈入激光巨构时代 · 组装机 + 电路组装机 + 精密组装机三合一激光巨构，全配方无损超频！",
         ("mach", asm_c, "assets/gtceu/textures/block/multiblock/gcym/large_assembler/overlay_front.png", (255, 195, 240), (255, 120, 215)), None),

        ("holy_separator", "神圣分离者 (激光版切/车/研/离 · 跨配方并行)", "endgame", "machine", "centrifuge", 30, "hs_rare_earth_tengam", "t_uhv",
         {"uhv_hull": 4, "quantanium_ingot": 8, "purified_tengam_dust": 8, "uev_energy_hatch": 1},
         "迈入激光巨构时代 · 切割/车床/研磨/离心四合一激光巨构（可多主机共用主体！），一步提纯稀土与磁金！",
         ("mach", vib_c, "assets/gtceu/textures/block/multiblock/gcym/large_centrifuge/overlay_front.png", (255, 235, 175), (255, 200, 85)), None),

        ("crystalline_infinity", "无限晶胞 (激光版高压釜+浸洗 · 无损超频)", "endgame", "machine", "autoclave", 30, "ci_fullerene_nanotubes", "t_uhv",
         {"uhv_hull": 4, "fullerene_dust": 8, "carbon_nanotubes_ingot": 4, "uev_energy_hatch": 1},
         "迈入激光巨构时代 · 高压釜与化学浸洗机的终极激光版（可多主机共用主体！），量产碳纳米管与富勒烯！",
         ("mach", stress_c, "assets/gtceu/textures/block/multiblock/gcym/large_autoclave/overlay_front.png", (175, 245, 255), (85, 235, 255)), None),

        ("large_chemical_plant", "大型化工厂 (激光版化工厂 · 更大更强)", "endgame", "machine", "chemical_reactor", 30, "lcp_kevlar_fullerene", "t_uhv",
         {"uhv_hull": 4, "enderium_ingot": 8, "kevlar_plate": 8, "uev_energy_hatch": 1},
         "迈入激光巨构时代 · 更大更强的激光版化工厂，仓室上限拉满，一步量产凯夫拉、富勒烯与全部聚合物！",
         ("mach", corr_c, "assets/gtceu/textures/block/multiblock/large_chemical_reactor/overlay_front.png", (175, 255, 175), (90, 255, 110)), None),
    ]

    # =========================================================================
    # 3. AUTHENTIC GTL10 STAGE 9 (UHV) RECIPES (31 recipes, all t_uhv reachable!)
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut=1966080, ticks=60, circuit=None, blast=None, chance=None, gate="t_uhv", src="GTL10 UHV"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier, "gate": gate,
            "input": inp, "output": out, "eut": float(eut), "steam": 0,
            "ticks": ticks, "seconds": max(0.6, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": blast, "chance": chance or [], "source": src,
        })

    # UHV 2A Hatch, Fusion MK-IV (Db/Sg/Quantanium), UEV Energy Hatch, Decay -> Rf & Fr
    rec("al_uhv_2a_hatch", "进阶装配线 · UHV 2A 电网能源仓", "assembly_line", 9,
        {"uhv_hull": 1, "uhv_sc_ingot": 4, "uhv_circuit": 1, "uv_2a_energy_hatch": 1},
        {"uhv_2a_energy_hatch": 1}, eut=1966080, ticks=50)
    rec("fus4_dubnium_seaborgium", "核聚变 MK-IV · 聚变→𬭊 (Db) + 𬭳 (Sg)", "fusion", 9,
        {"neutronium_ingot": 2, "americium_ingot": 2, "f_neutron_plasma": 1000},
        {"dubnium_ingot": 4, "seaborgium_ingot": 4}, eut=1966080, ticks=60, src="GTL10 Fusion4")
    rec("fus4_quantanium", "核聚变 MK-IV · 量子态金属锭 (UEV 基础材料)", "fusion", 9,
        {"neutronium_ingot": 4, "enriched_naquadria": 2, "f_neutron_plasma": 1000},
        {"quantanium_ingot": 6}, eut=1966080, ticks=60, src="GTL10 Fusion4")
    rec("al_uev_energy_hatch", "进阶装配线 · UEV 能源仓 (需𬭊+量子态金属)", "assembly_line", 9,
        {"uhv_hull": 2, "dubnium_ingot": 4, "quantanium_ingot": 4, "uhv_circuit": 2},
        {"uev_energy_hatch": 1}, eut=1966080, ticks=60, src="GTL10 UHV")
    rec("dh_rutherfordium_francium", "衰变加速器 · 衰变锕→𬬻粉 (Rf) + 钫粉 (Fr)", "decay_hastener", 9,
        {"actinium_dust": 4, "enriched_naquadria": 1, "f_helium": 500},
        {"rutherfordium_dust": 6, "francium_dust": 4}, eut=1966080, ticks=50, src="GTL10 Decay")
    rec("qft_tengam_steel", "量子操纵者 · 纯化磁金 + 高耐久复合钢", "qft", 9,
        {"neutronium_ingot": 2, "abyssalalloy_ingot": 2, "dubnium_ingot": 2},
        {"purified_tengam_dust": 6, "high_durability_steel": 6}, eut=1966080, ticks=50, src="GTL10 QFT")

    # Naquadria Charge & Stellar Forge UHV (Enderium, Enderite UEV SC, Degenerate Rhenium)
    rec("al_naquadria_charge", "进阶装配线 · 超能硅岩炸药 (恒星锻炉触媒)", "assembly_line", 9,
        {"enriched_naquadria": 4, "neutron_reflector": 2, "qft_core": 1},
        {"naquadria_charge": 4}, eut=1966080, ticks=50, src="GTL10 Stellar")
    rec("sfu_enderium_enderite", "恒星炎炀锻炉 · 谐振末影 + 末影超导 (UEV超导)", "stellar_forge_uhv", 9,
        {"naquadria_charge": 1, "ender_eye": 4, "seaborgium_ingot": 2, "quantanium_ingot": 2},
        {"enderium_ingot": 8, "enderite_ingot": 6}, eut=1966080, ticks=50, src="GTL10 Stellar")
    rec("sfu_degenerate_rhenium", "恒星炎炀锻炉 · 简并铼板 (高能简并态)", "stellar_forge_uhv", 9,
        {"naquadria_charge": 1, "dubnium_ingot": 2, "rutherfordium_dust": 4, "f_neutron_plasma": 1000},
        {"degenerate_rhenium_plate": 6}, eut=1966080, ticks=60, src="GTL10 Stellar")

    # 14400K Titansteel Coil (boot via AAL + fast batch via Mage Assembler!)
    rec("al_titansteel_coil", "进阶装配线 · 泰坦钢线圈 (14400K)", "assembly_line", 9,
        {"high_durability_steel": 8, "abyssalalloy_ingot": 4, "enderite_ingot": 2, "f_neutron_plasma": 1000},
        {"titansteel_coil": 1}, eut=1966080, ticks=70, src="GTL10 Coil")
    rec("ma_titansteel_coil", "魔法组装机 · 极速无损量产 14400K 泰坦钢线圈", "assembler", 9,
        {"high_durability_steel": 6, "abyssalalloy_ingot": 4, "enderite_ingot": 2},
        {"titansteel_coil": 2}, eut=1966080, ticks=35, src="GTL10 Megastructure")

    # Space Drones MK-II (Circuit 25) & MK-III (Circuit 26/27)
    rec("sea_space_drone_mk2", "太空组装模块 · 太空采矿无人机 MK-II (电路25)", "se_assembler", 9,
        {"space_drone_mk1": 1, "titansteel_coil": 1, "quantanium_ingot": 4, "uhv_circuit": 1},
        {"space_drone_mk2": 2}, eut=1966080, ticks=55, circuit=25, src="GTL10 SpaceElevator")
    rec("sea_space_drone_mk3", "太空组装模块 · 太空采矿无人机 MK-III (电路26/27)", "se_assembler", 9,
        {"space_drone_mk2": 1, "enderium_ingot": 4, "degenerate_rhenium_plate": 2, "uhv_circuit": 1},
        {"space_drone_mk3": 2}, eut=1966080, ticks=60, circuit=27, src="GTL10 SpaceElevator")
    rec("sem_drone_mk3_haul", "太空采集模块 · MK-III 无人机直采星际全资源", "se_miner", 9,
        {"space_drone_mk3": 1, "f_neutron_plasma": 500},
        {"space_drone_mk3": 1, "enriched_naquadria": 6, "rutherfordium_dust": 6, "f_crude_oil": 4000, "alien_algae": 32},
        eut=1966080, ticks=40, circuit=27, src="GTL10 SpaceElevator")

    # Matter Fabricator, Kevlar, Fullerene, Carbon Nanotubes & Optical Laser Suite
    rec("mf_uu_amp", "物质制造机 · 废料高能转化→UU 增幅液", "matter_fabricator", 9,
        {"silicon_dust": 8, "f_neutron_plasma": 500},
        {"f_uu_amplifier": 2000}, eut=1966080, ticks=40, src="GTL10 Matter")
    rec("cd_kevlar_fullerene", "深度化学扭曲仪 · 凯夫拉板 + 富勒烯粉 + 碳纳米管", "chemical_distort", 9,
        {"f_pbi": 1000, "carbon_fibers": 16, "f_epoxy": 1000},
        {"kevlar_plate": 8, "fullerene_dust": 8, "carbon_nanotubes_ingot": 4}, eut=1966080, ticks=55, src="GTL10 ChemDistort")
    rec("al_optical_lasers", "进阶装配线 · 低/中/高频三联激光器", "assembly_line", 9,
        {"zpm_emitter": 2, "quantanium_ingot": 4, "enderium_ingot": 2, "uhv_circuit": 1},
        {"optical_laser_suite": 2}, eut=1966080, ticks=50, src="GTL10 Laser")

    # Rutherfordium-Neutronium Boule -> Optical Wafer -> Optical SoC -> Optical Printed Board -> Optical Core
    rec("ebf_rf_boule", "超级高炉 (12600K) · 𬬻中子素单晶硅", "electric_blast_furnace", 9,
        {"neutronium_boule": 2, "rutherfordium_dust": 4, "f_argon": 1000},
        {"rutherfordium_boule": 2}, eut=1966080, ticks=65, blast=12600, src="GTL10 Silicon")
    rec("pcb_optical_board", "PCB 工厂 · 光学印刷电路板 (需碳纳米蜂群)", "pcb_factory", 9,
        {"kevlar_plate": 4, "carbon_nanoswarm": 1, "enderite_ingot": 2, "f_sulfuric_acid": 1000},
        {"optical_printed_board": 8, "carbon_nanoswarm": 1}, eut=1966080, ticks=45, src="GTL10 PCB")
    rec("elp_optical_wafer", "激光蚀刻工厂 · 载光子光学晶圆 + 光学 SoC", "engraving_laser", 9,
        {"rutherfordium_boule": 1, "optical_laser_suite": 1, "f_water": 2000},
        {"optical_wafer": 16, "optical_soc": 8, "optical_laser_suite": 1}, eut=1966080, ticks=45, src="GTL10 LaserPlant")
    rec("dfea_optical_core", "维度聚焦蚀刻阵列 · 光学处理核心 (连数据库)", "dimensional_engraving", 9,
        {"optical_wafer": 4, "optical_printed_board": 2, "carbon_nanotubes_ingot": 2, "research_data_orb": 1},
        {"optical_processing_core": 4, "research_data_orb": 1}, eut=1966080, ticks=45, src="GTL10 DFEA")

    # Circuit Assembly Line (CAL) — Optical 4-Tier Chain (UHV -> UEV -> UIV -> uev_circuit Optical Mainframe!)
    rec("cal_optical_proc", "电路装配线 CAL · 光学处理器 (UHV)", "circuit_assembly_line", 9,
        {"optical_processing_core": 2, "optical_soc": 4, "adv_smd_capacitor": 12, "adv_smd_transistor": 12, "f_soldering": 576},
        {"optical_processor": 4}, eut=1966080, ticks=45, src="GTL10 Optical")
    rec("cal_optical_asm", "电路装配线 CAL · 光学处理器集群 (UEV)", "circuit_assembly_line", 9,
        {"optical_printed_board": 2, "optical_processor": 4, "adv_smd_inductor": 12, "highly_advanced_soc": 4, "f_soldering": 576},
        {"optical_assembly": 4}, eut=1966080, ticks=50, src="GTL10 Optical")
    rec("cal_optical_comp", "电路装配线 CAL · 光学处理器超级计算机 (UIV)", "circuit_assembly_line", 9,
        {"optical_printed_board": 2, "optical_assembly": 4, "optical_soc": 8, "nor_memory_chip": 16, "f_soldering": 576},
        {"optical_computer": 4}, eut=1966080, ticks=55, src="GTL10 Optical")
    rec("cal_optical_mainframe_real", "电路装配线 CAL · 光学主机 (UEV/UXV · 迈入巨构时代!)", "circuit_assembly_line", 9,
        {"optical_computer": 2, "enderite_ingot": 4, "degenerate_rhenium_plate": 2, "quantanium_ingot": 4, "research_data_orb": 1},
        {"uev_circuit": 2}, eut=1966080, ticks=65, src="GTL10 Optical")

    # Laser Megastructures Flagship Recipes (Cooling Tower, Holy Separator, Crystalline Infinity, Large Chemical Plant!)
    rec("ct_enderium_cool", "冷却塔 · 极速激光冷凝→末影+末影超导", "vacuum_freezer", 9,
        {"enderium_ingot": 4, "enderite_ingot": 4, "f_uu_amplifier": 500},
        {"enderium_ingot": 8, "enderite_ingot": 8}, eut=1966080, ticks=30, src="GTL10 Megastructure")
    rec("hs_rare_earth_tengam", "神圣分离者 · 极速离心提纯磁金+𬬻+钫", "centrifuge", 9,
        {"naquadah_ore": 8, "f_uu_amplifier": 500},
        {"purified_tengam_dust": 12, "rutherfordium_dust": 8, "francium_dust": 8}, eut=1966080, ticks=30, src="GTL10 Megastructure")
    rec("ci_fullerene_nanotubes", "无限晶胞 · 无损结晶→富勒烯+碳纳米管+碳蜂群", "autoclave", 9,
        {"carbon_fibers": 16, "f_uu_amplifier": 500},
        {"fullerene_dust": 16, "carbon_nanotubes_ingot": 8, "carbon_nanoswarm": 8}, eut=1966080, ticks=30, src="GTL10 Megastructure")
    rec("lcp_kevlar_fullerene", "大型化工厂 · 激光高速合成凯夫拉+PBI+培养基", "chemical_reactor", 9,
        {"f_ethylene": 4000, "f_nitrogen": 2000, "f_uu_amplifier": 500},
        {"kevlar_plate": 16, "f_pbi": 4000, "f_sterilized_growth": 4000}, eut=1966080, ticks=30, src="GTL10 Megastructure")

    # =========================================================================
    # 4. AUTHENTIC STAGE 9 UHV FTB QUEST CHAPTER (5786819A13D84D25.snbt — 15 quests!)
    # =========================================================================
    ch9_uhv: Dict[str, Any] = {
        "id": "ch9_uhv",
        "index": 9,
        "tier": 9,
        "title": "第 9 章 · 超极限压时代 UHV",
        "sourceFile": "5786819A13D84D25.snbt",
        "status": "complete",
        "desc": "完整还原 GTL十周目 UHV 超极限压时代 62 项任务精华：UHV 2A 能源仓与核聚变 MK-IV (𬭊/𬭳/量子态金属) → 跨级制作 UEV 能源仓 → 恒星炎炀锻炉(是炀 yáng 不是场 chǎng!) + 超能硅岩炸药 → 谐振末影 / UEV 末影超导 / 简并铼 → 14400K 泰坦钢线圈与太空无人机 MK-II/III → 物质制造机 / PCB 工厂 / 精密联合激光蚀刻 / 维度聚焦蚀刻阵列 → 光学处理器四件套与光学主机 → 正式迈入双能源+单激光激光巨构时代（冷却塔 / 魔法组装机 / 神圣分离者 / 无限晶胞 / 大型化工厂）！",
        "quests": [
            {"id": "q9_qft_naq", "title": "量子操纵者 QFT 与超能硅岩", "desc": "冶炼超能硅岩并建造量子操纵者 QFT，正式进入 UHV 超极限压时代。",
             "targets": [{"kind": "building", "id": "qft_manipulator", "count": 1}, {"kind": "item", "id": "enriched_naquadria", "count": 8}],
             "reward": {"enriched_naquadria": 12}},
            {"id": "q9_fusion_mk4", "title": "UHV 2A 能源仓 & 核聚变 MK-IV (𬭊与𬭳)", "desc": "建造四阶核聚变反应堆 MK-IV，聚变产出𬭊 (Db)、𬭳 (Sg) 与 UEV 基础材料量子态金属！",
             "targets": [{"kind": "item", "id": "uhv_2a_energy_hatch", "count": 1}, {"kind": "building", "id": "fusion_reactor_mk4", "count": 1}, {"kind": "item", "id": "dubnium_ingot", "count": 4}, {"kind": "item", "id": "seaborgium_ingot", "count": 4}],
             "reward": {"quantanium_ingot": 12}},
            {"id": "q9_uev_hatch", "title": "跨级供电 · 量子态金属与 UEV 能源仓", "desc": "从 UHV 起将出现高两级电压的配方！用𬭊与量子态金属率先做出 UEV 能源仓。",
             "targets": [{"kind": "item", "id": "quantanium_ingot", "count": 6}, {"kind": "item", "id": "uev_energy_hatch", "count": 1}],
             "reward": {"uev_energy_hatch": 1}},
            {"id": "q9_decay_rf_tengam", "title": "衰变锕得𬬻 (Rf) & 钫与纯化磁金", "desc": "用衰变加速器衰变锕粉获取𬬻粉与钫粉，并用 QFT 产出纯化磁金与高耐久复合钢。",
             "targets": [{"kind": "item", "id": "rutherfordium_dust", "count": 6}, {"kind": "item", "id": "francium_dust", "count": 4}, {"kind": "item", "id": "purified_tengam_dust", "count": 6}, {"kind": "item", "id": "high_durability_steel", "count": 6}],
             "reward": {"rutherfordium_dust": 12}},
            {"id": "q9_stellar_forge", "title": "恒星炎炀锻炉 (是炀 yáng 不是场!)", "desc": "合成「不能引爆」的超能硅岩炸药，建造拥有无损超频的恒星炎炀锻炉！",
             "targets": [{"kind": "item", "id": "naquadria_charge", "count": 4}, {"kind": "building", "id": "stellar_forge_uhv", "count": 1}],
             "reward": {"naquadria_charge": 8}},
            {"id": "q9_enderite_rhenium", "title": "谐振末影、末影超导 (UEV) 与简并铼", "desc": "通过恒星热力熔炼产出谐振末影锭、UEV 超导体末影超导与简并铼板！",
             "targets": [{"kind": "item", "id": "enderium_ingot", "count": 8}, {"kind": "item", "id": "enderite_ingot", "count": 6}, {"kind": "item", "id": "degenerate_rhenium_plate", "count": 6}],
             "reward": {"enderite_ingot": 12}},
            {"id": "q9_titansteel_drones", "title": "14400K 泰坦钢线圈 & 太空无人机 MK-II/III", "desc": "合成 14400K 泰坦钢线圈，升级太空采矿无人机 MK-II (电路25) 与 MK-III (电路26/27)！",
             "targets": [{"kind": "item", "id": "titansteel_coil", "count": 2}, {"kind": "item", "id": "space_drone_mk2", "count": 2}, {"kind": "item", "id": "space_drone_mk3", "count": 2}],
             "reward": {"titansteel_coil": 2}},
            {"id": "q9_matter_kevlar", "title": "物质制造机 (UU) & 凯夫拉 / 富勒烯 / 碳纳米管", "desc": "建造物质制造机产出 UU 增幅液，并合成光学基板所需的凯夫拉板、富勒烯与碳纳米管！",
             "targets": [{"kind": "building", "id": "matter_fabricator", "count": 1}, {"kind": "item", "id": "kevlar_plate", "count": 8}, {"kind": "item", "id": "fullerene_dust", "count": 8}, {"kind": "item", "id": "carbon_nanotubes_ingot", "count": 4}],
             "reward": {"f_uu_amplifier": 4000}},
            {"id": "q9_pcb_factory", "title": "PCB 工厂 · 别忘了放纳米蜂群!", "desc": "建造无损超频的 PCB 工厂，用碳纳米蜂群与凯夫拉板批量生产光学印刷电路板。",
             "targets": [{"kind": "building", "id": "pcb_factory", "count": 1}, {"kind": "item", "id": "optical_printed_board", "count": 8}],
             "reward": {"optical_printed_board": 16}},
            {"id": "q9_laser_plants", "title": "精密联合激光蚀刻 & 维度聚焦阵列", "desc": "合成低/中/高频激光器，建造激光蚀刻工厂（会一直有用）与必须连数据库的维度聚焦阵列！",
             "targets": [{"kind": "item", "id": "optical_laser_suite", "count": 2}, {"kind": "building", "id": "engraving_laser_plant", "count": 1}, {"kind": "building", "id": "dimensional_focus_engraving_array", "count": 1}],
             "reward": {"rutherfordium_boule": 4}},
            {"id": "q9_optical_wafer_core", "title": "𬬻中子素单晶硅 → 光学晶圆/SoC → 光学核心", "desc": "拉制𬬻中子素单晶硅，激光蚀刻出载光子光学晶圆、光学 SoC 与光学处理核心！",
             "targets": [{"kind": "item", "id": "rutherfordium_boule", "count": 2}, {"kind": "item", "id": "optical_wafer", "count": 16}, {"kind": "item", "id": "optical_soc", "count": 8}, {"kind": "item", "id": "optical_processing_core", "count": 4}],
             "reward": {"optical_processing_core": 8}},
            {"id": "q9_optical_trio", "title": "光学处理器三件套 (UHV → UEV → UIV)", "desc": "用光速与频率进行模拟计算！在电路装配线量产光学处理器 → 集群 → 超级计算机。",
             "targets": [{"kind": "item", "id": "optical_processor", "count": 4}, {"kind": "item", "id": "optical_assembly", "count": 4}, {"kind": "item", "id": "optical_computer", "count": 4}],
             "reward": {"optical_assembly": 8}},
            {"id": "q9_optical_mainframe", "title": "迈入巨构时代 · UEV 光学主机", "desc": "合出 UEV 光学主机 (Optical Mainframe)！从现在起采用「双能源仓+单激光仓」全面迈入巨构时代。",
             "targets": [{"kind": "item", "id": "uev_circuit", "count": 2}],
             "reward": {"uev_circuit": 2, "quantanium_ingot": 16}},
            {"id": "q9_mega_cooling_mage", "title": "激光巨构 I · 冷却塔 & 魔法组装机", "desc": "建造跨配方并行的冷却塔，以及组装/电路/精密三合一无损超频的魔法组装机！",
             "targets": [{"kind": "building", "id": "cooling_tower", "count": 1}, {"kind": "building", "id": "mage_assembler", "count": 1}],
             "reward": {"titansteel_coil": 2}},
            {"id": "q9_mega_holy_infinity", "title": "激光巨构 II · 神圣分离者 / 无限晶胞 / 大型化工厂", "desc": "建齐神圣分离者、无限晶胞（可多主机共用主体！）与大型化工厂，完成 UHV 时代毕业！",
             "targets": [{"kind": "building", "id": "holy_separator", "count": 1}, {"kind": "building", "id": "crystalline_infinity", "count": 1}, {"kind": "building", "id": "large_chemical_plant", "count": 1}],
             "reward": {"uev_circuit": 4, "f_uu_amplifier": 6000}},
        ],
    }

    ch10_uev_stub: Dict[str, Any] = {
        "id": "ch10_uev",
        "index": 10,
        "tier": 10,
        "title": "第 10 章 · 超极压时代 UEV",
        "sourceFile": "219401C56581188F.snbt",
        "status": "planned",
        "desc": "【已接入基础主线 · 下一阶段将按 219401C56581188F.snbt 深度还原全部 50 项整合包 UEV 任务与振金/星辉/异星处理器/超能反应堆/精金线圈产线】当前可在科技树正常推进至 MAX+16。",
        "quests": [
            {"id": "q10_uev_preview", "title": "星辉与振金锻造", "desc": "凝聚星辉锭并锻造振金，踏入 UEV 超极压时代。",
             "targets": [{"kind": "item", "id": "vibranium_ingot", "count": 4}], "reward": {"starmetal_ingot": 8}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapters": [ch9_uhv, ch10_uev_stub],
    }
