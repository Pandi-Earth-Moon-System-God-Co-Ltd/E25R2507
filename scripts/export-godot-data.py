"""Build clean Godot 4 data & authentic LGPL-3.0 GTCEu pixel-art PNG icons in godot_gtl/."""

import io
import json
import os
import shutil
import sys
import zipfile
from typing import Any, Dict, List, Optional, Tuple
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
from gtl_max16_catalog import get_mv_to_max16_data
from gtl_stage0_stage1 import get_stage0_stage1_data
from gtl_stage2_mv import get_stage2_mv_data
from gtl_stage3_hv import get_stage3_hv_data
from gtl_stage4_ev import get_stage4_ev_data
from gtl_stage5_iv import get_stage5_iv_data
from gtl_stage6_luv import get_stage6_luv_data
from gtl_stage7_zpm import get_stage7_zpm_data
from gtl_stage8_uv import get_stage8_uv_data
from gtl_stage9_uhv import get_stage9_uhv_data
from gtl_stage10_uev import get_stage10_uev_data
from gtl_stage11_uiv import get_stage11_uiv_data
from gtl_stage12_uxv import get_stage12_uxv_data
from gtl_stage13_opv import get_stage13_opv_data
from gtl_stage14_max import get_stage14_max_data
from gtl_extra1_exploration import get_extra1_exploration_data
from gtl_extra2_distort_torn import get_extra2_distort_torn_data
from gtl_extra3_power import get_extra3_power_data
from gtl_extra4_ae2_disksavior import get_extra4_ae2_disksavior_data
from gtl_extra5_add_supb import get_extra5_add_supb_data
from gtl_supermax1_abyss import get_supermax1_abyss_data
from gtl_supermax2_imaginary import get_supermax2_imaginary_data
from gtl_supermax3_quantum import get_supermax3_quantum_data
from gtl_supermax4_finality import get_supermax4_finality_data
from gtl_tier_components import get_tier_components_data
from gtl_extra6_shanhai import get_extra6_shanhai_data
from gtl_full_materials_fluids import get_full_materials_fluids_data
from gtl_complete_machine_recipes import get_complete_machine_recipes, assign_authentic_programmed_circuits

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
GTL_DATA = os.path.join(ROOT, "gtl-data")
GTCEU_JAR = os.path.join(ROOT, "GTL十周目", "mods", "gtceu-1.20.1-1.4.4.jar")
MC_JAR = os.path.join(ROOT, "GTL十周目", "GTL十周目.jar")
GODOT_DIR = os.path.join(ROOT, "godot_gtl")
DATA_OUT = os.path.join(GODOT_DIR, "data")
ITEM_ICONS_OUT = os.path.join(GODOT_DIR, "assets", "icons", "items")
MACH_ICONS_OUT = os.path.join(GODOT_DIR, "assets", "icons", "machines")
UI_ICONS_OUT = os.path.join(GODOT_DIR, "assets", "icons", "ui")
TPL_ICONS_OUT = os.path.join(GODOT_DIR, "assets", "icons", "templates")

for d in (DATA_OUT, ITEM_ICONS_OUT, MACH_ICONS_OUT, UI_ICONS_OUT, TPL_ICONS_OUT):
    os.makedirs(d, exist_ok=True)


def to_bright_grayscale(img: Image.Image) -> Image.Image:
    """Convert colored GT icon to high-luminance grayscale RGBA for crisp runtime Color.modulate tinting."""
    rgba = img.convert("RGBA")
    px = rgba.load()
    w, h = rgba.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a:
                lum = int(0.30 * r + 0.59 * g + 0.11 * b)
                lum = min(255, int(lum * 1.25 + 28))
                px[x, y] = (lum, lum, lum, a)
    return rgba


def hex_to_rgb(h: Optional[str], fallback=(180, 185, 195)) -> Tuple[int, int, int]:
    if not h or not h.startswith("#") or len(h) < 7:
        return fallback
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16))


def tint_image(img: Image.Image, rgb: Tuple[int, int, int]) -> Image.Image:
    rgba = img.convert("RGBA")
    px = rgba.load()
    w, h = rgba.size
    r0, g0, b0 = rgb
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a:
                px[x, y] = (r * r0 // 255, g * g0 // 255, b * b0 // 255, a)
    return rgba


def load_png(z: zipfile.ZipFile, zset: set, path: str) -> Optional[Image.Image]:
    if path not in zset:
        return None
    img = Image.open(io.BytesIO(z.read(path))).convert("RGBA")
    # Crop first frame if animated spritesheet (height > width)
    if img.height > img.width and img.height % img.width == 0:
        img = img.crop((0, 0, img.width, img.width))
    return img


def composite_material_icon(
    z: zipfile.ZipFile,
    zset: set,
    form: str,
    color_hex: str,
    sec_hex: Optional[str] = None,
    icon_set: str = "metallic",
) -> Image.Image:
    rgb1 = hex_to_rgb(color_hex)
    rgb2 = hex_to_rgb(sec_hex, tuple(max(0, c - 45) for c in rgb1))
    iset = (icon_set or "dull").lower()
    if iset not in ("dull", "metallic", "shiny", "bright", "rough", "quartz", "gem_vertical", "wood", "fine", "lignite", "sand"):
        iset = "dull"

    def find_layer(suffix: str) -> Optional[Image.Image]:
        for s in (iset, "metallic", "dull"):
            p = f"assets/gtceu/textures/item/material_sets/{s}/{form}{suffix}.png"
            im = load_png(z, zset, p)
            if im:
                return im
        return None

    base = find_layer("")
    if not base:
        # Procedural crisp pixel icon for wires/cables/pipes/fluids
        return make_procedural_icon(form, rgb1, rgb2)
    out = tint_image(base, rgb1)
    sec = find_layer("_secondary")
    if sec:
        out = Image.alpha_composite(out, tint_image(sec, rgb2))
    ov = find_layer("_overlay")
    if ov:
        out = Image.alpha_composite(out, ov)
    return out.resize((64, 64), Image.Resampling.NEAREST)


def make_procedural_icon(kind: str, rgb1: Tuple[int, int, int], rgb2: Tuple[int, int, int]) -> Image.Image:
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if kind == "wire":
        d.rectangle([6, 1, 9, 14], fill=(*rgb1, 255))
        d.rectangle([7, 1, 7, 14], fill=(min(255, rgb1[0] + 45), min(255, rgb1[1] + 45), min(255, rgb1[2] + 45), 255))
        d.rectangle([5, 1, 5, 14], fill=(*rgb2, 255))
        d.rectangle([10, 1, 10, 14], fill=(*rgb2, 255))
    elif kind == "wire2":
        for ox in (3, 9):
            d.rectangle([ox, 1, ox + 3, 14], fill=(*rgb1, 255))
            d.rectangle([ox + 1, 1, ox + 1, 14], fill=(min(255, rgb1[0] + 45), min(255, rgb1[1] + 45), min(255, rgb1[2] + 45), 255))
    elif kind == "cable":
        d.rectangle([4, 1, 11, 14], fill=(28, 30, 36, 255))
        d.rectangle([5, 1, 10, 14], fill=(42, 46, 54, 255))
        d.rectangle([6, 0, 9, 3], fill=(*rgb1, 255))
        d.rectangle([6, 12, 9, 15], fill=(*rgb1, 255))
        d.line([(6, 5), (9, 5)], fill=(70, 76, 86, 255))
        d.line([(6, 10), (9, 10)], fill=(70, 76, 86, 255))
    elif kind == "pipe":
        d.rectangle([3, 3, 12, 12], fill=(*rgb2, 255))
        d.rectangle([4, 4, 11, 11], fill=(*rgb1, 255))
        d.rectangle([6, 6, 9, 9], fill=(25, 28, 34, 255))
    elif kind == "fluid":
        # Stylized liquid cell / droplet
        d.rounded_rectangle([3, 2, 12, 14], radius=2, fill=(38, 44, 54, 255), outline=(140, 154, 172, 255))
        d.rectangle([4, 5, 11, 13], fill=(*rgb1, 255))
        d.rectangle([5, 6, 7, 11], fill=(min(255, rgb1[0] + 55), min(255, rgb1[1] + 55), min(255, rgb1[2] + 55), 255))
    elif kind == "gas":
        d.rounded_rectangle([3, 2, 12, 14], radius=2, fill=(32, 38, 48, 255), outline=(150, 170, 195, 255))
        d.rectangle([4, 3, 11, 12], fill=(*rgb1, 190))
        d.point([(6, 5), (9, 7), (7, 10), (10, 4)], fill=(255, 255, 255, 220))
    elif kind == "plasma":
        d.ellipse([2, 2, 13, 13], fill=(*rgb2, 220), outline=(*rgb1, 255))
        d.ellipse([4, 4, 11, 11], fill=(*rgb1, 255))
        d.ellipse([6, 6, 9, 9], fill=(255, 255, 255, 255))
    elif kind == "belt":
        d.rectangle([2, 1, 13, 14], fill=(42, 46, 56, 255), outline=(92, 102, 118, 255))
        for y in (3, 7, 11):
            d.polygon([(5, y + 2), (8, y), (11, y + 2)], fill=(235, 185, 60, 255))
    elif kind == "hub":
        d.rectangle([1, 1, 14, 14], fill=(46, 62, 84, 255), outline=(110, 195, 240, 255))
        d.rectangle([4, 4, 11, 11], fill=(80, 175, 230, 255))
        d.rectangle([6, 6, 9, 9], fill=(220, 245, 255, 255))
    else:
        d.rectangle([2, 2, 13, 13], fill=(*rgb1, 255), outline=(*rgb2, 255))
    return im.resize((64, 64), Image.Resampling.NEAREST)


def composite_machine_icon(
    z: zipfile.ZipFile,
    zset: set,
    casing_path: str,
    overlay_path: Optional[str],
    tint_rgb: Optional[Tuple[int, int, int]] = None,
    badge_color: Optional[Tuple[int, int, int]] = None,
) -> Image.Image:
    base = load_png(z, zset, casing_path)
    if not base:
        base = Image.new("RGBA", (16, 16), (110, 116, 128, 255))
    if tint_rgb:
        base = tint_image(base, tint_rgb)
    if overlay_path:
        ov = load_png(z, zset, overlay_path)
        if ov:
            if ov.size != base.size:
                ov = ov.resize(base.size, Image.Resampling.NEAREST)
            base = Image.alpha_composite(base, ov)
    if badge_color:
        d = ImageDraw.Draw(base)
        d.rectangle([1, 1, 3, 3], fill=(*badge_color, 255))
    return base.resize((64, 64), Image.Resampling.NEAREST)


def main():
    with open(os.path.join(GTL_DATA, "materials.json"), encoding="utf-8") as f:
        mats = json.load(f)
    mat_by_id = {m["id"]: m for m in mats}

    with open(os.path.join(GTL_DATA, "fluids.json"), encoding="utf-8") as f:
        fluids = json.load(f)

    # Copy compact reference files for Godot JEI / future MV..MAX expansion
    shutil.copyfile(os.path.join(GTL_DATA, "tiers.json"), os.path.join(DATA_OUT, "tiers.json"))
    shutil.copyfile(os.path.join(GTL_DATA, "crafting_components.json"), os.path.join(DATA_OUT, "crafting_components.json"))
    with open(os.path.join(DATA_OUT, "materials_index.json"), "w", encoding="utf-8") as f:
        json.dump(
            [
                {
                    "id": m["id"],
                    "nameZh": m.get("nameZh") or m["id"],
                    "color": m.get("color") or "#b4b9c3",
                    "forms": m.get("forms", []),
                    "blastTemp": (m.get("blastTemp") or {}).get("temp"),
                    "element": m.get("element"),
                }
                for m in mats
            ],
            f,
            ensure_ascii=False,
        )
    with open(os.path.join(DATA_OUT, "fluids_index.json"), "w", encoding="utf-8") as f:
        json.dump(
            [
                {
                    "id": fl["id"],
                    "nameZh": fl.get("nameZh") or fl["id"],
                    "state": fl.get("state") or "liquid",
                    "materialId": fl.get("materialId"),
                }
                for fl in fluids
            ],
            f,
            ensure_ascii=False,
        )

    def mcol(mid: str, fb="#b8c0cc") -> str:
        if mid and mid.startswith("#"):
            return mid
        return (mat_by_id.get(mid) or {}).get("color") or fb

    def msec(mid: str) -> Optional[str]:
        return (mat_by_id.get(mid) or {}).get("secondaryColor")

    def miset(mid: str) -> str:
        return (mat_by_id.get(mid) or {}).get("iconSet") or "metallic"

    # =========================================================================
    # Clean Human-Readable ULV -> LV Item & Fluid Catalog
    # =========================================================================
    # (id, name, category, is_fluid, gt_source_id, icon_spec)
    # icon_spec: ("gt_item", path) | ("mc", path) | ("mat", form, mat_id) | ("proc", kind, color_hex)
    item_defs: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # Raw / Deposits (iconic vanilla Minecraft textures where applicable!)
        ("wood", "原木", "raw", False, "minecraft:oak_log", ("mc", "assets/minecraft/textures/block/oak_log.png")),
        ("coal", "煤炭", "raw", False, "minecraft:coal", ("mc", "assets/minecraft/textures/item/coal.png")),
        ("iron_ore", "铁矿石", "ore", False, "minecraft:raw_iron", ("mc", "assets/minecraft/textures/item/raw_iron.png")),
        ("copper_ore", "铜矿石", "ore", False, "minecraft:raw_copper", ("mc", "assets/minecraft/textures/item/raw_copper.png")),
        ("tin_ore", "锡矿石", "ore", False, "gtceu:raw_tin", ("mat", "raw_ore", "gtceu:tin")),
        ("zinc_ore", "闪锌矿", "ore", False, "gtceu:raw_sphalerite", ("mat", "raw_ore", "gtceu:sphalerite")),
        ("nickel_ore", "镍矿石", "ore", False, "gtceu:raw_nickel", ("mat", "raw_ore", "gtceu:nickel")),
        ("redstone", "红石粉", "raw", False, "minecraft:redstone", ("mc", "assets/minecraft/textures/item/redstone.png")),
        ("quartz_sand", "石英砂", "raw", False, "gtceu:quartz_sand_dust", ("mat", "dust", "gtceu:quartz_sand")),
        ("clay", "黏土", "raw", False, "minecraft:clay_ball", ("mc", "assets/minecraft/textures/item/clay_ball.png")),
        ("salt_ore", "岩盐", "ore", False, "gtceu:rock_salt_dust", ("mat", "raw_ore", "gtceu:rock_salt")),
        ("sticky_resin", "粘性树脂", "raw", False, "gtceu:sticky_resin", ("gt_item", "assets/gtceu/textures/item/sticky_resin.png")),

        # Dusts
        ("iron_dust", "铁粉", "dust", False, "gtceu:iron_dust", ("mat", "dust", "gtceu:iron")),
        ("copper_dust", "铜粉", "dust", False, "gtceu:copper_dust", ("mat", "dust", "gtceu:copper")),
        ("tin_dust", "锡粉", "dust", False, "gtceu:tin_dust", ("mat", "dust", "gtceu:tin")),
        ("zinc_dust", "锌粉", "dust", False, "gtceu:zinc_dust", ("mat", "dust", "gtceu:zinc")),
        ("nickel_dust", "镍粉", "dust", False, "gtceu:nickel_dust", ("mat", "dust", "gtceu:nickel")),
        ("gold_dust", "金粉", "dust", False, "gtceu:gold_dust", ("mat", "dust", "gtceu:gold")),
        ("lead_dust", "铅粉", "dust", False, "gtceu:lead_dust", ("mat", "dust", "gtceu:lead")),
        ("antimony_dust", "锑粉", "dust", False, "gtceu:antimony_dust", ("mat", "dust", "gtceu:antimony")),
        ("sulfur_dust", "硫粉", "dust", False, "gtceu:sulfur_dust", ("mat", "dust", "gtceu:sulfur")),
        ("coal_dust", "煤粉", "dust", False, "gtceu:coal_dust", ("mat", "dust", "gtceu:coal")),
        ("clay_dust", "黏土粉", "dust", False, "gtceu:clay_dust", ("mat", "dust", "gtceu:clay")),
        ("glass_dust", "玻璃粉", "dust", False, "gtceu:glass_dust", ("mat", "dust", "gtceu:glass")),
        ("wood_dust", "木浆粉", "dust", False, "gtceu:wood_dust", ("mat", "dust", "gtceu:wood")),
        ("raw_rubber_dust", "生橡胶粉", "dust", False, "gtceu:raw_rubber_dust", ("mat", "dust", "gtceu:raw_rubber")),
        ("aluminium_dust", "铝粉", "dust", False, "gtceu:aluminium_dust", ("mat", "dust", "gtceu:aluminium")),
        ("silicon_dust", "硅粉", "dust", False, "gtceu:silicon_dust", ("mat", "dust", "gtceu:silicon")),
        ("naoh_dust", "氢氧化钠粉", "dust", False, "gtceu:sodium_hydroxide_dust", ("mat", "dust", "gtceu:sodium_hydroxide")),

        # Ingots & Bars (vanilla Minecraft icons for Iron, Copper, Gold)
        ("iron_ingot", "铁锭", "ingot", False, "minecraft:iron_ingot", ("mc", "assets/minecraft/textures/item/iron_ingot.png")),
        ("wrought_iron_ingot", "锻铁锭", "ingot", False, "gtceu:wrought_iron_ingot", ("mat", "ingot", "gtceu:wrought_iron")),
        ("steel_ingot", "钢锭", "ingot", False, "gtceu:steel_ingot", ("mat", "ingot", "gtceu:steel")),
        ("copper_ingot", "铜锭", "ingot", False, "minecraft:copper_ingot", ("mc", "assets/minecraft/textures/item/copper_ingot.png")),
        ("tin_ingot", "锡锭", "ingot", False, "gtceu:tin_ingot", ("mat", "ingot", "gtceu:tin")),
        ("zinc_ingot", "锌锭", "ingot", False, "gtceu:zinc_ingot", ("mat", "ingot", "gtceu:zinc")),
        ("nickel_ingot", "镍锭", "ingot", False, "gtceu:nickel_ingot", ("mat", "ingot", "gtceu:nickel")),
        ("bronze_ingot", "青铜锭", "ingot", False, "gtceu:bronze_ingot", ("mat", "ingot", "gtceu:bronze")),
        ("brass_ingot", "黄铜锭", "ingot", False, "gtceu:brass_ingot", ("mat", "ingot", "gtceu:brass")),
        ("red_alloy_ingot", "红色合金锭", "ingot", False, "gtceu:red_alloy_ingot", ("mat", "ingot", "gtceu:red_alloy")),
        ("gold_ingot", "金锭", "ingot", False, "minecraft:gold_ingot", ("mc", "assets/minecraft/textures/item/gold_ingot.png")),
        ("lead_ingot", "铅锭", "ingot", False, "gtceu:lead_ingot", ("mat", "ingot", "gtceu:lead")),
        ("antimony_ingot", "锑锭", "ingot", False, "gtceu:antimony_ingot", ("mat", "ingot", "gtceu:antimony")),
        ("battery_alloy_ingot", "电池合金锭", "ingot", False, "gtceu:battery_alloy_ingot", ("mat", "ingot", "gtceu:battery_alloy")),
        ("soldering_alloy_ingot", "焊锡锭", "ingot", False, "gtceu:soldering_alloy_ingot", ("mat", "ingot", "gtceu:soldering_alloy")),
        ("invar_ingot", "殷钢锭", "ingot", False, "gtceu:invar_ingot", ("mat", "ingot", "gtceu:invar")),
        ("cupronickel_ingot", "白铜锭", "ingot", False, "gtceu:cupronickel_ingot", ("mat", "ingot", "gtceu:cupronickel")),
        ("aluminium_ingot", "铝锭", "ingot", False, "gtceu:aluminium_ingot", ("mat", "ingot", "gtceu:aluminium")),
        ("rubber_bar", "橡胶锭", "ingot", False, "gtceu:rubber_ingot", ("mat", "ingot", "gtceu:rubber")),
        ("firebrick", "耐火黏土砖", "part", False, "gtceu:firebrick", ("gt_item", "assets/gtceu/textures/item/firebrick.png")),

        # Plates, Rods, Gears, Foil, Rings, Pipes
        ("iron_plate", "铁板", "part", False, "gtceu:iron_plate", ("mat", "plate", "gtceu:iron")),
        ("wrought_iron_plate", "锻铁板", "part", False, "gtceu:wrought_iron_plate", ("mat", "plate", "gtceu:wrought_iron")),
        ("steel_plate", "钢板", "part", False, "gtceu:steel_plate", ("mat", "plate", "gtceu:steel")),
        ("copper_plate", "铜板", "part", False, "gtceu:copper_plate", ("mat", "plate", "gtceu:copper")),
        ("tin_plate", "锡板", "part", False, "gtceu:tin_plate", ("mat", "plate", "gtceu:tin")),
        ("bronze_plate", "青铜板", "part", False, "gtceu:bronze_plate", ("mat", "plate", "gtceu:bronze")),
        ("brass_plate", "黄铜板", "part", False, "gtceu:brass_plate", ("mat", "plate", "gtceu:brass")),
        ("invar_plate", "殷钢板", "part", False, "gtceu:invar_plate", ("mat", "plate", "gtceu:invar")),
        ("battery_alloy_plate", "电池合金板", "part", False, "gtceu:battery_alloy_plate", ("mat", "plate", "gtceu:battery_alloy")),
        ("rubber_plate", "橡胶板", "part", False, "gtceu:rubber_plate", ("mat", "plate", "gtceu:rubber")),
        ("copper_foil", "铜箔", "part", False, "gtceu:copper_foil", ("mat", "foil", "gtceu:copper")),
        ("iron_rod", "铁杆", "part", False, "gtceu:iron_rod", ("mat", "rod", "gtceu:iron")),
        ("mag_iron_rod", "磁化铁杆", "part", False, "gtceu:magnetic_iron_rod", ("mat", "rod", "gtceu:magnetic_iron")),
        ("steel_rod", "钢杆", "part", False, "gtceu:steel_rod", ("mat", "rod", "gtceu:steel")),
        ("bronze_rod", "青铜杆", "part", False, "gtceu:bronze_rod", ("mat", "rod", "gtceu:bronze")),
        ("brass_rod", "黄铜杆", "part", False, "gtceu:brass_rod", ("mat", "rod", "gtceu:brass")),
        ("tin_rod", "锡杆", "part", False, "gtceu:tin_rod", ("mat", "rod", "gtceu:tin")),
        ("iron_gear", "铁齿轮", "part", False, "gtceu:iron_gear", ("mat", "gear", "gtceu:iron")),
        ("bronze_gear", "青铜齿轮", "part", False, "gtceu:bronze_gear", ("mat", "gear", "gtceu:bronze")),
        ("small_steel_gear", "小型钢齿轮", "part", False, "gtceu:small_steel_gear", ("mat", "gear_small", "gtceu:steel")),
        ("steel_bolt", "钢螺栓", "part", False, "gtceu:steel_bolt", ("mat", "bolt", "gtceu:steel")),
        ("tin_rotor", "锡转子", "part", False, "gtceu:tin_rotor", ("mat", "rotor", "gtceu:tin")),
        ("rubber_ring", "橡胶环", "part", False, "gtceu:rubber_ring", ("mat", "ring", "gtceu:rubber")),
        ("bronze_pipe", "青铜流体管", "part", False, "gtceu:bronze_normal_fluid_pipe", ("proc", "pipe", mcol("gtceu:bronze", "#dd8822"))),
        ("glass_tube", "玻璃管", "part", False, "gtceu:glass_tube", ("gt_item", "assets/gtceu/textures/item/glass_tube.png")),

        # Wires & Cables
        ("tin_wire", "1x 锡导线", "wire", False, "gtceu:tin_single_wire", ("proc", "wire", mcol("gtceu:tin", "#dce6f0"))),
        ("tin_cable", "1x 锡线缆", "wire", False, "gtceu:tin_single_cable", ("proc", "cable", mcol("gtceu:tin", "#dce6f0"))),
        ("copper_wire", "1x 铜导线", "wire", False, "gtceu:copper_single_wire", ("proc", "wire", mcol("gtceu:copper", "#e07030"))),
        ("copper_fine_wire", "细铜导线", "wire", False, "gtceu:fine_copper_wire", ("mat", "wire_fine", "gtceu:copper")),
        ("copper_cable", "1x 铜线缆", "wire", False, "gtceu:copper_single_cable", ("proc", "cable", mcol("gtceu:copper", "#e07030"))),
        ("red_alloy_wire", "1x 红色合金导线", "wire", False, "gtceu:red_alloy_single_wire", ("proc", "wire", mcol("gtceu:red_alloy", "#c82020"))),
        ("red_alloy_cable", "1x 红色合金线缆", "wire", False, "gtceu:red_alloy_single_cable", ("proc", "cable", mcol("gtceu:red_alloy", "#c82020"))),
        ("gold_wire", "1x 金导线", "wire", False, "gtceu:gold_single_wire", ("proc", "wire", mcol("gtceu:gold", "#f2d030"))),
        ("cupronickel_wire2", "2x 白铜导线", "wire", False, "gtceu:cupronickel_double_wire", ("proc", "wire2", mcol("gtceu:cupronickel", "#e3a66f"))),

        # Components & Circuits & Coils
        ("ulv_hull", "ULV 机器方块", "component", False, "gtceu:ulv_machine_hull", ("gt_item", "assets/gtceu/textures/block/casings/voltage/ulv/side.png")),
        ("lv_casing", "LV 机器外壳", "component", False, "gtceu:lv_machine_casing", ("gt_item", "assets/gtceu/textures/block/casings/voltage/lv/top.png")),
        ("lv_hull", "LV 机器方块", "component", False, "gtceu:lv_machine_hull", ("gt_item", "assets/gtceu/textures/block/casings/voltage/lv/side.png")),
        ("lv_motor", "LV 电动机", "component", False, "gtceu:lv_electric_motor", ("gt_item", "assets/gtceu/textures/item/lv_electric_motor.png")),
        ("lv_piston", "LV 电动活塞", "component", False, "gtceu:lv_electric_piston", ("gt_item", "assets/gtceu/textures/item/lv_electric_piston.png")),
        ("lv_pump", "LV 电动泵", "component", False, "gtceu:lv_electric_pump", ("gt_item", "assets/gtceu/textures/item/lv_electric_pump.png")),
        ("lv_conveyor", "LV 传送带模块", "component", False, "gtceu:lv_conveyor_module", ("gt_item", "assets/gtceu/textures/item/lv_conveyor_module.png")),
        ("lv_robot_arm", "LV 机械臂", "component", False, "gtceu:lv_robot_arm", ("gt_item", "assets/gtceu/textures/item/lv_robot_arm.png")),
        ("lv_emitter", "LV 发射器", "component", False, "gtceu:lv_emitter", ("gt_item", "assets/gtceu/textures/item/lv_emitter.png")),
        ("lv_sensor", "LV 传感器", "component", False, "gtceu:lv_sensor", ("gt_item", "assets/gtceu/textures/item/lv_sensor.png")),
        ("coated_board", "涂胶电路基板", "circuit", False, "gtceu:resin_circuit_board", ("gt_item", "assets/gtceu/textures/item/resin_circuit_board.png")),
        ("resin_board", "树脂印刷电路板", "circuit", False, "gtceu:resin_printed_circuit_board", ("gt_item", "assets/gtceu/textures/item/resin_printed_circuit_board.png")),
        ("resistor", "电阻器", "circuit", False, "gtceu:resistor", ("gt_item", "assets/gtceu/textures/item/resistor.png")),
        ("vacuum_tube", "真空管", "circuit", False, "gtceu:vacuum_tube", ("gt_item", "assets/gtceu/textures/item/vacuum_tube.png")),
        ("lv_circuit", "LV 基础电子电路", "circuit", False, "gtceu:basic_electronic_circuit", ("gt_item", "assets/gtceu/textures/item/basic_electronic_circuit.png")),
        ("cupronickel_coil", "白铜线圈方块 (1800K)", "component", False, "gtceu:cupronickel_coil_block", ("gt_item", "assets/gtceu/textures/block/casings/coils/machine_coil_cupronickel.png")),

        # Real GT Fluids (mB)
        ("f_water", "水 (mB)", "fluid", True, "f:minecraft:water", ("mc", "assets/minecraft/textures/item/water_bucket.png")),
        ("f_steam", "蒸汽 (mB)", "fluid", True, "f:gtceu:steam", ("proc", "gas", "#d8e4ec")),
        ("f_brine", "盐水 (mB)", "fluid", True, "f:gtceu:salt_water", ("proc", "fluid", "#5ea4d8")),
        ("f_air", "空气 (mB)", "fluid", True, "f:gtceu:air", ("proc", "gas", "#b4dcf2")),
        ("f_oxygen", "氧气 (mB)", "fluid", True, "f:gtceu:oxygen", ("proc", "gas", "#60c8ff")),
        ("f_nitrogen", "氮气 (mB)", "fluid", True, "f:gtceu:nitrogen", ("proc", "gas", "#9ad2c8")),
        ("f_hydrogen", "氢气 (mB)", "fluid", True, "f:gtceu:hydrogen", ("proc", "gas", "#3868f0")),
        ("f_chlorine", "氯气 (mB)", "fluid", True, "f:gtceu:chlorine", ("proc", "gas", "#50d8a0")),
        ("f_rubber", "液态橡胶 (mB)", "fluid", True, "f:gtceu:rubber", ("proc", "fluid", "#22252b")),
        ("f_soldering", "熔融焊锡 (mB)", "fluid", True, "f:gtceu:soldering_alloy", ("proc", "fluid", "#9ba6c8")),
        ("f_glue", "胶水 (mB)", "fluid", True, "f:gtceu:glue", ("proc", "fluid", "#e2d498")),
        ("f_so2", "二氧化硫 (mB)", "fluid", True, "f:gtceu:sulfur_dioxide", ("proc", "gas", "#d8c858")),
        ("f_so3", "三氧化硫 (mB)", "fluid", True, "f:gtceu:sulfur_trioxide", ("proc", "gas", "#e8a842")),
        ("f_sulfuric_acid", "硫酸 (mB)", "fluid", True, "f:gtceu:sulfuric_acid", ("proc", "fluid", "#ff7820")),
    ]

    # =========================================================================
    # Authentic ULV -> LV Multi-Recipe Recipes
    # =========================================================================
    recipes: List[Dict[str, Any]] = []
    def rec(rid, name, mtype, tier, inp, out, eut=0, ticks=60, steam=0, circuit=None, blast=None, chance=None, gate=None, src="GTCEu 1.4.4"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier,
            "gate": gate or ("steam" if tier == 0 else "lv_electric"),
            "input": inp, "output": out,
            "eut": eut, "steam": steam, "ticks": ticks,
            "seconds": max(1.0, round(ticks / 20.0, 2)),
            "circuit": circuit, "blastTemp": blast,
            "chance": chance or [], "source": src,
        })

    # Basic Smelting (Stone/Bronze Furnace)
    rec("smelt_iron", "熔炼 · 铁锭", "furnace", 0, {"iron_ore": 1, "coal": 1}, {"iron_ingot": 1}, ticks=40, gate="", src="Vanilla/GT")
    rec("smelt_iron_dust", "熔炼 · 铁粉→铁锭", "furnace", 0, {"iron_dust": 1, "coal": 1}, {"iron_ingot": 1}, ticks=30, gate="", src="GTCEu")
    rec("smelt_copper", "熔炼 · 铜锭", "furnace", 0, {"copper_ore": 1, "coal": 1}, {"copper_ingot": 1}, ticks=40, gate="", src="Vanilla/GT")
    rec("smelt_copper_dust", "熔炼 · 铜粉→铜锭", "furnace", 0, {"copper_dust": 1, "coal": 1}, {"copper_ingot": 1}, ticks=30, gate="", src="GTCEu")
    rec("smelt_tin", "熔炼 · 锡锭", "furnace", 0, {"tin_ore": 1, "coal": 1}, {"tin_ingot": 1}, ticks=40, gate="", src="GTCEu")
    rec("smelt_tin_dust", "熔炼 · 锡粉→锡锭", "furnace", 0, {"tin_dust": 1, "coal": 1}, {"tin_ingot": 1}, ticks=30, gate="", src="GTCEu")
    rec("smelt_zinc", "熔炼 · 锌锭", "furnace", 0, {"zinc_ore": 1, "coal": 1}, {"zinc_ingot": 1}, ticks=40, gate="", src="GTCEu")
    rec("smelt_nickel", "熔炼 · 镍锭", "furnace", 0, {"nickel_ore": 1, "coal": 1}, {"nickel_ingot": 1}, ticks=50, gate="", src="GTCEu")
    rec("smelt_firebrick", "烧制 · 耐火黏土砖", "furnace", 0, {"clay": 2, "coal": 1}, {"firebrick": 2}, ticks=50, gate="", src="GTCEu")

    # Steam Macerator (ULV)
    rec("sm_iron", "蒸汽研磨 · 铁矿→2铁粉", "steam_macerator", 0, {"iron_ore": 1}, {"iron_dust": 2}, steam=120, ticks=80)
    rec("sm_copper", "蒸汽研磨 · 铜矿→2铜粉", "steam_macerator", 0, {"copper_ore": 1}, {"copper_dust": 2}, steam=120, ticks=80)
    rec("sm_tin", "蒸汽研磨 · 锡矿→2锡粉", "steam_macerator", 0, {"tin_ore": 1}, {"tin_dust": 2}, steam=120, ticks=80)
    rec("sm_zinc", "蒸汽研磨 · 闪锌矿→2锌粉+硫粉", "steam_macerator", 0, {"zinc_ore": 2}, {"zinc_dust": 2, "sulfur_dust": 1}, steam=120, ticks=80)
    rec("sm_coal", "蒸汽研磨 · 煤粉", "steam_macerator", 0, {"coal": 1}, {"coal_dust": 1}, steam=60, ticks=40)
    rec("sm_clay", "蒸汽研磨 · 黏土粉", "steam_macerator", 0, {"clay": 2}, {"clay_dust": 1}, steam=60, ticks=40)
    rec("sm_wood", "蒸汽研磨 · 木浆粉", "steam_macerator", 0, {"wood": 1}, {"wood_dust": 2}, steam=60, ticks=40)
    rec("sm_glass", "蒸汽研磨 · 石英砂→玻璃粉", "steam_macerator", 0, {"quartz_sand": 2}, {"glass_dust": 2}, steam=80, ticks=50)

    # Steam Alloy Smelter (ULV)
    rec("sa_bronze", "蒸汽合金 · 青铜锭 (3Cu+1Sn)", "steam_alloy_smelter", 0, {"copper_ingot": 3, "tin_ingot": 1}, {"bronze_ingot": 4}, steam=160, ticks=100)
    rec("sa_brass", "蒸汽合金 · 黄铜锭 (3Cu+1Zn)", "steam_alloy_smelter", 0, {"copper_ingot": 3, "zinc_ingot": 1}, {"brass_ingot": 4}, steam=160, ticks=100)
    rec("sa_red_alloy", "蒸汽合金 · 红色合金 (1Cu+4红石)", "steam_alloy_smelter", 0, {"copper_ingot": 1, "redstone": 4}, {"red_alloy_ingot": 1}, steam=180, ticks=80)
    rec("sa_invar", "蒸汽合金 · 殷钢锭 (2Fe+1Ni)", "steam_alloy_smelter", 0, {"iron_ingot": 2, "nickel_ingot": 1}, {"invar_ingot": 3}, steam=180, ticks=100)
    rec("sa_rubber", "蒸汽硫化 · 橡胶锭 (3生胶+1硫)", "steam_alloy_smelter", 0, {"raw_rubber_dust": 3, "sulfur_dust": 1}, {"rubber_bar": 1}, steam=140, ticks=80)
    rec("sa_glass_tube", "蒸汽塑形 · 玻璃管", "steam_alloy_smelter", 0, {"glass_dust": 1}, {"glass_tube": 1}, steam=100, ticks=60)

    # Steam Forge Hammer (ULV 3:2)
    rec("sfh_iron", "蒸汽锻压 · 铁板 (3:2)", "steam_forge_hammer", 0, {"iron_ingot": 3}, {"iron_plate": 2}, steam=100, ticks=50)
    rec("sfh_bronze", "蒸汽锻压 · 青铜板 (3:2)", "steam_forge_hammer", 0, {"bronze_ingot": 3}, {"bronze_plate": 2}, steam=100, ticks=50)
    rec("sfh_wrought", "蒸汽锻压 · 锻铁板 (3:2)", "steam_forge_hammer", 0, {"wrought_iron_ingot": 3}, {"wrought_iron_plate": 2}, steam=100, ticks=50)
    rec("sfh_steel", "蒸汽锻压 · 钢板 (3:2)", "steam_forge_hammer", 0, {"steel_ingot": 3}, {"steel_plate": 2}, steam=120, ticks=60)
    rec("sfh_copper", "蒸汽锻压 · 铜板 (3:2)", "steam_forge_hammer", 0, {"copper_ingot": 3}, {"copper_plate": 2}, steam=100, ticks=50)
    rec("sfh_tin", "蒸汽锻压 · 锡板 (3:2)", "steam_forge_hammer", 0, {"tin_ingot": 3}, {"tin_plate": 2}, steam=100, ticks=50)

    # Steam Extractor & Compressor
    rec("se_resin", "蒸汽提取 · 粘性树脂→3生橡胶粉", "steam_extractor", 0, {"sticky_resin": 1}, {"raw_rubber_dust": 3}, steam=80, ticks=60)
    rec("sc_bronze_parts", "蒸汽压制 · 青铜杆+齿轮+管道", "steam_compressor", 0, {"bronze_ingot": 4}, {"bronze_rod": 2, "bronze_gear": 1, "bronze_pipe": 1}, steam=120, ticks=60)
    rec("sc_iron_gear", "蒸汽压制 · 铁齿轮", "steam_compressor", 0, {"iron_ingot": 4}, {"iron_gear": 1}, steam=100, ticks=50)
    rec("sc_ulv_hull", "蒸汽组装 · ULV 机器方块", "steam_compressor", 0, {"wrought_iron_plate": 6, "bronze_plate": 2}, {"ulv_hull": 1}, steam=160, ticks=80)

    # Primitive Blast Furnace (ULV Steel)
    rec("pbf_wrought", "土高炉 · 铁锭→锻铁锭", "primitive_blast_furnace", 0, {"iron_ingot": 1, "coal": 1}, {"wrought_iron_ingot": 1}, ticks=80, gate="ulv_steel")
    rec("pbf_steel", "土高炉 · 铁锭炼钢 (2煤)", "primitive_blast_furnace", 0, {"iron_ingot": 1, "coal": 2}, {"steel_ingot": 1}, ticks=160, gate="ulv_steel")
    rec("pbf_steel_fast", "土高炉 · 锻铁高速炼钢 (1煤)", "primitive_blast_furnace", 0, {"wrought_iron_ingot": 1, "coal": 1}, {"steel_ingot": 1}, ticks=80, gate="ulv_steel")

    # LV Wiremill
    rec("wm_tin", "线材轧机 · 1x 锡导线 (1:2)", "wiremill", 1, {"tin_ingot": 1}, {"tin_wire": 2}, eut=7, ticks=50, circuit=1)
    rec("wm_copper", "线材轧机 · 1x 铜导线 (1:2)", "wiremill", 1, {"copper_ingot": 1}, {"copper_wire": 2}, eut=7, ticks=50, circuit=1)
    rec("wm_copper_fine", "线材轧机 · 细铜导线 (1:8)", "wiremill", 1, {"copper_ingot": 1}, {"copper_fine_wire": 8}, eut=7, ticks=80, circuit=3)
    rec("wm_red_alloy", "线材轧机 · 1x 红色合金导线 (1:2)", "wiremill", 1, {"red_alloy_ingot": 1}, {"red_alloy_wire": 2}, eut=7, ticks=50, circuit=1)
    rec("wm_gold", "线材轧机 · 1x 金导线 (1:2)", "wiremill", 1, {"gold_ingot": 1}, {"gold_wire": 2}, eut=7, ticks=60, circuit=1)
    rec("wm_cupronickel2", "线材轧机 · 2x 白铜导线", "wiremill", 1, {"cupronickel_ingot": 1}, {"cupronickel_wire2": 1}, eut=7, ticks=60, circuit=2)

    # LV Bender (1:1 Plates & 1:4 Foil)
    for mid, pname, ing, pl in [
        ("iron", "铁板", "iron_ingot", "iron_plate"),
        ("wrought", "锻铁板", "wrought_iron_ingot", "wrought_iron_plate"),
        ("steel", "钢板", "steel_ingot", "steel_plate"),
        ("copper", "铜板", "copper_ingot", "copper_plate"),
        ("tin", "锡板", "tin_ingot", "tin_plate"),
        ("bronze", "青铜板", "bronze_ingot", "bronze_plate"),
        ("brass", "黄铜板", "brass_ingot", "brass_plate"),
        ("invar", "殷钢板", "invar_ingot", "invar_plate"),
        ("battery", "电池合金板", "battery_alloy_ingot", "battery_alloy_plate"),
        ("rubber", "橡胶板", "rubber_bar", "rubber_plate"),
    ]:
        rec(f"bd_{mid}", f"卷板机 · {pname} (1:1)", "bender", 1, {ing: 1}, {pl: 1}, eut=24, ticks=40, circuit=1)
    rec("bd_copper_foil", "卷板机 · 铜箔 (1:4)", "bender", 1, {"copper_plate": 1}, {"copper_foil": 4}, eut=24, ticks=40, circuit=1)

    # LV Lathe (1:2 Rods & Rings & Bolts)
    for mid, rname, ing, rod in [
        ("iron", "铁杆", "iron_ingot", "iron_rod"),
        ("steel", "钢杆", "steel_ingot", "steel_rod"),
        ("bronze", "青铜杆", "bronze_ingot", "bronze_rod"),
        ("brass", "黄铜杆", "brass_ingot", "brass_rod"),
        ("tin", "锡杆", "tin_ingot", "tin_rod"),
    ]:
        rec(f"lt_{mid}", f"车床 · {rname} (1:2)", "lathe", 1, {ing: 1}, {rod: 2}, eut=16, ticks=40)
    rec("lt_rubber_ring", "车床 · 橡胶环 (1:4)", "lathe", 1, {"rubber_bar": 1}, {"rubber_ring": 4}, eut=16, ticks=40)
    rec("lt_steel_bolt", "车床 · 钢螺栓 (1:4)", "lathe", 1, {"steel_rod": 1}, {"steel_bolt": 4}, eut=12, ticks=40)

    # LV Polarizer
    rec("pol_iron", "磁化机 · 磁化铁杆", "polarizer", 1, {"iron_rod": 1}, {"mag_iron_rod": 1}, eut=16, ticks=50)

    # LV Alloy Smelter
    rec("as_bronze", "合金炉 · 青铜锭 (3Cu+1Sn)", "alloy_smelter", 1, {"copper_ingot": 3, "tin_ingot": 1}, {"bronze_ingot": 4}, eut=16, ticks=60)
    rec("as_brass", "合金炉 · 黄铜锭 (3Cu+1Zn)", "alloy_smelter", 1, {"copper_ingot": 3, "zinc_ingot": 1}, {"brass_ingot": 4}, eut=16, ticks=60)
    rec("as_red_alloy", "合金炉 · 红色合金 (1Cu+4红石)", "alloy_smelter", 1, {"copper_ingot": 1, "redstone": 4}, {"red_alloy_ingot": 1}, eut=16, ticks=50)
    rec("as_invar", "合金炉 · 殷钢锭 (2Fe+1Ni)", "alloy_smelter", 1, {"iron_ingot": 2, "nickel_ingot": 1}, {"invar_ingot": 3}, eut=16, ticks=60)
    rec("as_cupronickel", "合金炉 · 白铜锭 (1Cu+1Ni)", "alloy_smelter", 1, {"copper_ingot": 1, "nickel_ingot": 1}, {"cupronickel_ingot": 2}, eut=16, ticks=60)
    rec("as_battery", "合金炉 · 电池合金 (4Pb+1Sb)", "alloy_smelter", 1, {"lead_ingot": 4, "antimony_ingot": 1}, {"battery_alloy_ingot": 5}, eut=16, ticks=80)
    rec("as_soldering", "合金炉 · 焊锡锭 (6Sn+3Pb+1Sb)", "alloy_smelter", 1, {"tin_ingot": 6, "lead_ingot": 3, "antimony_ingot": 1}, {"soldering_alloy_ingot": 10}, eut=16, ticks=80)
    rec("as_rubber", "合金炉 · 硫化橡胶锭", "alloy_smelter", 1, {"raw_rubber_dust": 3, "sulfur_dust": 1}, {"rubber_bar": 1}, eut=8, ticks=50)
    rec("as_glass_tube", "合金炉 · 玻璃管", "alloy_smelter", 1, {"glass_dust": 1}, {"glass_tube": 1}, eut=16, ticks=50)
    rec("as_gold", "合金炉 · 金粉→金锭", "alloy_smelter", 1, {"gold_dust": 1}, {"gold_ingot": 1}, eut=8, ticks=40)
    rec("as_lead", "合金炉 · 铅粉→铅锭", "alloy_smelter", 1, {"lead_dust": 1}, {"lead_ingot": 1}, eut=8, ticks=40)
    rec("as_antimony", "合金炉 · 锑粉→锑锭", "alloy_smelter", 1, {"antimony_dust": 1}, {"antimony_ingot": 1}, eut=8, ticks=40)

    # LV Macerator (with chanced byproducts!)
    rec("mc_iron", "研磨机 · 铁矿→2铁粉 (14%镍粉)", "macerator", 1, {"iron_ore": 1}, {"iron_dust": 2}, eut=8, ticks=60, chance=[{"id": "nickel_dust", "count": 1, "bp": 1400}])
    rec("mc_copper", "研磨机 · 铜矿→2铜粉 (25%金粉)", "macerator", 1, {"copper_ore": 1}, {"copper_dust": 2}, eut=8, ticks=60, chance=[{"id": "gold_dust", "count": 1, "bp": 2500}])
    rec("mc_tin", "研磨机 · 锡矿→2锡粉 (14%铁粉)", "macerator", 1, {"tin_ore": 1}, {"tin_dust": 2}, eut=8, ticks=60, chance=[{"id": "iron_dust", "count": 1, "bp": 1400}])
    rec("mc_zinc", "研磨机 · 闪锌矿→2锌粉+硫粉+铅粉", "macerator", 1, {"zinc_ore": 2}, {"zinc_dust": 2, "sulfur_dust": 1, "lead_dust": 1}, eut=8, ticks=60)
    rec("mc_antimony", "研磨机 · 铜矿选锑→铜粉+锑粉", "macerator", 1, {"copper_ore": 3}, {"copper_dust": 3, "antimony_dust": 1}, eut=12, ticks=60)
    rec("mc_clay", "研磨机 · 黏土粉", "macerator", 1, {"clay": 2}, {"clay_dust": 1}, eut=4, ticks=30)
    rec("mc_coal", "研磨机 · 煤粉", "macerator", 1, {"coal": 1}, {"coal_dust": 1}, eut=4, ticks=30)
    rec("mc_glass", "研磨机 · 玻璃粉", "macerator", 1, {"quartz_sand": 2}, {"glass_dust": 2}, eut=8, ticks=40)

    # LV Extractor (144 mB/ingot)
    rec("ex_rubber", "提取机 · 橡胶锭→144mB 液态橡胶", "extractor", 1, {"rubber_bar": 1}, {"f_rubber": 144}, eut=30, ticks=40)
    rec("ex_soldering", "提取机 · 焊锡锭→144mB 熔融焊锡", "extractor", 1, {"soldering_alloy_ingot": 1}, {"f_soldering": 144}, eut=30, ticks=40)
    rec("ex_resin", "提取机 · 粘性树脂→3生橡胶粉", "extractor", 1, {"sticky_resin": 1}, {"raw_rubber_dust": 3}, eut=8, ticks=40)

    # LV Centrifuge
    rec("cf_resin", "离心机 · 粘性树脂→生胶+100mB 胶水", "centrifuge", 1, {"sticky_resin": 1}, {"raw_rubber_dust": 3, "f_glue": 100}, eut=5, ticks=60)
    rec("cf_air", "离心机 · 空气分离→氮气+氧气", "centrifuge", 1, {"f_air": 1000}, {"f_nitrogen": 780, "f_oxygen": 210}, eut=7, ticks=60)

    # LV Assembler (Cables + Full LV Components + Full LV Circuit Chain + EBF Coil!)
    rec("asm_tin_cable", "组装机 · 1x 锡线缆 (橡胶包胶)", "assembler", 1, {"tin_wire": 1, "f_rubber": 144}, {"tin_cable": 1}, eut=7, ticks=40, circuit=24)
    rec("asm_copper_cable", "组装机 · 1x 铜线缆 (橡胶包胶)", "assembler", 1, {"copper_wire": 1, "f_rubber": 144}, {"copper_cable": 1}, eut=7, ticks=40, circuit=24)
    rec("asm_red_cable", "组装机 · 1x 红色合金线缆", "assembler", 1, {"red_alloy_wire": 1, "f_rubber": 144}, {"red_alloy_cable": 1}, eut=7, ticks=40, circuit=24)
    rec("asm_lv_casing", "组装机 · LV 机器外壳 (8钢板)", "assembler", 1, {"steel_plate": 8}, {"lv_casing": 1}, eut=16, ticks=50, circuit=8)
    rec("asm_lv_hull", "组装机 · LV 机器方块", "assembler", 1, {"lv_casing": 1, "tin_cable": 2, "wrought_iron_plate": 2}, {"lv_hull": 1}, eut=16, ticks=50)
    rec("asm_lv_motor", "组装机 · LV 电动机", "assembler", 1, {"tin_cable": 2, "copper_wire": 4, "iron_rod": 2, "mag_iron_rod": 1}, {"lv_motor": 1}, eut=30, ticks=60)
    rec("asm_small_steel_gear", "组装机 · 小型钢齿轮", "assembler", 1, {"steel_plate": 1, "steel_rod": 1}, {"small_steel_gear": 1}, eut=16, ticks=40, circuit=1)
    rec("asm_lv_piston", "组装机 · LV 电动活塞", "assembler", 1, {"steel_plate": 3, "steel_rod": 2, "small_steel_gear": 1, "lv_motor": 1, "tin_cable": 2}, {"lv_piston": 1}, eut=30, ticks=60)
    rec("asm_tin_rotor", "组装机 · 锡转子", "assembler", 1, {"tin_plate": 4, "tin_rod": 1, "f_soldering": 32}, {"tin_rotor": 1}, eut=24, ticks=50)
    rec("asm_lv_pump", "组装机 · LV 电动泵", "assembler", 1, {"bronze_pipe": 1, "tin_rotor": 1, "rubber_ring": 2, "lv_motor": 1, "tin_cable": 1}, {"lv_pump": 1}, eut=30, ticks=60)
    rec("asm_lv_conveyor", "组装机 · LV 传送带模块", "assembler", 1, {"lv_motor": 2, "tin_cable": 1, "f_rubber": 864}, {"lv_conveyor": 1}, eut=30, ticks=60)
    rec("asm_coated_board", "组装机 · 涂胶电路基板", "assembler", 1, {"wood": 1, "sticky_resin": 2}, {"coated_board": 3}, eut=7, ticks=40)
    rec("asm_resin_board", "组装机 · 树脂印刷电路板", "assembler", 1, {"coated_board": 1, "copper_foil": 4, "f_glue": 100}, {"resin_board": 1}, eut=7, ticks=60)
    rec("asm_resistor", "组装机 · 电阻器", "assembler", 1, {"coal_dust": 1, "copper_fine_wire": 4, "f_glue": 100}, {"resistor": 4}, eut=7, ticks=60)
    rec("asm_vacuum_tube", "组装机 · 真空管", "assembler", 1, {"glass_tube": 1, "steel_bolt": 1, "copper_wire": 2, "red_alloy_wire": 1}, {"vacuum_tube": 2}, eut=7, ticks=80)
    rec("asm_lv_circuit", "组装机 · LV 基础电子电路", "assembler", 1, {"resin_board": 1, "resistor": 2, "vacuum_tube": 2, "red_alloy_wire": 2, "f_soldering": 72}, {"lv_circuit": 2}, eut=16, ticks=100)
    rec("asm_lv_robot_arm", "组装机 · LV 机械臂", "assembler", 1, {"tin_cable": 3, "steel_rod": 2, "lv_motor": 2, "lv_piston": 1, "lv_circuit": 1}, {"lv_robot_arm": 1}, eut=30, ticks=60)
    rec("asm_lv_emitter", "组装机 · LV 发射器", "assembler", 1, {"brass_rod": 4, "tin_cable": 2, "lv_circuit": 2, "quartz_sand": 1}, {"lv_emitter": 1}, eut=30, ticks=60)
    rec("asm_lv_sensor", "组装机 · LV 传感器", "assembler", 1, {"steel_plate": 4, "brass_rod": 1, "lv_circuit": 1, "quartz_sand": 1}, {"lv_sensor": 1}, eut=30, ticks=60)
    rec("asm_cupronickel_coil", "组装机 · 白铜线圈方块 (1800K · 真实GTL10配方)", "assembler", 1, {"cupronickel_wire2": 8, "bronze_foil": 8, "f_tin_alloy": 144}, {"cupronickel_coil": 1}, eut=30, ticks=100, gate="lv_ebf", src="GTL10 LV")

    # LV Chemical Reactor (Authentic GTCEu AcidRecipes!)
    rec("cr_rubber", "反应釜 · 液态橡胶 (9生胶+1硫→1296mB)", "chemical_reactor", 1, {"raw_rubber_dust": 9, "sulfur_dust": 1}, {"f_rubber": 1296}, eut=16, ticks=100, gate="lv_chem")
    rec("cr_so2", "反应釜 · 硫+氧→二氧化硫", "chemical_reactor", 1, {"sulfur_dust": 1, "f_oxygen": 2000}, {"f_so2": 1000}, eut=7, ticks=60, circuit=2, gate="lv_chem", src="GTCEu AcidRecipes")
    rec("cr_so3", "反应釜 · 二氧化硫+氧→三氧化硫", "chemical_reactor", 1, {"f_so2": 1000, "f_oxygen": 1000}, {"f_so3": 1000}, eut=7, ticks=80, gate="lv_chem", src="GTCEu AcidRecipes")
    rec("cr_h2so4", "反应釜 · 三氧化硫+水→硫酸", "chemical_reactor", 1, {"f_so3": 1000, "f_water": 1000}, {"f_sulfuric_acid": 1000}, eut=7, ticks=80, gate="lv_chem", src="GTCEu AcidRecipes")
    rec("cr_brine", "反应釜 · 岩盐+水→盐水", "chemical_reactor", 1, {"salt_ore": 1, "f_water": 1000}, {"f_brine": 1000}, eut=7, ticks=40, gate="lv_chem")

    # LV Electrolyzer
    rec("el_water", "电解机 · 电解水→氢+氧", "electrolyzer", 1, {"f_water": 1000}, {"f_hydrogen": 2000, "f_oxygen": 1000}, eut=30, ticks=80, gate="lv_chem")
    rec("el_brine", "电解机 · 电解盐水→氯+氢+氢氧化钠", "electrolyzer", 1, {"f_brine": 1000}, {"f_chlorine": 1000, "f_hydrogen": 1000, "naoh_dust": 3}, eut=30, ticks=80, gate="lv_chem")
    rec("el_clay", "电解机 · 电解黏土→硅粉+铝粉+水", "electrolyzer", 1, {"clay_dust": 13}, {"silicon_dust": 2, "aluminium_dust": 2, "f_water": 6000}, eut=30, ticks=100, gate="lv_chem")

    # EBF 1800K Multiblock
    rec("ebf_steel", "电力高炉 (1000K) · 铁+氧→钢锭", "electric_blast_furnace", 1, {"iron_ingot": 1, "f_oxygen": 200}, {"steel_ingot": 1}, eut=120, ticks=80, blast=1000, gate="lv_ebf")
    rec("ebf_aluminium", "电力高炉 (1700K) · 铝粉→铝锭", "electric_blast_furnace", 1, {"aluminium_dust": 1}, {"aluminium_ingot": 1}, eut=120, ticks=120, blast=1700, gate="lv_ebf")
    rec("ebf_cupronickel", "电力高炉 (1500K) · 白铜快速冶炼", "electric_blast_furnace", 1, {"copper_dust": 1, "nickel_dust": 1}, {"cupronickel_ingot": 2}, eut=120, ticks=80, blast=1500, gate="lv_ebf")

    # =========================================================================
    # Buildable Grid Buildings (Logistics, Power, Extractors, ULV & LV Machines)
    # =========================================================================
    bronze_casing = "assets/gtceu/textures/block/casings/steam/bronze/side.png"
    ulv_casing = "assets/gtceu/textures/block/casings/voltage/ulv/side.png"
    lv_casing_tex = "assets/gtceu/textures/block/casings/voltage/lv/side.png"
    brick_casing = "assets/gtceu/textures/block/casings/solid/machine_casing_heatproof.png"

    # (id, name, group, kind, recipeType, maxTier, defaultRecipe, gate, cost, desc, tex_spec)
    building_defs = [
        # Logistics & Hub
        ("hub", "中央仓库接口", "logistics", "hub", "", 0, "", "", {"iron_ingot": 4, "wood": 4}, "接收连线送入的物品/流体并写入公共仓库。", ("mc", "assets/minecraft/textures/block/barrel_top.png")),
        ("belt", "物品传送带", "logistics", "belt", "", 0, "", "", {"iron_plate": 1}, "物品物流连接参考件。", ("proc", "belt", "#d8b040")),
        ("pipe", "流体管道", "logistics", "pipe", "", 0, "", "", {"bronze_pipe": 1}, "流体物流连接参考件。", ("proc", "pipe", "#dd8822")),

        # Extractors & Power
        ("miner", "基础采掘机", "extract", "extractor_deposit", "", 0, "", "", {"iron_ingot": 6, "wood": 4}, "矿脉采掘设备。", ("mach", ulv_casing, "assets/gtceu/textures/block/machines/miner/overlay_front.png", None, (120, 210, 120))),
        ("water_pump", "河岸取水泵", "extract", "water_pump", "", 0, "", "", {"bronze_plate": 4, "bronze_pipe": 2}, "自动抽取水源产生 500 mB/s 水（可直供锅炉或流体线）。", ("mach", bronze_casing, "assets/gtceu/textures/block/machines/pump/overlay_front.png", None, (60, 165, 255))),
        ("air_collector", "空气收集器", "extract", "air_collector", "", 0, "", "lv_electric", {"steel_plate": 4, "bronze_pipe": 2}, "自动收集地表空气 500 mB/s（供离心机分离氧气与氮气）。", ("mach", lv_casing_tex, "assets/gtceu/textures/block/machines/gas_collector/overlay_front.png", None, (160, 225, 255))),
        ("coal_boiler", "青铜燃煤锅炉", "power", "boiler", "", 0, "", "steam", {"bronze_plate": 6, "firebrick": 4}, "消耗煤炭 + 水持续产出 240 mB/s 蒸汽并输出至蒸汽线。", ("mach", bronze_casing, "assets/gtceu/textures/block/machines/boiler/coal/overlay_front.png", None, (255, 130, 50))),
        ("lv_steam_turbine", "LV 蒸汽涡轮机", "power", "generator", "", 1, "", "lv_electric", {"ulv_hull": 1, "bronze_gear": 2, "copper_wire": 4}, "消耗 64 mB/s 蒸汽产生 32 EU/t (640 EU/s) LV 电力。", ("mach", lv_casing_tex, "assets/gtceu/textures/block/machines/steam_turbine/overlay_front.png", None, (255, 225, 70)), {"eu_per_tick": 32, "tier": 1, "fuel_steam": 64}),

        # Starter Smelter (vanilla Minecraft lit furnace icon!)
        ("stone_furnace", "基础熔炉", "ulv", "machine", "furnace", 0, "smelt_iron", "", {"wood": 4, "iron_ingot": 2}, "烧制基础金属锭与耐火黏土砖，支持多配方切换。", ("mc", "assets/minecraft/textures/block/furnace_front_on.png")),

        # ULV Steam Multi-Recipe Machines (6)
        ("gt_steam_macerator", "蒸汽研磨机 (ULV)", "ulv", "machine", "steam_macerator", 0, "sm_iron", "steam", {"bronze_plate": 6, "bronze_pipe": 2}, "ULV 多配方蒸汽研磨机 · 2× 矿石粉碎与各类粉体。", ("mach", bronze_casing, "assets/gtceu/textures/block/machines/macerator/overlay_front.png", None, (235, 165, 75))),
        ("gt_steam_alloy_smelter", "蒸汽合金炉 (ULV)", "ulv", "machine", "steam_alloy_smelter", 0, "sa_bronze", "steam", {"bronze_plate": 6, "firebrick": 4}, "ULV 多配方蒸汽合金炉 · 青铜/黄铜/红色合金/硫化橡胶/玻璃管。", ("mach", bronze_casing, "assets/gtceu/textures/block/machines/alloy_smelter/overlay_front.png", None, (235, 165, 75))),
        ("gt_steam_forge_hammer", "蒸汽锻造锤 (ULV)", "ulv", "machine", "steam_forge_hammer", 0, "sfh_iron", "steam", {"bronze_plate": 6, "iron_ingot": 6}, "ULV 蒸汽锻造锤 · 以 3:2 比例锻压金属板。", ("mach", bronze_casing, "assets/gtceu/textures/block/machines/forge_hammer/overlay_front.png", None, (235, 165, 75))),
        ("gt_steam_extractor", "蒸汽提取机 (ULV)", "ulv", "machine", "steam_extractor", 0, "se_resin", "steam", {"bronze_plate": 6, "bronze_pipe": 2}, "ULV 蒸汽提取机 · 提取粘性树脂制备生橡胶粉。", ("mach", bronze_casing, "assets/gtceu/textures/block/machines/extractor/overlay_front.png", None, (235, 165, 75))),
        ("gt_steam_compressor", "蒸汽压缩机 (ULV)", "ulv", "machine", "steam_compressor", 0, "sc_bronze_parts", "steam", {"bronze_plate": 6, "bronze_pipe": 2}, "ULV 蒸汽压缩机 · 压制青铜零件、铁齿轮与 ULV 机器方块。", ("mach", bronze_casing, "assets/gtceu/textures/block/machines/compressor/overlay_front.png", None, (235, 165, 75))),
        ("gt_primitive_blast", "土高炉 (ULV)", "ulv", "machine", "primitive_blast_furnace", 0, "pbf_wrought", "ulv_steel", {"firebrick": 16, "bronze_plate": 4}, "ULV 土高炉 · 无电冶炼锻铁与首批钢锭。", ("mach", brick_casing, "assets/gtceu/textures/block/machines/electric_blast_furnace/overlay_front.png", None, (220, 95, 65))),

        # LV Electric Multi-Recipe Machines (11)
        ("gt_lv_wiremill", "LV 线材轧机", "lv", "machine", "wiremill", 1, "wm_tin", "lv_electric", {"ulv_hull": 1, "steel_plate": 4, "copper_ingot": 4}, "LV 多配方线材轧机 · 1:2 导线与 1:8 细导线。", ("mach", lv_casing_tex, "assets/gtceu/textures/block/machines/wiremill/overlay_front.png", None, (95, 185, 255))),
        ("gt_lv_bender", "LV 卷板机", "lv", "machine", "bender", 1, "bd_steel", "lv_electric", {"ulv_hull": 1, "steel_plate": 6, "iron_gear": 2}, "LV 多配方卷板机 · 1:1 压板与 1:4 金属箔。", ("mach", lv_casing_tex, "assets/gtceu/textures/block/machines/bender/overlay_front.png", None, (95, 185, 255))),
        ("gt_lv_lathe", "LV 车床", "lv", "machine", "lathe", 1, "lt_iron", "lv_electric", {"ulv_hull": 1, "steel_plate": 4, "bronze_gear": 2}, "LV 多配方车床 · 1:2 金属杆、橡胶环与钢螺栓。", ("mach", lv_casing_tex, "assets/gtceu/textures/block/machines/lathe/overlay_front.png", None, (95, 185, 255))),
        ("gt_lv_polarizer", "LV 磁化机", "lv", "machine", "polarizer", 1, "pol_iron", "lv_electric", {"ulv_hull": 1, "copper_wire": 4, "iron_rod": 2}, "LV 磁化机 · 磁化铁杆用于制造 LV 电动机。", ("mach", lv_casing_tex, "assets/gtceu/textures/block/machines/polarizer/overlay_front.png", None, (95, 185, 255))),
        ("gt_lv_alloy_smelter", "LV 合金炉", "lv", "machine", "alloy_smelter", 1, "as_cupronickel", "lv_electric", {"ulv_hull": 1, "copper_wire": 4, "firebrick": 4}, "LV 多配方合金炉 · 12 种合金、焊锡、白铜与硫化橡胶。", ("mach", lv_casing_tex, "assets/gtceu/textures/block/machines/alloy_smelter/overlay_front.png", None, (95, 185, 255))),
        ("gt_lv_macerator", "LV 研磨机", "lv", "machine", "macerator", 1, "mc_iron", "lv_electric", {"ulv_hull": 1, "steel_plate": 4, "iron_gear": 2}, "LV 多配方研磨机 · 2× 粉碎并带真实概率副产物。", ("mach", lv_casing_tex, "assets/gtceu/textures/block/machines/macerator/overlay_front.png", None, (95, 185, 255))),
        ("gt_lv_extractor", "LV 提取机", "lv", "machine", "extractor", 1, "ex_rubber", "lv_electric", {"ulv_hull": 1, "bronze_pipe": 2, "steel_plate": 4}, "LV 多配方提取机 · 144mB 液态橡胶与熔融焊锡。", ("mach", lv_casing_tex, "assets/gtceu/textures/block/machines/extractor/overlay_front.png", None, (95, 185, 255))),
        ("gt_lv_centrifuge", "LV 离心机", "lv", "machine", "centrifuge", 1, "cf_resin", "lv_electric", {"ulv_hull": 1, "steel_plate": 4, "tin_cable": 2}, "LV 多配方离心机 · 粘性树脂产胶水、空气分离制氧。", ("mach", lv_casing_tex, "assets/gtceu/textures/block/machines/centrifuge/overlay_front.png", None, (95, 185, 255))),
        ("gt_lv_assembler", "LV 组装机", "lv", "machine", "assembler", 1, "asm_tin_cable", "lv_electric", {"ulv_hull": 1, "steel_plate": 4, "tin_wire": 4, "copper_wire": 4}, "LV 多配方组装机 · 包胶线缆、LV 部件、完整 LV 电路链与白铜线圈。", ("mach", lv_casing_tex, "assets/gtceu/textures/block/machines/assembler/overlay_front.png", None, (95, 185, 255))),
        ("gt_lv_chemical_reactor", "LV 化学反应釜", "lv", "machine", "chemical_reactor", 1, "cr_so2", "lv_chem", {"lv_hull": 1, "lv_motor": 1, "bronze_pipe": 2, "glass_tube": 2}, "LV 多配方反应釜 · 真实 GTCEu 硫酸化工链（SO₂→SO₃→H₂SO₄）与液态橡胶。", ("mach", lv_casing_tex, "assets/gtceu/textures/block/machines/chemical_reactor/overlay_front.png", None, (95, 185, 255))),
        ("gt_lv_electrolyzer", "LV 电解机", "lv", "machine", "electrolyzer", 1, "el_water", "lv_chem", {"lv_hull": 1, "gold_wire": 4, "glass_tube": 2, "lv_circuit": 2}, "LV 多配方电解机 · 电解水/盐水/黏土（制氢氧氯与铝粉）。", ("mach", lv_casing_tex, "assets/gtceu/textures/block/machines/electrolyzer/overlay_front.png", None, (95, 185, 255))),

        # LV -> UV Upgradable Coil Multiblock EBF
        ("gt_lv_ebf", "电力高炉 (EBF · 可升级线圈)", "multiblock", "machine", "electric_blast_furnace", 8, "ebf_steel", "lv_ebf", {"lv_hull": 1, "lv_circuit": 2, "invar_plate": 8, "tin_cable": 4}, "GT 标志性多方块 · 在面板装配 9 格结构并可逐级升级线圈 (1800K白铜 → 10800K三钛)！", ("mach", brick_casing, "assets/gtceu/textures/block/machines/electric_blast_furnace/overlay_front.png", None, (255, 110, 60))),
    ]

    # Merge ALL 16 Authentic GTL10 Chapters (Stage 0 ULV -> Stage 14 MAX -> Stage 15 MAX+16)!
    s01 = get_stage0_stage1_data(mcol)
    s2 = get_stage2_mv_data(mcol)
    s3 = get_stage3_hv_data(mcol)
    s4 = get_stage4_ev_data(mcol)
    s5 = get_stage5_iv_data(mcol)
    s6 = get_stage6_luv_data(mcol)
    s7 = get_stage7_zpm_data(mcol)
    s8 = get_stage8_uv_data(mcol)
    s9 = get_stage9_uhv_data(mcol)
    s10 = get_stage10_uev_data(mcol)
    s11 = get_stage11_uiv_data(mcol)
    s12 = get_stage12_uxv_data(mcol)
    s13 = get_stage13_opv_data(mcol)
    s14 = get_stage14_max_data(mcol)
    ex1 = get_extra1_exploration_data(mcol)
    ex2 = get_extra2_distort_torn_data(mcol)
    ex3 = get_extra3_power_data(mcol)
    ex4 = get_extra4_ae2_disksavior_data(mcol)
    ex5 = get_extra5_add_supb_data(mcol)
    sm1 = get_supermax1_abyss_data(mcol)
    sm2 = get_supermax2_imaginary_data(mcol)
    sm3 = get_supermax3_quantum_data(mcol)
    sm4 = get_supermax4_finality_data(mcol)
    ex6 = get_extra6_shanhai_data(mcol)
    ext = get_mv_to_max16_data(mcol)
    for mod in (s01, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, ex1, ex2, ex3, ex4, ex5, sm1, sm2, sm3, sm4, ex6, ext):
        item_defs.extend(mod["items"])
        recipes.extend(mod["recipes"])
        building_defs.extend(mod["buildings"])

    # Merge full 30-electric-tier standard 8-piece components (240 total) + ALL 1,446 materials + ALL 1,104 fluids!
    existing_iids = {x[0] for x in item_defs}
    existing_sids = {x[4] for x in item_defs}
    existing_rids = {r["id"] for r in recipes}
    tcomp = get_tier_components_data(existing_iids)
    item_defs.extend(tcomp["items"])
    recipes.extend(tcomp["recipes"])
    existing_sids.update(x[4] for x in tcomp["items"])
    existing_rids.update(r["id"] for r in tcomp["recipes"])
    full_mf = get_full_materials_fluids_data(existing_iids, existing_sids, existing_rids)
    item_defs.extend(full_mf["items"])
    recipes.extend(full_mf["recipes"])

    # Enrich ALL 159 machineTypes with authentic data-driven GT recipes (extractor, extruder, mixer,
    # ABS, centrifuge, electrolyzer, vacuum_freezer, ore_processor, CoAL, CAL, fusion, petrochem, megastructures!)
    recipes.extend(get_complete_machine_recipes(item_defs, building_defs, recipes))
    assign_authentic_programmed_circuits(recipes)

    merged_chapters = (
        [ch for ch in s01["chapters"] if ch["id"] != "ch2_mv"]
        + [ch for ch in s2["chapters"] if ch["id"] != "ch3_hv"]
        + [ch for ch in s3["chapters"] if ch["id"] != "ch4_ev"]
        + [ch for ch in s4["chapters"] if ch["id"] != "ch5_iv"]
        + [ch for ch in s5["chapters"] if ch["id"] != "ch6_luv"]
        + [ch for ch in s6["chapters"] if ch["id"] != "ch7_zpm"]
        + [ch for ch in s7["chapters"] if ch["id"] != "ch8_uv"]
        + [ch for ch in s8["chapters"] if ch["id"] != "ch9_uhv"]
        + [ch for ch in s9["chapters"] if ch["id"] != "ch10_uev"]
        + [ch for ch in s10["chapters"] if ch["id"] != "ch11_uiv"]
        + [ch for ch in s11["chapters"] if ch["id"] != "ch12_uxv"]
        + [ch for ch in s12["chapters"] if ch["id"] != "ch13_opv"]
        + [ch for ch in s13["chapters"] if ch["id"] != "ch14_max"]
        + [ch for ch in s14["chapters"] if ch["id"] != "ch15_maxp16"]
        + [sm1["chapter"], sm2["chapter"], sm3["chapter"], sm4["chapter"]]
        + ex1["chapters"]
        + ex2["chapters"]
        + ex3["chapters"]
        + ex4["chapters"]
        + [ex5["chapter"], ex6["chapter"]]
    )
    # Re-index chapters sequentially (0..N-1)
    for idx_ch, ch_obj in enumerate(merged_chapters):
        ch_obj["index"] = idx_ch

    # Branching DSP-Style Tech Tree (ULV Tier 0 -> MAX+16 Tier 30!)
    techs = [
        {
            "id": "steam", "name": "蒸汽动力与青铜机器", "tierLabel": "ULV", "tier": 0, "era": "ULV · 蒸汽时代",
            "col": 1, "row": 1, "icon": "res://assets/icons/machines/coal_boiler.png",
            "requires": [], "cost": {"bronze_ingot": 8, "iron_ingot": 8},
            "desc": "解锁燃煤锅炉与全套 ULV 青铜蒸汽机器（研磨/合金/锻压/提取/压缩），迈出机械化第一步。",
        },
        {
            "id": "ulv_rubber", "name": "橡胶硫化与红色合金", "tierLabel": "ULV", "tier": 0, "era": "ULV · 绝缘与导电",
            "col": 2, "row": 0, "icon": "res://assets/icons/items/rubber_bar.png",
            "requires": ["steam"], "cost": {"raw_rubber_dust": 6, "sulfur_dust": 2, "redstone": 8},
            "desc": "掌握粘性树脂提胶、硫磺硫化橡胶与红石合金冶炼工艺，为 LV 线缆绝缘与电路打底。",
        },
        {
            "id": "ulv_steel", "name": "土高炉冶钢工程", "tierLabel": "ULV", "tier": 0, "era": "ULV · 冶钢时代",
            "col": 2, "row": 2, "icon": "res://assets/icons/machines/gt_primitive_blast.png",
            "requires": ["steam"], "cost": {"firebrick": 12, "bronze_plate": 6, "coal": 16},
            "desc": "解锁耐火砖土高炉，无电冶炼锻铁与首批钢锭，开启工业结构件时代。",
        },
        {
            "id": "lv_electric", "name": "LV 低压电气工程 (32 EU/t)", "tierLabel": "LV", "tier": 1, "era": "LV · 低压电气时代",
            "col": 3, "row": 1, "icon": "res://assets/icons/machines/lv_steam_turbine.png",
            "requires": ["ulv_rubber", "ulv_steel"], "cost": {"steel_ingot": 8, "red_alloy_ingot": 4, "rubber_bar": 4, "ulv_hull": 1},
            "desc": "解锁 LV 蒸汽涡轮机、空气收集器与 9 台 LV 单方块机器（线材轧机/卷板机/车床/磁化/组装等）。",
        },
        {
            "id": "lv_electronics", "name": "LV 电子电路与精密组件", "tierLabel": "LV", "tier": 1, "era": "LV · 电子工业",
            "col": 4, "row": 0, "icon": "res://assets/icons/items/lv_circuit.png",
            "requires": ["lv_electric"], "cost": {"tin_cable": 4, "copper_foil": 4, "glass_tube": 2, "rubber_bar": 4},
            "desc": "整合包胶线缆、铜箔电路基板、电阻器与真空管工艺，贯通 LV 基础电子电路自动化量产。",
        },
        {
            "id": "lv_chem", "name": "LV 硫酸化工与电解", "tierLabel": "LV", "tier": 1, "era": "LV · 基础化工",
            "col": 4, "row": 1, "icon": "res://assets/icons/machines/gt_lv_chemical_reactor.png",
            "requires": ["lv_electric"], "cost": {"lv_hull": 1, "lv_circuit": 2, "glass_tube": 4},
            "desc": "解锁 LV 化学反应釜与电解机，打通真实 GTCEu 硫酸三段化工链与电解黏土制铝粉。",
        },
        {
            "id": "lv_metallurgy", "name": "白铜与高温合金冶金", "tierLabel": "LV", "tier": 1, "era": "LV · 合金冶金",
            "col": 4, "row": 2, "icon": "res://assets/icons/items/cupronickel_ingot.png",
            "requires": ["lv_electric"], "cost": {"cupronickel_ingot": 6, "invar_ingot": 6, "soldering_alloy_ingot": 4},
            "desc": "掌握白铜、殷钢与焊锡的高温合金配比，为 1800K 白铜线圈与耐热高炉外壳做好准备。",
        },
        {
            "id": "lv_ebf", "name": "电力高炉与白铜线圈 (1800K)", "tierLabel": "LV", "tier": 1, "era": "LV → MV · 工业高炉",
            "col": 5, "row": 1, "icon": "res://assets/icons/machines/gt_lv_ebf.png",
            "requires": ["lv_electronics", "lv_chem", "lv_metallurgy"], "cost": {"lv_circuit": 4, "lv_motor": 2, "cupronickel_ingot": 8, "invar_ingot": 8},
            "desc": "解锁白铜线圈 (1800K) 与多方块电力高炉 (EBF)，熔炼首批 1700K 铝锭迈向 MV 时代！",
        },
    ]
    techs.extend(ext["techs"])

    milestones = [
        {"id": "m1", "tier": "ULV", "title": "青铜与蒸汽管网", "target": "bronze_ingot", "count": 8, "desc": "冶炼青铜并建造燃煤锅炉与蒸汽机器。"},
        {"id": "m2", "tier": "ULV", "title": "红色合金与硫化橡胶", "target": "rubber_bar", "count": 4, "desc": "蒸汽提取粘性树脂，在蒸汽合金炉合成红色合金与橡胶锭。"},
        {"id": "m3", "tier": "ULV", "title": "土高炉炼钢与 ULV 方块", "target": "steel_ingot", "count": 8, "desc": "用土高炉产出钢锭并压制 ULV 机器方块。"},
        {"id": "m4", "tier": "LV", "title": "LV 线材轧制与橡胶包胶", "target": "tin_cable", "count": 4, "desc": "用 LV 线材轧机 + 提取机(144mB橡胶) + 组装机制造 1x 锡线缆。"},
        {"id": "m5", "tier": "LV", "title": "LV 机器方块与电动机", "target": "lv_motor", "count": 2, "desc": "磁化铁杆并组装 LV 机器方块与 LV 电动机。"},
        {"id": "m6", "tier": "LV", "title": "LV 基础电子电路", "target": "lv_circuit", "count": 2, "desc": "涂胶基板→树脂电路板 + 电阻器 + 真空管 + 焊锡 → LV 基础电子电路。"},
        {"id": "m7", "tier": "LV", "title": "GTCEu 硫酸化工链", "target": "f_sulfuric_acid", "count": 1000, "desc": "单反应釜完成 SO₂ → SO₃ → 1000mB 硫酸。"},
        {"id": "m8", "tier": "LV→MV", "title": "1800K 电力高炉炼铝", "target": "aluminium_ingot", "count": 2, "desc": "装配 9 格白铜线圈电力高炉，熔炼 1700K 铝锭！"},
    ]
    milestones.extend(ext["milestones"])

    # Export PNG icons directly from LGPL-3.0 gtceu-1.20.1-1.4.4.jar + local vanilla MC client jar
    exported_items = 0
    exported_machines = 0
    exported_ui = 0
    mc_zip = zipfile.ZipFile(MC_JAR) if os.path.exists(MC_JAR) else None
    mc_set = set(mc_zip.namelist()) if mc_zip else set()
    try:
        with zipfile.ZipFile(GTCEU_JAR) as z:
            zset = set(z.namelist())

            # Export 25 crisp runtime-tintable grayscale template icons (zero PNG bloat for 5,000+ items!)
            tpl_specs = {
                "tpl_ingot": ("gt_raw", "assets/gtceu/textures/item/material_sets/metallic/ingot.png"),
                "tpl_dust": ("gt_raw", "assets/gtceu/textures/item/material_sets/dull/dust.png"),
                "tpl_plate": ("gt_raw", "assets/gtceu/textures/item/material_sets/metallic/plate.png"),
                "tpl_rod": ("gt_raw", "assets/gtceu/textures/item/material_sets/metallic/stick.png"),
                "tpl_gear": ("gt_raw", "assets/gtceu/textures/item/material_sets/metallic/gear.png"),
                "tpl_foil": ("gt_raw", "assets/gtceu/textures/item/material_sets/metallic/foil.png"),
                "tpl_raw_ore": ("gt_raw", "assets/gtceu/textures/item/material_sets/dull/raw_ore.png"),
                "tpl_gem": ("gt_raw", "assets/gtceu/textures/item/material_sets/gem_vertical/gem.png"),
                "tpl_wire": ("proc_white", "wire"),
                "tpl_fluid": ("proc_white", "fluid"),
                "tpl_gas": ("proc_white", "gas"),
                "tpl_plasma": ("proc_white", "plasma"),
                "tpl_motor": ("gt_gray", "assets/gtceu/textures/item/lv_electric_motor.png"),
                "tpl_piston": ("gt_gray", "assets/gtceu/textures/item/lv_electric_piston.png"),
                "tpl_pump": ("gt_gray", "assets/gtceu/textures/item/lv_electric_pump.png"),
                "tpl_conveyor": ("gt_gray", "assets/gtceu/textures/item/lv_conveyor_module.png"),
                "tpl_robot_arm": ("gt_gray", "assets/gtceu/textures/item/lv_robot_arm.png"),
                "tpl_emitter": ("gt_gray", "assets/gtceu/textures/item/lv_emitter.png"),
                "tpl_sensor": ("gt_gray", "assets/gtceu/textures/item/lv_sensor.png"),
                "tpl_field_gen": ("gt_gray", "assets/gtceu/textures/item/lv_field_generator.png"),
                "tpl_circuit": ("gt_gray", "assets/gtceu/textures/item/wetware_processor.png"),
                "tpl_wafer": ("gt_gray", "assets/gtceu/textures/item/silicon_wafer.png"),
                "tpl_data_orb": ("gt_gray", "assets/gtceu/textures/item/data_orb.png"),
                "tpl_star": ("gt_gray", "assets/gtceu/textures/item/quantum_star.png"),
                "tpl_casing": ("gt_gray", "assets/gtceu/textures/block/casings/voltage/max/side.png"),
            }
            exported_tpls = 0
            for tname, (tkind, tpath) in tpl_specs.items():
                if tkind == "gt_raw":
                    raw = load_png(z, zset, tpath)
                    im = raw.resize((64, 64), Image.Resampling.NEAREST) if raw else make_procedural_icon("solid", (235, 235, 235), (165, 165, 165))
                elif tkind == "gt_gray":
                    raw = load_png(z, zset, tpath)
                    im = to_bright_grayscale(raw).resize((64, 64), Image.Resampling.NEAREST) if raw else make_procedural_icon("solid", (235, 235, 235), (165, 165, 165))
                else:
                    im = make_procedural_icon(tpath, (242, 244, 248), (175, 180, 190))
                im.save(os.path.join(TPL_ICONS_OUT, f"{tname}.png"))
                exported_tpls += 1

            items_json = []
            seen_item_ids = set()
            for iid, iname, icat, is_fluid, src_id, spec in item_defs:
                if iid in seen_item_ids:
                    continue
                seen_item_ids.add(iid)
                tint_hex = ""
                if spec[0] == "tpl":
                    icon_file = f"res://assets/icons/templates/{spec[1]}.png"
                    tint_hex = spec[2]
                else:
                    icon_file = f"res://assets/icons/items/{iid}.png"
                    out_path = os.path.join(ITEM_ICONS_OUT, f"{iid}.png")
                    im = None
                    if spec[0] == "mc" and mc_zip is not None:
                        raw = load_png(mc_zip, mc_set, spec[1])
                        if raw:
                            im = raw.resize((64, 64), Image.Resampling.NEAREST)
                    elif spec[0] == "gt_item":
                        raw = load_png(z, zset, spec[1])
                        if raw:
                            im = raw.resize((64, 64), Image.Resampling.NEAREST)
                    elif spec[0] == "gt_tint":
                        raw = load_png(z, zset, spec[1])
                        if raw:
                            im = tint_image(raw, hex_to_rgb(spec[2])).resize((64, 64), Image.Resampling.NEAREST)
                    elif spec[0] == "mat":
                        _, form, mat_id = spec
                        im = composite_material_icon(z, zset, form, mcol(mat_id), msec(mat_id), miset(mat_id))
                    elif spec[0] == "proc":
                        _, kind, chex = spec
                        rgb1 = hex_to_rgb(chex)
                        rgb2 = tuple(max(0, c - 45) for c in rgb1)
                        im = make_procedural_icon(kind, rgb1, rgb2)
                    if im is None:
                        im = make_procedural_icon("solid", (160, 175, 195), (90, 100, 115))
                    im.save(out_path)
                    exported_items += 1
                item_obj = {
                    "id": iid,
                    "name": iname,
                    "category": icat,
                    "fluid": is_fluid,
                    "sourceId": src_id,
                    "icon": icon_file,
                }
                if tint_hex:
                    item_obj["tint"] = tint_hex
                items_json.append(item_obj)

            buildings_json = []
            seen_bldg_ids = set()
            ebf_struct = ["lv_casing", "cupronickel_coil", "lv_casing", "cupronickel_coil", "lv_hull", "cupronickel_coil", "lv_casing", "cupronickel_coil", "lv_casing"]
            for bdef in building_defs:
                bid, bname, bgroup, bkind, rtype, mtier, drec, gate, cost, desc, spec = bdef[:11]
                if bid in seen_bldg_ids:
                    continue
                seen_bldg_ids.add(bid)
                gen_spec = bdef[11] if len(bdef) > 11 else None
                out_path = os.path.join(MACH_ICONS_OUT, f"{bid}.png")
                im = None
                if spec[0] == "mc" and mc_zip is not None:
                    raw = load_png(mc_zip, mc_set, spec[1])
                    if raw:
                        im = raw.resize((64, 64), Image.Resampling.NEAREST)
                elif spec[0] == "mach":
                    _, cpath, opath, tint, badge = spec
                    im = composite_machine_icon(z, zset, cpath, opath, tint, badge)
                elif spec[0] == "proc":
                    _, kind, chex = spec
                    rgb1 = hex_to_rgb(chex)
                    rgb2 = tuple(max(0, c - 45) for c in rgb1)
                    im = make_procedural_icon(kind, rgb1, rgb2)
                if im is None:
                    im = make_procedural_icon("hub", (77, 184, 240), (35, 95, 145))
                im.save(out_path)
                exported_machines += 1
                entry: Dict[str, Any] = {
                    "id": bid,
                    "name": bname,
                    "group": bgroup,
                    "kind": bkind,
                    "recipeType": rtype,
                    "maxTier": mtier,
                    "defaultRecipe": drec,
                    "gate": gate,
                    "cost": cost,
                    "desc": desc,
                    "icon": f"res://assets/icons/machines/{bid}.png",
                }
                if gen_spec:
                    if "boiler_steam" in gen_spec:
                        entry["boilerSteam"] = int(gen_spec["boiler_steam"])
                    else:
                        entry["gen"] = gen_spec
                if bid == "gt_lv_ebf":
                    entry["structure"] = ebf_struct
                buildings_json.append(entry)

            # Export DSP HUD category & utility UI icons (64x64 crisp pixel art)
            ui_icon_specs = {
                "cat_source": ("mc", "assets/minecraft/textures/item/iron_pickaxe.png"),
                "cat_logistics": ("mc", "assets/minecraft/textures/item/hopper.png"),
                "cat_power": ("mc", "assets/minecraft/textures/item/blaze_powder.png"),
                "cat_ulv": ("mc", "assets/minecraft/textures/block/furnace_front_on.png"),
                "cat_lv": ("gt", "assets/gtceu/textures/item/basic_electronic_circuit.png"),
                "cat_multiblock": ("gt", "assets/gtceu/textures/block/casings/coils/machine_coil_cupronickel.png"),
                "cat_endgame": ("gt", "assets/gtceu/textures/item/quantum_star.png"),
                "ui_tech": ("mc", "assets/minecraft/textures/item/knowledge_book.png"),
                "ui_quest": ("mc", "assets/minecraft/textures/item/writable_book.png"),
                "ui_warehouse": ("mc", "assets/minecraft/textures/block/barrel_top.png"),
                "ui_jei": ("mc", "assets/minecraft/textures/item/book.png"),
                "ui_demo": ("mc", "assets/minecraft/textures/item/ender_eye.png"),
                "ui_dismantle": ("mc", "assets/minecraft/textures/item/diamond_pickaxe.png"),
                "ui_craft": ("mc", "assets/minecraft/textures/block/crafting_table_front.png"),
                "ui_pause": ("mc", "assets/minecraft/textures/block/redstone_lamp_on.png"),
            }
            for uname, (src_kind, path) in ui_icon_specs.items():
                raw = None
                if src_kind == "mc" and mc_zip is not None:
                    raw = load_png(mc_zip, mc_set, path)
                elif src_kind == "gt":
                    raw = load_png(z, zset, path)
                im = raw.resize((64, 64), Image.Resampling.NEAREST) if raw else make_procedural_icon("hub", (90, 180, 235), (40, 80, 120))
                im.save(os.path.join(UI_ICONS_OUT, f"{uname}.png"))
                exported_ui += 1
    finally:
        if mc_zip is not None:
            mc_zip.close()

    # Deposits on the 2D factory grid
    deposits = [
        {"id": "iron_ore", "name": "铁矿脉", "color": "#c8b8a8"},
        {"id": "copper_ore", "name": "铜矿脉", "color": "#d97838"},
        {"id": "tin_ore", "name": "锡矿脉", "color": "#c8d8e6"},
        {"id": "zinc_ore", "name": "闪锌矿脉", "color": "#c4cf82"},
        {"id": "nickel_ore", "name": "镍矿脉", "color": "#9cb8c8"},
        {"id": "coal", "name": "煤矿脉", "color": "#3c4048"},
        {"id": "redstone", "name": "红石脉", "color": "#c82828"},
        {"id": "quartz_sand", "name": "石英砂床", "color": "#dfd8be"},
        {"id": "clay", "name": "河滩黏土", "color": "#8e9eb0"},
        {"id": "salt_ore", "name": "岩盐矿床", "color": "#e6e0e8"},
        {"id": "wood", "name": "原木林", "color": "#6e9846"},
        {"id": "sticky_resin", "name": "橡胶树林", "color": "#c99630"},
    ]
    deposits.extend(ext["deposits"])

    # Sort buildings strictly by unlock voltage tier (ULV 0 -> MAX+16 30), then maxTier!
    tech_tier_map = {t["id"]: int(t.get("tier", 0)) for t in techs}
    buildings_json.sort(key=lambda b: (tech_tier_map.get(b.get("gate", ""), 0), int(b.get("maxTier", 0))))

    db = {
        "version": "godot-gtl-max16-6.1",
        "maxTier": 30,
        "coils": ext["coils"],
        "chapters": merged_chapters,
        "items": items_json,
        "buildings": buildings_json,
        "recipes": recipes,
        "techs": techs,
        "milestones": milestones,
        "deposits": deposits,
    }
    with open(os.path.join(DATA_OUT, "gtl_max16.json"), "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, separators=(",", ":"))
    old_db = os.path.join(DATA_OUT, "gtl_ulv_lv.json")
    if os.path.exists(old_db):
        os.remove(old_db)

    # Write LGPL-3.0 & local vanilla texture attribution file
    with open(os.path.join(GODOT_DIR, "assets", "LICENSE_GTCEU.txt"), "w", encoding="utf-8") as f:
        f.write(
            "GTCEu Modern & Local Minecraft Textures Notice\n"
            "==============================================\n"
            "1. GregTech item, material layer, casing, and machine overlay icons in assets/icons/\n"
            "   are derived from GregTechCEu Modern (gtceu-1.20.1-1.4.4.jar), licensed under LGPL-3.0.\n"
            "   Source: https://github.com/GregTechCEu/GregTech-Modern\n"
            "\n"
            "2. Selected vanilla icons (wood, coal, raw iron/copper, redstone, clay, iron/copper/gold ingots,\n"
            "   water bucket, furnace, barrel, and HUD UI icons) are extracted from your local Minecraft\n"
            "   1.20.1 client jar (GTL十周目.jar) for local personal prototype use only (Mojang AB).\n"
            "   Replace vanilla Minecraft textures with original/open-licensed art before public/commercial release.\n"
            "\n"
            "3. Excluded proprietary/non-commercial modpacks:\n"
            "   - hk3gtl (All Rights Reserved) - NOT INCLUDED\n"
            "   - sgjourney (CC BY-NC-SA 4.0) - NOT INCLUDED\n"
            "   - gt_shanhai / shanhai_dev - NOT INCLUDED\n"
        )

    print(json.dumps({
        "items": len(items_json),
        "buildings": len(buildings_json),
        "recipes": len(recipes),
        "techs": len(techs),
        "milestones": len(milestones),
        "exported_item_pngs": exported_items,
        "exported_machine_pngs": exported_machines,
        "exported_ui_pngs": exported_ui,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
