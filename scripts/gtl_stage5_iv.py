"""Stage 5 (强高压时代 IV: 3B3502FBD9F2C4CE.snbt — 35 quests) Authentic GTL10 Expansion + FTB Quest Chapter.

Covers the entire GTL10 IV Era:
- IV Components (Motor/Piston/Pump/Conveyor/Robot Arm/Emitter/Sensor/Field Generator) + Quantum Star!
- IV Parallel Control Hatch (4x 并行控制仓), Auto-Config Maintenance Hatch ("五倍速！！"), IV 2A & 64A Energy Hatches!
- Special Carbides & Alloys ("各种锭"): Tungsten Carbide, Titanium Carbide, Tantalum Carbide, Molybdenum Disilicide, HSLA Steel, HSS-E & HSS-S!
- Fiber-Reinforced Circuit Board + Full Advanced SMD Five-Piece Set!
- QBit CPU Chip & HPIC Chip -> Quantum Processor (IV) -> Assembly (LuV) -> Supercomputer (ZPM) -> Mainframe (UV)!
- Lanthanide Line (Samarium Dust) -> Samarium Iron Arsenic Oxide (IV Superconductor)!
- Iconic GTL10 IV Multiblocks: Alloy Blast Smelter (合金冶炼炉 ABS), Large Circuit Assembler (大型电路组装机),
  Large Pyrolyse Oven (大型热解炉), Heat Exchanger (大型热交换机), Fission Reactor Module (裂变反应堆模块)!

Strictly uses LGPL-3.0 GTCEu 1.4.4 textures + local MC vanilla icons.
Excludes hk3gtl, sgjourney, gt_shanhai, shanhai_dev.
"""

from typing import Any, Callable, Dict, List, Tuple


def get_stage5_iv_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    iv_casing = "assets/gtceu/textures/block/casings/voltage/iv/side.png"
    ts_casing = "assets/gtceu/textures/block/casings/solid/machine_casing_robust_tungstensteel.png"
    ht_casing = "assets/gtceu/textures/block/casings/gcym/high_temperature_smelting_casing.png"

    # =========================================================================
    # 1. AUTHENTIC GTL10 STAGE 5 (IV) ITEMS
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # IV Components & Parallel / Maintenance / Energy Hatches
        ("quantum_star", "量子之星", "component", False, "gtceu:quantum_star",
         ("gt_item", "assets/gtceu/textures/item/quantum_star.png")),
        ("iv_motor", "IV 电动机", "component", False, "gtceu:iv_electric_motor",
         ("gt_item", "assets/gtceu/textures/item/iv_electric_motor.png")),
        ("iv_piston", "IV 电动活塞", "component", False, "gtceu:iv_electric_piston",
         ("gt_item", "assets/gtceu/textures/item/iv_electric_piston.png")),
        ("iv_pump", "IV 电动泵", "component", False, "gtceu:iv_electric_pump",
         ("gt_item", "assets/gtceu/textures/item/iv_electric_pump.png")),
        ("iv_conveyor", "IV 传送带模块", "component", False, "gtceu:iv_conveyor_module",
         ("gt_item", "assets/gtceu/textures/item/iv_conveyor_module.png")),
        ("iv_robot_arm", "IV 机械臂", "component", False, "gtceu:iv_robot_arm",
         ("gt_item", "assets/gtceu/textures/item/iv_robot_arm.png")),
        ("iv_emitter", "IV 发射器", "component", False, "gtceu:iv_emitter",
         ("gt_item", "assets/gtceu/textures/item/iv_emitter.png")),
        ("iv_sensor", "IV 传感器", "component", False, "gtceu:iv_sensor",
         ("gt_item", "assets/gtceu/textures/item/iv_sensor.png")),
        ("iv_field_generator", "IV 力场发生器", "component", False, "gtceu:iv_field_generator",
         ("gt_item", "assets/gtceu/textures/item/iv_field_generator.png")),
        ("iv_parallel_hatch", "IV 4× 并行控制仓", "component", False, "gtceu:iv_parallel_hatch",
         ("gt_item", "assets/gtceu/textures/block/machines/parallel_hatch_mk1/overlay_front.png")),
        ("auto_config_maint_hatch", "全自动配置维护仓 (五倍速)", "component", False, "gtceu:auto_configuration_maintenance_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/cleanroom/filter_casing.png", "#ffe066")),
        ("iv_2a_energy_hatch", "IV 2A 电网能源仓", "component", False, "gtmadvancedhatch:iv_2a_net_energy_input_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/iv/side.png", "#8898ff")),
        ("iv_64a_energy_hatch", "IV 64A 电网能源仓", "component", False, "gtmadvancedhatch:iv_64a_net_energy_input_hatch",
         ("gt_tint", "assets/gtceu/textures/block/casings/voltage/iv/side.png", "#aa77ff")),

        # IV Special Carbides, Disilicide, HSLA, HSS-E, HSS-S, Lanthanide & IV Superconductor!
        ("tungsten_carbide_ingot", "碳化钨锭", "ingot", False, "gtceu:tungsten_carbide_ingot", ("mat", "ingot", "gtceu:tungsten_carbide")),
        ("titanium_carbide_ingot", "碳化钛锭", "ingot", False, "gtceu:titanium_carbide_ingot", ("mat", "ingot", "gtceu:titanium_carbide")),
        ("tantalum_carbide_ingot", "碳化钽锭", "ingot", False, "gtceu:tantalum_carbide_ingot", ("mat", "ingot", "gtceu:tantalum_carbide")),
        ("molybdenum_disilicide_ingot", "二硅化钼锭", "ingot", False, "gtceu:molybdenum_disilicide_ingot", ("mat", "ingot", "gtceu:molybdenum_disilicide")),
        ("hsla_steel_ingot", "HSLA 钢锭", "ingot", False, "gtceu:hsla_steel_ingot", ("mat", "ingot", "gtceu:hsla_steel")),
        ("hsse_ingot", "高速钢-E 锭", "ingot", False, "gtceu:hsse_ingot", ("mat", "ingot", "gtceu:hsse")),
        ("hsss_ingot", "高速钢-S 锭", "ingot", False, "gtceu:hsss_ingot", ("mat", "ingot", "gtceu:hsss")),
        ("samarium_dust", "钐粉 (镧系稀土)", "dust", False, "gtceu:samarium_dust", ("mat", "dust", "gtceu:samarium")),
        ("samarium_sc_ingot", "钐铁砷氧化物 (IV超导)", "ingot", False, "gtceu:samarium_iron_arsenic_oxide_ingot",
         ("mat", "ingot", "gtceu:samarium_iron_arsenic_oxide")),

        # Fiber-Reinforced Board + Advanced SMD Five-Piece Set + Quantum Processor 四件套!
        ("fiber_reinforced_board", "纤维强化电路基板", "circuit", False, "gtceu:fiber_reinforced_circuit_board",
         ("gt_item", "assets/gtceu/textures/item/fiber_reinforced_circuit_board.png")),
        ("fiber_reinforced_printed_board", "纤维强化印刷电路板", "circuit", False, "gtceu:fiber_reinforced_printed_circuit_board",
         ("gt_item", "assets/gtceu/textures/item/fiber_reinforced_printed_circuit_board.png")),
        ("adv_smd_resistor", "高级贴片电阻 (Adv SMD)", "circuit", False, "gtceu:advanced_smd_resistor",
         ("gt_item", "assets/gtceu/textures/item/advanced_smd_resistor.png")),
        ("adv_smd_capacitor", "高级贴片电容 (Adv SMD)", "circuit", False, "gtceu:advanced_smd_capacitor",
         ("gt_item", "assets/gtceu/textures/item/advanced_smd_capacitor.png")),
        ("adv_smd_diode", "高级贴片二极管 (Adv SMD)", "circuit", False, "gtceu:advanced_smd_diode",
         ("gt_item", "assets/gtceu/textures/item/advanced_smd_diode.png")),
        ("adv_smd_inductor", "高级贴片电感 (Adv SMD)", "circuit", False, "gtceu:advanced_smd_inductor",
         ("gt_item", "assets/gtceu/textures/item/advanced_smd_inductor.png")),
        ("adv_smd_transistor", "高级贴片晶体管 (Adv SMD)", "circuit", False, "gtceu:advanced_smd_transistor",
         ("gt_item", "assets/gtceu/textures/item/advanced_smd_transistor.png")),
        ("qbit_cpu_chip", "量子位 CPU 芯片 (QBit)", "circuit", False, "gtceu:qbit_cpu_chip",
         ("gt_item", "assets/gtceu/textures/item/qbit_cpu_chip.png")),
        ("hpic_chip", "高压功率集成芯片 (HPIC)", "circuit", False, "gtceu:hpic_chip",
         ("gt_item", "assets/gtceu/textures/item/hpic_chip.png")),
        ("quantum_processor_assembly", "量子处理器集群 (LuV)", "circuit", False, "gtceu:quantum_processor_assembly",
         ("gt_item", "assets/gtceu/textures/item/quantum_processor_assembly.png")),
        ("quantum_processor_computer", "量子处理器超级计算机 (ZPM)", "circuit", False, "gtceu:quantum_processor_computer",
         ("gt_item", "assets/gtceu/textures/item/quantum_processor_computer.png")),
        ("quantum_processor_mainframe", "量子处理器主机 (UV)", "circuit", False, "gtceu:quantum_processor_mainframe",
         ("gt_item", "assets/gtceu/textures/item/quantum_processor_mainframe.png")),
    ]

    # =========================================================================
    # 2. AUTHENTIC GTL10 STAGE 5 (IV) SINGLEBLOCKS & MULTIBLOCKS
    # =========================================================================
    buildings: List[Tuple] = [
        # IV Singleblocks ("可能是最后一种小机器")
        ("gt_iv_mixer", "IV 搅拌机", "lv", "machine", "mixer", 5, "mix_hsse_prep", "t_iv",
         {"iv_hull": 1, "iv_motor": 1, "tungstensteel_ingot": 4, "glass_tube": 2},
         "最后一代单方块搅拌机（对低级配方最高 16× 超频）· 混炼高速钢与特种碳化物前驱。",
         ("mach", iv_casing, "assets/gtceu/textures/block/machines/mixer/overlay_front.png", None, (110, 130, 255)), None),

        ("gt_iv_assembler", "IV 组装机", "lv", "machine", "assembler", 5, "asm_adv_smd_res", "t_iv",
         {"iv_hull": 1, "iv_robot_arm": 1, "iv_conveyor": 2, "iv_circuit": 2},
         "最后一代单方块组装机 · 制造高级 SMD 贴片五件套、IV 部件与并行控制仓！",
         ("mach", iv_casing, "assets/gtceu/textures/block/machines/assembler/overlay_front.png", None, (110, 130, 255)), None),

        ("gt_iv_cutter", "IV 切割机", "lv", "machine", "cutter", 5, "cut_hpic_chip", "t_iv",
         {"iv_hull": 1, "iv_motor": 1, "iv_conveyor": 1, "tungsten_carbide_ingot": 4},
         "最后一代单方块切割机 · 切割高压功率芯片 (HPIC) 与量子位 CPU 芯片！",
         ("mach", iv_casing, "assets/gtceu/textures/block/machines/cutter/overlay_front.png", None, (110, 130, 255)), None),

        # Iconic GTL10 IV Multiblocks (3B3502FBD9F2C4CE.snbt quests #3, #20, #29, #31, #32!)
        ("alloy_blast_smelter", "合金冶炼炉 ABS (IV–UV多方块)", "multiblock", "machine", "alloy_blast_smelter", 8, "abs_hsse", "t_iv",
         {"iv_hull": 2, "tungsten_carbide_ingot": 8, "hssg_coil": 2, "iv_parallel_hatch": 1},
         "GCYM 招牌多方块 · 将搅拌+高炉合二为一，一步冶炼高速钢-E/S、碳化钨、镀铑钯与硅岩合金！",
         ("mach", ht_casing, "assets/gtceu/textures/block/multiblock/gcym/blast_alloy_smelter/overlay_front.png", None, (130, 150, 255)), None),

        ("large_circuit_assembler", "大型电路组装机 (IV–UV多方块)", "multiblock", "machine", "circuit_assembler", 8, "ca_quantum_proc", "t_iv",
         {"iv_hull": 2, "iv_robot_arm": 2, "iv_emitter": 2, "iv_parallel_hatch": 1},
         "GCYM 并行电路多方块 · 极速量产量子处理器(IV→UV 主机)及全部前代电路！",
         ("mach", ts_casing, "assets/gtceu/textures/block/multiblock/gcym/large_circuit_assembler/overlay_front.png", None, (115, 195, 255)), None),

        ("large_pyrolyse_oven", "大型热解炉 (IV多方块 · 更大更强)", "multiblock", "machine", "pyrolyse_oven", 5, "lpo_mega_ethylene", "t_iv",
         {"iv_hull": 2, "iv_piston": 2, "hssg_coil": 2, "tungstensteel_ingot": 12},
         "4× 超频大型热解炉（会一直陪着你）· 海量产乙烯、杂酚油与高纯碳源！",
         ("mach", ts_casing, "assets/gtceu/textures/block/multiblock/pyrolyse_oven/overlay_front.png", (180, 200, 255), (120, 155, 255)), None),

        ("heat_exchanger", "大型热交换机 (IV多方块 · 超临界蒸汽)", "power", "boiler", "", 5, "", "t_iv",
         {"iv_hull": 1, "titanium_carbide_ingot": 8, "iv_pump": 2, "tungstensteel_ingot": 8},
         "高温液态金属热交换 · 稳定产出 4,800 mB/s 工业级高压蒸汽（普通锅炉的 20 倍）！",
         ("mach", ts_casing, "assets/gtceu/textures/block/multiblock/generator/large_tungstensteel_boiler/overlay_front.png", None, (125, 215, 255)),
         {"boiler_steam": 4800}),

        ("fission_reactor_module", "裂变反应堆模块 (GTL10 IV多方块)", "multiblock", "machine", "fission_module", 5, "fis_pu_radon", "t_iv",
         {"iv_hull": 2, "tungstensteel_ingot": 12, "iv_field_generator": 1, "iv_circuit": 2},
         "GTL10 核裂变模块化多方块 · 一步批量产出钚-239、气态氡、钐粉与高能中子副产！",
         ("mach", ts_casing, "assets/gtceu/textures/block/machines/world_accelerator/overlay_front.png", (175, 255, 175), (90, 245, 120)), None),
    ]

    # =========================================================================
    # 3. AUTHENTIC GTL10 STAGE 5 (IV) RECIPES
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, eut=7680, ticks=60, circuit=None, blast=None, chance=None, gate="t_iv", src="GTL10 IV"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier,
            "gate": gate, "input": inp, "output": out,
            "eut": float(eut), "steam": 0, "ticks": ticks,
            "seconds": max(0.8, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": blast,
            "chance": chance or [], "source": src,
        })

    # Quantum Star & Lanthanide (Samarium) & IV Superconductor
    rec("lcr_samarium", "大化反 · 镧系稀土酸浸→钐粉", "chemical_reactor", 5,
        {"platinum_ore": 3, "chrome_ore": 2, "f_sulfuric_acid": 1000}, {"samarium_dust": 4, "platinum_ingot": 2},
        eut=3840, ticks=60, src="GTCEu Lanthanide")
    rec("ebf_samarium_sc", "电力高炉 (4500K) · 钐+铁+砷→钐铁砷氧化物 (IV超导)", "electric_blast_furnace", 5,
        {"samarium_dust": 2, "iron_dust": 2, "gallium_arsenide_dust": 2, "f_oxygen": 1000}, {"samarium_sc_ingot": 6},
        eut=7680, ticks=80, blast=4500, src="GTCEu Superconductor")
    rec("ac_quantum_star", "EV高压釜 · 量子之眼+气态氡+钚→量子之星", "autoclave", 4,
        {"quantum_eye": 2, "plutonium_ingot": 1, "f_radon": 1000}, {"quantum_star": 2},
        eut=1920, ticks=70, gate="t_iv", src="GTCEu")

    # IV Five Parts + Emitter/Sensor/FieldGen + Parallel / Auto-Maint / Energy Hatches
    rec("asm_iv_motor", "组装机 · IV 电动机", "assembler", 4,
        {"tungstensteel_ingot": 4, "platinum_ingot": 2, "magnetic_steel_rod": 2, "ev_motor": 1}, {"iv_motor": 1},
        eut=1920, ticks=60, gate="t_iv")
    rec("asm_iv_piston", "组装机 · IV 电动活塞", "assembler", 4,
        {"tungstensteel_ingot": 4, "iv_motor": 1, "small_steel_gear": 2, "platinum_ingot": 2}, {"iv_piston": 1},
        eut=1920, ticks=60, gate="t_iv")
    rec("asm_iv_pump", "组装机 · IV 电动泵", "assembler", 4,
        {"tungstensteel_ingot": 4, "iv_motor": 1, "ptfe_ingot": 4, "rubber_ring": 2}, {"iv_pump": 1},
        eut=1920, ticks=60, gate="t_iv")
    rec("asm_iv_conveyor", "组装机 · IV 传送带模块", "assembler", 4,
        {"iv_motor": 2, "platinum_ingot": 2, "f_pbi": 288}, {"iv_conveyor": 1},
        eut=1920, ticks=60, gate="t_iv")
    rec("asm_iv_robot_arm", "组装机 · IV 机械臂", "assembler", 4,
        {"tungstensteel_ingot": 4, "iv_motor": 2, "iv_piston": 1, "iv_circuit": 1}, {"iv_robot_arm": 1},
        eut=1920, ticks=60, gate="t_iv")
    rec("asm_iv_emitter", "组装机 · IV 发射器 (量子之星)", "assembler", 4,
        {"tungstensteel_ingot": 4, "quantum_star": 1, "iv_circuit": 2, "platinum_ingot": 2}, {"iv_emitter": 1},
        eut=1920, ticks=60, gate="t_iv")
    rec("asm_iv_sensor", "组装机 · IV 传感器 (量子之星)", "assembler", 4,
        {"tungstensteel_ingot": 4, "quantum_star": 1, "iv_circuit": 1}, {"iv_sensor": 1},
        eut=1920, ticks=60, gate="t_iv")
    rec("asm_iv_field_gen", "组装机 · IV 力场发生器 (钐超导)", "assembler", 5,
        {"samarium_sc_ingot": 4, "quantum_star": 2, "iv_emitter": 2, "iv_circuit": 2}, {"iv_field_generator": 1},
        eut=7680, ticks=80)
    rec("asm_iv_parallel", "IV组装机 · IV 4× 并行控制仓", "assembler", 5,
        {"iv_hull": 1, "iv_sensor": 1, "iv_emitter": 1, "iv_circuit": 4, "tungsten_carbide_ingot": 4},
        {"iv_parallel_hatch": 1}, eut=7680, ticks=80, src="GCYM Parallel")
    rec("asm_auto_maint", "IV组装机 · 全自动配置维护仓 (五倍速)", "assembler", 5,
        {"configurable_maintenance_hatch": 1, "iv_robot_arm": 2, "iv_circuit": 4, "quantum_star": 1},
        {"auto_config_maint_hatch": 1}, eut=7680, ticks=80, src="GTL10 AutoMaint")
    rec("asm_iv_2a_hatch", "IV组装机 · IV 2A 电网能源仓", "assembler", 5,
        {"iv_hull": 1, "ev_voltage_coil": 2, "iv_circuit": 2, "hpic_chip": 2},
        {"iv_2a_energy_hatch": 1}, eut=7680, ticks=60)
    rec("asm_iv_64a_hatch", "IV组装机 · IV 64A 电网能源仓", "assembler", 5,
        {"iv_2a_energy_hatch": 2, "samarium_sc_ingot": 4, "iv_circuit": 4, "hpic_chip": 4},
        {"iv_64a_energy_hatch": 1}, eut=7680, ticks=80, src="GTL10 64A")

    # Special Carbides, Disilicide, HSLA, HSS-E, HSS-S (EBF + Alloy Blast Smelter!)
    rec("ebf_tungsten_carbide", "电力高炉 (3058K) · 钨粉+碳→碳化钨锭", "electric_blast_furnace", 5,
        {"tungsten_dust": 2, "coal_dust": 2, "f_argon": 100}, {"tungsten_carbide_ingot": 2},
        eut=4096, ticks=60, blast=3058)
    rec("ebf_ti_carbide", "电力高炉 (3430K) · 钛+碳→碳化钛锭", "electric_blast_furnace", 5,
        {"titanium_ingot": 2, "coal_dust": 2, "f_argon": 100}, {"titanium_carbide_ingot": 2},
        eut=4096, ticks=60, blast=3430)
    rec("ebf_ta_carbide", "电力高炉 (4120K) · 锰+钨+碳→碳化钽锭", "electric_blast_furnace", 5,
        {"manganese_dust": 2, "tungsten_dust": 2, "coal_dust": 2, "f_helium": 100}, {"tantalum_carbide_ingot": 4},
        eut=6144, ticks=70, blast=4120)
    rec("ebf_mosi2", "电力高炉 (2300K) · 硅+钨酸矿→二硅化钼锭", "electric_blast_furnace", 5,
        {"silicon_ingot": 4, "tungstate_ore": 2}, {"molybdenum_disilicide_ingot": 4},
        eut=3840, ticks=60, blast=2300)
    rec("ebf_hsla", "电力高炉 (1711K) · 殷钢+钒钢+钛→HSLA 钢锭", "electric_blast_furnace", 5,
        {"invar_ingot": 2, "vanadium_steel_ingot": 2, "titanium_ingot": 1}, {"hsla_steel_ingot": 5},
        eut=3840, ticks=60, blast=1711)
    rec("mix_hsse_prep", "IV搅拌机 · 高速钢-G→高速钢-E/S 预混", "mixer", 5,
        {"hssg_ingot": 6, "chrome_ingot": 2, "platinum_ingot": 2}, {"hsse_ingot": 5, "hsss_ingot": 5},
        eut=6144, ticks=70, circuit=1)

    # Alloy Blast Smelter (ABS) one-step high-speed alloy production!
    rec("abs_hsse", "合金冶炼炉 · 一步熔炼高速钢-E + 高速钢-S", "alloy_blast_smelter", 5,
        {"tungstensteel_ingot": 6, "chrome_ingot": 2, "titanium_ingot": 2, "platinum_ingot": 2, "f_argon": 200},
        {"hsse_ingot": 8, "hsss_ingot": 8}, eut=7680, ticks=60, src="GCYM ABS")
    rec("abs_carbides", "合金冶炼炉 · 一步熔炼三大碳化物", "alloy_blast_smelter", 5,
        {"tungsten_dust": 4, "titanium_ingot": 4, "coal_dust": 8, "f_argon": 200},
        {"tungsten_carbide_ingot": 4, "titanium_carbide_ingot": 4, "tantalum_carbide_ingot": 4},
        eut=7680, ticks=60, src="GCYM ABS")
    rec("abs_rpp_fast", "合金冶炼炉 · 一步熔炼镀铑钯 (LuV前驱)", "alloy_blast_smelter", 6,
        {"platinum_ingot": 6, "iridium_ingot": 2, "f_argon": 200}, {"rhodium_plated_palladium": 10},
        eut=30720, ticks=50, gate="t_luv", src="GCYM ABS")

    # Fiber-Reinforced Board + Advanced SMD Five-Piece Set + QBit/HPIC + Quantum Processor 四件套!
    rec("lcr_fiber_board", "大化反 · 环氧+碳纤维→纤维强化基板", "chemical_reactor", 5,
        {"epoxy_plate": 2, "carbon_fibers": 4, "f_pbi": 144}, {"fiber_reinforced_board": 2}, eut=3840, ticks=50)
    rec("lcr_fiber_printed", "大化反 · 纤维强化印刷电路板", "chemical_reactor", 5,
        {"fiber_reinforced_board": 1, "platinum_ingot": 1, "f_sulfuric_acid": 250}, {"fiber_reinforced_printed_board": 1}, eut=3840, ticks=50)

    rec("asm_adv_smd_res", "IV组装机 · 高级贴片电阻 (Adv SMD)", "assembler", 5,
        {"tantalum_carbide_ingot": 1, "platinum_ingot": 1, "f_pbi": 144}, {"adv_smd_resistor": 16}, eut=3840, ticks=50)
    rec("asm_adv_smd_cap", "IV组装机 · 高级贴片电容 (Adv SMD)", "assembler", 5,
        {"titanium_carbide_ingot": 1, "hsla_steel_ingot": 1, "f_pbi": 144}, {"adv_smd_capacitor": 16}, eut=3840, ticks=50)
    rec("asm_adv_smd_dio", "IV组装机 · 高级贴片二极管 (Adv SMD)", "assembler", 5,
        {"gallium_arsenide_dust": 2, "platinum_ingot": 1, "f_pbi": 144}, {"adv_smd_diode": 16}, eut=3840, ticks=50)
    rec("asm_adv_smd_ind", "IV组装机 · 高级贴片电感 (Adv SMD)", "assembler", 5,
        {"hsse_ingot": 1, "platinum_ingot": 1, "f_pbi": 144}, {"adv_smd_inductor": 16}, eut=3840, ticks=50)
    rec("asm_adv_smd_tra", "IV组装机 · 高级贴片晶体管 (Adv SMD)", "assembler", 5,
        {"molybdenum_disilicide_ingot": 1, "platinum_ingot": 1, "f_pbi": 144}, {"adv_smd_transistor": 16}, eut=3840, ticks=50)

    rec("cut_qbit_cpu", "IV切割机 · 量子之眼+纳米CPU→8× QBit 芯片", "cutter", 5,
        {"nano_cpu_chip": 4, "quantum_eye": 1, "f_radon": 250}, {"qbit_cpu_chip": 8}, eut=4096, ticks=50)
    rec("cut_hpic_chip", "IV切割机 · MPIC+硅晶圆→4× HPIC 芯片", "cutter", 5,
        {"mpic_chip": 2, "silicon_wafer": 1, "f_water": 400}, {"hpic_chip": 4}, eut=4096, ticks=50)

    rec("ca_quantum_proc", "大型电路组装 · 量子处理器 (IV · 真实配方)", "circuit_assembler", 5,
        {"fiber_reinforced_printed_board": 1, "qbit_cpu_chip": 1, "nano_cpu_chip": 1, "adv_smd_capacitor": 4, "adv_smd_transistor": 4, "f_soldering": 144},
        {"iv_circuit": 2}, eut=7680, ticks=50, src="GTCEu Quantum")
    rec("ca_quantum_asm", "大型电路组装 · 量子处理器集群 (LuV)", "circuit_assembler", 5,
        {"fiber_reinforced_printed_board": 1, "iv_circuit": 2, "adv_smd_inductor": 4, "adv_smd_capacitor": 8, "ram_chip": 8, "f_soldering": 288},
        {"quantum_processor_assembly": 2}, eut=7680, ticks=60, src="GTCEu Quantum")
    rec("ca_quantum_comp", "大型电路组装 · 量子处理器超级计算机 (ZPM)", "circuit_assembler", 5,
        {"fiber_reinforced_printed_board": 2, "quantum_processor_assembly": 2, "nor_memory_chip": 8, "hpic_chip": 2, "f_soldering": 576},
        {"quantum_processor_computer": 2}, eut=7680, ticks=80, src="GTCEu Quantum")
    rec("ca_quantum_mainframe", "大型电路组装 · 量子处理器主机 (UV)", "circuit_assembler", 5,
        {"hssg_ingot": 4, "quantum_processor_computer": 2, "adv_smd_diode": 8, "adv_smd_inductor": 8, "f_soldering": 576},
        {"quantum_processor_mainframe": 1}, eut=7680, ticks=100, src="GTCEu Quantum")

    # Large Pyrolyse Oven & Fission Reactor Module
    rec("lpo_mega_ethylene", "大型热解炉 · 4× 规模干馏→煤炭+杂酚油+乙烯", "pyrolyse_oven", 5,
        {"wood": 64, "f_nitrogen": 1000}, {"coal": 80, "f_creosote": 4000, "f_ethylene": 3200},
        eut=3840, ticks=50, src="GTL10 LargePyrolyse")
    rec("fis_pu_radon", "裂变反应堆模块 · 核裂变→钚+气态氡+钐粉", "fission_module", 5,
        {"f_water": 2000, "tungstate_ore": 2}, {"plutonium_ingot": 4, "f_radon": 2000, "samarium_dust": 4},
        eut=4096, ticks=60, src="GTL10 FissionModule")

    # =========================================================================
    # 4. AUTHENTIC STAGE 5 IV FTB QUEST CHAPTER (3B3502FBD9F2C4CE.snbt — 15 quests!)
    # =========================================================================
    ch5_iv: Dict[str, Any] = {
        "id": "ch5_iv",
        "index": 5,
        "tier": 5,
        "title": "第 5 章 · 强高压时代 IV",
        "sourceFile": "3B3502FBD9F2C4CE.snbt",
        "status": "complete",
        "desc": "完整还原 GTL十周目 IV 时代 35 项任务精华：最后一代单机(IV 搅拌/组装/切割) → 碳化钨/碳化钛/碳化钽/二硅化钼/HSLA 与高速钢-G/E/S → IV 4× 并行控制仓 & 全自动配置维护仓(五倍速) → 合金冶炼炉 ABS & 大型电路组装机 & 大型热解炉 & 热交换机 & 裂变反应堆模块 → 纤维强化基板 + 高级贴片五件套 + 量子处理器四件套 → 装配线 & 5400K 高速钢-G 线圈！",
        "quests": [
            {"id": "q5_iv_singles", "title": "最后一代单机 · IV 搅拌 / 组装 / 切割", "desc": "升级至 IV 搅拌机、组装机与切割机，之后全面迈入 GCYM 大型并行多方块时代！",
             "targets": [{"kind": "building", "id": "gt_iv_mixer", "count": 1}, {"kind": "building", "id": "gt_iv_assembler", "count": 1}, {"kind": "building", "id": "gt_iv_cutter", "count": 1}],
             "reward": {"tungstensteel_ingot": 16, "platinum_ingot": 8}},
            {"id": "q5_carbides", "title": "各种锭 · 五大特种碳化物与 HSLA 钢", "desc": "冶炼碳化钨、碳化钛、碳化钽、二硅化钼与 HSLA 钢，铺平 GCYM 大机器材料地基！",
             "targets": [{"kind": "item", "id": "tungsten_carbide_ingot", "count": 4}, {"kind": "item", "id": "titanium_carbide_ingot", "count": 4}, {"kind": "item", "id": "tantalum_carbide_ingot", "count": 4}, {"kind": "item", "id": "molybdenum_disilicide_ingot", "count": 4}],
             "reward": {"hsla_steel_ingot": 12}},
            {"id": "q5_hss", "title": "高速钢三兄弟 (HSS-G / E / S) 与 5400K 线圈", "desc": "冶炼高速钢-G/E/S 并组装 5400K 高速钢-G 线圈（并在 EBF 一键升级！）。",
             "targets": [{"kind": "item", "id": "hssg_coil", "count": 4}, {"kind": "item", "id": "hsse_ingot", "count": 4}, {"kind": "item", "id": "hsss_ingot", "count": 4}],
             "reward": {"hssg_ingot": 16}},
            {"id": "q5_qstar_parts", "title": "量子之星与 IV 发射/传感器", "desc": "用高压釜培育量子之星，组装 IV 发射器与 IV 传感器。",
             "targets": [{"kind": "item", "id": "quantum_star", "count": 2}, {"kind": "item", "id": "iv_emitter", "count": 1}, {"kind": "item", "id": "iv_sensor", "count": 1}],
             "reward": {"quantum_star": 4, "iv_motor": 2, "iv_robot_arm": 1}},
            {"id": "q5_parallel_maint", "title": "IV 4× 并行控制仓 & 全自动配置维护仓 (五倍速)", "desc": "解锁 GCYM 并行控制仓与“五倍速！！”全自动配置维护仓，工厂产能飞跃！",
             "targets": [{"kind": "item", "id": "iv_parallel_hatch", "count": 2}, {"kind": "item", "id": "auto_config_maint_hatch", "count": 1}],
             "reward": {"iv_parallel_hatch": 2}},
            {"id": "q5_abs", "title": "合金冶炼炉 (ABS)", "desc": "建造合金冶炼炉：一步融合搅拌+高炉，极速量产高速钢、碳化物与镀铑钯！",
             "targets": [{"kind": "building", "id": "alloy_blast_smelter", "count": 1}],
             "reward": {"tungsten_carbide_ingot": 12, "f_argon": 2000}},
            {"id": "q5_lanthanide_sc", "title": "镧系稀土 (钐粉) → IV 超导与力场发生器", "desc": "提纯钐粉并高炉烧制 IV 超导体钐铁砷氧化物，组装 IV 力场发生器。",
             "targets": [{"kind": "item", "id": "samarium_dust", "count": 4}, {"kind": "item", "id": "samarium_sc_ingot", "count": 4}, {"kind": "item", "id": "iv_field_generator", "count": 1}],
             "reward": {"samarium_sc_ingot": 8}},
            {"id": "q5_fiber_adv_smd", "title": "纤维强化印刷电路板 & 高级贴片五件套", "desc": "大化反制纤维强化电路板，IV 组装机量产全套高级 SMD 贴片元件！",
             "targets": [{"kind": "item", "id": "fiber_reinforced_printed_board", "count": 2}, {"kind": "item", "id": "adv_smd_resistor", "count": 8}, {"kind": "item", "id": "adv_smd_capacitor", "count": 8}, {"kind": "item", "id": "adv_smd_transistor", "count": 8}],
             "reward": {"adv_smd_diode": 16, "adv_smd_inductor": 16}},
            {"id": "q5_qbit_hpic", "title": "量子位 CPU (QBit) & 高压功率芯片 (HPIC)", "desc": "切割 QBit 与 HPIC 芯片，解锁量子处理器与 IV 64A 能源仓！",
             "targets": [{"kind": "item", "id": "qbit_cpu_chip", "count": 8}, {"kind": "item", "id": "hpic_chip", "count": 4}],
             "reward": {"qbit_cpu_chip": 8, "hpic_chip": 8}},
            {"id": "q5_large_ca_quantum", "title": "大型电路组装机 & 量子处理器四件套 (IV→UV)", "desc": "建造大型电路组装机，依次量产量子处理器(IV) → 集群(LuV) → 超算(ZPM) → 主机(UV)！",
             "targets": [{"kind": "building", "id": "large_circuit_assembler", "count": 1}, {"kind": "item", "id": "iv_circuit", "count": 2}, {"kind": "item", "id": "quantum_processor_assembly", "count": 2}, {"kind": "item", "id": "quantum_processor_computer", "count": 1}],
             "reward": {"quantum_processor_assembly": 2, "quantum_processor_mainframe": 1}},
            {"id": "q5_assembly_line", "title": "GT 灵魂多方块 · 装配线", "desc": "建造重型装配线（支撑 IV→UHV 全部高端机器方块、线圈与核聚变核心）！",
             "targets": [{"kind": "building", "id": "assembly_line", "count": 1}],
             "reward": {"f_pbi": 2000, "iv_64a_energy_hatch": 1}},
            {"id": "q5_heat_pyro", "title": "大型热解炉 & 大型热交换机 (4800 mB/s 蒸汽)", "desc": "建造更大更强的大型热解炉与热交换机，提供充沛化工原料与超临界蒸汽！",
             "targets": [{"kind": "building", "id": "large_pyrolyse_oven", "count": 1}, {"kind": "building", "id": "heat_exchanger", "count": 1}],
             "reward": {"f_ethylene": 6000}},
            {"id": "q5_fission", "title": "裂变反应堆模块 (核素/钐粉自动化)", "desc": "部署 GTL10 裂变反应堆模块，一步稳产钚-239、气态氡与钐粉！",
             "targets": [{"kind": "building", "id": "fission_reactor_module", "count": 1}],
             "reward": {"plutonium_ingot": 8, "samarium_dust": 8}},
            {"id": "q5_iv_64a", "title": "IV 2A / 64A 电网能源仓 & 镀铑钯", "desc": "制作 IV 64A 电网能源仓，准备迈入 LuV 核聚变时代！",
             "targets": [{"kind": "item", "id": "iv_64a_energy_hatch", "count": 1}],
             "reward": {"f_pbi": 2000, "platinum_ingot": 16}},
        ],
    }

    ch6_luv_stub: Dict[str, Any] = {
        "id": "ch6_luv",
        "index": 6,
        "tier": 6,
        "title": "第 6 章 · 剧差压时代 LuV",
        "sourceFile": "319332DBAE997BBE.snbt",
        "status": "planned",
        "desc": "【已接入基础主线 · 下一阶段将按 319332DBAE997BBE.snbt 深度还原全部 39 项整合包 LuV 任务与核聚变 MK-I/硅岩线圈/晶体处理器/太空前置产线】当前可在科技树正常推进至 MAX+16。",
        "quests": [
            {"id": "q6_luv_preview", "title": "核聚变 MK-I 与硅岩线圈 (7200K)", "desc": "建造核聚变反应堆 MK-I 产出氦等离子体，组装 7200K 硅岩线圈。",
             "targets": [{"kind": "item", "id": "naquadah_coil", "count": 2}], "reward": {"rhodium_plated_palladium": 16}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapters": [ch5_iv, ch6_luv_stub],
    }
