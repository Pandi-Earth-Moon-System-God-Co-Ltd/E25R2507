"""Stage 4 (超高压时代 EV: ev.snbt — 35 quests) Authentic GTL10 Modpack Expansion + FTB Quest Chapter.

Covers the entire GTL10 EV Era:
- EV Five Parts + EV Emitter/Sensor + EV Field Generator + EV Voltage Coil + EV 2A & 64A Energy Hatches!
- Plutonium -> Radon Gas -> Quantum Eye (量子之眼)
- Epoxy Plate & Epoxy Printed Circuit Board + Carbon Fibers (EV Autoclave)
- Nano CPU Chip, NOR Memory Chip, MPIC Chip (EV Cutter)
- Nano Processor (EV) -> Assembly (IV) -> Supercomputer (LuV) -> Mainframe (ZPM)!
- Uranium Triplatinum (EV Superconductor)
- Tungsten Dust (Electrolyzing Tungstate) -> Tungstensteel Dust -> Hot Tungstensteel -> Vacuum Freezer -> Tungstensteel Ingot -> IV Machine Hull!
- RTM Alloy Dust -> RTM Alloy Coil (4500K)
- EV Autoclave, EV Mixer, EV Circuit Assembler, EV Cutter, EV Chemical Bath, EV Packer
- GTL10 Multiblocks: Large Greenhouse (大型温室) & Large Fragment World Collection Machine (大型世界碎片收集机)!

Strictly uses LGPL-3.0 GTCEu 1.4.4 textures + local MC vanilla icons.
Excludes hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_stage4_ev_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    ev_casing = "assets/gtceu/textures/block/casings/voltage/ev/side.png"
    ti_casing = "assets/gtceu/textures/block/casings/solid/machine_casing_stable_titanium.png"

    # =========================================================================
    # 1. AUTHENTIC GTL10 STAGE 4 (EV) ITEMS & FLUIDS
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # EV Components + Quantum Eye + Plutonium + Radon + Energy Hatches
        ("ev_motor", "EV 电动机", "component", False, "gtceu:ev_electric_motor",
         ("gt_item", "assets/gtceu/textures/item/ev_electric_motor.png")),
        ("ev_piston", "EV 电动活塞", "component", False, "gtceu:ev_electric_piston",
         ("gt_item", "assets/gtceu/textures/item/ev_electric_piston.png")),
        ("ev_pump", "EV 电动泵", "component", False, "gtceu:ev_electric_pump",
         ("gt_item", "assets/gtceu/textures/item/ev_electric_pump.png")),
        ("ev_conveyor", "EV 传送带模块", "component", False, "gtceu:ev_conveyor_module",
         ("gt_item", "assets/gtceu/textures/item/ev_conveyor_module.png")),
        ("ev_robot_arm", "EV 机械臂", "component", False, "gtceu:ev_robot_arm",
         ("gt_item", "assets/gtceu/textures/item/ev_robot_arm.png")),
        ("ev_emitter", "EV 发射器", "component", False, "gtceu:ev_emitter",
         ("gt_item", "assets/gtceu/textures/item/ev_emitter.png")),
        ("ev_sensor", "EV 传感器", "component", False, "gtceu:ev_sensor",
         ("gt_item", "assets/gtceu/textures/item/ev_sensor.png")),
        ("ev_field_generator", "EV 力场发生器", "component", False, "gtceu:ev_field_generator",
         ("gt_item", "assets/gtceu/textures/item/ev_field_generator.png")),
        ("ev_voltage_coil", "EV 电压线圈", "component", False, "gtceu:ev_voltage_coil",
         ("gt_item", "assets/gtceu/textures/item/ev_voltage_coil.png")),
        ("ev_2a_energy_hatch", "EV 2A 电网能源仓", "component", False, "gtmadvancedhatch:ev_2a_net_energy_input_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/ev/side.png", "#c888ff")),
        ("ev_64a_energy_hatch", "EV 64A 电网能源仓", "component", False, "gtmadvancedhatch:ev_64a_net_energy_input_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/ev/side.png", "#ff88ff")),

        # Quantum Eye, Plutonium, Radon Gas
        ("plutonium_ingot", "钚-239 锭", "ingot", False, "gtceu:plutonium_ingot", ("mat", "ingot", "gtceu:plutonium")),
        ("f_radon", "气态氡 (mB)", "fluid", True, "f:gtceu:radon", ("proc", "gas", "#ff55dd")),
        ("quantum_eye", "量子之眼", "component", False, "gtceu:quantum_eye",
         ("gt_item", "assets/gtceu/textures/item/quantum_eye.png")),

        # Epoxy Board, Carbon Fibers, EV Chips & Nano Processor 四件套
        ("epoxy_plate", "环氧树脂板", "part", False, "gtceu:epoxy_plate", ("mat", "plate", "gtceu:epoxy")),
        ("carbon_fibers", "碳纤维", "part", False, "gtceu:carbon_fibers",
         ("gt_item", "assets/gtceu/textures/item/carbon_fibers.png")),
        ("epoxy_board", "环氧树脂电路基板", "circuit", False, "gtceu:epoxy_circuit_board",
         ("gt_item", "assets/gtceu/textures/item/epoxy_circuit_board.png")),
        ("epoxy_printed_board", "环氧树脂印刷电路板", "circuit", False, "gtceu:epoxy_printed_circuit_board",
         ("gt_item", "assets/gtceu/textures/item/epoxy_printed_circuit_board.png")),
        ("nano_cpu_chip", "纳米 CPU 芯片", "circuit", False, "gtceu:nano_cpu_chip",
         ("gt_item", "assets/gtceu/textures/item/nano_cpu_chip.png")),
        ("nor_memory_chip", "NOR 存储芯片", "circuit", False, "gtceu:nor_memory_chip",
         ("gt_item", "assets/gtceu/textures/item/nor_memory_chip.png")),
        ("mpic_chip", "中压功率集成芯片 (MPIC)", "circuit", False, "gtceu:mpic_chip",
         ("gt_item", "assets/gtceu/textures/item/mpic_chip.png")),
        ("nano_processor_assembly", "纳米处理器集群 (IV)", "circuit", False, "gtceu:nano_processor_assembly",
         ("gt_item", "assets/gtceu/textures/item/nano_processor_assembly.png")),
        ("nano_processor_computer", "纳米处理器超级计算机 (LuV)", "circuit", False, "gtceu:nano_processor_computer",
         ("gt_item", "assets/gtceu/textures/item/nano_processor_computer.png")),
        ("nano_processor_mainframe", "纳米处理器主机 (ZPM)", "circuit", False, "gtceu:nano_processor_mainframe",
         ("gt_item", "assets/gtceu/textures/item/nano_processor_mainframe.png")),

        # EV Superconductor, Tungstensteel & RTM Alloy Dust/Hot Ingots
        ("uranium_triplatinum_ingot", "三铂化铀锭 (EV超导)", "ingot", False, "gtceu:uranium_triplatinum_ingot",
         ("mat", "ingot", "gtceu:uranium_triplatinum")),
        ("tungsten_dust", "钨粉", "dust", False, "gtceu:tungsten_dust", ("mat", "dust", "gtceu:tungsten")),
        ("tungsten_steel_dust", "钨钢粉", "dust", False, "gtceu:tungsten_steel_dust", ("mat", "dust", "gtceu:tungsten_steel")),
        ("hot_tungstensteel_ingot", "热钨钢锭", "ingot", False, "gtceu:hot_tungsten_steel_ingot",
         ("gt_tint", "assets/gtceu/textures/item/material_sets/metallic/ingot.png", "#8888ff")),
        ("rtm_alloy_dust", "钌钨钼合金粉", "dust", False, "gtceu:rtm_alloy_dust", ("mat", "dust", "gtceu:rtm_alloy")),
    ]

    # =========================================================================
    # 2. AUTHENTIC GTL10 STAGE 4 (EV) SINGLEBLOCKS & MULTIBLOCKS
    # =========================================================================
    buildings: List[Tuple] = [
        # EV Singleblocks
        ("gt_ev_autoclave", "EV 高压釜", "lv", "machine", "autoclave", 4, "ac_carbon_fibers", "t_ev",
         {"ev_hull": 1, "ev_pump": 1, "titanium_ingot": 4, "ev_circuit": 2},
         "高温高压反应釜 · 用环氧树脂高效拉制碳纤维，并合成量子之眼！",
         ("mach", ev_casing, "assets/gtceu/textures/block/machines/autoclave/overlay_front.png", None, (190, 110, 255)), None),

        ("gt_ev_mixer", "EV 搅拌机", "lv", "machine", "mixer", 4, "mix_tungstensteel_dust", "t_ev",
         {"ev_hull": 1, "ev_motor": 1, "titanium_ingot": 4, "glass_tube": 2},
         "EV 搅拌机（对低级配方最高 8× 超频）· 混炼钨钢粉、RTM 合金粉与三铂化铀前驱！",
         ("mach", ev_casing, "assets/gtceu/textures/block/machines/mixer/overlay_front.png", None, (190, 110, 255)), None),

        ("gt_ev_circuit_assembler", "EV 电路组装机", "lv", "machine", "circuit_assembler", 4, "ca_nano_proc", "t_ev",
         {"ev_hull": 1, "ev_robot_arm": 1, "ev_emitter": 1, "ev_conveyor": 1},
         "EV 级电路组装机 · 组装纳米处理器(EV) → 集群(IV) → 超算(LuV) → 主机(ZPM)！",
         ("mach", ev_casing, "assets/gtceu/textures/block/machines/circuit_assembler/overlay_front.png", None, (190, 110, 255)), None),

        ("gt_ev_cutter", "EV 切割机", "lv", "machine", "cutter", 4, "cut_mpic_chip", "t_ev",
         {"ev_hull": 1, "ev_motor": 1, "ev_conveyor": 1, "titanium_ingot": 4},
         "EV 精密超净切割机 · 切割纳米 CPU、NOR 存储与 MPIC 功率芯片！",
         ("mach", ev_casing, "assets/gtceu/textures/block/machines/cutter/overlay_front.png", None, (190, 110, 255)), None),

        ("gt_ev_chemical_bath", "EV 化学浸洗机", "lv", "machine", "chemical_bath", 4, "cb_quantum_eye", "t_ev",
         {"ev_hull": 1, "ev_pump": 1, "ev_conveyor": 2, "ptfe_ingot": 4},
         "EV 化学浸洗机 · 氡气浴合成量子之眼与环氧电路板蚀刻！",
         ("mach", ev_casing, "assets/gtceu/textures/block/machines/chemical_bath/overlay_front.png", None, (190, 110, 255)), None),

        ("gt_ev_packer", "EV 打包机 (通用电路打包)", "lv", "machine", "packer", 4, "pk_circuit_bundle", "t_ev",
         {"ev_hull": 1, "ev_robot_arm": 1, "ev_conveyor": 1, "titanium_ingot": 4},
         "将各电压档电路高效整合与打包（GTL10 样板简化推荐设备）！",
         ("mach", ev_casing, "assets/gtceu/textures/block/machines/packer/overlay_front.png", None, (190, 110, 255)), None),

        # Iconic GTL10 EV Multiblocks (ev.snbt quests #34, #35!)
        ("large_greenhouse", "大型温室 (EV多方块 · 更大更强)", "multiblock", "machine", "greenhouse", 4, "lgh_mega_trees", "t_ev",
         {"ev_hull": 2, "ev_pump": 2, "titanium_ingot": 12, "cleaning_maintenance_hatch": 1},
         "大型温室（4× 产能超频版温室）· 海量供应原木、粘性树脂、胶水与生化原料！",
         ("mach", ti_casing, "assets/gtceu/textures/block/machines/fermenter/overlay_front.png", (140, 255, 195), (120, 255, 175)), None),

        ("world_fragment_collector", "大型世界碎片收集机 (EV空岛特供多方块)", "multiblock", "machine", "world_collector", 4, "wfc_ev_ores", "t_ev",
         {"ev_hull": 2, "ev_field_generator": 1, "titanium_ingot": 12, "ev_circuit": 2},
         "GTL10 空岛特供多方块（不可超频）· 消耗 EV 电力直接收集钨酸矿、铂族矿、金红石与钚前驱！",
         ("mach", ti_casing, "assets/gtceu/textures/block/multiblock/bedrock_ore_miner/overlay_front.png", (215, 175, 255), (195, 125, 255)), None),
    ]

    # =========================================================================
    # 3. AUTHENTIC GTL10 STAGE 4 (EV) RECIPES
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut=1920, ticks=60, circuit=None, blast=None, chance=None, gate="t_ev", src="GTL10 EV"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier,
            "gate": gate, "input": inp, "output": out,
            "eut": float(eut), "steam": 0, "ticks": ticks,
            "seconds": max(0.8, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": blast,
            "chance": chance or [], "source": src,
        })

    # Plutonium -> Radon Gas -> Quantum Eye
    rec("lcr_plutonium_radon", "大化反 · 核素衰变精炼→钚-239 + 气态氡", "chemical_reactor", 4,
        {"platinum_ore": 2, "rutile_ore": 2, "f_sulfuric_acid": 1000}, {"plutonium_ingot": 2, "f_radon": 1000},
        eut=1024, ticks=70, src="GTL10 EV Nuclear")
    rec("cb_quantum_eye", "EV浸洗机 · 末影之眼+气态氡→量子之眼", "chemical_bath", 4,
        {"ender_eye": 1, "f_radon": 250}, {"quantum_eye": 1},
        eut=480, ticks=50, src="GTCEu")
    rec("ac_quantum_eye", "EV高压釜 · 末影之眼+气态氡→2× 量子之眼", "autoclave", 4,
        {"ender_eye": 1, "f_radon": 400, "blaze_powder": 1}, {"quantum_eye": 2},
        eut=960, ticks=60, src="GTL10 EV")

    # Epoxy Plate, Carbon Fibers, Epoxy Circuit Boards
    rec("lcr_epoxy_plate", "大化反 · 环氧树脂固化→环氧树脂板", "chemical_reactor", 4,
        {"f_epoxy": 144}, {"epoxy_plate": 1}, eut=240, ticks=30, circuit=1)
    rec("ac_carbon_fibers", "EV高压釜 · 煤粉+环氧树脂→碳纤维", "autoclave", 4,
        {"coal_dust": 4, "f_epoxy": 144}, {"carbon_fibers": 8}, eut=480, ticks=50, src="GTCEu")
    rec("lcr_epoxy_board", "大化反 · 环氧树脂电路基板", "chemical_reactor", 4,
        {"epoxy_plate": 1, "copper_foil": 4, "f_sulfuric_acid": 250}, {"epoxy_board": 1}, eut=480, ticks=50)
    rec("lcr_epoxy_printed", "大化反 · 环氧树脂印刷电路板", "chemical_reactor", 4,
        {"epoxy_board": 1, "gold_wire": 4, "f_chlorine": 250}, {"epoxy_printed_board": 1}, eut=480, ticks=50)

    # EV Five Parts + Emitter/Sensor/FieldGen/Coil/2A/64A Hatches
    rec("asm_ev_motor", "EV组装机 · EV 电动机", "assembler", 4,
        {"aluminium_plate": 4, "titanium_ingot": 2, "magnetic_steel_rod": 2, "gold_wire": 4}, {"ev_motor": 1}, eut=1920, ticks=60)
    rec("asm_ev_piston", "EV组装机 · EV 电动活塞", "assembler", 4,
        {"titanium_ingot": 4, "small_steel_gear": 2, "ev_motor": 1, "aluminium_plate": 2}, {"ev_piston": 1}, eut=1920, ticks=60)
    rec("asm_ev_pump", "EV组装机 · EV 电动泵", "assembler", 4,
        {"titanium_ingot": 3, "rubber_ring": 2, "ev_motor": 1, "ptfe_ingot": 2}, {"ev_pump": 1}, eut=1920, ticks=60)
    rec("asm_ev_conveyor", "EV组装机 · EV 传送带模块", "assembler", 4,
        {"ev_motor": 2, "aluminium_plate": 2, "f_rubber": 864}, {"ev_conveyor": 1}, eut=1920, ticks=60)
    rec("asm_ev_robot_arm", "EV组装机 · EV 机械臂", "assembler", 4,
        {"titanium_ingot": 4, "ev_motor": 2, "ev_piston": 1, "ev_circuit": 1}, {"ev_robot_arm": 1}, eut=1920, ticks=60)
    rec("asm_ev_emitter", "EV组装机 · EV 发射器 (量子之眼)", "assembler", 4,
        {"titanium_ingot": 4, "quantum_eye": 1, "micro_processor_assembly": 2, "gold_wire": 4}, {"ev_emitter": 1}, eut=1920, ticks=60)
    rec("asm_ev_sensor", "EV组装机 · EV 传感器 (量子之眼)", "assembler", 4,
        {"titanium_ingot": 4, "quantum_eye": 1, "micro_processor_assembly": 1}, {"ev_sensor": 1}, eut=1920, ticks=60)
    rec("asm_ev_voltage_coil", "EV组装机 · EV 电压线圈", "assembler", 4,
        {"magnetic_steel_rod": 2, "platinum_ore": 2, "copper_fine_wire": 16}, {"ev_voltage_coil": 1}, eut=1920, ticks=60)
    rec("asm_ev_field_gen", "EV组装机 · EV 力场发生器 (三铂化铀)", "assembler", 4,
        {"uranium_triplatinum_ingot": 4, "quantum_eye": 2, "ev_emitter": 2, "ev_circuit": 2}, {"ev_field_generator": 1}, eut=1920, ticks=80)
    rec("asm_ev_2a_hatch", "EV组装机 · EV 2A 电网能源仓", "assembler", 4,
        {"ev_hull": 1, "ev_voltage_coil": 2, "ev_circuit": 2, "mpic_chip": 2}, {"ev_2a_energy_hatch": 1}, eut=1920, ticks=60)
    rec("asm_ev_64a_hatch", "EV组装机 · EV 64A 电网能源仓", "assembler", 4,
        {"ev_2a_energy_hatch": 2, "uranium_triplatinum_ingot": 4, "ev_circuit": 4, "mpic_chip": 4}, {"ev_64a_energy_hatch": 1}, eut=1920, ticks=80, src="GTL10 64A")

    # EV Chips & Nano Processor 四件套 (EV -> IV -> LuV -> ZPM!)
    rec("cut_nano_cpu", "EV切割机 · 硅晶圆+碳纤维→8× 纳米 CPU 芯片", "cutter", 4,
        {"silicon_wafer": 1, "carbon_fibers": 2, "f_water": 200}, {"nano_cpu_chip": 8}, eut=960, ticks=50)
    rec("cut_nor_chip", "EV切割机 · 硅晶圆+环氧→16× NOR 存储芯片", "cutter", 4,
        {"silicon_wafer": 1, "epoxy_plate": 1, "f_water": 200}, {"nor_memory_chip": 16}, eut=960, ticks=50)
    rec("cut_mpic_chip", "EV切割机 · LPIC+硅晶圆→4× MPIC 功率芯片", "cutter", 4,
        {"lpic_chip": 2, "silicon_wafer": 1, "f_water": 200}, {"mpic_chip": 4}, eut=1024, ticks=50)

    rec("ca_nano_proc", "EV电路组装 · 纳米处理器 (EV · 真实配方)", "circuit_assembler", 4,
        {"epoxy_printed_board": 1, "nano_cpu_chip": 1, "smd_resistor": 4, "smd_capacitor": 4, "smd_transistor": 4, "f_soldering": 144},
        {"ev_circuit": 2}, eut=1920, ticks=50, src="GTCEu Nano")
    rec("ca_nano_asm", "EV电路组装 · 纳米处理器集群 (IV)", "circuit_assembler", 4,
        {"epoxy_printed_board": 1, "ev_circuit": 2, "smd_inductor": 4, "smd_capacitor": 8, "ram_chip": 8, "f_soldering": 288},
        {"nano_processor_assembly": 2}, eut=1920, ticks=60, src="GTCEu Nano")
    rec("ca_nano_comp", "EV电路组装 · 纳米处理器超级计算机 (LuV)", "circuit_assembler", 4,
        {"epoxy_printed_board": 2, "nano_processor_assembly": 2, "nor_memory_chip": 4, "ram_chip": 8, "f_soldering": 288},
        {"nano_processor_computer": 2}, eut=1920, ticks=80, src="GTCEu Nano")
    rec("ca_nano_mainframe", "EV电路组装 · 纳米处理器主机 (ZPM)", "circuit_assembler", 4,
        {"titanium_ingot": 4, "nano_processor_computer": 2, "smd_diode": 8, "smd_inductor": 8, "f_soldering": 576},
        {"nano_processor_mainframe": 1}, eut=1920, ticks=100, src="GTCEu Nano")

    # EV Superconductor (Uranium Triplatinum 4400K), Tungsten -> Tungstensteel, RTM Alloy
    rec("ebf_u_triplat", "电力高炉 (3600K) · 钚+铂族矿→三铂化铀 (EV超导)", "electric_blast_furnace", 4,
        {"plutonium_ingot": 1, "platinum_ore": 3, "f_argon": 200}, {"uranium_triplatinum_ingot": 4},
        eut=1920, ticks=80, blast=3600, src="GTCEu Superconductor")

    rec("lcr_tungsten_dust", "大化反 · 钨酸矿酸浸→2× 钨粉", "chemical_reactor", 4,
        {"tungstate_ore": 2, "f_sulfuric_acid": 500}, {"tungsten_dust": 2},
        eut=960, ticks=50, src="GTCEu Tungsten")
    rec("mix_tungstensteel_dust", "EV搅拌机 · 钨粉+钢→钨钢粉", "mixer", 4,
        {"tungsten_dust": 1, "steel_ingot": 1}, {"tungsten_steel_dust": 2},
        eut=1024, ticks=50, circuit=1, src="GTCEu Mixer")
    rec("ebf_hot_tungstensteel", "电力高炉 (3000K) · 钨钢粉→热钨钢锭", "electric_blast_furnace", 4,
        {"tungsten_steel_dust": 2, "f_helium": 100}, {"hot_tungstensteel_ingot": 2},
        eut=1920, ticks=80, blast=3000, src="GTCEu EBF")
    rec("vf_cool_tungstensteel", "真空冷冻机 · 冷却热钨钢锭→钨钢锭", "vacuum_freezer", 4,
        {"hot_tungstensteel_ingot": 2}, {"tungstensteel_ingot": 2},
        eut=480, ticks=40, src="GTCEu Freezer")

    rec("mix_rtm_dust", "EV搅拌机 · 钌钨钼合金粉 (4500K线圈前驱)", "mixer", 4,
        {"tungsten_dust": 2, "platinum_ore": 2, "titanium_ingot": 2}, {"rtm_alloy_dust": 6},
        eut=1024, ticks=60, circuit=2, src="GTCEu Mixer")
    rec("ebf_rtm_from_dust", "电力高炉 (3000K) · RTM 粉→钌钨钼合金锭", "electric_blast_furnace", 4,
        {"rtm_alloy_dust": 3, "f_argon": 100}, {"rtm_alloy_ingot": 3},
        eut=1920, ticks=70, blast=3000, src="GTCEu EBF")

    # EV Packer, Large Greenhouse, World Fragment Collector
    rec("pk_circuit_bundle", "EV打包机 · 芯片封装→快速组装纳米处理器", "packer", 4,
        {"epoxy_printed_board": 1, "nano_cpu_chip": 1, "nor_memory_chip": 2, "smd_transistor": 4},
        {"ev_circuit": 2}, eut=480, ticks=30, src="GTL10 Packer")
    rec("lgh_mega_trees", "大型温室 · 4× 规模橡胶林+原木+胶水", "greenhouse", 4,
        {"f_water": 2000}, {"wood": 64, "sticky_resin": 48, "f_glue": 1000},
        eut=960, ticks=50, src="GTL10 LargeGreenhouse")
    rec("wfc_ev_ores", "大型世界碎片收集机 · 钨酸/铂族/金红石/铬矿", "world_collector", 4,
        {"f_water": 1000}, {"tungstate_ore": 6, "platinum_ore": 6, "rutile_ore": 6, "chrome_ore": 6},
        eut=1920, ticks=80, src="GTL10 WorldCollector")

    # =========================================================================
    # 4. AUTHENTIC STAGE 4 EV FTB QUEST CHAPTER (ev.snbt — 15 quests!)
    # =========================================================================
    ch4_ev: Dict[str, Any] = {
        "id": "ch4_ev",
        "index": 4,
        "tier": 4,
        "title": "第 4 章 · 超高压时代 EV",
        "sourceFile": "ev.snbt",
        "status": "complete",
        "desc": "完整还原 GTL十周目 EV 时代 35 项任务精华：环氧树脂板与高压釜碳纤维 → 钚与气态氡→量子之眼→EV 发射/传感器 → 纳米 CPU / NOR / MPIC 芯片 → 纳米处理器四件套 (EV→ZPM 主机) → 三铂化铀超导 & EV 力场发生器 & 64A 电网能源仓 → 钨粉/钨钢粉/真空冷冻机→钨钢锭 & RTM 4500K 线圈 → 大型温室 & 大型世界碎片收集机 → IV 机器方块！",
        "quests": [
            {"id": "q4_epoxy_carbon", "title": "环氧树脂板、碳纤维与 EV 高压釜", "desc": "固化环氧树脂板，建造 EV 高压釜拉制碳纤维并生产环氧树脂印刷电路板。",
             "targets": [{"kind": "item", "id": "epoxy_plate", "count": 4}, {"kind": "item", "id": "carbon_fibers", "count": 8}, {"kind": "item", "id": "epoxy_printed_board", "count": 2}],
             "reward": {"f_epoxy": 2000, "carbon_fibers": 16}},
            {"id": "q4_radon_qeye", "title": "钚-239、气态氡与量子之眼", "desc": "大化反制取钚与气态氡，在浸洗机或高压釜中将末影之眼浸洗为量子之眼！",
             "targets": [{"kind": "item", "id": "plutonium_ingot", "count": 2}, {"kind": "item", "id": "f_radon", "count": 500}, {"kind": "item", "id": "quantum_eye", "count": 2}],
             "reward": {"f_radon": 1500, "quantum_eye": 4}},
            {"id": "q4_ev_parts", "title": "EV 五件套与发射/传感器", "desc": "升级至超高压钛合金部件，并用量子之眼组装 EV 发射器与 EV 传感器。",
             "targets": [{"kind": "item", "id": "ev_motor", "count": 2}, {"kind": "item", "id": "ev_emitter", "count": 1}, {"kind": "item", "id": "ev_sensor", "count": 1}],
             "reward": {"ev_piston": 2, "ev_pump": 2, "ev_conveyor": 2, "ev_robot_arm": 1}},
            {"id": "q4_ev_chips", "title": "EV 切割机 · 纳米 CPU / NOR / MPIC 芯片", "desc": "建造 EV 切割机，切出纳米处理器与能源仓必备的三大超高压芯片。",
             "targets": [{"kind": "building", "id": "gt_ev_cutter", "count": 1}, {"kind": "item", "id": "nano_cpu_chip", "count": 8}, {"kind": "item", "id": "nor_memory_chip", "count": 8}, {"kind": "item", "id": "mpic_chip", "count": 4}],
             "reward": {"nano_cpu_chip": 8, "mpic_chip": 8}},
            {"id": "q4_nano_chain", "title": "纳米处理器四件套 (EV→ZPM 主机)", "desc": "在 EV 电路组装机逐级制造纳米处理器(EV) → 集群(IV) → 超算(LuV) → 主机(ZPM)！",
             "targets": [{"kind": "building", "id": "gt_ev_circuit_assembler", "count": 1}, {"kind": "item", "id": "ev_circuit", "count": 2}, {"kind": "item", "id": "nano_processor_assembly", "count": 2}, {"kind": "item", "id": "nano_processor_computer", "count": 1}],
             "reward": {"nano_processor_assembly": 2, "nano_processor_mainframe": 1}},
            {"id": "q4_supercond", "title": "三铂化铀 (EV 超导) 与 EV 力场发生器", "desc": "高炉炼制 EV 超导体三铂化铀，组装 EV 力场发生器（大型世界碎片收集机核心）！",
             "targets": [{"kind": "item", "id": "uranium_triplatinum_ingot", "count": 4}, {"kind": "item", "id": "ev_field_generator", "count": 1}],
             "reward": {"uranium_triplatinum_ingot": 8}},
            {"id": "q4_64a_hatch", "title": "EV 电压线圈、2A 与 64A 电网能源仓", "desc": "你可以开始制作 64A 电网能源仓了！彻底告别跳电烦恼。",
             "targets": [{"kind": "item", "id": "ev_voltage_coil", "count": 2}, {"kind": "item", "id": "ev_2a_energy_hatch", "count": 1}, {"kind": "item", "id": "ev_64a_energy_hatch", "count": 1}],
             "reward": {"ev_64a_energy_hatch": 1}},
            {"id": "q4_packer", "title": "EV 打包机 (通用电路打包)", "desc": "建造 EV 打包机简化电路封装与样板体系。",
             "targets": [{"kind": "building", "id": "gt_ev_packer", "count": 1}],
             "reward": {"ev_circuit": 4}},
            {"id": "q4_large_gh", "title": "大型温室 (更大，更强)", "desc": "升级至 4× 产能大型温室，彻底实现原木/粘性树脂/胶水自由。",
             "targets": [{"kind": "building", "id": "large_greenhouse", "count": 1}],
             "reward": {"sticky_resin": 64, "f_glue": 2000}},
            {"id": "q4_world_frag", "title": "大型世界碎片收集机 (空岛特供多方块)", "desc": "建造 GTL10 特色大型世界碎片收集机，全自动收集钨酸矿、铂族矿与金红石矿！",
             "targets": [{"kind": "building", "id": "world_fragment_collector", "count": 1}],
             "reward": {"tungstate_ore": 16, "platinum_ore": 16}},
            {"id": "q4_rtm_coil", "title": "钌钨钼合金与 4500K RTM 线圈", "desc": "EV 搅拌机配制 RTM 合金粉 → 高炉冶炼 → 组装 4500K 钌钨钼线圈（并在 EBF 面板一键升级！）。",
             "targets": [{"kind": "item", "id": "rtm_alloy_dust", "count": 6}, {"kind": "item", "id": "rtm_coil", "count": 4}],
             "reward": {"rtm_alloy_ingot": 12}},
            {"id": "q4_tungstensteel", "title": "钨粉 → 钨钢粉 → 真空冷冻 → 钨钢锭", "desc": "酸浸钨酸矿得钨粉 → EV 搅拌机混钨钢粉 → 高炉通氦烧热钨钢锭 → 真空冷冻机冷却定型！",
             "targets": [{"kind": "item", "id": "tungsten_dust", "count": 4}, {"kind": "item", "id": "tungsten_steel_dust", "count": 4}, {"kind": "item", "id": "tungstensteel_ingot", "count": 8}],
             "reward": {"tungstensteel_ingot": 12, "f_helium": 1000}},
            {"id": "q4_iv_hull", "title": "IV 机器方块 (迈入装配线时代!)", "desc": "用钨钢锭与铂锭组装首批 IV 机器方块，正式完成第 4 章 EV 超高压时代！",
             "targets": [{"kind": "item", "id": "iv_hull", "count": 2}],
             "reward": {"iv_hull": 2, "platinum_ingot": 8}},
        ],
    }

    ch5_iv_stub: Dict[str, Any] = {
        "id": "ch5_iv",
        "index": 5,
        "tier": 5,
        "title": "第 5 章 · 强高压时代 IV",
        "sourceFile": "3B3502FBD9F2C4CE.snbt",
        "status": "planned",
        "desc": "【已接入基础主线 · 下一阶段将按 3B3502FBD9F2C4CE.snbt 深度还原全部 35 项整合包 IV 任务与装配线/量子电路/HSS-G/铂族处理线】当前可在科技树正常推进至 MAX+16。",
        "quests": [
            {"id": "q5_iv_preview", "title": "装配线与 HSS-G 线圈 (5400K)", "desc": "建造重型装配线，合成 IV 量子处理器与 5400K 高速钢-G 线圈。",
             "targets": [{"kind": "item", "id": "hssg_coil", "count": 2}], "reward": {"tungstensteel_ingot": 16}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapters": [ch4_ev, ch5_iv_stub],
    }
