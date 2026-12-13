#!/usr/bin/env python3
"""
Add classic Glass (`glass`, 玻璃) item, crisp 64x64 translucent glass block icon,
and authentic Glass -> Glass Tube -> Vacuum Electronic Tube (`真空电子管`) recipes
into godot_gtl/data/gtl_max16.json.

Idempotent: safe to re-run cleanly.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
GODOT_ROOT = ROOT / "godot_gtl"
DB_PATH = GODOT_ROOT / "data" / "gtl_max16.json"
GLASS_ICON = GODOT_ROOT / "assets" / "icons" / "items" / "glass.png"


def generate_glass_icon() -> None:
    """Render a crisp 64x64 translucent cyan-white Minecraft/GregTech glass block icon."""
    ss = 4
    s = 64 * ss
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)

    # Soft translucent glass pane body
    pad = 6 * ss
    d.rounded_rectangle(
        [pad, pad, s - pad, s - pad],
        radius=8 * ss,
        fill=(212, 240, 252, 165),
        outline=(118, 178, 210, 245),
        width=3 * ss,
    )
    # Inner subtle highlight frame
    in_pad = 10 * ss
    d.rounded_rectangle(
        [in_pad, in_pad, s - in_pad, s - in_pad],
        radius=5 * ss,
        outline=(255, 255, 255, 195),
        width=2 * ss,
    )
    # Classic diagonal glass reflections (top-left & bottom-right)
    d.line([(16 * ss, 26 * ss), (26 * ss, 16 * ss)], fill=(255, 255, 255, 235), width=4 * ss)
    d.line([(18 * ss, 36 * ss), (36 * ss, 18 * ss)], fill=(255, 255, 255, 170), width=3 * ss)
    d.line([(38 * ss, 48 * ss), (48 * ss, 38 * ss)], fill=(255, 255, 255, 200), width=3 * ss)

    GLASS_ICON.parent.mkdir(parents=True, exist_ok=True)
    im.resize((64, 64), Image.Resampling.LANCZOS).save(GLASS_ICON, "PNG", optimize=True)


def main() -> int:
    generate_glass_icon()
    db = json.loads(DB_PATH.read_text(encoding="utf-8"))

    items_by_id = {it["id"]: it for it in db["items"]}
    if "glass" not in items_by_id:
        # Insert right next to glass_dust / quartz_sand so it appears early in Warehouse & JEI
        new_glass = {
            "id": "glass",
            "name": "玻璃",
            "category": "material",
            "fluid": False,
            "icon": "res://assets/icons/items/glass.png",
        }
        ins_idx = next((i for i, x in enumerate(db["items"]) if x["id"] == "glass_dust"), len(db["items"]))
        db["items"].insert(ins_idx, new_glass)
        items_by_id["glass"] = new_glass
    else:
        items_by_id["glass"]["icon"] = "res://assets/icons/items/glass.png"
        items_by_id["glass"].pop("tint", None)

    # Make vacuum_tube searchable by both "真空管" and "电子管"
    if "vacuum_tube" in items_by_id:
        items_by_id["vacuum_tube"]["name"] = "真空电子管"

    existing_rids = {r["id"] for r in db["recipes"]}
    new_recipes = [
        {
            "id": "smelt_glass",
            "name": "基础熔炼 · 石英砂→玻璃",
            "machineType": "stone_furnace",
            "tier": 0,
            "seconds": 2.0,
            "steam": 0,
            "eut": 0,
            "gate": "",
            "input": {"quartz_sand": 1, "coal": 1},
            "output": {"glass": 1},
            "chance": [],
        },
        {
            "id": "smelt_glass_tube",
            "name": "基础吹制 · 玻璃→玻璃管",
            "machineType": "stone_furnace",
            "tier": 0,
            "seconds": 2.4,
            "steam": 0,
            "eut": 0,
            "gate": "",
            "input": {"glass": 1, "coal": 1},
            "output": {"glass_tube": 1},
            "chance": [],
        },
        {
            "id": "sa_glass_from_sand",
            "name": "蒸汽熔制 · 石英砂→玻璃 ×2",
            "machineType": "steam_alloy_smelter",
            "tier": 0,
            "seconds": 2.2,
            "steam": 48,
            "eut": 0,
            "gate": "steam",
            "input": {"quartz_sand": 2},
            "output": {"glass": 2},
            "chance": [],
        },
        {
            "id": "sa_glass_to_tube",
            "name": "蒸汽塑形 · 玻璃→玻璃管 ×2",
            "machineType": "steam_alloy_smelter",
            "tier": 0,
            "seconds": 2.0,
            "steam": 48,
            "eut": 0,
            "gate": "steam",
            "input": {"glass": 1},
            "output": {"glass_tube": 2},
            "chance": [],
        },
        {
            "id": "as_glass_to_tube",
            "name": "合金炉 · 玻璃→玻璃管 ×2",
            "machineType": "alloy_smelter",
            "tier": 1,
            "seconds": 1.6,
            "steam": 0,
            "eut": 16,
            "gate": "lv_electric",
            "input": {"glass": 1},
            "output": {"glass_tube": 2},
            "chance": [],
        },
        {
            "id": "sa_vacuum_tube_glass",
            "name": "玻璃封装 · 真空电子管（玻璃+铜线+红石合金）",
            "machineType": "steam_alloy_smelter",
            "tier": 0,
            "seconds": 3.0,
            "steam": 64,
            "eut": 0,
            "gate": "ulv_rubber",
            "input": {"glass": 1, "copper_wire": 2, "red_alloy_wire": 1},
            "output": {"vacuum_tube": 1},
            "chance": [],
        },
        {
            "id": "sm_crush_glass",
            "name": "蒸汽研磨 · 玻璃→玻璃粉",
            "machineType": "steam_macerator",
            "tier": 0,
            "seconds": 1.8,
            "steam": 32,
            "eut": 0,
            "gate": "steam",
            "input": {"glass": 1},
            "output": {"glass_dust": 1},
            "chance": [],
        },
        {
            "id": "ex_glass_block",
            "name": "提取机 · 玻璃→144mB 液态玻璃",
            "machineType": "extractor",
            "tier": 1,
            "seconds": 2.0,
            "steam": 0,
            "eut": 30,
            "gate": "lv_electric",
            "input": {"glass": 1},
            "output": {"f_glass": 144},
            "chance": [],
        },
    ]

    added = 0
    for r in new_recipes:
        if r["id"] not in existing_rids:
            db["recipes"].append(r)
            existing_rids.add(r["id"])
            added += 1

    DB_PATH.write_text(json.dumps(db, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"[OK] Added `glass` (玻璃) item + crisp 64x64 icon + {added} glass/electronic-tube recipes!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
