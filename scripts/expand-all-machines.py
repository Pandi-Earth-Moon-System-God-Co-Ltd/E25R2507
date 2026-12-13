#!/usr/bin/env python3
"""
Option 3 Full Machine Expansion:
  1. Fixes `smelt_glass` / `smelt_glass_tube` machineType -> "furnace"
  2. Adds complete GTCEu / GTNH Singleblock voltage tiers (LV..LuV) across all core machine types
  3. Adds iconic GTNH / GTCEu / GCYM Multiblocks (Pyrolyse Oven, Oil Cracker, Distillation Tower,
     Multi Smelter, Large Turbines, 18 GCYM Large Processing Multiblocks, Mega Chemical/Distillation)
  4. Adds all remaining 38 authentic HK3GTL-1.3.24 MAX+1..16 Multiblocks & Research Institutes
     with real 64x64 textures extracted directly from gtceu-1.20.1-1.4.4.jar and HK3GTL-1.3.24!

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


def make_gtceu_machine_icon(
    zf: zipfile.ZipFile,
    casing_rel: str,
    overlay_rel: str,
    emissive_rel: str | None = None,
    border_rgb: tuple[int, int, int] | None = None,
) -> Image.Image:
    base = load_jar_png(zf, casing_rel, 64)
    if base is None:
        base = Image.new("RGBA", (64, 64), (160, 175, 195, 255))
    ov = load_jar_png(zf, overlay_rel, 64)
    if ov is not None:
        base.alpha_composite(ov)
    if emissive_rel:
        em = load_jar_png(zf, emissive_rel, 64)
        if em is not None:
            base.alpha_composite(em)
    if border_rgb is not None:
        ImageDraw.Draw(base).rectangle([0, 0, 63, 63], outline=(*border_rgb, 215), width=2)
    return base


def make_hk3_machine_icon(casing_rel: str, ov_dir: str, border_rgb: tuple[int, int, int]) -> Image.Image:
    cp = HK3_TEX / casing_rel
    base = Image.open(cp).convert("RGBA") if cp.is_file() else Image.new("RGBA", (64, 64), (55, 65, 85, 255))
    if base.size != (64, 64):
        base = base.resize((64, 64), Image.Resampling.LANCZOS)
    od = HK3_TEX / "block" / "overlay" / ov_dir
    ov_f = None
    for cand in ("overlay_front_active.png", "overlay_front.png", "front.png"):
        if (od / cand).is_file():
            ov_f = od / cand
            break
    if ov_f is None and (HK3_TEX / ov_dir).is_file():
        ov_f = HK3_TEX / ov_dir
    if ov_f is not None:
        ov = Image.open(ov_f).convert("RGBA")
        w, h = ov.size
        if h > w and h % w == 0:
            ov = ov.crop((0, 0, w, w))
        if ov.size != (64, 64):
            ov = ov.resize((64, 64), Image.Resampling.NEAREST if ov.size[0] <= 32 else Image.Resampling.LANCZOS)
        base.alpha_composite(ov)
    ImageDraw.Draw(base).rectangle([0, 0, 63, 63], outline=(*border_rgb, 215), width=2)
    return base


def resolve_gate(techs_by_id: dict, base_gate: str, branch: str) -> str:
    """Attach new machine to the era's dispersed sub-branch if it exists, otherwise core gate."""
    cand = f"{base_gate}_b_{branch}"
    if cand in techs_by_id:
        return cand
    return base_gate


def main() -> int:
    db = json.loads(DB_PATH.read_text(encoding="utf-8"))
    techs_by_id = {t["id"]: t for t in db["techs"]}
    buildings_by_id = {b["id"]: b for b in db["buildings"]}
    recipes_by_mtype: dict[str, list[dict]] = {}
    for r in db["recipes"]:
        # 1. Fix glass smelting recipes machineType -> "furnace"
        if r["id"] in ("smelt_glass", "smelt_glass_tube") and r["machineType"] == "stone_furnace":
            r["machineType"] = "furnace"
        recipes_by_mtype.setdefault(r["machineType"], []).append(r)

    def default_rec_for(mtype: str, max_t: int) -> str:
        cands = [r for r in recipes_by_mtype.get(mtype, []) if int(r.get("tier", 0)) <= max_t]
        return cands[0]["id"] if cands else ""

    zf = zipfile.ZipFile(GTCEU_JAR)
    MACHINES_DIR.mkdir(parents=True, exist_ok=True)
    added_single = 0
    added_multi = 0
    added_hk3 = 0

    def register_building(b: dict, icon_img: Image.Image) -> bool:
        bid = b["id"]
        out_p = MACHINES_DIR / f"{bid}.png"
        icon_img.save(out_p, "PNG", optimize=True)
        b["icon"] = f"res://assets/icons/machines/{bid}.png"
        if bid in buildings_by_id:
            buildings_by_id[bid].update(b)
            return False
        db["buildings"].append(b)
        buildings_by_id[bid] = b
        return True

    # =========================================================================
    # 2. COMPLETE GTCEu / GTNH SINGLEBLOCK VOLTAGE PROGRESSION (LV .. LuV)
    # =========================================================================
    # (mtype_key, cn_name, gtceu_overlay_folder, tiers_to_ensure, recipeType)
    singleblock_specs = [
        ("electric_furnace", "电炉",           "electric_furnace",   [1, 2, 3, 4, 5],       "furnace"),
        ("macerator",        "研磨机",         "macerator",          [1, 2, 3, 4, 5, 6],    "macerator"),
        ("bender",           "卷板机",         "bender",             [1, 2, 3, 4, 5, 6],    "bender"),
        ("wiremill",         "线材轧机",       "wiremill",           [1, 2, 3, 4, 5, 6],    "wiremill"),
        ("lathe",            "车床",           "lathe",              [1, 2, 3, 4, 5, 6],    "lathe"),
        ("extruder",         "压模机",         "extruder",           [2, 3, 4, 5, 6],       "extruder"),
        ("centrifuge",       "离心机",         "centrifuge",         [1, 2, 3, 4, 5, 6],    "centrifuge"),
        ("electrolyzer",     "电解机",         "electrolyzer",       [1, 2, 3, 4, 5, 6],    "electrolyzer"),
        ("chemical_reactor", "化学反应釜",     "chemical_reactor",   [1, 2, 3, 4, 5, 6],    "chemical_reactor"),
        ("assembler",        "组装机",         "assembler",          [5, 6],                "assembler"),
        ("circuit_assembler","电路组装机",     "circuit_assembler",  [5, 6, 7],             "circuit_assembler"),
        ("alloy_smelter",    "合金炉",         "alloy_smelter",      [3, 4, 5],             "alloy_smelter"),
        ("extractor",        "提取机",         "extractor",          [2, 3, 4, 5],          "extractor"),
        ("arc_furnace",      "电弧炉",         "arc_furnace",        [2, 3, 4, 5],          "arc_furnace"),
        ("mixer",            "搅拌机",         "mixer",              [3, 6],                "mixer"),
        ("cutter",           "切割机",         "cutter",             [6],                   "cutter"),
        ("chemical_bath",    "化学浸洗机",     "chemical_bath",      [5, 6],                "chemical_bath"),
        ("autoclave",        "高压釜",         "autoclave",          [3, 5, 6],             "autoclave"),
        ("sifter",           "筛矿机",         "sifter",             [3, 4, 5],             "sifter"),
        ("laser_engraver",   "激光蚀刻机",     "laser_engraver",     [4, 5, 6],             "laser_engraver"),
        ("compressor",       "压缩机",         "compressor",         [1, 2, 3, 4],          "steam_compressor"),
        ("forge_hammer",     "锻造锤",         "forge_hammer",       [1, 2, 3, 4],          "steam_hammer"),
        ("fluid_solidifier", "流体固化机",     "fluid_solidifier",   [1, 2, 3, 4],          "chemical_bath"),
        ("forming_press",    "冲压机床",       "forming_press",      [1, 2, 3, 4],          "bender"),
        ("polarizer",        "磁化机",         "polarizer",          [1, 2, 3, 4],          "assembler"),
        ("ore_washer",       "洗矿厂",         "ore_washer",         [1, 2, 3, 4],          "macerator"),
        ("distillery",       "蒸馏室",         "distillery",         [1, 2, 3, 4],          "petro_cracker"),
        ("brewery",          "酿造室",         "brewery",            [1, 2, 3],             "chemical_reactor"),
        ("fermenter",        "发酵槽",         "fermenter",          [1, 2, 3],             "chemical_reactor"),
    ]

    for mkey, cn_name, ov_folder, tiers, rtype in singleblock_specs:
        for t_idx in tiers:
            tcode, tlbl, base_gate, hull, circ, ingot, bcol = TIER_INFO[t_idx]
            bid = f"gt_{tcode}_{mkey}"
            alt_bid = f"{tcode}_{mkey}"
            if bid in buildings_by_id or alt_bid in buildings_by_id:
                continue
            gate = resolve_gate(techs_by_id, base_gate, "proc")
            casing = f"assets/gtceu/textures/block/casings/voltage/{tcode}/side.png"
            ov = f"assets/gtceu/textures/block/machines/{ov_folder}/overlay_front_active.png"
            em = f"assets/gtceu/textures/block/machines/{ov_folder}/overlay_front_active_emissive.png"
            icon_im = make_gtceu_machine_icon(zf, casing, ov, em, bcol)
            b_obj = {
                "id": bid,
                "name": f"{tlbl} {cn_name}",
                "group": "lv",
                "kind": "machine",
                "recipeType": rtype,
                "maxTier": t_idx,
                "defaultRecipe": default_rec_for(rtype, t_idx),
                "gate": gate,
                "cost": {hull: 1, circ: 2, ingot: 4},
                "desc": f"{tlbl} 电压单方块{cn_name}，支持最高 {tlbl} 阶配方并享有电压超频加速。",
            }
            if register_building(b_obj, icon_im):
                added_single += 1

    # =========================================================================
    # 3. CLASSIC GTNH / GTCEu / GCYM ICONIC MULTIBLOCKS (28 machines!)
    # =========================================================================
    gcym_cas = {
        "macerator":  "assets/gtceu/textures/block/casings/gcym/secure_maceration_casing.png",
        "metal":      "assets/gtceu/textures/block/casings/gcym/stress_proof_casing.png",
        "chem":       "assets/gtceu/textures/block/casings/gcym/reaction_safe_mixing_casing.png",
        "asm":        "assets/gtceu/textures/block/casings/gcym/large_scale_assembling_casing.png",
        "laser":      "assets/gtceu/textures/block/casings/gcym/laser_safe_engraving_casing.png",
        "hot":        "assets/gtceu/textures/block/casings/gcym/high_temperature_smelting_casing.png",
        "corr":       "assets/gtceu/textures/block/casings/gcym/corrosion_proof_casing.png",
        "water":      "assets/gtceu/textures/block/casings/gcym/watertight_casing.png",
        "sift":       "assets/gtceu/textures/block/casings/gcym/vibration_safe_casing.png",
        "cut":        "assets/gtceu/textures/block/casings/gcym/shock_proof_cutting_casing.png",
        "stainless":  "assets/gtceu/textures/block/casings/solid/machine_casing_clean_stainless_steel.png",
        "titanium":   "assets/gtceu/textures/block/casings/solid/machine_casing_stable_titanium.png",
        "steel":      "assets/gtceu/textures/block/casings/solid/machine_casing_solid_steel.png",
        "tungsten":   "assets/gtceu/textures/block/casings/solid/machine_casing_robust_tungstensteel.png",
    }

    multiblock_specs = [
        # (id, name, group, kind, rtype, maxTier, base_gate, branch, cost, desc, casing_key, ov_rel, gen_spec)
        ("gtnh_pyrolyse_oven", "热解炉 (GTNH · MV 木炭/乙烯干馏)", "multiblock", "machine", "petro_cracker", 4, "t_mv", "multi",
         {"mv_hull": 2, "mv_circuit": 4, "aluminium_ingot": 12},
         "经典 GTNH 多方块热解炉，高效干馏原木与石化原料产出焦炭、杂酚油与乙烯。",
         "steel", "assets/gtceu/textures/block/multiblock/pyrolyse_oven/overlay_front_active.png", None),

        ("gtnh_multi_smelter", "大型多方块熔炉 (HV · 64 并行超级电炉)", "multiblock", "machine", "furnace", 8, "t_hv", "multi",
         {"hv_hull": 2, "hv_circuit": 4, "stainless_steel": 16},
         "经典 GTCEu/GTNH 高速并行多方块熔炉，大批量极速烧制金属锭与玻璃。",
         "hot", "assets/gtceu/textures/block/multiblock/multi_furnace/overlay_front_active.png", None),

        ("gtnh_oil_cracker", "石油裂化机 (HV · 催化裂化)", "multiblock", "machine", "petro_cracker", 6, "t_hv", "multi",
         {"hv_hull": 2, "hv_circuit": 4, "stainless_steel": 16},
         "经典 GTCEu 石油裂化多方块，使用蒸汽与氢气将原油裂解为乙烯与石化单体。",
         "stainless", "assets/gtceu/textures/block/multiblock/cracking_unit/overlay_front_active.png", None),

        ("gtnh_distillation_tower", "分馏蒸馏塔 (HV · 全馏分石化)", "multiblock", "machine", "petro_cracker", 8, "t_hv", "multi",
         {"hv_hull": 2, "hv_circuit": 4, "stainless_steel": 20},
         "经典 GTCEu/GTNH 垂直多方块蒸馏塔，精密分馏原油与各类有机化工原料。",
         "stainless", "assets/gtceu/textures/block/multiblock/distillation_tower/overlay_front_active.png", None),

        ("gtnh_large_steam_turbine", "大型蒸汽涡轮机 (HV · 1.02 kEU/t)", "power", "generator", "", 3, "t_hv", "power",
         {"hv_hull": 2, "hv_circuit": 2, "stainless_steel": 12},
         "经典多方块蒸汽发电涡轮，消耗蒸汽 640 mB/s 稳定产出 1,024 EU/t 高压电力。",
         "steel", "assets/gtceu/textures/block/multiblock/generator/large_steam_turbine/overlay_front_active.png",
         {"eu_per_tick": 1024, "tier": 3, "fuel_steam": 640}),

        ("gtnh_large_gas_turbine", "大型燃气涡轮机 (EV · 4.10 kEU/t)", "power", "generator", "", 4, "t_ev", "power",
         {"ev_hull": 2, "ev_circuit": 2, "titanium_ingot": 12},
         "经典多方块燃气涡轮，燃烧乙烯与氧气稳定输出 4,096 EU/t 超高压电力。",
         "titanium", "assets/gtceu/textures/block/multiblock/generator/large_gas_turbine/overlay_front_active.png",
         {"eu_per_tick": 4096, "tier": 4, "fuel": {"f_ethylene": 240, "f_oxygen": 160}}),

        ("gtnh_large_plasma_turbine", "大型等离子涡轮机 (LuV · 131 kEU/t)", "power", "generator", "", 7, "t_luv", "power",
         {"luv_hull": 2, "luv_circuit": 4, "naquadah_ingot": 12},
         "经典聚变配套发电巨构，将氦等离子体高效转化为 131,072 EU/t (ZPM) 澎湃电力。",
         "tungsten", "assets/gtceu/textures/block/multiblock/generator/large_plasma_turbine/overlay_front_active.png",
         {"eu_per_tick": 131072, "tier": 7, "fuel": {"f_helium_plasma": 250}}),

        ("gtnh_industrial_ebf", "工业强化高炉 (EV · 高速多方块高炉)", "multiblock", "machine", "electric_blast_furnace", 8, "t_ev", "multi",
         {"ev_hull": 2, "ev_circuit": 4, "titanium_ingot": 16},
         "GTNH 风格工业高炉，自带并行加速，大批量冶炼钛、钨钢与高温合金。",
         "hot", "assets/gtceu/textures/block/multiblock/electric_blast_furnace/overlay_front_active.png", None),

        ("gtnh_mega_distillation_tower", "超级蒸馏塔 (IV · 超大规模分馏)", "multiblock", "machine", "petro_cracker", 12, "t_iv", "multi",
         {"iv_hull": 4, "iv_circuit": 6, "tungstensteel_ingot": 24},
         "GTNH 标志性超级蒸馏塔，高并行处理全部中后期化工分馏产线。",
         "tungsten", "assets/gtceu/textures/block/multiblock/distillation_tower/overlay_front_active.png", None),

        ("gtnh_mega_chemical_reactor", "超级化工厂 MCR (LuV · 高并行化工)", "multiblock", "machine", "chemical_reactor", 14, "t_luv", "multi",
         {"luv_hull": 4, "luv_circuit": 6, "naquadah_ingot": 24},
         "GTNH 终极多方块化工厂，一口气吞吐全链条高级化工与聚合物反应。",
         "corr", "assets/gtceu/textures/block/multiblock/large_chemical_reactor/overlay_front_active.png", None),

        # --- 18 GCYM Large Processing Multiblocks (IV / LuV) ---
        ("gcym_large_maceration_tower", "GCYM 大型研磨塔 (IV · 高并行研磨)", "multiblock", "machine", "macerator", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GCYM 工业大型研磨塔，高并行粉碎矿石与中间粉料。",
         "macerator", "assets/gtceu/textures/block/machines/macerator/overlay_front_active.png", None),

        ("gcym_large_bender", "GCYM 大型卷板冲压厂 (IV · 高并行卷板)", "multiblock", "machine", "bender", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GCYM 工业大型卷板机，高并行轧制金属板、箔与致密板。",
         "metal", "assets/gtceu/textures/block/machines/bender/overlay_front_active.png", None),

        ("gcym_large_wiremill", "GCYM 大型线材拉丝厂 (IV · 高并行线材)", "multiblock", "machine", "wiremill", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GCYM 工业大型线材轧机，极速拉制各阶超导线缆与细线。",
         "metal", "assets/gtceu/textures/block/machines/wiremill/overlay_front_active.png", None),

        ("gcym_large_lathe", "GCYM 大型精密车床厂 (IV · 高并行车削)", "multiblock", "machine", "lathe", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GCYM 工业大型车床，高并行加工金属杆、长杆与透镜。",
         "metal", "assets/gtceu/textures/block/machines/lathe/overlay_front_active.png", None),

        ("gcym_large_extruder", "GCYM 大型压模成型厂 (IV · 高并行压模)", "multiblock", "machine", "extruder", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GCYM 工业大型压模机，一步挤压齿轮、管道、环与转子。",
         "metal", "assets/gtceu/textures/block/machines/extruder/overlay_front_active.png", None),

        ("gcym_large_centrifuge", "GCYM 大型离心分离厂 (IV · 高并行离心)", "multiblock", "machine", "centrifuge", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GCYM 工业大型离心机，高并行分离稀土与多元矿粉。",
         "sift", "assets/gtceu/textures/block/machines/centrifuge/overlay_front_active.png", None),

        ("gcym_large_electrolyzer", "GCYM 大型电解精炼厂 (IV · 高并行电解)", "multiblock", "machine", "electrolyzer", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GCYM 工业大型电解槽，大规模电解矿石与化工原料。",
         "corr", "assets/gtceu/textures/block/machines/electrolyzer/overlay_front_active.png", None),

        ("gcym_large_extractor", "GCYM 大型提取熔融厂 (IV · 高并行提取)", "multiblock", "machine", "extractor", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GCYM 工业大型提取机，批量熔融金属与玻璃流体。",
         "water", "assets/gtceu/textures/block/machines/extractor/overlay_front_active.png", None),

        ("gcym_large_arc_smelter", "GCYM 大型电弧冶炼厂 (IV · 高并行电弧)", "multiblock", "machine", "arc_furnace", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GCYM 工业大型电弧炉，高效富氧熔炼退火铜与合金。",
         "hot", "assets/gtceu/textures/block/machines/arc_furnace/overlay_front_active.png", None),

        ("gcym_large_mixer", "GCYM 大型工业搅拌厂 (IV · 高并行搅拌)", "multiblock", "machine", "mixer", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GCYM 工业大型搅拌机，大批量配制多元合金粉与化工混合液。",
         "chem", "assets/gtceu/textures/block/machines/mixer/overlay_front_active.png", None),

        ("gcym_large_cutter", "GCYM 大型精密切割厂 (IV · 高并行切割)", "multiblock", "machine", "cutter", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GCYM 工业大型切割机，高速切片晶圆与金属螺栓。",
         "cut", "assets/gtceu/textures/block/machines/cutter/overlay_front_active.png", None),

        ("gcym_large_chemical_bath", "GCYM 大型化学浸洗池 (IV · 高并行浸洗)", "multiblock", "machine", "chemical_bath", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GCYM 工业大型浸洗与固化多方块，批量冷却与化学镀层。",
         "water", "assets/gtceu/textures/block/machines/chemical_bath/overlay_front_active.png", None),

        ("gcym_large_autoclave", "GCYM 大型高压结晶釜 (IV · 高并行结晶)", "multiblock", "machine", "autoclave", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GCYM 工业大型高压釜，高速结晶宝石与高阶电路晶片。",
         "water", "assets/gtceu/textures/block/machines/autoclave/overlay_front_active.png", None),

        ("gcym_large_sifter", "GCYM 大型振动筛矿厂 (IV · 高并行筛矿)", "multiblock", "machine", "sifter", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GCYM 工业大型筛矿机，高产出筛分精品宝石与矿粉。",
         "sift", "assets/gtceu/textures/block/machines/sifter/overlay_front_active.png", None),

        ("gcym_large_assembler", "GCYM 大型精密组装厂 (IV · 高并行组装)", "multiblock", "machine", "assembler", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GCYM 工业大型组装机，高并行组装机器外壳与中后期组件。",
         "asm", "assets/gtceu/textures/block/machines/assembler/overlay_front_active.png", None),

        ("gcym_large_circuit_assembler", "GCYM 大型电路组装厂 (LuV · 高并行电路)", "multiblock", "machine", "circuit_assembler", 12, "t_luv", "multi",
         {"luv_hull": 2, "luv_circuit": 4, "naquadah_ingot": 16}, "GCYM 大型电路板组装多方块，高速批量生产高阶处理器。",
         "asm", "assets/gtceu/textures/block/machines/circuit_assembler/overlay_front_active.png", None),

        ("gcym_large_engraver", "GCYM 大型激光蚀刻厂 (IV · 高并行光刻)", "multiblock", "machine", "laser_engraver", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GCYM 工业大型激光蚀刻机，高并行光刻 SoC 与高精度晶圆。",
         "laser", "assets/gtceu/textures/block/machines/laser_engraver/overlay_front_active.png", None),

        ("gcym_large_alloy_smelter", "GCYM 大型合金冶炼厂 (IV · 高并行合金)", "multiblock", "machine", "alloy_smelter", 10, "t_iv", "multi",
         {"iv_hull": 2, "iv_circuit": 4, "tungstensteel_ingot": 16}, "GCYM 工业大型合金炉，高速大批量熔铸各类金属与玻璃管。",
         "hot", "assets/gtceu/textures/block/machines/alloy_smelter/overlay_front_active.png", None),
    ]

    for bid, bname, grp, kind, rtype, max_t, base_gate, branch, cost, desc, ckey, ov_rel, gen_spec in multiblock_specs:
        if bid in buildings_by_id:
            continue
        gate = resolve_gate(techs_by_id, base_gate, branch)
        border = (255, 200, 75) if kind == "generator" else (110, 195, 255)
        icon_im = make_gtceu_machine_icon(zf, gcym_cas[ckey], ov_rel, None, border)
        b_obj: dict = {
            "id": bid,
            "name": bname,
            "group": grp,
            "kind": kind,
            "recipeType": rtype,
            "maxTier": max_t,
            "defaultRecipe": default_rec_for(rtype, max_t) if rtype else "",
            "gate": gate,
            "cost": cost,
            "desc": desc,
        }
        if gen_spec is not None:
            b_obj["gen"] = gen_spec
        if register_building(b_obj, icon_im):
            added_multi += 1

    # =========================================================================
    # 4. ALL REMAINING 38 AUTHENTIC HK3GTL-1.3.24 MAX+1..16 MULTIBLOCKS!
    # =========================================================================
    sh = "block/casings/industrial_controller_shell.png"
    gl = "block/casings/glass_honkai_stabilized.png"
    cp = "block/casings/casing_colored_purple.png"
    cc = "block/casings/casing_colored_cyan.png"
    cb = "block/casings/casing_colored_blue.png"
    cm = "block/casings/casing_colored_magenta.png"
    cy = "block/casings/casing_colored_yellow.png"
    cw = "block/casings/casing_colored_white.png"
    ck = "block/casings/casing_colored_black.png"
    cr = "block/casings/casing_colored_red.png"

    hk3_specs = [
        # (id, name, grp, kind, rtype, maxT, base_gate, branch, cost, desc, casing, ov_dir, border, gen_spec)
        ("hk3_honkai_tower_1", "一阶崩坏能采集塔 (MAX+1)", "endgame", "machine", "honkai_absorb", 18, "t_maxp1", "multi",
         {"abyss_stable_frame": 2, "abyss_1_circuit": 2}, "HK3 原版一阶崩坏能采集巨塔，稳定捕集初始崩坏能微粒与原液。",
         cp, "i01_v2", (215, 130, 255), None),
        ("hk3_honkai_tower_2", "二阶崩坏能采集塔 (MAX+3)", "endgame", "machine", "honkai_absorb", 20, "t_maxp3", "multi",
         {"abyss_stable_frame": 4, "abyss_3_circuit": 2}, "HK3 二阶升级崩坏能采集塔，大幅提高崩坏能捕获通量。",
         cp, "i01_2_unique_r178", (225, 135, 255), None),
        ("hk3_honkai_tower_3", "三阶崩坏能采集塔 (MAX+7)", "endgame", "machine", "honkai_absorb", 24, "t_maxp7", "multi",
         {"imaginary_lattice_casing": 4, "imaginary_3_circuit": 2}, "HK3 三阶虚数调谐崩坏能采集塔，跨维度高密度捕集。",
         cm, "i01_3_unique_r178", (245, 145, 235), None),
        ("hk3_honkai_tower_4", "四阶崩坏能采集塔 (MAX+11)", "endgame", "machine", "honkai_absorb", 30, "t_maxp11", "multi",
         {"quantum_flux_casing": 4, "quantum_3_circuit": 2}, "HK3 四阶终极崩坏能采集塔，量子之海满功率虹吸采集。",
         cc, "i01_4_unique_r178", (105, 235, 255), None),

        ("hk3_spectrum_analysis_array", "崩坏能样本光谱分析阵列 (MAX+1)", "endgame", "machine", "abyss_research", 18, "t_maxp1", "multi",
         {"abyss_stable_frame": 2, "abyss_1_circuit": 2}, "对崩坏能微粒与圣遗物进行高能光谱解析，产出海渊数据核心。",
         sh, "i02_v2", (195, 155, 255), None),
        ("hk3_fuel_blending_plant", "崩坏能燃料调配厂 (MAX+1)", "endgame", "machine", "honkai_condense", 18, "t_maxp1", "multi",
         {"abyss_stable_frame": 2, "abyss_1_circuit": 2}, "按比例调配崩坏能载体与高能母液，制备稳定崩坏燃料。",
         cm, "i03_v2", (255, 130, 210), None),
        ("hk3_detector_calibration_bench", "探测器精密校准台 (MAX+2)", "endgame", "machine", "abyss_research", 19, "t_maxp2", "multi",
         {"abyss_stable_frame": 2, "abyss_2_circuit": 2}, "校准崩坏能观测探头与海渊测量阵列，提高解析精度。",
         sh, "i04_unique_r178", (165, 200, 255), None),
        ("hk3_imitation_core_chamber", "仿制核心结晶反应室 (MAX+2)", "endgame", "machine", "honkai_condense", 20, "t_maxp2", "multi",
         {"abyss_stable_frame": 4, "abyss_2_circuit": 2}, "高温高压结晶仿制律者核心与压缩崩坏结晶。",
         cp, "i05_unique_r178", (235, 130, 255), None),
        ("hk3_fuel_concentration_plant", "浓缩崩坏能燃料精制厂 (MAX+2)", "endgame", "machine", "honkai_condense", 22, "t_maxp2", "multi",
         {"abyss_stable_frame": 4, "abyss_2_circuit": 2}, "多级浓缩液态崩坏燃料，大幅提升高阶反应堆燃烧热值。",
         cm, "i06_unique_r178", (255, 125, 200), None),
        ("hk3_honkai_fractionation_center", "崩坏能离心分离中心 (MAX+2)", "endgame", "machine", "honkai_phase_pure", 22, "t_maxp2", "multi",
         {"abyss_stable_frame": 4, "abyss_2_circuit": 2}, "高速离心分离液态崩坏母液与海渊冷却介质。",
         gl, "i08_unique_r178", (135, 210, 255), None),
        ("hk3_honkai_stabilization_tower", "液态崩坏能稳定塔 (MAX+3)", "endgame", "machine", "honkai_phase_pure", 24, "t_maxp3", "multi",
         {"abyss_stable_frame": 4, "abyss_3_circuit": 2}, "抑制崩坏能临界畸变，稳定输出高纯液态崩坏能。",
         gl, "i09_unique_r178", (150, 225, 255), None),
        ("hk3_medium_regen_tower", "稳定介质再生塔 (MAX+3)", "endgame", "machine", "honkai_phase_pure", 24, "t_maxp3", "multi",
         {"abyss_stable_frame": 4, "abyss_3_circuit": 2}, "循环再生海渊冷却液与崩坏稳定介质，实现闭环零浪费。",
         cb, "i10_unique_r178", (120, 200, 255), None),
        ("hk3_honkai_coating_array", "崩坏抗性包覆阵列 (MAX+3)", "endgame", "machine", "soulium_smelt", 24, "t_maxp3", "multi",
         {"abyss_stable_frame": 4, "abyss_3_circuit": 2}, "为魂钢与超结构构件喷涂崩坏抗性保护膜。",
         sh, "i13_unique_r178", (210, 175, 255), None),

        # Soulium & Fuel Rod Line
        ("hk3_soulium_mixing_kettle", "魂钢前驱体配制釜 (MAX+1)", "endgame", "machine", "soulium_smelt", 18, "t_maxp1", "multi",
         {"abyss_stable_frame": 2, "abyss_1_circuit": 2}, "混合稀土金属与液态崩坏能，配制魂钢前体混合物。",
         sh, "i11_unique_r178", (200, 185, 255), None),
        ("hk3_soulium_die_caster", "魂钢聚合压铸机 (MAX+2)", "endgame", "machine", "soulium_smelt", 20, "t_maxp2", "multi",
         {"abyss_stable_frame": 4, "abyss_2_circuit": 2}, "高压聚合压铸稳定魂钢初生质与魂钢坯料。",
         sh, "i12_unique_r178", (220, 180, 255), None),
        ("hk3_soulium_annealing_furnace", "魂钢重构退火炉 (MAX+3)", "endgame", "machine", "soulium_smelt", 24, "t_maxp3", "multi",
         {"abyss_stable_frame": 4, "abyss_3_circuit": 2}, "高温重构晶界并退火定型，量产高强魂钢锭。",
         cr, "i33_unique_r180", (255, 165, 115), None),
        ("hk3_soulium_precision_center", "魂钢精密加工中心 (MAX+4)", "endgame", "machine", "soulium_superforge", 26, "t_maxp4", "multi",
         {"abyss_stable_frame": 6, "abyss_4_circuit": 2}, "五轴纳米级精加工定向魂钢构件与海渊稳定框架。",
         sh, "i38_unique_r181", (190, 200, 255), None),
        ("hk3_fuel_rod_encapsulation", "崩坏能燃料棒封装阵列 (MAX+2)", "endgame", "machine", "honkai_condense", 22, "t_maxp2", "multi",
         {"abyss_stable_frame": 4, "abyss_2_circuit": 2}, "全自动封装高密度崩坏能燃料棒供反应堆发电。",
         cm, "i39_unique_r181", (255, 145, 210), None),

        # Honkai Reactors (Small / Medium / Ultimate / Phase Transition / Network Injector)
        ("hk3_small_reactor", "小型崩坏能反应堆 (MAX+1 · 256 GEU/t)", "power", "generator", "", 15, "t_maxp1", "power",
         {"abyss_stable_frame": 2, "abyss_1_circuit": 2}, "入门级崩坏能裂变反应堆，消耗崩坏碎片产出 256 GEU/t 澎湃双能源。",
         cm, "i19_unique_r178", (255, 140, 225), {"eu_per_tick": 256e9, "tier": 15, "fuel": {"honkai_energy_crystal": 1}}),
        ("hk3_medium_reactor", "中型崩坏能反应堆 (MAX+2 · 1 TEU/t)", "power", "generator", "", 16, "t_maxp2", "power",
         {"abyss_stable_frame": 4, "abyss_2_circuit": 2}, "中规模崩坏能反应堆，消耗高密度燃料棒产出 1 TEU/t 稳定电力。",
         cm, "i20_unique_r178", (255, 125, 220), {"eu_per_tick": 1e12, "tier": 16, "fuel": {"honkai_fuel_rod": 1}}),
        ("hk3_ultimate_reactor", "究极崩坏能反应堆 (MAX+8 · 20 PEU/t)", "power", "generator", "", 22, "t_maxp8", "power",
         {"imaginary_lattice_casing": 6, "imaginary_4_circuit": 4}, "虚数阶段顶级崩坏反应堆，输出 20 PEU/t 超巨量工业能源。",
         cr, "i22_unique_r178", (255, 110, 175), {"eu_per_tick": 2e16, "tier": 22, "fuel": {"honkai_fuel_rod": 2}}),
        ("hk3_phase_transition_gen", "崩坏能相变释能机 (MAX+10 · 80 PEU/t)", "power", "generator", "", 24, "t_maxp10", "power",
         {"quantum_flux_casing": 6, "quantum_2_circuit": 4}, "利用量子相变瞬时释放崩坏能势能，输出 80 PEU/t。",
         cc, "i23_unique_r178", (95, 235, 255), {"eu_per_tick": 8e16, "tier": 24, "fuel": {"f_quantum_sea_fluid": 200}}),
        ("hk3_network_injector", "崩坏能网络注入器 (MAX+5 · 12 TEU/t)", "power", "generator", "", 19, "t_maxp5", "power",
         {"imaginary_lattice_casing": 4, "imaginary_1_circuit": 2}, "将稳定液态崩坏能直接注入全厂无线双能源矩阵。",
         cp, "network_injector_appearance_0002_r7", (220, 145, 255), {"eu_per_tick": 1.2e13, "tier": 19, "fuel": {"f_liquid_honkai": 200}}),

        # Nanobot & World Bubble Line (MAX+6 .. MAX+12)
        ("hk3_nano_unit_synth", "纳米基元合成器 (MAX+6)", "endgame", "machine", "imag_weaver", 24, "t_maxp6", "multi",
         {"imaginary_lattice_casing": 4, "imaginary_2_circuit": 2}, "在虚数晶格场中定向生长超稳态纳米基元。",
         sh, "i40_unique_r182", (165, 215, 255), None),
        ("hk3_nanobot_assembly_array", "纳米机器人装配阵列 (MAX+7)", "endgame", "machine", "imag_weaver", 26, "t_maxp7", "multi",
         {"imaginary_lattice_casing": 4, "imaginary_3_circuit": 2}, "大规模并联装配工业纳米蜂群与虚数编织核心。",
         sh, "i41_unique_r182", (185, 225, 255), None),
        ("hk3_nano_programming_chamber", "纳米自组织编程舱 (MAX+8)", "endgame", "machine", "imag_circuit_s", 26, "t_maxp8", "multi",
         {"imaginary_lattice_casing": 4, "imaginary_4_circuit": 2}, "向纳米蜂群写入自组织逻辑指令，产出虚数高阶主脑。",
         cp, "i44_unique_r182", (215, 165, 255), None),
        ("hk3_quantum_anomaly_obs", "量子异常观测阵列 (MAX+9)", "endgame", "machine", "quanta_obs", 28, "t_maxp9", "multi",
         {"quantum_flux_casing": 4, "quantum_1_circuit": 2}, "持续监测量子之海波函数坍缩并提取世界泡异常样本。",
         cb, "i24_unique_r178", (100, 215, 255), None),
        ("hk3_bubble_coord_center", "世界泡坐标解析中心 (MAX+9)", "endgame", "machine", "thousand_train", 28, "t_maxp9", "multi",
         {"quantum_flux_casing": 4, "quantum_1_circuit": 2}, "为千界一乘解算可抵达世界泡的精确时空坐标。",
         cc, "i25_unique_r178", (95, 235, 245), None),
        ("hk3_bubble_mining_dispatch", "世界泡无人采掘调度台 (MAX+10)", "endgame", "machine", "thousand_train", 28, "t_maxp10", "multi",
         {"quantum_flux_casing": 4, "quantum_2_circuit": 2}, "向遥远世界泡派遣无人钻探编队，采集超导金属氢与远古传承。",
         cc, "i26_unique_r178", (110, 240, 255), None),
        ("hk3_bubble_capture_array", "世界泡整体捕获阵列 (MAX+11)", "endgame", "machine", "bubble_melt", 30, "t_maxp11", "multi",
         {"quantum_flux_casing": 6, "quantum_3_circuit": 2}, "用量子锚定力场完整捕获整座世界泡以供熔解回收。",
         cb, "i27_unique_r178", (125, 210, 255), None),
        ("hk3_sim_bubble_synth", "模拟世界泡构筑机 (MAX+12)", "endgame", "machine", "finality_buf", 30, "t_maxp12", "multi",
         {"quantum_flux_casing": 6, "quantum_4_circuit": 2}, "在受控实验域内人工构筑模拟世界泡与终焉缓冲单元。",
         cp, "i29_unique_r180", (205, 160, 255), None),

        # 4 HK3 Research Institutes (Dedicated CWU Compute Super-Structures!)
        ("hk3_matter_recon_institute", "物质重构研究所 (MAX+3 · +512 CWU/s)", "endgame", "computer", "", 20, "t_maxp3", "multi",
         {"abyss_stable_frame": 4, "abyss_3_circuit": 2}, "HK3 物质重构专项研究院，提供 +512 CWU/s 科研算力！",
         cp, "s02_unique_r178", (210, 150, 255), None),
        ("hk3_quantum_domain_institute", "量子域研究所 (MAX+9 · +2048 CWU/s)", "endgame", "computer", "", 26, "t_maxp9", "multi",
         {"quantum_flux_casing": 4, "quantum_1_circuit": 2}, "HK3 量子域专项研究院，提供 +2,048 CWU/s 科研算力！",
         cc, "s03_unique_r178", (95, 240, 255), None),
        ("hk3_world_maint_institute", "世界维系研究所 (MAX+13 · +4096 CWU/s)", "endgame", "computer", "", 30, "t_maxp13", "multi",
         {"hyperion_ship_casing": 4, "finality_1_circuit": 2}, "HK3 世界维系专项研究院，提供 +4,096 CWU/s 科研算力！",
         cw, "s04_unique_r178", (255, 225, 145), None),
        ("hk3_civilization_cognition_dome", "文明认知穹顶 (MAX+15 · +16384 CWU/s)", "endgame", "computer", "", 30, "t_maxp15", "multi",
         {"hyperion_ship_casing": 6, "finality_3_circuit": 2}, "HK3 终焉文明认知穹顶，提供 +16,384 CWU/s 巅峰科研算力！",
         cw, "s05_unique_r178", (255, 240, 185), None),

        # Finality Wonder & Proclamation Towers (MAX+14 .. MAX+16)
        ("hk3_star_ring_verification_tower", "文明星环校验塔 (MAX+14)", "endgame", "machine", "wonder_sanctum", 30, "t_maxp14", "multi",
         {"hyperion_ship_casing": 6, "finality_2_circuit": 4}, "校验文明奇观拓扑与星环稳态，锻造存在证明铭牌。",
         cw, "w08_appearance_0002_r18", (255, 230, 155), None),
        ("hk3_wonder_stabilization_field", "奇观级防崩溃稳定场 (MAX+15)", "endgame", "machine", "destiny_loom", 30, "t_maxp15", "multi",
         {"hyperion_ship_casing": 6, "finality_3_circuit": 4}, "维持终焉巨构群高能稳态，加速命运丝线与终局共鸣合成。",
         cy, "w09_appearance_0002_r18", (255, 220, 125), None),
        ("hk3_endgame_resonance_tower", "终局共鸣宣告塔 (MAX+16)", "endgame", "machine", "grand_altar", 30, "t_maxp16", "multi",
         {"hyperion_ship_casing": 8, "finality_4_circuit": 4}, "向全维度宣告无限工业大统一终局共鸣的至高奇观建筑。",
         cw, "w11_puppetry_f5", (255, 248, 200), None),
    ]

    for bid, bname, grp, kind, rtype, max_t, base_gate, branch, cost, desc, casing, ov_dir, border, gen_spec in hk3_specs:
        if bid in buildings_by_id:
            continue
        gate = resolve_gate(techs_by_id, base_gate, branch)
        icon_im = make_hk3_machine_icon(casing, ov_dir, border)
        b_obj = {
            "id": bid,
            "name": bname,
            "group": grp,
            "kind": kind,
            "recipeType": rtype,
            "maxTier": max_t,
            "defaultRecipe": default_rec_for(rtype, max_t) if rtype else "",
            "gate": gate,
            "cost": cost,
            "desc": desc,
        }
        if gen_spec is not None:
            b_obj["gen"] = gen_spec
        if register_building(b_obj, icon_im):
            added_hk3 += 1

    DB_PATH.write_text(json.dumps(db, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"[OK] Added {added_single} GTCEu/GTNH singleblock machines!")
    print(f"[OK] Added {added_multi} GTNH/GTCEu/GCYM iconic multiblocks!")
    print(f"[OK] Added {added_hk3} authentic HK3GTL-1.3.24 MAX+1..16 multiblocks & institutes!")
    print(f"[OK] Total buildings in game now: {len(db['buildings'])}!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
