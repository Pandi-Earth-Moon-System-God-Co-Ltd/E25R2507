"""Complete 30-Electric-Tier (LV -> MAX+16) Standard 8-Piece Component Catalog (240 total parts + 15 Honkai Circuits).

Fills every missing tier of the iconic GregTech 8-piece component set:
- 电动马达 (motor), 电力活塞 (piston), 电动泵 (pump), 传送带 (conveyor),
  机械臂 (robot_arm), 发射器 (emitter), 传感器 (sensor), 力场发生器 (field_generator)
across:
- Classic GTCEu 14 electric tiers: LV, MV, HV, EV, IV, LuV, ZPM, UV, UHV, UEV, UIV, UXV, OpV, MAX
- Super-MAX 16 tiers: 海渊 I..IV (MAX+1..+4), 虚数 I..IV (MAX+5..+8), 量子 I..IV (MAX+9..+12), 终焉 I..IV (MAX+13..+16)
Plus 15 tiers of 崩坏能电路板 (ULV..MAX)!

Uses runtime grayscale icon templates (`tpl_*`) + tier tint colors -> ZERO extra PNG bloat!
"""

from typing import Any, Callable, Dict, List, Set, Tuple


def _tva(t: int) -> float:
    return float(max(7, (8 * (4 ** t) * 15) // 16))


# (tier_int, key_prefix, zh_label, color_hex, gate_tech, main_ingot, circuit_id, machine_type)
TIER_SPECS: List[Tuple[int, str, str, str, str, str, str, str]] = [
    (2,  "mv",  "MV",  "#ff9848", "t_mv",  "aluminium_ingot",      "mv_circuit",  "assembler"),
    (3,  "hv",  "HV",  "#ffd858", "t_hv",  "stainless_steel",      "hv_circuit",  "assembler"),
    (6,  "luv", "LuV", "#e080ff", "t_luv", "rhodium_plated_palladium", "luv_circuit", "assembly_line"),
    (7,  "zpm", "ZPM", "#ff6888", "t_zpm", "naquadah_alloy",       "zpm_circuit", "assembly_line"),
    (8,  "uv",  "UV",  "#58f0d0", "t_uv",  "tritanium_ingot",      "uv_circuit",  "assembly_line"),
    (9,  "uhv", "UHV", "#8098ff", "t_uhv", "neutronium_ingot",     "uhv_circuit", "assembly_line"),
    (10, "uev", "UEV", "#68ff88", "t_uev", "cosmic_neutronium",    "uev_circuit", "suprachronal_assembly"),
    (11, "uiv", "UIV", "#c878ff", "t_uiv", "cosmic_neutronium",    "uiv_circuit", "suprachronal_assembly"),
    (12, "uxv", "UXV", "#ff88d0", "t_uxv", "starmetal_ingot",      "uxv_circuit", "suprachronal_assembly"),
    (13, "opv", "OpV", "#ffd078", "t_opv", "infinity_ingot",       "opv_circuit", "suprachronal_assembly"),
    (14, "max", "MAX", "#ff5870", "t_max", "spacetime_ingot",      "max_circuit", "suprachronal_assembly"),
    # Super-MAX 16 tiers (Abyss I..IV, Imaginary I..IV, Quantum I..IV, Finality I..IV)
    (15, "abyss_1",     "海渊 I (MAX+1)",   "#68b8ff", "t_maxp1",  "soulium_ingot",              "abyss_1_circuit",     "suprachronal_assembly"),
    (16, "abyss_2",     "海渊 II (MAX+2)",  "#4898ff", "t_maxp2",  "oriented_soulium_component", "abyss_2_circuit",     "suprachronal_assembly"),
    (17, "abyss_3",     "海渊 III (MAX+3)", "#6878ff", "t_maxp3",  "spacetime_singularity",      "abyss_3_circuit",     "suprachronal_assembly"),
    (18, "abyss_4",     "海渊 IV (MAX+4)",  "#8860ff", "t_maxp4",  "shirabon_ingot",             "abyss_4_circuit",     "suprachronal_assembly"),
    (19, "imaginary_1", "虚数 I (MAX+5)",   "#ffe878", "t_maxp5",  "fluid_alloy_ingot",          "imaginary_1_circuit", "suprachronal_assembly"),
    (20, "imaginary_2", "虚数 II (MAX+6)",  "#ffc848", "t_maxp6",  "nano_ceramic_plate",         "imaginary_2_circuit", "suprachronal_assembly"),
    (21, "imaginary_3", "虚数 III (MAX+7)", "#ffa038", "t_maxp7",  "imaginary_weave_core",       "imaginary_3_circuit", "suprachronal_assembly"),
    (22, "imaginary_4", "虚数 IV (MAX+8)",  "#ff7858", "t_maxp8",  "hqdm_ingot",                 "imaginary_4_circuit", "suprachronal_assembly"),
    (23, "quantum_1",   "量子 I (MAX+9)",   "#a878ff", "t_maxp9",  "world_bubble_sample",        "quantum_1_circuit",   "suprachronal_assembly"),
    (24, "quantum_2",   "量子 II (MAX+10)", "#9050ff", "t_maxp10", "sc_metal_hydrogen_ingot",    "quantum_2_circuit",   "suprachronal_assembly"),
    (25, "quantum_3",   "量子 III (MAX+11)","#c858ff", "t_maxp11", "divine_key_core",            "quantum_3_circuit",   "suprachronal_assembly"),
    (26, "quantum_4",   "量子 IV (MAX+12)", "#ff58e0", "t_maxp12", "two_way_foil",               "quantum_4_circuit",   "suprachronal_assembly"),
    (27, "finality_1",  "终焉 I (MAX+13)",  "#ff78b8", "t_maxp13", "hyperion_ship_casing",       "finality_1_circuit",  "suprachronal_assembly"),
    (28, "finality_2",  "终焉 II (MAX+14)", "#ff5090", "t_maxp14", "finality_dominion_core",     "finality_2_circuit",  "suprachronal_assembly"),
    (29, "finality_3",  "终焉 III (MAX+15)","#ffd068", "t_maxp15", "proof_of_existence_tablet",  "finality_3_circuit",  "suprachronal_assembly"),
    (30, "finality_4",  "终焉 IV (MAX+16)", "#ffffff", "t_maxp16", "max16_omega_crown",          "finality_4_circuit",  "suprachronal_assembly"),
]

# (suffix, zh_name, tpl_name, circuit_qty, ingot_qty)
PARTS_8: List[Tuple[str, str, str, int, int]] = [
    ("motor",           "电动马达",   "tpl_motor",     1, 4),
    ("piston",          "电力活塞",   "tpl_piston",    1, 4),
    ("pump",            "电动泵",     "tpl_pump",      1, 4),
    ("conveyor",        "传送带",     "tpl_conveyor",  1, 4),
    ("robot_arm",       "机械臂",     "tpl_robot_arm", 2, 4),
    ("emitter",         "发射器",     "tpl_emitter",   2, 4),
    ("sensor",          "传感器",     "tpl_sensor",    2, 4),
    ("field_generator", "力场发生器", "tpl_field_gen", 2, 6),
]

HONKAI_CIRCUIT_TIERS = [
    ("ulv", "ULV", "#9aa8b8"), ("lv", "LV", "#b0d0ff"), ("mv", "MV", "#ff9848"),
    ("hv", "HV", "#ffd858"), ("ev", "EV", "#c878ff"), ("iv", "IV", "#6890ff"),
    ("luv", "LuV", "#e080ff"), ("zpm", "ZPM", "#ff6888"), ("uv", "UV", "#58f0d0"),
    ("uhv", "UHV", "#8098ff"), ("uev", "UEV", "#68ff88"), ("uiv", "UIV", "#c878ff"),
    ("uxv", "UXV", "#ff88d0"), ("opv", "OpV", "#ffd078"), ("max", "MAX", "#ff58a8"),
]


def get_tier_components_data(existing_ids: Set[str]) -> Dict[str, Any]:
    items: List[Tuple[str, str, str, bool, str, Tuple]] = []
    recipes: List[Dict[str, Any]] = []

    for tier, pref, zh_t, col_hex, gate, mat_id, circ_id, mtype in TIER_SPECS:
        for suf, zh_p, tpl, c_qty, m_qty in PARTS_8:
            iid = f"{pref}_{suf}"
            if iid in existing_ids:
                continue
            existing_ids.add(iid)
            items.append((
                iid,
                f"{zh_t} {zh_p}",
                "component",
                False,
                f"gtceu:{iid}" if tier <= 14 else f"gtl_ext:{iid}",
                ("tpl", tpl, col_hex),
            ))
            inp = {mat_id: m_qty, circ_id: c_qty}
            if tier >= 15:
                inp["f_liquid_honkai"] = 500
            elif tier >= 6:
                inp["f_soldering"] = 288
            recipes.append({
                "id": f"part_{iid}",
                "name": f"{zh_t} {zh_p} 组装",
                "machineType": mtype,
                "tier": tier,
                "gate": gate,
                "input": inp,
                "output": {iid: 2},
                "eut": _tva(tier),
                "steam": 0,
                "ticks": 30,
                "seconds": 1.5,
                "circuit": None,
                "blastTemp": None,
                "chance": [],
                "source": "GT 31阶标准八件套",
            })

    # 15 Tiers of Honkai Circuit Boards (ULV..MAX) crafted in Abyss Circuit Foundry
    for idx_hc, (tk, tlbl, col_hex) in enumerate(HONKAI_CIRCUIT_TIERS):
        iid = f"honkai_circuit_{tk}"
        if iid in existing_ids:
            continue
        existing_ids.add(iid)
        items.append((
            iid,
            f"崩坏能电路板 ({tlbl})",
            "circuit",
            False,
            f"gtl_ext:{iid}",
            ("tpl", "tpl_circuit", col_hex),
        ))
        recipes.append({
            "id": f"acf_{iid}",
            "name": f"海渊电路铸造 · 崩坏能电路板 ({tlbl})",
            "machineType": "abyss_circuit_f",
            "tier": 15,
            "gate": "t_maxp1",
            "input": {"soulium_ingot": 2, "compressed_honkai_core": 1, "f_liquid_honkai": 500},
            "output": {iid: 4},
            "eut": _tva(15),
            "steam": 0,
            "ticks": 25,
            "seconds": 1.25,
            "circuit": idx_hc + 1,
            "blastTemp": None,
            "chance": [],
            "source": "超限·崩坏能电路",
        })

    return {"items": items, "buildings": [], "recipes": recipes}
