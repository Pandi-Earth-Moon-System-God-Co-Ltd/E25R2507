#!/usr/bin/env python3
"""
GTNH Wave 2 Expansion:
  - ZPM & UV high-tier singleblocks (completing full LV..UV singleblock ladder)
  - ULV Solar Boiler + LV..UV Solar Panel Arrays (clean fuel-free power!)
  - Classic GTNH Coke Oven (ULV) + Coke recipes
  - Real Buildable Cleanroom (HV) & Sterile Cleanroom (LuV)
  - Iconic GTNH Multiblocks: Industrial Vacuum Freezer, Industrial Ore Washer/Thermal Centrifuge/Sifter,
    Extreme Combustion Engine, Nuclear Fission Reactor, XL Steam/Gas/Plasma Turbines,
    Mass Fabricator + Replicator (authentic UU-Matter chain!), Mega Assembler, Mega Circuit Factory
  - Legendary GTNH Endgame Monument: Stargate (星门) + Stargate Ring + Stargate Chevron!

Idempotent: safe to re-run cleanly.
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
MACHINES_DIR = GODOT_ROOT / "assets" / "icons" / "machines"
ITEMS_DIR = GODOT_ROOT / "assets" / "icons" / "items"
GTCEU_JAR = ROOT / "GTL十周目" / "mods" / "gtceu-1.20.1-1.4.4.jar"
HK3_TEX = ROOT / "HK3GTL-1.3.24" / "assets" / "hk3gtl" / "textures"

TIER_INFO = {
    1: ("lv",  "LV",  "lv_electric", "lv_hull",  "lv_circuit",  "steel_ingot",              (210, 225, 240)),
    2: ("mv",  "MV",  "t_mv",        "mv_hull",  "mv_circuit",  "aluminium_ingot",          (80,  215, 255)),
    3: ("hv",  "HV",  "t_hv",        "hv_hull",  "hv_circuit",  "stainless_steel",          (255, 200, 60)),
    4: ("ev",  "EV",  "t_ev",        "ev_hull",  "ev_circuit",  "titanium_ingot",           (195, 115, 255)),
    5: ("iv",  "IV",  "t_iv",        "iv_hull",  "iv_circuit",  "tungstensteel_ingot",      (95,  140, 255)),
    6: ("luv", "LuV", "t_luv",       "luv_hull", "luv_circuit", "rhodium_plated_palladium", (235, 120, 255)),
    7: ("zpm", "ZPM", "t_zpm",       "zpm_hull", "zpm_circuit", "naquadah_alloy",           (255, 95,  125)),
    8: ("uv",  "UV",  "t_uv",        "uv_hull",  "uv_circuit",  "darmstadtium_ingot",       (75,  245, 220)),
}


def load_jar_png(zf: zipfile.ZipFile, rel: str, size: int = 64) -> Image.Image | None:
    if rel not in zf.namelist():
        return None
    im = Image.open(io.BytesIO(zf.read(rel))).convert("RGBA")
    w, h = im.size
    if h > w and h % w == 0:
        im = im.crop((0, 0, w, w))
    if im.size != (size, size):
        im = im.resize((size, size), Image.Resampling.NEAREST if im.size[0] <= 32 else Image.Resampling.LANCZOS)
    return im


def make_gtceu_icon(zf: zipfile.ZipFile, casing_rel: str, ov_rel: str, em_rel: str | None, border: tuple[int, int, int]) -> Image.Image:
    base = load_jar_png(zf, casing_rel, 64) or Image.new("RGBA", (64, 64), (150, 165, 185, 255))
    ov = load_jar_png(zf, ov_rel, 64)
    if ov is not None:
        base.alpha_composite(ov)
    if em_rel:
        em = load_jar_png(zf, em_rel, 64)
        if em is not None:
            base.alpha_composite(em)
    ImageDraw.Draw(base).rectangle([0, 0, 63, 63], outline=(*border, 220), width=2)
    return base


def make_solar_icon(zf: zipfile.ZipFile, tcode: str, border: tuple[int, int, int]) -> Image.Image:
    base = load_jar_png(zf, f"assets/gtceu/textures/block/casings/voltage/{tcode}/top.png", 64)
    if base is None:
        base = Image.new("RGBA", (64, 64), (45, 65, 95, 255))
    # Draw crisp deep-cobalt solar wafer grid on top
    d = ImageDraw.Draw(base)
    d.rounded_rectangle([6, 6, 57, 57], radius=6, fill=(22, 54, 118, 245), outline=(140, 210, 255, 245), width=2)
    for x in (19, 32, 45):
        d.line([(x, 8), (x, 55)], fill=(120, 195, 255, 190), width=1)
    for y in (19, 32, 45):
        d.line([(8, y), (55, y)], fill=(120, 195, 255, 190), width=1)
    d.line([(12, 16), (24, 10)], fill=(255, 255, 255, 165), width=2)
    d.rectangle([0, 0, 63, 63], outline=(*border, 225), width=2)
    return base


def make_cleanroom_icon(sterile: bool) -> Image.Image:
    im = Image.new("RGBA", (64, 64), (240, 248, 255, 255))
    d = ImageDraw.Draw(im)
    accent = (130, 85, 235) if sterile else (45, 175, 215)
    d.rounded_rectangle([3, 3, 60, 60], radius=8, fill=(246, 252, 255, 255), outline=(*accent, 240), width=3)
    # Clean HEPA filter louver lines + sterile cross
    for y in range(12, 52, 6):
        d.line([(10, y), (53, y)], fill=(195, 225, 240, 220), width=2)
    d.rounded_rectangle([20, 20, 44, 44], radius=6, fill=(255, 255, 255, 245), outline=(*accent, 235), width=2)
    d.rectangle([30, 24, 34, 40], fill=(*accent, 255))
    d.rectangle([24, 30, 40, 34], fill=(*accent, 255))
    return im


def make_stargate_icon() -> Image.Image:
    im = Image.new("RGBA", (64, 64), (16, 22, 36, 255))
    d = ImageDraw.Draw(im)
    # Glowing blue wormhole event horizon inside golden naquadah ring with 9 chevrons!
    d.ellipse([10, 10, 54, 54], fill=(45, 175, 255, 240), outline=(235, 185, 70, 255), width=5)
    d.ellipse([18, 18, 46, 46], fill=(135, 235, 255, 210))
    d.ellipse([24, 24, 40, 40], fill=(235, 252, 255, 225))
    for ang_deg in range(0, 360, 40):
        import math
        a = math.radians(ang_deg)
        cx = int(round(32 + math.cos(a) * 23))
        cy = int(round(32 + math.sin(a) * 23))
        d.rectangle([cx - 2, cy - 2, cx + 2, cy + 2], fill=(255, 120, 45, 255))
    d.rectangle([0, 0, 63, 63], outline=(255, 215, 95, 240), width=2)
    return im


def make_item_badge_icon(bg_rgb: tuple[int, int, int], ring_rgb: tuple[int, int, int], core_rgb: tuple[int, int, int]) -> Image.Image:
    im = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([6, 6, 58, 58], fill=(*bg_rgb, 240), outline=(*ring_rgb, 255), width=4)
    d.ellipse([18, 18, 46, 46], fill=(*core_rgb, 250))
    d.ellipse([24, 24, 34, 34], fill=(255, 255, 255, 185))
    return im


def resolve_gate(techs_by_id: dict, base_gate: str, branch: str) -> str:
    cand = f"{base_gate}_b_{branch}"
    return cand if cand in techs_by_id else base_gate


def main() -> int:
    db = json.loads(DB_PATH.read_text(encoding="utf-8"))
    techs_by_id = {t["id"]: t for t in db["techs"]}
    items_by_id = {i["id"]: i for i in db["items"]}
    buildings_by_id = {b["id"]: b for b in db["buildings"]}
    existing_rids = {r["id"] for r in db["recipes"]}

    # 1. Add Stargate monument components (items)
    new_items = [
        ("stargate_ring",    "星门环框 (GTNH)", "component", (32, 42, 66), (235, 185, 70), (75, 195, 255)),
        ("stargate_chevron", "星门符文锁 (GTNH)", "component", (42, 26, 58), (255, 130, 55), (255, 225, 120)),
    ]
    for iid, iname, cat, c1, c2, c3 in new_items:
        p = ITEMS_DIR / f"{iid}.png"
        make_item_badge_icon(c1, c2, c3).save(p, "PNG", optimize=True)
        if iid not in items_by_id:
            obj = {"id": iid, "name": iname, "category": cat, "fluid": False, "icon": f"res://assets/icons/items/{iid}.png"}
            db["items"].append(obj)
            items_by_id[iid] = obj

    # 2. Add authentic GTNH recipes: Coke Oven, Mass Fabricator (UU-Matter), Replicator, Stargate
    new_recipes = [
        {
            "id": "coke_coal",
            "name": "焦炉干馏 · 煤炭 → 焦炭宝石 + 乙烯",
            "machineType": "coke_oven",
            "tier": 0, "seconds": 4.0, "steam": 0, "eut": 0, "gate": "",
            "input": {"coal": 2},
            "output": {"m_coke_gem": 2, "f_ethylene": 50},
            "chance": [],
        },
        {
            "id": "coke_wood",
            "name": "焦炉干馏 · 原木 → 煤炭 + 焦炭宝石",
            "machineType": "coke_oven",
            "tier": 0, "seconds": 3.5, "steam": 0, "eut": 0, "gate": "",
            "input": {"wood": 2},
            "output": {"coal": 2, "m_coke_gem": 1},
            "chance": [],
        },
        {
            "id": "mass_fab_uu",
            "name": "物质制造 · 高能聚变产出 UU-物质 (mB)",
            "machineType": "mass_fab",
            "tier": 5, "seconds": 3.0, "steam": 0, "eut": 4096, "gate": "t_iv",
            "input": {"f_hydrogen": 200},
            "output": {"f_uu_matter": 100},
            "chance": [],
        },
        {
            "id": "rep_platinum",
            "name": "物质复制 · UU-物质 → 铂锭 ×2",
            "machineType": "replicator",
            "tier": 5, "seconds": 2.5, "steam": 0, "eut": 4096, "gate": "t_iv",
            "input": {"f_uu_matter": 100},
            "output": {"platinum_ingot": 2},
            "chance": [],
        },
        {
            "id": "rep_iridium",
            "name": "物质复制 · UU-物质 → 铱锭 ×2",
            "machineType": "replicator",
            "tier": 6, "seconds": 2.5, "steam": 0, "eut": 16384, "gate": "t_luv",
            "input": {"f_uu_matter": 144},
            "output": {"iridium_ingot": 2},
            "chance": [],
        },
        {
            "id": "rep_naquadah",
            "name": "物质复制 · UU-物质 → 硅岩锭 ×2",
            "machineType": "replicator",
            "tier": 6, "seconds": 3.0, "steam": 0, "eut": 32768, "gate": "t_luv",
            "input": {"f_uu_matter": 200},
            "output": {"naquadah_ingot": 2},
            "chance": [],
        },
        {
            "id": "stargate_make_ring",
            "name": "星门工程 · 锻造星门环框",
            "machineType": "stargate",
            "tier": 14, "seconds": 4.0, "steam": 0, "eut": 2000000000, "gate": "t_max",
            "input": {"infinity_ingot": 4, "spacetime_ingot": 4, "max_circuit": 2},
            "output": {"stargate_ring": 1},
            "chance": [],
        },
        {
            "id": "stargate_make_chevron",
            "name": "星门工程 · 铭刻星门符文锁",
            "machineType": "stargate",
            "tier": 14, "seconds": 4.0, "steam": 0, "eut": 2000000000, "gate": "t_max",
            "input": {"stargate_ring": 1, "mhd_starmatter": 2, "max_circuit": 2},
            "output": {"stargate_chevron": 1},
            "chance": [],
        },
        {
            "id": "stargate_activate_crown",
            "name": "星门启动 · 跨维跃迁共鸣产出终极冠冕",
            "machineType": "stargate",
            "tier": 30, "seconds": 5.0, "steam": 0, "eut": 2000000000, "gate": "t_maxp16",
            "input": {"stargate_chevron": 1, "genesis_singularity": 1, "maxp16_circuit": 1},
            "output": {"max16_omega_crown": 2},
            "chance": [],
        },
    ]
    added_r = 0
    for r in new_recipes:
        if r["id"] not in existing_rids:
            db["recipes"].append(r)
            existing_rids.add(r["id"])
            added_r += 1

    r_by_mt: dict[str, list[dict]] = {}
    for r in db["recipes"]:
        r_by_mt.setdefault(r["machineType"], []).append(r)

    def def_rec(mt: str, max_t: int) -> str:
        cands = [r for r in r_by_mt.get(mt, []) if int(r.get("tier", 0)) <= max_t]
        return cands[0]["id"] if cands else ""

    zf = zipfile.ZipFile(GTCEU_JAR)
    added_b = 0

    def reg(b: dict, icon: Image.Image) -> None:
        nonlocal added_b
        bid = b["id"]
        icon.save(MACHINES_DIR / f"{bid}.png", "PNG", optimize=True)
        b["icon"] = f"res://assets/icons/machines/{bid}.png"
        if bid in buildings_by_id:
            buildings_by_id[bid].update(b)
        else:
            db["buildings"].append(b)
            buildings_by_id[bid] = b
            added_b += 1

    # 3. Complete ZPM (7) & UV (8) Singleblock Ladder (+26 machines!)
    high_sb_specs = [
        ("assembler",         "组装机",         "assembler",         [7, 8], "assembler"),
        ("chemical_reactor",  "化学反应釜",     "chemical_reactor",  [7, 8], "chemical_reactor"),
        ("circuit_assembler", "电路组装机",     "circuit_assembler", [8],    "circuit_assembler"),
        ("laser_engraver",    "激光蚀刻机",     "laser_engraver",    [7, 8], "laser_engraver"),
        ("electrolyzer",      "电解机",         "electrolyzer",      [7, 8], "electrolyzer"),
        ("centrifuge",        "离心机",         "centrifuge",        [7, 8], "centrifuge"),
        ("extruder",          "压模机",         "extruder",          [7, 8], "extruder"),
        ("bender",            "卷板机",         "bender",            [7, 8], "bender"),
        ("wiremill",          "线材轧机",       "wiremill",          [7, 8], "wiremill"),
        ("lathe",             "车床",           "lathe",             [7, 8], "lathe"),
        ("macerator",         "研磨机",         "macerator",         [7, 8], "macerator"),
        ("mixer",             "搅拌机",         "mixer",             [7, 8], "mixer"),
        ("cutter",            "切割机",         "cutter",            [7, 8], "cutter"),
        ("autoclave",         "高压釜",         "autoclave",         [7, 8], "autoclave"),
    ]
    for mkey, cn_name, ov_folder, tiers, rtype in high_sb_specs:
        for t_idx in tiers:
            tcode, tlbl, base_gate, hull, circ, ingot, bcol = TIER_INFO[t_idx]
            bid = f"gt_{tcode}_{mkey}"
            if bid in buildings_by_id or f"{tcode}_{mkey}" in buildings_by_id:
                continue
            gate = resolve_gate(techs_by_id, base_gate, "proc")
            icon = make_gtceu_icon(
                zf,
                f"assets/gtceu/textures/block/casings/voltage/{tcode}/side.png",
                f"assets/gtceu/textures/block/machines/{ov_folder}/overlay_front_active.png",
                f"assets/gtceu/textures/block/machines/{ov_folder}/overlay_front_active_emissive.png",
                bcol,
            )
            reg({
                "id": bid,
                "name": f"{tlbl} {cn_name}",
                "group": "lv",
                "kind": "machine",
                "recipeType": rtype,
                "maxTier": t_idx,
                "defaultRecipe": def_rec(rtype, t_idx),
                "gate": gate,
                "cost": {hull: 1, circ: 2, ingot: 4},
                "desc": f"{tlbl} 顶级电压单方块{cn_name}，支持 {tlbl} 阶配方高速加工。",
            }, icon)

    # 4. ULV Solar Boiler + LV..UV Clean Solar Panel Arrays (9 passive green-energy units!)
    solar_boiler_icon = make_solar_icon(zf, "ulv", (240, 175, 65))
    reg({
        "id": "gtnh_solar_boiler",
        "name": "高压太阳能蒸汽锅炉 (ULV · 免煤产汽)",
        "group": "power",
        "kind": "boiler",
        "solar": True,
        "boilerSteam": 360,
        "recipeType": "",
        "maxTier": 0,
        "defaultRecipe": "",
        "gate": "steam",
        "cost": {"bronze_plate": 4, "glass": 4, "bronze_pipe": 2},
        "desc": "经典 GTNH 太阳能蒸汽锅炉！无需煤炭，只要接水即可持续产出 +360 mB/s 清洁蒸汽。",
    }, solar_boiler_icon)

    for t_idx in range(1, 9):
        tcode, tlbl, base_gate, hull, circ, ingot, bcol = TIER_INFO[t_idx]
        eut = 8 * (4 ** t_idx)
        gate = resolve_gate(techs_by_id, base_gate, "power")
        reg({
            "id": f"gtnh_solar_{tcode}",
            "name": f"{tlbl} 太阳能电池阵列 (无燃料发电)",
            "group": "power",
            "kind": "generator",
            "recipeType": "",
            "maxTier": t_idx,
            "defaultRecipe": "",
            "gate": gate,
            "cost": {hull: 1, circ: 2, "glass": 4, ingot: 4},
            "desc": f"清洁无燃料太阳能发电阵列，持续稳定输出 {tlbl} 级电力，零燃料消耗！",
            "gen": {"eu_per_tick": eut, "tier": t_idx, "fuel": {}},
        }, make_solar_icon(zf, tcode, bcol))

    # 5. Classic GTNH Coke Oven + Cleanrooms + Late-Game Multiblocks + Stargate!
    steel_c = "assets/gtceu/textures/block/casings/solid/machine_casing_solid_steel.png"
    ti_c    = "assets/gtceu/textures/block/casings/solid/machine_casing_stable_titanium.png"
    ws_c    = "assets/gtceu/textures/block/casings/solid/machine_casing_robust_tungstensteel.png"
    bricks  = "assets/gtceu/textures/block/casings/solid/machine_casing_coke_oven_bricks.png"
    frost   = "assets/gtceu/textures/block/casings/solid/machine_casing_frost_proof.png"
    asm_c   = "assets/gtceu/textures/block/casings/gcym/large_scale_assembling_casing.png"
    wat_c   = "assets/gtceu/textures/block/casings/gcym/watertight_casing.png"
    sift_c  = "assets/gtceu/textures/block/casings/gcym/vibration_safe_casing.png"

    special_specs = [
        ("gtnh_coke_oven", "焦炉 (GTNH · ULV 焦炭干馏)", "ulv", "machine", "coke_oven", 1, "", "multi",
         {"firebrick": 12, "clay": 8}, "经典 GTNH 开局焦炉！无需蒸汽与电力，将煤炭与原木干馏为高热值焦炭与乙烯。",
         make_gtceu_icon(zf, bricks, "assets/gtceu/textures/block/multiblock/coke_oven/overlay_front_active.png", None, (235, 130, 55)), None),

        ("gtnh_cleanroom", "洁净室 (GTNH · HV 电路/晶圆 +25% 提速)", "multiblock", "cleanroom", "", 3, "t_hv", "multi",
         {"hv_hull": 2, "hv_circuit": 4, "glass": 16, "stainless_steel": 12},
         "经典 GTNH 洁净室！建成即全厂激活超净等级 Lv.1，所有电路与晶圆产线享 +25% 加工提速！",
         make_cleanroom_icon(False), None),

        ("gtnh_sterile_cleanroom", "无菌超净室 (GTNH · LuV 电路/晶圆 +50% 提速)", "multiblock", "cleanroom", "", 6, "t_luv", "multi",
         {"luv_hull": 2, "luv_circuit": 4, "glass": 16, "naquadah_ingot": 12},
         "顶级无菌级超净室！建成即激活全厂最高超净等级 Lv.2，所有电路与晶圆享 +50% 极速加成！",
         make_cleanroom_icon(True), None),

        ("gtnh_ind_vacuum_freezer", "工业真空冷冻机 (GTNH · IV 高并行急冷)", "multiblock", "machine", "vacuum_freezer", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16},
         "GTNH 标志性工业级真空冷冻机，高速并行急冷高炉热锭与低温超导液。",
         make_gtceu_icon(zf, frost, "assets/gtceu/textures/block/multiblock/vacuum_freezer/overlay_front_active.png", None, (110, 220, 255)), None),

        ("gtnh_ind_ore_washer", "工业洗矿厂 (GTNH · HV 高速洗矿)", "multiblock", "machine", "macerator", 8, "t_hv", "multi",
         {"hv_hull": 2, "hv_circuit": 4, "stainless_steel": 14},
         "GTNH 工业级洗矿多方块，大批量高效处理粉碎矿石与精矿。",
         make_gtceu_icon(zf, wat_c, "assets/gtceu/textures/block/machines/ore_washer/overlay_front_active.png", None, (95, 195, 255)), None),

        ("gtnh_ind_thermal_centrifuge", "工业热力离心厂 (GTNH · EV 高速分离)", "multiblock", "machine", "centrifuge", 8, "t_ev", "multi",
         {"ev_hull": 2, "ev_circuit": 4, "titanium_ingot": 14},
         "GTNH 工业级热力离心多方块，高效分离副产物与贵金属矿粉。",
         make_gtceu_icon(zf, ti_c, "assets/gtceu/textures/block/machines/thermal_centrifuge/overlay_front_active.png", None, (235, 145, 95)), None),

        ("gtnh_ind_sifting_machine", "工业筛矿厂 (GTNH · EV 高速筛分)", "multiblock", "machine", "sifter", 8, "t_ev", "multi",
         {"ev_hull": 2, "ev_circuit": 4, "titanium_ingot": 14},
         "GTNH 工业级振动筛矿多方块，高并行筛分高纯宝石与稀土。",
         make_gtceu_icon(zf, sift_c, "assets/gtceu/textures/block/machines/sifter/overlay_front_active.png", None, (195, 160, 255)), None),

        ("gtnh_extreme_combustion_engine", "极限内燃引擎 ECE (GTNH · IV 8.19 kEU/t)", "power", "generator", "", 5, "t_iv", "power",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16},
         "GTNH 经典极限内燃机，高效燃烧高十六烷值柴油/乙烯，澎湃输出 8,192 EU/t！",
         make_gtceu_icon(zf, ws_c, "assets/gtceu/textures/block/multiblock/generator/extreme_combustion_engine/overlay_front_active.png", None, (255, 155, 55)),
         {"eu_per_tick": 8192, "tier": 5, "fuel": {"f_ethylene": 300, "f_oxygen": 200}}),

        ("gtnh_nuclear_reactor", "裂变核反应堆 (GTNH · EV 16.38 kEU/t)", "power", "generator", "", 5, "t_ev", "power",
         {"ev_hull": 2, "ev_circuit": 4, "titanium_ingot": 16},
         "经典工业裂变核反应堆，利用高纯水循环冷却输出 16,384 EU/t 稳定基荷电力。",
         make_gtceu_icon(zf, ti_c, "assets/gtceu/textures/block/multiblock/generator/large_steam_turbine/overlay_front_active.png", None, (120, 245, 130)),
         {"eu_per_tick": 16384, "tier": 5, "fuel": {"f_water": 400}}),

        ("gtnh_xl_steam_turbine", "XL 超大型蒸汽涡轮 (GTNH · IV 8.19 kEU/t)", "power", "generator", "", 5, "t_iv", "power",
         {"iv_hull": 4, "iv_circuit": 4, "tungstensteel_ingot": 20},
         "GTNH 标志性 XL 巨型蒸汽涡轮，吞吐海量蒸汽稳定发电 8,192 EU/t。",
         make_gtceu_icon(zf, steel_c, "assets/gtceu/textures/block/multiblock/generator/large_steam_turbine/overlay_front_active.png", None, (185, 220, 255)),
         {"eu_per_tick": 8192, "tier": 5, "fuel_steam": 2400}),

        ("gtnh_xl_gas_turbine", "XL 超大型燃气涡轮 (GTNH · LuV 32.8 kEU/t)", "power", "generator", "", 6, "t_luv", "power",
         {"luv_hull": 4, "luv_circuit": 4, "naquadah_ingot": 20},
         "GTNH 标志性 XL 巨型燃气涡轮，稳定输出 32,768 EU/t 剧差压电力。",
         make_gtceu_icon(zf, ti_c, "assets/gtceu/textures/block/multiblock/generator/large_gas_turbine/overlay_front_active.png", None, (255, 215, 95)),
         {"eu_per_tick": 32768, "tier": 6, "fuel": {"f_ethylene": 400, "f_oxygen": 250}}),

        ("gtnh_xl_plasma_turbine", "XL 超大型等离子涡轮 (GTNH · UV 524 kEU/t)", "power", "generator", "", 8, "t_uv", "power",
         {"uv_hull": 4, "uv_circuit": 4, "darmstadtium_ingot": 20},
         "GTNH 标志性 XL 巨型等离子涡轮，释放聚变等离子体输出 524,288 EU/t (UV)！",
         make_gtceu_icon(zf, ws_c, "assets/gtceu/textures/block/multiblock/generator/large_plasma_turbine/overlay_front_active.png", None, (95, 245, 230)),
         {"eu_per_tick": 524288, "tier": 8, "fuel": {"f_helium_plasma": 500}}),

        ("gtnh_mass_fabricator", "物质制造机 (GTNH · IV UU-物质生成)", "multiblock", "machine", "mass_fab", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16},
         "经典格雷/IC2 物质制造机！消耗高能电力将氢气转化为万能「UU-物质 (mB)」。",
         make_gtceu_icon(zf, ws_c, "assets/gtceu/textures/block/machines/electrolyzer/overlay_front_active.png", None, (235, 115, 255)), None),

        ("gtnh_replicator", "物质复制机 (GTNH · IV 稀有金属复制)", "multiblock", "machine", "replicator", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16},
         "经典格雷物质复制机！消耗 UU-物质直接复制铂、铱、硅岩等稀有金属！",
         make_gtceu_icon(zf, ws_c, "assets/gtceu/textures/block/machines/assembler/overlay_front_active.png", None, (220, 125, 255)), None),

        ("gtnh_mega_assembler", "超级组装工厂 (GTNH · ZPM 超大并行)", "multiblock", "machine", "assembler", 14, "t_zpm", "multi",
         {"zpm_hull": 4, "zpm_circuit": 6, "naquadah_alloy": 24},
         "GTNH 超级组装工厂，海量并行生产晚期高阶机器与组件。",
         make_gtceu_icon(zf, asm_c, "assets/gtceu/textures/block/machines/assembler/overlay_front_active.png", None, (255, 110, 145)), None),

        ("gtnh_mega_circuit_factory", "超级电路工厂 (GTNH · UV 超大并行)", "multiblock", "machine", "circuit_assembler", 14, "t_uv", "multi",
         {"uv_hull": 4, "uv_circuit": 6, "darmstadtium_ingot": 24},
         "GTNH 超级电路制造工厂，高并行批量生产湿件与晚期超限电路。",
         make_gtceu_icon(zf, asm_c, "assets/gtceu/textures/block/machines/circuit_assembler/overlay_front_active.png", None, (85, 245, 225)), None),

        ("gtnh_stargate", "星门 Stargate (GTNH 终极毕业丰碑!)", "endgame", "machine", "stargate", 30, "t_max", "multi",
         {"max_hull": 8, "max_circuit": 8, "infinity_ingot": 16, "spacetime_ingot": 16},
         "GTNH 工业传奇的最高象征——星门！锻造星门环框与符文锁，开启跨维度终极毕业跃迁！",
         make_stargate_icon(), None),
    ]

    for bid, bname, grp, kind, rtype, max_t, base_gate, branch, cost, desc, icon_im, gen_spec in special_specs:
        gate = resolve_gate(techs_by_id, base_gate, branch) if base_gate else ""
        b_obj: dict = {
            "id": bid,
            "name": bname,
            "group": grp,
            "kind": kind,
            "recipeType": rtype,
            "maxTier": max_t,
            "defaultRecipe": def_rec(rtype, max_t) if rtype else "",
            "gate": gate,
            "cost": cost,
            "desc": desc,
        }
        if gen_spec is not None:
            b_obj["gen"] = gen_spec
        reg(b_obj, icon_im)

    DB_PATH.write_text(json.dumps(db, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"[OK] Added {added_r} GTNH recipes (Coke Oven / UU-Matter / Replicator / Stargate)!")
    print(f"[OK] Added {added_b} new GTNH machines (ZPM/UV singleblocks, Solar, Cleanrooms, Coke Oven, XL Turbines, Stargate)!")
    print(f"[OK] Total items: {len(db['items'])} | Total buildings: {len(db['buildings'])} | Total recipes: {len(db['recipes'])}!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
