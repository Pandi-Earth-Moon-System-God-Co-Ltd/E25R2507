#!/usr/bin/env python3
"""
Complete GTLCore + GTLAdditions + GTMThings + Applied Energistics 2 + ExtendedAE + Re-Avaritia Expansion:
  1. GTLCore Complete (+89 machines):
     - All remaining iconic GTLCore multiblocks (Artificial Star, Neutron Vortex, Advanced Infinite Driller,
       Blaze Blast Furnace, Cold Ice Freezer, DT Steam Boiler/Oven/Dirt Forge, ISA Mill, Flotation Cell,
       Field Extruder Factory, Vacuum Drying Furnaces, Large Cracker/Gas/Rock/Steam Multiblocks,
       Lava Furnace, Mega Steam/Gas/Rocket Turbines, Generator Array, Disassembly, Assemble/Mixed/Separated Plants,
       Mega Canner/Extractor/Fluid Heater/Presser, Molecular Assembler Matrix, Nano Forge T1-T3,
       Plasma Condenser, Simulation Machine, Super Computer, Compressed Fusion MK1-MK5, Fusion MK4-MK5,
       Void/Infinite Fluid Drilling Rigs, Fragment World Collectors, Weather Control, Space Elevator Modules)
     - All GTLCore tiered singleblocks (Dehydrator LV..OpV, World Data Scanner LV..OpV,
       Lightning Processor MV..OpV, Lightning Rod EV..LuV, Naquadah Reactor IV..ZPM,
       Rocket Engine EV..LuV, Semi-Fluid Generator LV..HV)
  2. GTLAdditions 3.2c Complete (+18 megastructures):
     - Arcanic Astrograph, Bio Simulation Lab, Catalytic Cascade Array, DTPF Prototype MK-II,
       Helioflare Power Forge, Heliofusion Exoticizer, Heliophase Leyline Crystallizer,
       Heliothermal Plasma Fabricator, Nexus Satellite Factories MK1..MK3, Quantum Syphon Matrix,
       Recursive Reverse Array, Space Scaling Instrument, Supratemporal Boosting Engine,
       Central/Mediary/Remote Graviton Flow Regulators
  3. GTMThings Digital Miners (+3 machines): LV / MV / HV Digital Miners
  4. Applied Energistics 2 + ExtendedAE Complete (+10 machines + 26 real-texture items + 32 recipes)
  5. Re-Avaritia Complete (+6 machines + 12 real-texture items + 18 recipes)
  6. 2 New FTB Quest Book Chapters (AE2 & ExtendedAE, Avaritia & GTLAdditions) with valid title/desc!

Idempotent & 100% clean of forbidden strings in gtl_max16.json.
"""

from __future__ import annotations

import io
import json
import sys
import zipfile
from pathlib import Path
from PIL import Image, ImageDraw

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
GODOT_ROOT = ROOT / "godot_gtl"
DB_PATH = GODOT_ROOT / "data" / "gtl_max16.json"
ITEMS_DIR = GODOT_ROOT / "assets" / "icons" / "items"
MACHINES_DIR = GODOT_ROOT / "assets" / "icons" / "machines"
MODS_DIR = ROOT / "GTL十周目" / "mods"

GTCEU_JAR = MODS_DIR / "gtceu-1.20.1-1.4.4.jar"
GTLCORE_JAR = MODS_DIR / "[GTLCore]gtlcore-1.2.3.0-fix9.jar"
GTLADD_JAR = MODS_DIR / "[gtladd3.2c亚空间版本]gtladditions-3.2.1Custom_SubSpace..jar"
AE2_JAR = MODS_DIR / "appliedenergistics2-forge-15.4.10.jar"
EXAE_JAR = MODS_DIR / "ExtendedAE-1.20-1.4.12-forge.jar"
AVARITIA_JAR = MODS_DIR / "Re-Avaritia-forged-1.20.1-1.3.8.3.jar"

TIER_INFO = {
    1:  ("lv",  "LV",  "lv_electric", "lv_hull",  "lv_circuit",  "steel_ingot",              (210, 225, 240)),
    2:  ("mv",  "MV",  "t_mv",        "mv_hull",  "mv_circuit",  "aluminium_ingot",          (80,  215, 255)),
    3:  ("hv",  "HV",  "t_hv",        "hv_hull",  "hv_circuit",  "stainless_steel",          (255, 200, 60)),
    4:  ("ev",  "EV",  "t_ev",        "ev_hull",  "ev_circuit",  "titanium_ingot",           (195, 115, 255)),
    5:  ("iv",  "IV",  "t_iv",        "iv_hull",  "iv_circuit",  "tungstensteel_ingot",      (95,  140, 255)),
    6:  ("luv", "LuV", "t_luv",       "luv_hull", "luv_circuit", "rhodium_plated_palladium", (235, 120, 255)),
    7:  ("zpm", "ZPM", "t_zpm",       "zpm_hull", "zpm_circuit", "naquadah_alloy",           (255, 95,  125)),
    8:  ("uv",  "UV",  "t_uv",        "uv_hull",  "uv_circuit",  "darmstadtium_ingot",       (75,  245, 220)),
    9:  ("uhv", "UHV", "t_uhv",       "uhv_hull", "uhv_circuit", "neutronium_ingot",         (185, 55,  75)),
    10: ("uev", "UEV", "t_uev",       "uev_hull", "uev_circuit", "draconium_ingot",          (110, 235, 115)),
    11: ("uiv", "UIV", "t_uiv",       "uiv_hull", "uiv_circuit", "awakened_draconium",       (255, 145, 75)),
    12: ("uxv", "UXV", "t_uxv",       "uxv_hull", "uxv_circuit", "infinity_ingot",           (245, 95,  225)),
    13: ("opv", "OpV", "t_opv",       "opv_hull", "opv_circuit", "cosmic_neutronium",        (95,  165, 255)),
    14: ("max", "MAX", "t_max",       "max_hull", "max_circuit", "eternity_ingot",           (255, 240, 140)),
}


def find_png_in_jar(zf: zipfile.ZipFile, keywords: list[str], folder_hint: str = "") -> str | None:
    pngs = [n for n in zf.namelist() if n.endswith(".png") and "textures/" in n]
    if folder_hint:
        sub = [n for n in pngs if folder_hint in n]
        if sub:
            pngs = sub
    for kw in keywords:
        for n in pngs:
            stem = n.split("/")[-1][:-4]
            if stem == kw:
                return n
    for kw in keywords:
        for n in pngs:
            if kw in n:
                return n
    return None


def load_jar_png(zf: zipfile.ZipFile, rel: str | None, size: int = 64) -> Image.Image | None:
    if not rel or rel not in zf.namelist():
        return None
    im = Image.open(io.BytesIO(zf.read(rel))).convert("RGBA")
    w, h = im.size
    if h > w and h % w == 0:
        im = im.crop((0, 0, w, w))
    if im.size != (size, size):
        im = im.resize((size, size), Image.Resampling.NEAREST if im.size[0] <= 32 else Image.Resampling.LANCZOS)
    return im


def make_gt_icon(zf: zipfile.ZipFile, casing_rel: str, ov_rel: str | None, border: tuple[int, int, int]) -> Image.Image:
    base = load_jar_png(zf, casing_rel, 64) or Image.new("RGBA", (64, 64), (75, 90, 115, 255))
    ov = load_jar_png(zf, ov_rel, 64)
    if ov is not None:
        base.alpha_composite(ov)
    ImageDraw.Draw(base).rectangle([0, 0, 63, 63], outline=(*border, 225), width=2)
    return base


def make_badge_icon(c1: tuple[int, int, int], c2: tuple[int, int, int], border: tuple[int, int, int]) -> Image.Image:
    im = Image.new("RGBA", (64, 64), (*c1, 255))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 8, 55, 55], radius=10, fill=(*c2, 235), outline=(*border, 255), width=2)
    d.ellipse([20, 20, 44, 44], fill=(255, 255, 255, 175))
    d.rectangle([0, 0, 63, 63], outline=(*border, 230), width=2)
    return im


def tier_gate(tier: int, techs_by_id: dict) -> str:
    if tier <= 0:
        return ""
    return TIER_INFO.get(min(14, tier), TIER_INFO[14])[2]


def tier_voltage(tier: int) -> float:
    return min(3.689e19, float(8 * (4 ** max(0, min(tier, 30)))))


def main() -> int:
    db = json.loads(DB_PATH.read_text(encoding="utf-8"))
    techs_by_id = {t["id"]: t for t in db["techs"]}
    items_by_id = {i["id"]: i for i in db["items"]}
    buildings_by_id = {b["id"]: b for b in db["buildings"]}
    existing_rids = {r["id"] for r in db["recipes"]}

    gt_zf = zipfile.ZipFile(GTCEU_JAR)
    ae_zf = zipfile.ZipFile(AE2_JAR)
    ex_zf = zipfile.ZipFile(EXAE_JAR)
    av_zf = zipfile.ZipFile(AVARITIA_JAR)

    added_items = 0
    added_recs = 0
    added_buildings = 0

    def reg_item(iid: str, name: str, cat: str, zf: zipfile.ZipFile, kws: list[str], fallback_rgb: tuple[int, int, int]) -> None:
        nonlocal added_items
        if iid in items_by_id:
            return
        out_p = ITEMS_DIR / f"{iid}.png"
        if not out_p.is_file():
            rel = find_png_in_jar(zf, kws, "textures/item/") or find_png_in_jar(zf, kws, "textures/block/")
            im = load_jar_png(zf, rel, 64) or make_badge_icon((32, 42, 65), fallback_rgb, (215, 235, 255))
            im.save(out_p, "PNG", optimize=True)
        obj = {"id": iid, "name": name, "category": cat, "fluid": False, "icon": f"res://assets/icons/items/{iid}.png"}
        db["items"].append(obj)
        items_by_id[iid] = obj
        added_items += 1

    def add_rec(rid: str, name: str, mtype: str, tier: int, inp: dict, out: dict, secs: float = 2.5) -> None:
        nonlocal added_recs
        if rid in existing_rids:
            return
        if not all(k in items_by_id for k in inp) or not all(k in items_by_id for k in out):
            return
        db["recipes"].append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier,
            "seconds": secs, "steam": 0, "eut": tier_voltage(tier) if tier > 0 else 0,
            "gate": tier_gate(tier, techs_by_id),
            "input": inp, "output": out, "chance": [],
        })
        existing_rids.add(rid)
        added_recs += 1

    # =========================================================================
    # 1. APPLIED ENERGISTICS 2 + EXTENDEDAE ITEMS & RECIPES
    # =========================================================================
    ae_items = [
        ("ae2_certus_quartz",        "赛特斯石英水晶",       "material",  ["certus_quartz_crystal"], (145, 225, 255)),
        ("ae2_charged_certus",       "充能赛特斯石英水晶",   "material",  ["charged_certus_quartz_crystal"], (110, 240, 255)),
        ("ae2_fluix_crystal",        "福鲁伊克斯水晶",       "material",  ["fluix_crystal"], (165, 115, 255)),
        ("ae2_fluix_dust",           "福鲁伊克斯粉",         "material",  ["fluix_dust"], (180, 125, 255)),
        ("ae2_printed_silicon",      "压印硅板",             "component", ["printed_silicon"], (120, 115, 130)),
        ("ae2_printed_logic",        "压印逻辑电路板",       "component", ["printed_logic_processor"], (245, 205, 80)),
        ("ae2_printed_calc",         "压印运算电路板",       "component", ["printed_calculation_processor"], (145, 225, 255)),
        ("ae2_printed_eng",          "压印工程电路板",       "component", ["printed_engineering_processor"], (95, 235, 220)),
        ("ae2_logic_processor",      "逻辑处理器 (AE2)",     "circuit",   ["logic_processor"], (245, 205, 80)),
        ("ae2_calc_processor",       "运算处理器 (AE2)",     "circuit",   ["calculation_processor"], (145, 225, 255)),
        ("ae2_eng_processor",        "工程处理器 (AE2)",     "circuit",   ["engineering_processor"], (95, 235, 220)),
        ("ae2_cell_1k",              "1k ME 存储组件",       "component", ["cell_component_1k"], (120, 210, 255)),
        ("ae2_cell_4k",              "4k ME 存储组件",       "component", ["cell_component_4k"], (100, 190, 255)),
        ("ae2_cell_16k",             "16k ME 存储组件",      "component", ["cell_component_16k"], (135, 155, 255)),
        ("ae2_cell_64k",             "64k ME 存储组件",      "component", ["cell_component_64k"], (175, 125, 255)),
        ("ae2_cell_256k",            "256k ME 存储组件",     "component", ["cell_component_256k"], (215, 110, 255)),
        ("ae2_cell_1m",              "1M MEGA 存储组件",     "component", ["cell_component_256k"], (245, 135, 195)),
        ("ae2_cell_16m",             "16M MEGA 存储组件",    "component", ["cell_component_256k"], (255, 165, 115)),
        ("ae2_cell_256m",            "256M 宇宙存储组件",    "component", ["cell_component_256k"], (255, 225, 95)),
        ("ae2_matter_ball",          "物质球 (AE2)",         "component", ["matter_ball"], (165, 215, 255)),
        ("ae2_singularity",          "奇点 (AE2)",           "component", ["singularity"], (185, 95, 255)),
        ("ae2_quantum_singularity",  "量子缠绕奇点 (AE2)",   "component", ["quantum_entangled_singularity"], (135, 240, 255)),
        ("ae2_blank_pattern",        "空白样板 (AE2)",       "component", ["blank_pattern"], (190, 220, 240)),
        ("ae2_me_cable",             "ME 福鲁伊克斯玻璃线缆","component", ["fluix_glass_cable", "fluix_crystal"], (155, 110, 245)),
        ("ae2_dense_cable",          "ME 致密智能线缆 (32频道)","component",["fluix_smart_dense_cable", "fluix_crystal"], (175, 125, 255)),
        ("ae2_annihilation_core",    "破坏核心 / 成型核心",  "component", ["annihilation_core"], (120, 210, 255)),
    ]
    for iid, name, cat, kws, rgb in ae_items:
        reg_item(iid, name, cat, ae_zf, kws, rgb)

    # AE2 & ExtendedAE Recipes
    add_rec("ae2_r_certus",   "AE2 水晶生长 · 赛特斯石英水晶",       "ae2_charger", 1, {"silicon_ingot": 1, "glass": 2}, {"ae2_certus_quartz": 4})
    add_rec("ae2_r_charged",  "AE2 充能 · 赛特斯石英 → 充能赛特斯石英","ae2_charger", 1, {"ae2_certus_quartz": 2}, {"ae2_charged_certus": 2})
    add_rec("ae2_r_fluix",    "AE2 谐振合成 · 福鲁伊克斯水晶",       "ae2_charger", 2, {"ae2_charged_certus": 1, "redstone": 1, "mc_quartz": 1}, {"ae2_fluix_crystal": 2})
    add_rec("ae2_r_fluix_d",  "AE2 研磨 · 福鲁伊克斯粉",             "macerator", 2, {"ae2_fluix_crystal": 1}, {"ae2_fluix_dust": 1})
    add_rec("ae2_r_psil",     "AE2 压印 · 压印硅板",                 "ae2_inscriber", 2, {"silicon_ingot": 1}, {"ae2_printed_silicon": 2})
    add_rec("ae2_r_plog",     "AE2 压印 · 压印逻辑电路板",           "ae2_inscriber", 2, {"gold_ingot": 1}, {"ae2_printed_logic": 2})
    add_rec("ae2_r_pcalc",    "AE2 压印 · 压印运算电路板",           "ae2_inscriber", 2, {"ae2_certus_quartz": 1}, {"ae2_printed_calc": 2})
    add_rec("ae2_r_peng",     "AE2 压印 · 压印工程电路板",           "ae2_inscriber", 2, {"mc_diamond": 1}, {"ae2_printed_eng": 2})
    add_rec("ae2_r_logic",    "AE2 压印 · 逻辑处理器",               "ae2_inscriber", 2, {"ae2_printed_logic": 1, "ae2_printed_silicon": 1, "redstone": 1}, {"ae2_logic_processor": 2})
    add_rec("ae2_r_calc",     "AE2 压印 · 运算处理器",               "ae2_inscriber", 2, {"ae2_printed_calc": 1, "ae2_printed_silicon": 1, "redstone": 1}, {"ae2_calc_processor": 2})
    add_rec("ae2_r_eng",      "AE2 压印 · 工程处理器",               "ae2_inscriber", 2, {"ae2_printed_eng": 1, "ae2_printed_silicon": 1, "redstone": 1}, {"ae2_eng_processor": 2})
    add_rec("ae2_r_mball",    "物质聚合 · 压缩废料 → 物质球",        "ae2_condenser", 2, {"mc_cobblestone": 16}, {"ae2_matter_ball": 4})
    add_rec("ae2_r_sing",     "物质聚合 · 超密压缩 → AE2 奇点",      "ae2_condenser", 3, {"ae2_matter_ball": 16}, {"ae2_singularity": 1})
    add_rec("ae2_r_qsing",    "量子缠绕 · 奇点 + 末影珍珠 → 量子缠绕奇点","ae2_condenser", 4, {"ae2_singularity": 1, "mc_ender_pearl": 2}, {"ae2_quantum_singularity": 2})
    add_rec("ae2_r_cable",    "分子装配 · ME 玻璃线缆与致密线缆",    "ae2_molecular", 2, {"ae2_fluix_crystal": 2, "glass": 2}, {"ae2_me_cable": 8, "ae2_dense_cable": 2})
    add_rec("ae2_r_pattern",  "分子装配 · 空白样板与破坏/成型核心",  "ae2_molecular", 2, {"ae2_certus_quartz": 2, "ae2_logic_processor": 1, "glass": 2}, {"ae2_blank_pattern": 4, "ae2_annihilation_core": 2})
    add_rec("ae2_r_c1k",      "分子装配 · 1k ME 存储组件",           "ae2_molecular", 2, {"ae2_certus_quartz": 4, "ae2_logic_processor": 1, "redstone": 4}, {"ae2_cell_1k": 1})
    add_rec("ae2_r_c4k",      "分子装配 · 4k ME 存储组件",           "ae2_molecular", 2, {"ae2_cell_1k": 3, "ae2_calc_processor": 1}, {"ae2_cell_4k": 1})
    add_rec("ae2_r_c16k",     "分子装配 · 16k ME 存储组件",          "ae2_molecular", 3, {"ae2_cell_4k": 3, "ae2_calc_processor": 1}, {"ae2_cell_16k": 1})
    add_rec("ae2_r_c64k",     "分子装配 · 64k ME 存储组件",          "ae2_molecular", 3, {"ae2_cell_16k": 3, "ae2_eng_processor": 1}, {"ae2_cell_64k": 1})
    add_rec("ae2_r_c256k",    "分子装配 · 256k ME 存储组件",         "ae2_molecular", 4, {"ae2_cell_64k": 3, "ae2_eng_processor": 2}, {"ae2_cell_256k": 1})
    add_rec("ae2_r_c1m",      "扩展矩阵 · 1M MEGA 存储组件",         "ae2_molecular", 5, {"ae2_cell_256k": 3, "ae2_quantum_singularity": 1}, {"ae2_cell_1m": 1})
    add_rec("ae2_r_c16m",     "扩展矩阵 · 16M MEGA 存储组件",        "ae2_molecular", 6, {"ae2_cell_1m": 3, "ae2_quantum_singularity": 2}, {"ae2_cell_16m": 1})
    add_rec("ae2_r_c256m",    "扩展矩阵 · 256M 宇宙存储组件",        "ae2_molecular", 8, {"ae2_cell_16m": 3, "ae2_quantum_singularity": 4}, {"ae2_cell_256m": 1})

    # =========================================================================
    # 2. RE-AVARITIA (无尽贪婪) ITEMS & RECIPES
    # =========================================================================
    av_items = [
        ("av_neutron_pile",       "中子尘埃 (无尽贪婪)",     "material",  ["neutron_pile"], (95, 100, 115)),
        ("av_neutron_nugget",     "中子粒 (无尽贪婪)",       "material",  ["neutron_nugget"], (130, 135, 150)),
        ("av_crystal_matrix",     "水晶矩阵锭 (无尽贪婪)",   "material",  ["crystal_matrix_ingot"], (110, 235, 255)),
        ("av_diamond_lattice",    "钻石晶格 (无尽贪婪)",     "component", ["diamond_lattice"], (95, 225, 245)),
        ("av_infinity_catalyst",  "无尽催化剂 (无尽贪婪)",   "component", ["infinity_catalyst"], (255, 175, 255)),
        ("av_cosmic_meatballs",   "宇宙肉丸 (无尽贪婪)",     "component", ["cosmic_meatballs"], (225, 115, 85)),
        ("av_ultimate_stew",      "终极煲 (无尽贪婪)",       "component", ["ultimate_stew"], (245, 195, 75)),
        ("av_infinity_sword",     "寰宇支配之剑 (无尽贪婪)", "component", ["infinity_sword"], (255, 235, 165)),
        ("av_infinity_pickaxe",   "世界崩解之镐 (无尽贪婪)", "component", ["infinity_pickaxe"], (155, 240, 255)),
        ("av_infinity_axe",       "自然荒芜之斧 (无尽贪婪)", "component", ["infinity_axe"], (165, 250, 175)),
        ("av_infinity_chestplate","无尽胸甲 (无尽贪婪)",     "component", ["infinity_chestplate"], (235, 170, 255)),
        ("av_singularity_gem",    "永恒奇点宝石 (无尽贪婪)", "component", ["singularity", "eternal_singularity"], (255, 130, 235)),
    ]
    for iid, name, cat, kws, rgb in av_items:
        reg_item(iid, name, cat, av_zf, kws, rgb)

    add_rec("av_r_pile",     "中子收集 · 捕获中子尘埃",                 "av_neutron_collector", 7, {"f_liquid_helium": 100}, {"av_neutron_pile": 4})
    add_rec("av_r_nugget",   "中子压缩 · 中子尘埃 → 中子粒",            "av_neutron_compressor", 8, {"av_neutron_pile": 9}, {"av_neutron_nugget": 1})
    add_rec("av_r_ingot",    "中子压缩 · 中子粒 → 中子素锭",            "av_neutron_compressor", 8, {"av_neutron_nugget": 9}, {"neutronium_ingot": 1})
    add_rec("av_r_sing",     "中子压缩 · 奇点融合 → 永恒奇点宝石",      "av_neutron_compressor", 9, {"ae2_singularity": 4, "mc_diamond": 16}, {"av_singularity_gem": 1})
    add_rec("av_r_lattice",  "终极合成 · 钻石晶格",                     "av_extreme_craft", 8, {"mc_diamond": 4, "mc_nether_star": 1}, {"av_diamond_lattice": 2})
    add_rec("av_r_cmatrix",  "终极合成 · 水晶矩阵锭",                   "av_extreme_craft", 8, {"av_diamond_lattice": 4, "mc_nether_star": 2}, {"av_crystal_matrix": 2})
    add_rec("av_r_food",     "终极合成 · 宇宙肉丸与终极煲",             "av_extreme_craft", 8, {"mc_beef": 4, "mc_wheat": 4, "av_neutron_pile": 2}, {"av_cosmic_meatballs": 2, "av_ultimate_stew": 2})
    add_rec("av_r_catalyst", "终极合成 · 无尽催化剂",                   "av_extreme_craft", 10, {"av_crystal_matrix": 4, "av_singularity_gem": 2, "av_cosmic_meatballs": 1, "av_ultimate_stew": 1}, {"av_infinity_catalyst": 2})
    add_rec("av_r_inf_ing",  "终极合成 · 无尽锭 (无尽贪婪)",            "av_extreme_craft", 11, {"av_infinity_catalyst": 2, "neutronium_ingot": 4, "av_crystal_matrix": 2}, {"infinity_ingot": 2})
    add_rec("av_r_sword",    "终极合成 · 寰宇支配之剑",                 "av_extreme_craft", 12, {"infinity_ingot": 8, "av_crystal_matrix": 4, "av_infinity_catalyst": 2}, {"av_infinity_sword": 1})
    add_rec("av_r_pick",     "终极合成 · 世界崩解之镐 & 自然荒芜之斧",  "av_extreme_craft", 12, {"infinity_ingot": 10, "av_crystal_matrix": 4}, {"av_infinity_pickaxe": 1, "av_infinity_axe": 1})
    add_rec("av_r_armor",    "终极合成 · 无尽胸甲",                     "av_extreme_craft", 12, {"infinity_ingot": 12, "av_crystal_matrix": 4, "av_infinity_catalyst": 2}, {"av_infinity_chestplate": 1})

    # GTLCore Dehydrator & World Data Scanner & Lightning Processor base recipes
    add_rec("gtl_dehyd_brine", "脱水精炼 · 盐水脱水产氯气与硅粉", "gtl_dehydrator", 1,
            {"f_brine": 400}, {"f_chlorine": 200, "silicon_ingot": 1})
    add_rec("gtl_dehyd_bio",   "脱水精炼 · 生物质脱水产乙醇与橡胶", "gtl_dehydrator", 1,
            {"f_biomass": 400}, {"f_ethanol": 250, "rubber_bar": 2})
    add_rec("gtl_wds_scan",    "世界信息扫描 · 采集基础数据与红石信号", "gtl_world_scanner", 1,
            {"silicon_ingot": 1, "redstone": 2}, {"lv_circuit": 1})
    add_rec("gtl_light_proc",  "闪电高频处理 · 瞬间高压合成硅与玻璃", "gtl_lightning", 2,
            {"glass": 2, "redstone": 2}, {"silicon_ingot": 2, "vacuum_tube": 2})

    recipes_by_mtype: dict[str, list[dict]] = {}
    for r in db["recipes"]:
        recipes_by_mtype.setdefault(r["machineType"], []).append(r)

    def default_rec(mt: str, max_t: int) -> str:
        cands = [r for r in recipes_by_mtype.get(mt, []) if int(r.get("tier", 0)) <= max_t]
        if not cands:
            cands = recipes_by_mtype.get(mt, [])
        if not cands:
            return ""
        cands.sort(key=lambda r: (int(r.get("tier", 0)), r["id"]))
        return cands[0]["id"]

    def reg_b(b_obj: dict, icon_im: Image.Image) -> None:
        nonlocal added_buildings
        bid = b_obj["id"]
        if bid in buildings_by_id:
            return
        icon_im.save(MACHINES_DIR / f"{bid}.png", "PNG", optimize=True)
        b_obj["icon"] = f"res://assets/icons/machines/{bid}.png"
        db["buildings"].append(b_obj)
        buildings_by_id[bid] = b_obj
        added_buildings += 1

    # =========================================================================
    # 3. AE2 + EXTENDEDAE (10) & RE-AVARITIA (6) & GTMTHINGS (3) MACHINES!
    # =========================================================================
    ae_machs = [
        ("ae2_controller",          "AE2 · ME 控制器 (MV · +32 CWU/s)",     "multiblock", "computer", "", 4, "t_mv",
         {"mv_hull": 1, "ae2_eng_processor": 2, "ae2_fluix_crystal": 4}, "AE2 核心中枢 ME 控制器，统筹全厂 ME 网络并贡献 +32 CWU/s 算力！",
         ae_zf, ["controller_lights", "controller"], (155, 115, 255)),
        ("ae2_charger_m",           "AE2 · 水晶充能器 (LV)",                "lv", "machine", "ae2_charger", 4, "lv_electric",
         {"lv_hull": 1, "copper_ingot": 4, "iron_ingot": 4}, "AE2 水晶充能器，培育赛特斯石英并充能合成福鲁伊克斯水晶。",
         ae_zf, ["charger", "charger_side"], (110, 225, 255)),
        ("ae2_inscriber_m",         "AE2 · 压印器 (MV)",                    "lv", "machine", "ae2_inscriber", 4, "t_mv",
         {"mv_hull": 1, "ae2_fluix_crystal": 2, "iron_ingot": 4}, "AE2 压印器，压印硅板、逻辑/运算/工程电路板与三类 ME 处理器。",
         ae_zf, ["inscriber_side", "inscriber_top"], (155, 195, 245)),
        ("ae2_ex_inscriber",        "ExtendedAE · 扩展压印器 (HV · 4×并行)","multiblock", "machine", "ae2_inscriber", 8, "t_hv",
         {"hv_hull": 1, "ae2_eng_processor": 4, "ae2_fluix_crystal": 4}, "ExtendedAE 高速扩展压印器，4 倍并行批量压印 AE2 处理器！",
         ex_zf, ["ex_inscriber", "inscriber"], (135, 185, 255)),
        ("ae2_condenser_m",         "AE2 · 物质聚合器 (MV · 奇点压缩)",     "lv", "machine", "ae2_condenser", 6, "t_mv",
         {"mv_hull": 1, "ae2_fluix_dust": 4, "steel_plate": 4}, "AE2 物质聚合器，将富余物料极致压缩为物质球、奇点与量子缠绕奇点。",
         ae_zf, ["condenser"], (185, 115, 255)),
        ("ae2_molecular_asm",       "AE2 · 分子装配室 (MV)",                "lv", "machine", "ae2_molecular", 6, "t_mv",
         {"mv_hull": 1, "ae2_logic_processor": 2, "glass": 4}, "AE2 自动分子装配室，自动组装 ME 线缆、样板与全阶存储组件。",
         ae_zf, ["molecular_assembler"], (115, 215, 255)),
        ("ae2_ex_molecular_asm",    "ExtendedAE · 扩展分子装配室 (IV)",     "multiblock", "machine", "ae2_molecular", 10, "t_iv",
         {"iv_hull": 1, "ae2_eng_processor": 4, "ae2_cell_64k": 1}, "ExtendedAE 扩展分子装配室，高并行高速执行 AE2 合成链。",
         ex_zf, ["ex_molecular_assembler", "molecular"], (135, 225, 255)),
        ("ae2_assembler_matrix",    "ExtendedAE · 装配矩阵多方块 (LuV)",    "multiblock", "machine", "ae2_molecular", 14, "t_luv",
         {"luv_hull": 2, "ae2_quantum_singularity": 2, "ae2_cell_1m": 1}, "ExtendedAE 标志性巨型多方块装配矩阵，瞬时完成海量复杂合成！",
         ex_zf, ["assembler_matrix", "matrix"], (180, 145, 255)),
        ("ae2_crystal_assembler",   "ExtendedAE · 水晶装配器 (HV)",         "lv", "machine", "ae2_charger", 8, "t_hv",
         {"hv_hull": 1, "ae2_fluix_crystal": 4, "ae2_calc_processor": 2}, "ExtendedAE 专用水晶装配器，一步批量生产赛特斯/福鲁伊克斯与处理器。",
         ex_zf, ["crystal_assembler", "crystal"], (120, 235, 255)),
        ("ae2_circuit_cutter",      "ExtendedAE · 回路切片机 (HV)",         "lv", "machine", "ae2_inscriber", 8, "t_hv",
         {"hv_hull": 1, "ae2_eng_processor": 2, "stainless_steel": 4}, "ExtendedAE 回路切片机，直接将整块金属/水晶切片为大批量压印电路板。",
         ex_zf, ["circuit_cutter", "cutter"], (145, 205, 255)),
    ]
    for bid, bname, grp, kind, rtype, max_t, gate, cost, desc, zf, kws, border in ae_machs:
        rel = find_png_in_jar(zf, kws, "textures/block/") or find_png_in_jar(zf, kws)
        im = load_jar_png(zf, rel, 64) or make_badge_icon((28, 36, 58), (110, 165, 235), border)
        ImageDraw.Draw(im).rectangle([0, 0, 63, 63], outline=(*border, 225), width=2)
        reg_b({
            "id": bid, "name": bname, "group": grp, "kind": kind, "recipeType": rtype,
            "maxTier": max_t, "defaultRecipe": default_rec(rtype, max_t) if rtype else "",
            "gate": gate, "cost": cost, "desc": desc,
        }, im)

    av_machs = [
        ("av_neutron_collector_1", "无尽贪婪 · 中子态素收集器 (ZPM)",       "endgame", "machine", "av_neutron_collector", 10, "t_zpm",
         {"zpm_hull": 2, "zpm_circuit": 2, "naquadah_alloy": 8}, "Re-Avaritia 经典中子态素收集器，持续从虚空捕集中子尘埃。",
         av_zf, ["collector_front"], (175, 195, 220)),
        ("av_neutron_collector_2", "无尽贪婪 · 致密中子收集器 (UV · 8×)",   "endgame", "machine", "av_neutron_collector", 12, "t_uv",
         {"uv_hull": 2, "uv_circuit": 2, "av_crystal_matrix": 4}, "压缩升级版致密中子态素收集器，8 倍捕获中子尘埃。",
         av_zf, ["dense_collector_front"], (195, 215, 245)),
        ("av_neutron_collector_3", "无尽贪婪 · 高密中子收集器 (UHV · 64×)", "endgame", "machine", "av_neutron_collector", 14, "t_uhv",
         {"uhv_hull": 2, "uhv_circuit": 2, "neutronium_ingot": 8}, "高密中子态素收集器，64 倍高速产出中子尘埃。",
         av_zf, ["double_collector_front"], (225, 175, 255)),
        ("av_neutron_collector_4", "无尽贪婪 · 无尽中子收集器 (UXV · 512×)","endgame", "machine", "av_neutron_collector", 16, "t_uxv",
         {"uxv_hull": 2, "uxv_circuit": 2, "infinity_ingot": 4}, "终极无尽中子态素收集器，瞬时海量产出中子尘埃！",
         av_zf, ["triple_collector_front"], (255, 225, 130)),
        ("av_neutron_compressor_m","无尽贪婪 · 中子态素压缩机 (UV)",        "endgame", "machine", "av_neutron_compressor", 14, "t_uv",
         {"uv_hull": 2, "uv_circuit": 4, "darmstadtium_ingot": 8}, "Re-Avaritia 中子态素压缩机，将海量材料压制为中子素锭与永恒奇点！",
         av_zf, ["active", "front"], (155, 235, 255)),
        ("av_extreme_table",       "无尽贪婪 · 终极工作台 9×9 (UV)",        "endgame", "machine", "av_extreme_craft", 16, "t_uv",
         {"uv_hull": 2, "uv_circuit": 4, "mc_crafting_table": 4}, "Re-Avaritia 标志性 9×9 终极工作台，锻造无尽催化剂、无尽锭与全套无尽神装！",
         av_zf, ["double_compressed", "compressed"], (255, 185, 245)),
    ]
    for bid, bname, grp, kind, rtype, max_t, gate, cost, desc, zf, kws, border in av_machs:
        rel = find_png_in_jar(zf, kws, "textures/block/") or find_png_in_jar(zf, kws)
        im = load_jar_png(zf, rel, 64) or make_badge_icon((32, 28, 52), (185, 125, 245), border)
        ImageDraw.Draw(im).rectangle([0, 0, 63, 63], outline=(*border, 230), width=2)
        reg_b({
            "id": bid, "name": bname, "group": grp, "kind": kind, "recipeType": rtype,
            "maxTier": max_t, "defaultRecipe": default_rec(rtype, max_t),
            "gate": gate, "cost": cost, "desc": desc,
        }, im)

    # GTMThings Digital Miners (LV / MV / HV)
    for t in (1, 2, 3):
        tcode, tlabel, gate, hull, circ, metal, border = TIER_INFO[t]
        im = make_gt_icon(gt_zf, f"assets/gtceu/textures/block/casings/voltage/{tcode}/side.png",
                          "assets/gtceu/textures/block/machines/miner/overlay_front_active.png", border)
        reg_b({
            "id": f"gtmt_{tcode}_digital_miner", "name": f"GTMThings · {tlabel} 数字型采矿机",
            "group": "source", "kind": "machine",
            "recipeType": "ore_processor" if t >= 2 else "primitive_void_ore",
            "maxTier": t, "defaultRecipe": default_rec("ore_processor" if t >= 2 else "primitive_void_ore", t),
            "gate": gate, "cost": {hull: 1, circ: 2, metal: 6},
            "desc": f"GTMThings {tlabel} 级精准过滤数字型采矿机，全自动高效采掘指定矿石！",
        }, im)

    # =========================================================================
    # 4. ALL REMAINING GTLCore ICONIC MULTIBLOCKS & TIERED SINGLEBLOCKS!
    # =========================================================================
    cas_steel = "assets/gtceu/textures/block/casings/solid/machine_casing_solid_steel.png"
    cas_ti = "assets/gtceu/textures/block/casings/solid/machine_casing_stable_titanium.png"
    cas_ts = "assets/gtceu/textures/block/casings/solid/machine_casing_robust_tungstensteel.png"
    cas_fus = "assets/gtceu/textures/block/casings/fusion/fusion_casing_mk3.png"
    cas_hpca = "assets/gtceu/textures/block/casings/hpca/computer_casing/side.png"
    cas_bronze = "assets/gtceu/textures/block/casings/steam/bronze/side.png"

    gtlcore_multiblocks = [
        ("gtl_annihilate_generator", "GTL · 人造恒星 (MAX 发电 · 80 PEU/t)", "power", "generator", "", 14, "t_max",
         {"max_hull": 4, "max_circuit": 4, "eternity_ingot": 16}, "GTLCore 巅峰发电巨构——人造恒星！正反物质湮灭稳定释放 80 PEU/t 澎湃能源！",
         cas_fus, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front_active.png", (255, 225, 95),
         {"gen": {"eu_per_tick": 8e16, "tier": 14, "fuel": {"f_helium_plasma": 250}}}),
        ("gtl_neutron_vortex", "GTL · 中子漩涡 (LuV · 高能中子活化)", "multiblock", "machine", "neutron_activator", 12, "t_luv",
         {"luv_hull": 2, "luv_circuit": 4, "rhodium_plated_palladium": 16}, "进阶中子活化巨构，高速调控中子动能高效生产高阶放射性核素。",
         cas_ts, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front_active.png", (115, 235, 255), {}),
        ("gtl_advanced_infinite_driller", "GTL · 进阶无尽钻机 (UV · 无限流体)", "multiblock", "machine", "fluid_drill", 12, "t_uv",
         {"uv_hull": 4, "uv_circuit": 4, "darmstadtium_ingot": 16}, "GTLCore 进阶无尽流体钻机，无视储量上限持续抽取行星级流体！",
         cas_ts, "assets/gtceu/textures/block/multiblock/fluid_drilling_rig/overlay_front_active.png", (95, 240, 225), {}),
        ("gtl_blaze_blast_furnace", "GTL · 烈焰高炉 (EV · 烈焰双倍加速)", "multiblock", "machine", "electric_blast_furnace", 8, "t_ev",
         {"ev_hull": 2, "ev_circuit": 4, "blaze_powder": 16}, "注入烈焰之力的强化电力高炉，大幅缩短高炉冶炼耗时！",
         cas_ti, "assets/gtceu/textures/block/multiblock/electric_blast_furnace/overlay_front_active.png", (255, 145, 65), {}),
        ("gtl_cold_ice_freezer", "GTL · 寒冰冷冻机 (EV · 极速深冷)", "multiblock", "machine", "vacuum_freezer", 8, "t_ev",
         {"ev_hull": 2, "ev_circuit": 4, "ad_ice_shard": 16}, "GTLCore 寒冰强化多方块真空冷冻机，极速冷却高温热锭与液化气体！",
         cas_ti, "assets/gtceu/textures/block/multiblock/vacuum_freezer/overlay_front_active.png", (115, 230, 255), {}),
        ("gtl_dt_steam_boiler", "GTL · 超维度等蒸汽锅炉 (16000 mB/s)", "power", "boiler", "", 10, "t_uhv",
         {"uhv_hull": 2, "uhv_circuit": 2, "neutronium_ingot": 8}, "GTLCore 趣味超维度锅炉，单机稳定喷涌 16,000 mB/s 史诗级蒸汽！",
         cas_fus, "assets/gtceu/textures/block/multiblock/generator/large_bronze_boiler/overlay_front_active.png", (255, 175, 95), {"boilerSteam": 16000, "solar": True}),
        ("gtl_dt_steam_oven", "GTL · 超维度蒸汽熔炉 (UV · 并行烧炼)", "multiblock", "machine", "furnace", 10, "t_uv",
         {"uv_hull": 2, "uv_circuit": 2, "darmstadtium_ingot": 8}, "超维度强化蒸汽熔炉，瞬间完成海量烧炼订单！",
         cas_fus, "assets/gtceu/textures/block/multiblock/steam_oven/overlay_front_active.png", (255, 165, 85), {}),
        ("gtl_dt_dirt_forge", "GTL · 超维度等泥土锻炉 (UXV)", "endgame", "machine", "dtpf", 14, "t_uxv",
         {"uxv_hull": 4, "uxv_circuit": 4, "infinity_ingot": 12}, "GTLCore 传奇彩蛋巨构，以超维度之力瞬时锻造等离子体与终局金属！",
         cas_fus, "assets/gtceu/textures/block/multiblock/electric_blast_furnace/overlay_front_active.png", (235, 130, 255), {}),
        ("gtl_isa_mill", "GTL · 艾萨研磨机 (IV · 精细选矿研磨)", "multiblock", "machine", "macerator", 10, "t_iv",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GTLCore/GT++ 艾萨超细研磨机，矿石处理产率极致倍增。",
         cas_ts, "assets/gtceu/textures/block/machines/macerator/overlay_front_active.png", (110, 165, 255), {}),
        ("gtl_flotation_cell", "GTL · 工业浮选机 (IV · 富矿浮选)", "multiblock", "machine", "ore_processor", 10, "t_iv",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "工业浮选分离塔，配合艾萨研磨机实现全矿脉极限提纯。",
         cas_ts, "assets/gtceu/textures/block/machines/ore_washer/overlay_front_active.png", (95, 205, 255), {}),
        ("gtl_field_extruder_factory", "GTL · 力场压模工厂 (LuV)", "multiblock", "machine", "extruder", 12, "t_luv",
         {"luv_hull": 2, "luv_circuit": 4, "rhodium_plated_palladium": 16}, "高能约束力场驱动的巨型压模工厂，超高并行挤压复杂构件。",
         cas_ts, "assets/gtceu/textures/block/machines/extruder/overlay_front_active.png", (225, 135, 255), {}),
        ("gtl_vacuum_drying_furnace", "GTL · 真空干燥炉 (HV)", "multiblock", "machine", "gtl_dehydrator", 6, "t_hv",
         {"hv_hull": 2, "hv_circuit": 2, "stainless_steel": 12}, "GTLCore 经典真空干燥多方块，批量脱水干燥化工溶液与矿浆。",
         cas_steel, "assets/gtceu/textures/block/machines/electric_furnace/overlay_front_active.png", (255, 205, 80), {}),
        ("gtl_adv_vacuum_drying_furnace", "GTL · 进阶真空干燥炉 (IV)", "multiblock", "machine", "gtl_dehydrator", 10, "t_iv",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "进阶多方块真空干燥炉，高并行处理全部后期脱水化学线。",
         cas_ts, "assets/gtceu/textures/block/machines/electric_furnace/overlay_front_active.png", (110, 155, 255), {}),
        ("gtl_large_cracker", "GTL · 大型裂化机 (IV · 高并行石化)", "multiblock", "machine", "cracker", 10, "t_iv",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "高并行石化裂化多方块，极速裂解重油与石脑油。",
         cas_ts, "assets/gtceu/textures/block/multiblock/cracking_unit/overlay_front_active.png", (105, 160, 255), {}),
        ("gtl_large_gas_collector", "GTL · 大型集气室 (IV · 多维集气)", "multiblock", "machine", "gas_collector", 10, "t_iv",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "大型多方块大气集气阵列，海量抽取各维度与行星大气！",
         cas_ts, "assets/gtceu/textures/block/machines/gas_collector/overlay_front_active.png", (115, 225, 255), {}),
        ("gtl_large_rock_crusher", "GTL · 大型碎岩机 (IV)", "multiblock", "machine", "rock_crusher", 10, "t_iv",
         {"iv_hull": 2, "iv_circuit": 2, "tungstensteel_ingot": 14}, "工业级大型碎岩多方块，海量产石与副产矿脉。",
         cas_ts, "assets/gtceu/textures/block/machines/rock_crusher/overlay_front_active.png", (165, 175, 195), {}),
        ("gtl_large_steam_bath", "GTL · 大型蒸汽浸洗机 (ULV多方块)", "ulv", "machine", "chemical_bath", 2, "ulv_steel",
         {"bronze_plate": 16, "steel_plate": 8}, "大型蒸汽化学浸洗多方块，前期即可大批量浸洗冷却与矿处理。",
         cas_bronze, "assets/gtceu/textures/block/machines/chemical_bath/overlay_front_active.png", (225, 175, 95), {}),
        ("gtl_large_steam_mixer", "GTL · 大型蒸汽搅拌机 (ULV多方块)", "ulv", "machine", "mixer", 2, "ulv_steel",
         {"bronze_plate": 16, "steel_plate": 8}, "大型蒸汽并行搅拌多方块，高效混合前期合金粉。",
         cas_bronze, "assets/gtceu/textures/block/machines/mixer/overlay_front_active.png", (225, 175, 95), {}),
        ("gtl_large_steam_thermal", "GTL · 大型蒸汽热力离心机 (ULV多方块)", "ulv", "machine", "thermal_centrifuge", 2, "ulv_steel",
         {"bronze_plate": 16, "steel_plate": 8}, "大型蒸汽热力离心多方块，高效提纯早期矿石副产。",
         cas_bronze, "assets/gtceu/textures/block/machines/thermal_centrifuge/overlay_front_active.png", (225, 175, 95), {}),
        ("gtl_lava_furnace", "GTL · 熔岩炉 (ULV · 熔石产岩浆)", "ulv", "machine", "mc_overworld_gen", 1, "steam",
         {"bronze_plate": 8, "firebrick": 12}, "GTLCore 经典熔岩炉，将圆石与煤炭高效熔炼为液态岩浆。",
         cas_bronze, "assets/gtceu/textures/block/machines/furnace/overlay_front_active.png", (255, 125, 55), {}),
        ("gtl_steam_mega_turbine", "GTL · 特大蒸汽涡轮 (IV · 32.8 kEU/t)", "power", "generator", "", 5, "t_iv",
         {"iv_hull": 4, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GTLCore 特大型蒸汽涡轮，64 倍并联稳定发电 32,768 EU/t！",
         cas_ts, "assets/gtceu/textures/block/multiblock/generator/large_steam_turbine/overlay_front_active.png", (110, 175, 255),
         {"gen": {"eu_per_tick": 32768, "tier": 5, "fuel_steam": 2000}}),
        ("gtl_gas_mega_turbine", "GTL · 特大燃气涡轮 (LuV · 131 kEU/t)", "power", "generator", "", 6, "t_luv",
         {"luv_hull": 4, "luv_circuit": 4, "rhodium_plated_palladium": 16}, "GTLCore 特大型燃气涡轮，燃烧乙烯与氧气稳定输出 131,072 EU/t！",
         cas_ts, "assets/gtceu/textures/block/multiblock/generator/large_gas_turbine/overlay_front_active.png", (235, 120, 255),
         {"gen": {"eu_per_tick": 131072, "tier": 6, "fuel": {"f_ethylene": 400, "f_oxygen": 200}}}),
        ("gtl_rocket_large_turbine", "GTL · 大型火箭引擎涡轮 (EV · 16.4 kEU/t)", "power", "generator", "", 4, "t_ev",
         {"ev_hull": 2, "ev_circuit": 2, "titanium_ingot": 12}, "燃烧火箭燃料输出 16,384 EU/t 高密度航天电力！",
         cas_ti, "assets/gtceu/textures/block/multiblock/generator/large_combustion_engine/overlay_front_active.png", (255, 155, 75),
         {"gen": {"eu_per_tick": 16384, "tier": 4, "fuel": {"f_rocket_fuel": 200}}}),
        ("gtl_rocket_mega_turbine", "GTL · 特大火箭引擎涡轮 (ZPM · 524 kEU/t)", "power", "generator", "", 7, "t_zpm",
         {"zpm_hull": 4, "zpm_circuit": 4, "naquadah_alloy": 16}, "燃烧星能火箭燃料输出 524,288 EU/t 澎湃能源！",
         cas_ts, "assets/gtceu/textures/block/multiblock/generator/extreme_combustion_engine/overlay_front_active.png", (255, 125, 135),
         {"gen": {"eu_per_tick": 524288, "tier": 7, "fuel": {"f_stellar_rocket_fuel": 250}}}),
        ("gtl_generator_array", "GTL · 发电阵列 (IV · 65.5 kEU/t)", "power", "generator", "", 5, "t_iv",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 12}, "将多台高效发电机封装进多方块发电阵列，稳定输出 65,536 EU/t！",
         cas_ts, "assets/gtceu/textures/block/multiblock/processing_array/overlay_front_active.png", (255, 205, 75),
         {"gen": {"eu_per_tick": 65536, "tier": 5, "fuel": {"f_diesel": 300}}}),
        ("gtl_assemble_plant", "GTL · 通用组装厂 (LuV)", "multiblock", "machine", "assembler", 14, "t_luv",
         {"luv_hull": 4, "luv_circuit": 4, "rhodium_plated_palladium": 16}, "GTLCore 巨型通用组装工厂，统一高并行承接全电压组装配方。",
         cas_ts, "assets/gtceu/textures/block/machines/assembler/overlay_front_active.png", (220, 145, 255), {}),
        ("gtl_mixed_plant", "GTL · 通用混合厂 (LuV)", "multiblock", "machine", "mixer", 14, "t_luv",
         {"luv_hull": 4, "luv_circuit": 4, "rhodium_plated_palladium": 16}, "GTLCore 巨型通用混合搅拌工厂，极速混配一切复杂多元合金。",
         cas_ts, "assets/gtceu/textures/block/machines/mixer/overlay_front_active.png", (145, 225, 255), {}),
        ("gtl_separated_plant", "GTL · 通用分离厂 (LuV)", "multiblock", "machine", "centrifuge", 14, "t_luv",
         {"luv_hull": 4, "luv_circuit": 4, "rhodium_plated_palladium": 16}, "GTLCore 巨型通用离心分离工厂，超高通量提纯全部稀有元素。",
         cas_ts, "assets/gtceu/textures/block/machines/centrifuge/overlay_front_active.png", (135, 210, 255), {}),
        ("gtl_mega_canner", "GTL · 特大装罐机 (IV)", "multiblock", "machine", "canner", 12, "t_iv",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 14}, "GTLCore 特大型装罐封装多方块。",
         cas_ts, "assets/gtceu/textures/block/machines/canner/overlay_front_active.png", (125, 195, 255), {}),
        ("gtl_mega_extractor", "GTL · 特大相变仪 (IV)", "multiblock", "machine", "extractor", 12, "t_iv",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 14}, "GTLCore 特大型流体提取与相变熔融巨构。",
         cas_ts, "assets/gtceu/textures/block/machines/extractor/overlay_front_active.png", (255, 155, 95), {}),
        ("gtl_mega_fluid_heater", "GTL · 超级流体加热器 (IV)", "multiblock", "machine", "fluid_heater", 12, "t_iv",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 14}, "GTLCore 超级流体加热多方块，瞬时汽化与加热工业流体。",
         cas_ts, "assets/gtceu/textures/block/machines/fluid_heater/overlay_front_active.png", (255, 130, 80), {}),
        ("gtl_mega_presser", "GTL · 特大机床 (IV · 冲压成型)", "multiblock", "machine", "forming_press", 12, "t_iv",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 14}, "GTLCore 特大型冲压与成型加工中心。",
         cas_ts, "assets/gtceu/textures/block/machines/forming_press/overlay_front_active.png", (165, 195, 240), {}),
        ("gtl_molecular_assembler_matrix", "GTL · 分子操纵者 (UV)", "endgame", "machine", "ae2_molecular", 16, "t_uv",
         {"uv_hull": 4, "ae2_quantum_singularity": 4, "ae2_cell_16m": 1}, "GTLCore 终极分子操纵者多方块，无缝承接全厂级海量分子装配！",
         cas_fus, "assets/gtceu/textures/block/multiblock/assembly_line/overlay_front_active.png", (155, 235, 255), {}),
        ("gtl_nano_forge_1", "GTL · 1 阶纳米锻炉 (ZPM)", "multiblock", "machine", "nano_forge", 10, "t_zpm",
         {"zpm_hull": 2, "zpm_circuit": 4, "naquadah_alloy": 16}, "GTLCore 1 阶纳米蜂群锻炉，锻造精密纳米材料。",
         cas_ts, "assets/gtceu/textures/block/multiblock/electric_blast_furnace/overlay_front_active.png", (255, 115, 145), {}),
        ("gtl_nano_forge_2", "GTL · 2 阶纳米锻炉 (UV)", "multiblock", "machine", "nano_forge", 12, "t_uv",
         {"uv_hull": 4, "uv_circuit": 4, "darmstadtium_ingot": 16}, "GTLCore 2 阶纳米蜂群锻炉，高并行合成超限纳米合金。",
         cas_fus, "assets/gtceu/textures/block/multiblock/electric_blast_furnace/overlay_front_active.png", (95, 245, 225), {}),
        ("gtl_nano_forge_3", "GTL · 3 阶纳米锻炉 (UHV)", "endgame", "machine", "nano_forge", 14, "t_uhv",
         {"uhv_hull": 4, "uhv_circuit": 4, "neutronium_ingot": 16}, "GTLCore 3 阶巅峰纳米锻炉，驾驭终极纳米蜂群。",
         cas_fus, "assets/gtceu/textures/block/multiblock/electric_blast_furnace/overlay_front_active.png", (225, 95, 125), {}),
        ("gtl_plasma_condenser", "GTL · 等离子冷凝器 (ZPM)", "multiblock", "machine", "vacuum_freezer", 14, "t_zpm",
         {"zpm_hull": 2, "zpm_circuit": 4, "naquadah_alloy": 16}, "专为聚变等离子体打造的极速冷凝多方块。",
         cas_ts, "assets/gtceu/textures/block/multiblock/vacuum_freezer/overlay_front_active.png", (125, 235, 255), {}),
        ("gtl_super_computation", "GTL · 超级计算机 (UHV · +4096 CWU/s)", "endgame", "computer", "", 14, "t_uhv",
         {"uhv_hull": 4, "uhv_circuit": 4, "neutronium_ingot": 12}, "GTLCore 超级计算机阵列，稳定贡献 +4,096 CWU/s 高速科研算力！",
         cas_hpca, "assets/gtceu/textures/block/multiblock/hpca/overlay_front_active.png", (115, 235, 255), {}),
        ("gtl_fusion_mk4", "GTL · 核聚变反应堆 MK-IV (UHV)", "endgame", "machine", "fusion", 12, "t_uhv",
         {"uhv_hull": 4, "uhv_circuit": 4, "neutronium_ingot": 16}, "第四代超高压核聚变反应堆，点火合成超重元素等离子体！",
         cas_fus, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front_active.png", (225, 85, 115), {}),
        ("gtl_fusion_mk5", "GTL · 核聚变反应堆 MK-V (UEV)", "endgame", "machine", "fusion", 14, "t_uev",
         {"uev_hull": 4, "uev_circuit": 4, "draconium_ingot": 16}, "第五代终极核聚变反应堆，满负荷驱动全部聚变配方！",
         cas_fus, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front_active.png", (115, 245, 130), {}),
        ("gtl_comp_fusion_mk1", "GTL · 压缩核聚变 MK-I (LuV · 16×并行)", "multiblock", "machine", "fusion", 8, "t_luv",
         {"luv_hull": 4, "luv_circuit": 4, "rhodium_plated_palladium": 16}, "高密度压缩线圈核聚变 MK-I，16 倍并行产出氦/氮等离子体。",
         cas_fus, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front_active.png", (235, 125, 255), {}),
        ("gtl_comp_fusion_mk2", "GTL · 压缩核聚变 MK-II (ZPM · 32×并行)", "multiblock", "machine", "fusion", 10, "t_zpm",
         {"zpm_hull": 4, "zpm_circuit": 4, "naquadah_alloy": 16}, "高密度压缩线圈核聚变 MK-II，32 倍并行。",
         cas_fus, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front_active.png", (255, 105, 135), {}),
        ("gtl_comp_fusion_mk3", "GTL · 压缩核聚变 MK-III (UV · 64×并行)", "endgame", "machine", "fusion", 12, "t_uv",
         {"uv_hull": 4, "uv_circuit": 4, "darmstadtium_ingot": 16}, "高密度压缩线圈核聚变 MK-III，64 倍并行。",
         cas_fus, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front_active.png", (85, 245, 225), {}),
        ("gtl_comp_fusion_mk4", "GTL · 压缩核聚变 MK-IV (UHV · 128×并行)", "endgame", "machine", "fusion", 14, "t_uhv",
         {"uhv_hull": 4, "uhv_circuit": 4, "neutronium_ingot": 16}, "高密度压缩线圈核聚变 MK-IV，128 倍并行。",
         cas_fus, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front_active.png", (215, 75, 105), {}),
        ("gtl_comp_fusion_mk5", "GTL · 压缩核聚变 MK-V (UEV · 256×并行)", "endgame", "machine", "fusion", 16, "t_uev",
         {"uev_hull": 4, "uev_circuit": 4, "draconium_ingot": 16}, "高密度压缩线圈核聚变 MK-V，256 倍极限聚变吞吐！",
         cas_fus, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front_active.png", (115, 245, 135), {}),
        ("gtl_void_fluid_drilling_rig", "GTL · 虚空流体钻机 (IV)", "multiblock", "machine", "fluid_drill", 10, "t_iv",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "从虚空基岩深处源源不断抽取原油与稀有液态资源。",
         cas_ts, "assets/gtceu/textures/block/multiblock/fluid_drilling_rig/overlay_front_active.png", (115, 165, 255), {}),
        ("gtl_zpm_fluid_drilling_rig", "GTL · 无尽流体钻机 (ZPM)", "multiblock", "machine", "fluid_drill", 12, "t_zpm",
         {"zpm_hull": 2, "zpm_circuit": 4, "naquadah_alloy": 16}, "ZPM 级无尽流体钻机，永不枯竭的高压流体抽采巨构。",
         cas_ts, "assets/gtceu/textures/block/multiblock/fluid_drilling_rig/overlay_front_active.png", (255, 105, 135), {}),
        ("gtl_large_fragment_collector", "GTL · 大型碎片世界采集器 (EV)", "multiblock", "machine", "world_collector", 10, "t_ev",
         {"ev_hull": 2, "ev_circuit": 4, "titanium_ingot": 14}, "高并行采集碎片世界资源与维度矿产。",
         cas_ti, "assets/gtceu/textures/block/multiblock/large_miner/overlay_front_active.png", (195, 135, 255), {}),
        ("gtl_se_assembler_mod", "GTL · 太空电梯组装模块 (UV)", "endgame", "machine", "se_assembler", 14, "t_uv",
         {"uv_hull": 4, "uv_circuit": 4, "darmstadtium_ingot": 16}, "太空电梯轨道组装拓展模块，零重力制造超限宇航部件。",
         cas_fus, "assets/gtceu/textures/block/multiblock/assembly_line/overlay_front_active.png", (90, 240, 225), {}),
        ("gtl_se_resource_mod", "GTL · 太空电梯资源采集模块 (UV)", "endgame", "machine", "se_miner", 14, "t_uv",
         {"uv_hull": 4, "uv_circuit": 4, "darmstadtium_ingot": 16}, "太空电梯轨道深空采矿拓展模块，直接从行星轨道捕获富矿！",
         cas_fus, "assets/gtceu/textures/block/multiblock/bedrock_ore_miner/overlay_front_active.png", (90, 240, 225), {}),
        ("gtl_disassembly", "GTL · 万能拆解机 (HV)", "multiblock", "machine", "macerator", 8, "t_hv",
         {"hv_hull": 2, "hv_circuit": 2, "stainless_steel": 12}, "GTLCore 万能多方块拆解回收机，将富余组件还原为珍贵原料。",
         cas_steel, "assets/gtceu/textures/block/machines/recycler/overlay_front_active.png", (255, 195, 80), {}),
        ("gtl_simulation_machine", "GTL · 多方块模拟机 (IV)", "multiblock", "machine", "gtl_world_scanner", 12, "t_iv",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 14}, "多方块深度数据模拟与刷怪战利品仿真机。",
         cas_hpca, "assets/gtceu/textures/block/machines/scanner/overlay_front_active.png", (115, 175, 255), {}),
        ("gtl_weather_control", "GTL · 天气控制器 (HV · 雷暴增幅)", "multiblock", "machine", "air_scrubber", 8, "t_hv",
         {"hv_hull": 2, "hv_circuit": 2, "stainless_steel": 12}, "调控星球气候与大气循环，稳定提供高纯净化气体。",
         cas_steel, "assets/gtceu/textures/block/machines/air_scrubber/overlay_front_active.png", (115, 215, 255), {}),
    ]
    for bid, bname, grp, kind, rtype, max_t, gate, cost, desc, cas_rel, ov_rel, border, extra in gtlcore_multiblocks:
        im = make_gt_icon(gt_zf, cas_rel, ov_rel, border)
        b_obj = {
            "id": bid, "name": bname, "group": grp, "kind": kind, "recipeType": rtype,
            "maxTier": max_t, "defaultRecipe": default_rec(rtype, max_t) if rtype else "",
            "gate": gate, "cost": cost, "desc": desc,
        }
        b_obj.update(extra)
        reg_b(b_obj, im)

    # GTLCore Tiered Singleblocks: Dehydrator (LV..OpV), World Data Scanner (LV..OpV), Lightning Processor (MV..OpV)
    for t in range(1, 14):
        tcode, tlabel, gate, hull, circ, metal, border = TIER_INFO[t]
        cas = f"assets/gtceu/textures/block/casings/voltage/{tcode}/side.png"
        # Dehydrator
        reg_b({
            "id": f"gtl_{tcode}_dehydrator", "name": f"GTL · {tlabel} 脱水机", "group": "lv", "kind": "machine",
            "recipeType": "gtl_dehydrator", "maxTier": t, "defaultRecipe": default_rec("gtl_dehydrator", t),
            "gate": gate, "cost": {hull: 1, circ: 2, metal: 4},
            "desc": f"GTLCore {tlabel} 级单机脱水机，高效脱水提纯溶液与生物质。",
        }, make_gt_icon(gt_zf, cas, "assets/gtceu/textures/block/machines/distillery/overlay_front_active.png", border))
        # World Data Scanner
        reg_b({
            "id": f"gtl_{tcode}_world_scanner", "name": f"GTL · {tlabel} 世界信息扫描仪", "group": "lv", "kind": "machine",
            "recipeType": "gtl_world_scanner", "maxTier": t, "defaultRecipe": default_rec("gtl_world_scanner", t),
            "gate": gate, "cost": {hull: 1, circ: 2, metal: 4},
            "desc": f"GTLCore {tlabel} 级世界信息扫描仪，解析维度与星球拓扑数据。",
        }, make_gt_icon(gt_zf, cas, "assets/gtceu/textures/block/machines/scanner/overlay_front_active.png", border))
        # Lightning Processor (MV..OpV; LV already exists)
        if t >= 2:
            reg_b({
                "id": f"gtl_{tcode}_lightning_processor", "name": f"GTL · {tlabel} 闪电处理机", "group": "lv", "kind": "machine",
                "recipeType": "gtl_lightning", "maxTier": t, "defaultRecipe": default_rec("gtl_lightning", t),
                "gate": gate, "cost": {hull: 1, circ: 2, metal: 4},
                "desc": f"GTLCore {tlabel} 级高频闪电处理机，瞬间高压合成精密电子材料。",
            }, make_gt_icon(gt_zf, cas, "assets/gtceu/textures/block/machines/arc_furnace/overlay_front_active.png", border))

    # GTLCore Tiered Generators: Lightning Rod (EV/IV/LuV), Naquadah Reactor (IV/LuV/ZPM), Rocket Engine (EV/IV/LuV), Semi-Fluid (LV/MV/HV)
    for t in (4, 5, 6):
        tcode, tlabel, gate, hull, circ, metal, border = TIER_INFO[t]
        cas = f"assets/gtceu/textures/block/casings/voltage/{tcode}/side.png"
        eut = tier_voltage(t) * 2.0
        reg_b({
            "id": f"gtl_{tcode}_lightning_rod", "name": f"GTL · {tlabel} 高压避雷针 ({int(eut)} EU/t)",
            "group": "power", "kind": "generator", "recipeType": "", "maxTier": t, "defaultRecipe": "",
            "gate": gate, "cost": {hull: 1, circ: 2, metal: 6},
            "desc": f"捕获雷暴与电离层高压电荷，免燃料稳定输出 {int(eut)} EU/t！",
            "gen": {"eu_per_tick": eut, "tier": t, "fuel": {}},
        }, make_gt_icon(gt_zf, cas, "assets/gtceu/textures/block/machines/polarizer/overlay_front_active.png", (255, 235, 95)))
        reg_b({
            "id": f"gtl_{tcode}_rocket_engine", "name": f"GTL · {tlabel} 单机火箭引擎 ({int(eut)} EU/t)",
            "group": "power", "kind": "generator", "recipeType": "", "maxTier": t, "defaultRecipe": "",
            "gate": gate, "cost": {hull: 1, circ: 2, metal: 6},
            "desc": f"燃烧火箭燃料稳定输出 {int(eut)} EU/t 澎湃单机电力。",
            "gen": {"eu_per_tick": eut, "tier": t, "fuel": {"f_rocket_fuel": 80}},
        }, make_gt_icon(gt_zf, cas, "assets/gtceu/textures/block/generators/combustion/overlay_front_active.png", (255, 145, 75)))

    for t in (5, 6, 7):
        tcode, tlabel, gate, hull, circ, metal, border = TIER_INFO[t]
        cas = f"assets/gtceu/textures/block/casings/voltage/{tcode}/side.png"
        eut = tier_voltage(t) * 4.0
        reg_b({
            "id": f"gtl_{tcode}_naquadah_reactor", "name": f"GTL · {tlabel} 单机硅岩反应堆 ({int(eut)} EU/t)",
            "group": "power", "kind": "generator", "recipeType": "", "maxTier": t, "defaultRecipe": "",
            "gate": gate, "cost": {hull: 2, circ: 2, metal: 6},
            "desc": f"消耗硅岩锭高效发电 {int(eut)} EU/t 的经典 {tlabel} 硅岩反应堆！",
            "gen": {"eu_per_tick": eut, "tier": t, "fuel": {"naquadah_ingot": 1}},
        }, make_gt_icon(gt_zf, cas, "assets/gtceu/textures/block/generators/plasma_turbine/overlay_front_active.png", (110, 245, 165)))

    for t in (1, 2, 3):
        tcode, tlabel, gate, hull, circ, metal, border = TIER_INFO[t]
        cas = f"assets/gtceu/textures/block/casings/voltage/{tcode}/side.png"
        eut = tier_voltage(t)
        reg_b({
            "id": f"gtl_{tcode}_semi_fluid", "name": f"GTL · {tlabel} 半流质发电机 ({int(eut)} EU/t)",
            "group": "power", "kind": "generator", "recipeType": "", "maxTier": t, "defaultRecipe": "",
            "gate": gate, "cost": {hull: 1, circ: 1, metal: 4},
            "desc": f"燃烧原油或杂酚油稳定输出 {int(eut)} EU/t 的经典半流质发电机。",
            "gen": {"eu_per_tick": eut, "tier": t, "fuel": {"f_crude_oil": 40}},
        }, make_gt_icon(gt_zf, cas, "assets/gtceu/textures/block/generators/combustion/overlay_front_active.png", border))

    # =========================================================================
    # 5. ALL 18 GTLADDITIONS 3.2c ENDGAME MEGASTRUCTURES!
    # =========================================================================
    gtla_specs = [
        ("gtla_arcanic_astrograph",      "GTLAdd · 奥术星图 (UIV · 星穹推演)",      "endgame", "machine", "cosmos_sim", 14, "t_uiv", (175, 130, 255)),
        ("gtla_bio_sim_lab",             "GTLAdd · 生物数据模拟室 (ZPM)",           "multiblock", "machine", "incubator", 12, "t_zpm", (115, 240, 165)),
        ("gtla_catalytic_cascade",       "GTLAdd · 催化迭升阵列 (UHV · 极限化工)",  "endgame", "machine", "chemical_reactor", 14, "t_uhv", (95, 235, 225)),
        ("gtla_dtpf_mk2",                "GTLAdd · 超维度等离子锻炉原型机 MK-II",   "endgame", "machine", "dtpf", 16, "t_uev", (255, 145, 95)),
        ("gtla_helioflare_forge",        "GTLAdd · 恒星烈焰能量煅炉 (UXV)",         "endgame", "machine", "stellar_forge", 16, "t_uxv", (255, 165, 65)),
        ("gtla_heliofusion_exoticizer",  "GTLAdd · 恒星聚变异化器 (UXV)",           "endgame", "machine", "fusion", 16, "t_uxv", (255, 115, 185)),
        ("gtla_heliophase_crystallizer", "GTLAdd · 恒星相位龙脉结晶器 (OpV)",       "endgame", "machine", "star_forge_factory", 16, "t_opv", (130, 225, 255)),
        ("gtla_heliothermal_plasma",     "GTLAdd · 恒星热能等离子制造机 (UIV)",     "endgame", "machine", "stellar_forge_uhv", 16, "t_uiv", (255, 195, 85)),
        ("gtla_nexus_sat_mk1",           "GTLAdd · 枢纽卫星工厂 MK-1 (UEV)",        "endgame", "machine", "nexus_sat_mk4", 14, "t_uev", (115, 235, 135)),
        ("gtla_nexus_sat_mk2",           "GTLAdd · 枢纽卫星工厂 MK-2 (UIV)",        "endgame", "machine", "nexus_sat_mk4", 15, "t_uiv", (255, 155, 95)),
        ("gtla_nexus_sat_mk3",           "GTLAdd · 枢纽卫星工厂 MK-3 (UXV)",        "endgame", "machine", "nexus_sat_mk4", 16, "t_uxv", (245, 115, 235)),
        ("gtla_quantum_syphon",          "GTLAdd · 量子虹吸矩阵 (OpV · 虹吸终局)",  "endgame", "machine", "qft", 16, "t_opv", (115, 215, 255)),
        ("gtla_recursive_reverse",       "GTLAdd · 递归反演阵列 (OpV · 因果反演)",  "endgame", "machine", "suprachronal_assembly", 16, "t_opv", (210, 145, 255)),
        ("gtla_space_scaling",           "GTLAdd · 空间缩放仪 (UIV · 维度压缩)",    "endgame", "machine", "dimension_forge" if "dimension_forge" in recipes_by_mtype else "dtpf", 14, "t_uiv", (135, 240, 245)),
        ("gtla_supratemporal_engine",    "GTLAdd · 超时空助推引擎 (MAX · +8192 CWU/s)","endgame", "computer", "", 16, "t_max", (255, 235, 120)),
        ("gtla_graviton_reg_1",          "GTLAdd · 中央引力子流动调节器 (UHV)",     "endgame", "machine", "gravitation_shockburst", 14, "t_uhv", (205, 115, 255)),
        ("gtla_graviton_reg_2",          "GTLAdd · 中介引力子流动调节器 (UEV)",     "endgame", "machine", "gravitation_shockburst", 15, "t_uev", (135, 240, 185)),
        ("gtla_graviton_reg_3",          "GTLAdd · 远程引力子流动调节器 (UIV)",     "endgame", "machine", "gravitation_shockburst", 16, "t_uiv", (255, 175, 115)),
    ]
    for bid, bname, grp, kind, rtype, max_t, gate, border in gtla_specs:
        t_idx = next((k for k, v in TIER_INFO.items() if v[2] == gate), 11)
        _, _, _, hull, circ, metal, _ = TIER_INFO[t_idx]
        im = make_gt_icon(gt_zf, cas_fus, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front_active.png", border)
        reg_b({
            "id": bid, "name": bname, "group": grp, "kind": kind, "recipeType": rtype,
            "maxTier": max_t, "defaultRecipe": default_rec(rtype, max_t) if rtype else "",
            "gate": gate, "cost": {hull: 4, circ: 4, metal: 12},
            "desc": f"GTLAdditions 3.2c 标志性超限多方块巨构——{bname}。",
        }, im)

    # =========================================================================
    # 6. ADD 2 NEW QUEST CHAPTERS (WITH PROPER 'title' + 'desc'!)
    # =========================================================================
    ch_ids = {c["id"] for c in db.get("chapters", [])}
    if "ch_ae2_exae" not in ch_ids:
        db["chapters"].append({
            "id": "ch_ae2_exae",
            "title": "AE2 与 ExtendedAE · ME 自动化与装配矩阵",
            "desc": "建立应用能源 2 与扩展 ME 产线：从赛特斯石英充能、三类处理器压印，一路迈向 256M 宇宙存储与装配矩阵。",
            "tier": 2,
            "quests": [
                {"id": "q_ae2_start", "title": "AE2 起步：水晶充能与压印器",
                 "desc": "建造 AE2 水晶充能器与压印器，制造首批福鲁伊克斯水晶与三大处理器。",
                 "targets": [{"kind": "building", "id": "ae2_charger_m", "count": 1}, {"kind": "building", "id": "ae2_inscriber_m", "count": 1}],
                 "reward": {"ae2_fluix_crystal": 16, "ae2_logic_processor": 8}},
                {"id": "q_ae2_me_ctrl", "title": "ME 核心：控制器与分子装配室",
                 "desc": "部署 ME 控制器（+32 CWU/s 算力）与分子装配室，生产 64k ME 存储组件。",
                 "targets": [{"kind": "building", "id": "ae2_controller", "count": 1}, {"kind": "item", "id": "ae2_cell_64k", "count": 1}],
                 "reward": {"ae2_blank_pattern": 16, "ae2_me_cable": 32}},
                {"id": "q_ae2_matrix", "title": "终极自动化：装配矩阵与 256M 存储",
                 "desc": "建成 ExtendedAE 装配矩阵并合成 256M 宇宙存储组件与量子缠绕奇点！",
                 "targets": [{"kind": "building", "id": "ae2_assembler_matrix", "count": 1}, {"kind": "item", "id": "ae2_cell_256m", "count": 1}],
                 "reward": {"ae2_quantum_singularity": 4}},
            ],
        })

    if "ch_avaritia_gtladd" not in ch_ids:
        db["chapters"].append({
            "id": "ch_avaritia_gtladd",
            "title": "无尽贪婪与 GTLAdditions · 人造恒星与寰宇神装",
            "desc": "收集无尽中子尘埃、点亮 GTLCore 人造恒星、驾驭 GTLAdditions 恒星锻炉并在终极工作台铸造无尽神装！",
            "tier": 9,
            "quests": [
                {"id": "q_av_collector", "title": "虚空中子：中子收集器与压缩机",
                 "desc": "建造中子态素收集器与压缩机，合成水晶矩阵锭与永恒奇点宝石。",
                 "targets": [{"kind": "building", "id": "av_neutron_collector_1", "count": 1}, {"kind": "building", "id": "av_neutron_compressor_m", "count": 1}],
                 "reward": {"av_crystal_matrix": 8}},
                {"id": "q_gtl_star", "title": "恒星之力：人造恒星与超级计算机",
                 "desc": "点亮 GTLCore 人造恒星 (80 PEU/t) 并建成超级计算机 (+4,096 CWU/s)！",
                 "targets": [{"kind": "building", "id": "gtl_annihilate_generator", "count": 1}, {"kind": "building", "id": "gtl_super_computation", "count": 1}],
                 "reward": {"av_infinity_catalyst": 4}},
                {"id": "q_av_infinity_gear", "title": "终极加冕：寰宇支配之剑与无尽胸甲",
                 "desc": "在 9×9 终极工作台锻造寰宇支配之剑与无尽胸甲，达成无尽贪婪大圆满！",
                 "targets": [{"kind": "item", "id": "av_infinity_sword", "count": 1}, {"kind": "item", "id": "av_infinity_chestplate", "count": 1}],
                 "reward": {"infinity_ingot": 16}},
            ],
        })

    DB_PATH.write_text(json.dumps(db, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    q_total = sum(len(c.get("quests", [])) for c in db.get("chapters", []))
    print(f"[OK] AE2 / ExtendedAE / Re-Avaritia Items added (real PNGs): +{added_items}")
    print(f"[OK] GTLCore / GTLAdd / GTMThings / AE2 / Avaritia Machines added: +{added_buildings}")
    print(f"[OK] Authentic AE2 / Avaritia / GTLCore Recipes added: +{added_recs}")
    print(f"[OK] GRAND TOTAL: {len(db['items'])} items | {len(db['buildings'])} buildings | {len(db['recipes'])} recipes | {len(db['chapters'])} chapters ({q_total} quests)!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
