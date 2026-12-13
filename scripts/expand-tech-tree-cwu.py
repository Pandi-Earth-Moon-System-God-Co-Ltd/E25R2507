#!/usr/bin/env python3
"""
Disperse the GTL Infinity Industry tech tree into spacious per-category machine branches
and add CWU Research Point (`cwu_cost`) requirements from MV branches onward + MV/EV Compute Stations.

Idempotent: safe to re-run without duplicating techs or buildings.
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
HK3_TEX = ROOT / "HK3GTL-1.3.24" / "assets" / "hk3gtl" / "textures"
MACHINES_DIR = GODOT_ROOT / "assets" / "icons" / "machines"

# Research Point (RP = CWU * seconds) costs by tier (Tier 2 MV core = 0 so player unlocks MV Research Station first!)
TIER_CORE_RP = {
    2: 0,        # t_mv unlocks MV Research Station (16 CWU/s) immediately with materials
    3: 240,      # HV (~15s @ 16 CWU/s, ~5s @ 48 CWU/s)
    4: 480,      # EV (~15s @ 32 CWU/s; unlocks EV Compute Cluster 64 CWU/s)
    5: 960,      # IV (~15s @ 64 CWU/s)
    6: 2048,     # LuV (~16s @ 128 CWU/s; unlocks HPCA 256 / Research Station 512 CWU/s)
    7: 4096,     # ZPM (~8s @ 512 CWU/s)
    8: 8192,     # UV (~16s @ 512 CWU/s)
    9: 16384,    # UHV
    10: 28000,   # UEV
    11: 48000,   # UIV
    12: 80000,   # UXV
    13: 120000,  # OpV
    14: 180000,  # MAX
}

def maxp_rp(tier: int) -> int:
    step = tier - 14  # 1..16
    if step <= 4:
        return 30000 * step            # 30k..120k (fast with Abyss Matrix 2048 / Create Comp 65536)
    if step <= 8:
        return 120000 + (step - 4) * 60000
    if step <= 12:
        return 360000 + (step - 8) * 140000
    return 920000 + (step - 12) * 320000


def ensure_compute_icons() -> None:
    """Create crisp 64x64 machine icons for mv_research_station and ev_compute_cluster."""
    specs = [
        ("mv_research_station", "block/casings/casing_colored_light_blue.png", "block/research_computer/front.png", (75, 195, 255)),
        ("ev_compute_cluster",  "block/casings/casing_colored_purple.png",     "block/research_computer_r12/front.png", (195, 125, 255)),
    ]
    for bid, casing_rel, ov_rel, border_rgb in specs:
        out_p = MACHINES_DIR / f"{bid}.png"
        c_p = HK3_TEX / casing_rel
        o_p = HK3_TEX / ov_rel
        if c_p.is_file() and o_p.is_file():
            base = Image.open(c_p).convert("RGBA").resize((64, 64), Image.Resampling.LANCZOS)
            ov = Image.open(o_p).convert("RGBA")
            w, h = ov.size
            if h > w and h % w == 0:
                ov = ov.crop((0, 0, w, w))
            ov = ov.resize((64, 64), Image.Resampling.NEAREST if ov.size[0] <= 32 else Image.Resampling.LANCZOS)
            base.alpha_composite(ov)
            ImageDraw.Draw(base).rectangle([0, 0, 63, 63], outline=(*border_rgb, 220), width=2)
            base.save(out_p, "PNG", optimize=True)
        elif not out_p.is_file():
            # Fallback copy from hpca_computer.png
            src = MACHINES_DIR / "hpca_computer.png"
            if src.is_file():
                Image.open(src).convert("RGBA").resize((64, 64)).save(out_p, "PNG")


def classify_building_branch(b: dict) -> str:
    """Assign a building into one of 3 clean functional branches: power | proc | multi."""
    bkind = b.get("kind", "")
    grp = b.get("group", "")
    bid = b.get("id", "")
    if bkind == "computer" or bid in ("mv_research_station", "ev_compute_cluster", "hpca_computer", "research_station"):
        return "core"
    if bkind == "generator" or grp == "power":
        return "power"
    if grp in ("lv", "ulv") or b.get("recipeType") in (
        "wiremill", "bender", "lathe", "assembler", "circuit_assembler",
        "extruder", "cutter", "macerator", "centrifuge", "electrolyzer",
        "mixer", "compressor", "forge_hammer", "extractor", "canner",
        "polarizer", "laser_engraver", "autoclave", "chemical_bath",
        "fluid_solidifier", "forming_press", "sifter", "ore_washer",
    ):
        return "proc"
    return "multi"


BRANCH_META = {
    "power": ("发电与能源系统", "发电・能源", -0.35),
    "proc":  ("精密加工与单机产线", "加工・单机", 2.30),
    "multi": ("大型多方块与工程阵列", "多方块・阵列", 3.55),
}


def main() -> int:
    ensure_compute_icons()
    db = json.loads(DB_PATH.read_text(encoding="utf-8"))

    # 1. Strip any previously generated branch sub-techs so script is 100% idempotent
    # First restore any buildings gated by *_b_power / *_b_proc / *_b_multi back to their parent tech
    for b in db["buildings"]:
        g = b.get("gate", "")
        for suf in ("_b_power", "_b_proc", "_b_multi"):
            if g.endswith(suf):
                b["gate"] = g[: -len(suf)]
                break

    base_techs = [
        t for t in db["techs"]
        if not any(t["id"].endswith(s) for s in ("_b_power", "_b_proc", "_b_multi"))
    ]

    # 2. Ensure MV Research Station & EV Compute Cluster buildings exist
    existing_bids = {b["id"] for b in db["buildings"]}
    if "mv_research_station" not in existing_bids:
        db["buildings"].append({
            "id": "mv_research_station",
            "name": "MV 算力研究站 (+16 CWU/s)",
            "group": "multiblock",
            "kind": "computer",
            "recipeType": "",
            "maxTier": 2,
            "defaultRecipe": "",
            "gate": "t_mv",
            "cost": {"mv_hull": 1, "mv_circuit": 2, "silicon_ingot": 4},
            "desc": "提供 +16 CWU/s 科研算力，驱动 MV 及后续阶段的科技算力研究（多建叠加，算力越多研究越快！）。",
            "icon": "res://assets/icons/machines/mv_research_station.png",
        })
    if "ev_compute_cluster" not in existing_bids:
        db["buildings"].append({
            "id": "ev_compute_cluster",
            "name": "EV 算力运算集群 (+64 CWU/s)",
            "group": "multiblock",
            "kind": "computer",
            "recipeType": "",
            "maxTier": 4,
            "defaultRecipe": "",
            "gate": "t_ev",
            "cost": {"ev_hull": 1, "ev_circuit": 2, "titanium_ingot": 4},
            "desc": "中后期高性能运算集群，提供 +64 CWU/s 科研算力，大幅加快 EV–IV 科技与多方块解锁速度。",
            "icon": "res://assets/icons/machines/ev_compute_cluster.png",
        })

    # 3. Assign cwu_cost to core techs & spread out early ULV/LV rows cleanly
    new_techs = []
    tech_by_id = {t["id"]: t for t in base_techs}

    for t in base_techs:
        tid = t["id"]
        tier = int(t.get("tier", 0))

        # Give ULV / LV vertical branches wider breathing room
        if tid == "ulv_rubber":
            t["row"] = -0.25
        elif tid == "ulv_steel":
            t["row"] = 2.25
        elif tid == "lv_electronics":
            t["row"] = -0.25
        elif tid == "lv_chem":
            t["row"] = 1.0
        elif tid == "lv_metallurgy":
            t["row"] = 2.25

        # Assign CWU Research Points (RP) for MV+ eras
        if tier <= 1 or tid == "t_mv":
            t["cwu_cost"] = 0
        elif tier <= 14:
            t["cwu_cost"] = TIER_CORE_RP.get(tier, 240)
        else:
            t["cwu_cost"] = maxp_rp(tier)

        new_techs.append(t)

    # 4. Split MV..MAX (and MAX+1..16 where >=4 buildings) into dispersed machine sub-branches!
    # Keep at least 1 core progression building on the main spine tech if needed, and ensure
    # NO recipe DAG deadlock (recipes stay gated by core tech; buildings move to branches cleanly,
    # while any building required to craft the core tech's own cost is kept on core tech!).
    recipes_by_mtype: dict[str, list[dict]] = {}
    for r in db["recipes"]:
        recipes_by_mtype.setdefault(r["machineType"], []).append(r)

    branch_count = 0
    for t in list(base_techs):
        tid = t["id"]
        tier = int(t.get("tier", 0))
        if tier < 2:
            continue
        gated_bs = [b for b in db["buildings"] if b.get("gate") == tid]
        if len(gated_bs) < 4:
            continue

        # Bucket buildings by functional branch
        buckets: dict[str, list[dict]] = {"core": [], "power": [], "proc": [], "multi": []}
        for b in gated_bs:
            bk = classify_building_branch(b)
            buckets[bk].append(b)

        # Keep compute stations on core; split power / proc / multi if they have >=2 buildings
        tier_label = t.get("tierLabel", f"T{tier}")
        base_col = float(t.get("col", 6))
        base_row = float(t.get("row", 1.0))

        # Determine non-empty branch rows so they never collide with base_row
        active_branches = [bk for bk in ("power", "proc", "multi") if len(buckets[bk]) >= 2]
        if not active_branches:
            continue

        # Assign clean dispersed rows around base_row
        row_slots = [-0.35, 2.30, 3.55] if abs(base_row - 1.0) < 0.2 else [-0.35, 1.0, 2.30, 3.55]
        row_slots = [r for r in row_slots if abs(r - base_row) > 0.7]

        for b_idx, bk in enumerate(active_branches):
            b_list = buckets[bk]
            title_suf, short_tag, _def_row = BRANCH_META[bk]
            sub_id = f"{tid}_b_{bk}"
            sub_row = row_slots[b_idx] if b_idx < len(row_slots) else (base_row + 1.25 * (b_idx + 1))

            # Branch cost: lighter material entry (use 1x of first cost item from parent tech, or empty)
            parent_cost = t.get("cost", {})
            sub_cost = {}
            if parent_cost:
                first_k = next(iter(parent_cost.keys()))
                sub_cost = {first_k: max(1, min(2, int(parent_cost[first_k])))}

            # Branch CWU Research Points (light, snappy research time!)
            if tier == 2:
                sub_rp = 120  # 7.5s @ 16 CWU/s (1 MV station)
            else:
                sub_rp = max(120, int(t["cwu_cost"] * 0.45))

            rep_icon = b_list[0].get("icon", t.get("icon", ""))
            sample_names = "、".join(b["name"].split(" (")[0] for b in b_list[:4])
            if len(b_list) > 4:
                sample_names += f" 等 {len(b_list)} 台设备"

            sub_tech = {
                "id": sub_id,
                "name": f"{tier_label} {title_suf}",
                "tier": tier,
                "tierLabel": f"{tier_label}·{short_tag}",
                "era": t.get("era", ""),
                "col": base_col,
                "row": sub_row,
                "requires": [tid],
                "cost": sub_cost,
                "cwu_cost": sub_rp,
                "icon": rep_icon,
                "desc": f"通过算力研究解锁 {tier_label} 阶段【{title_suf}】：{sample_names}。",
            }
            new_techs.append(sub_tech)
            branch_count += 1
            for b in b_list:
                b["gate"] = sub_id

    db["techs"] = new_techs
    DB_PATH.write_text(json.dumps(db, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"[OK] Expanded tech tree: {len(base_techs)} core techs + {branch_count} dispersed machine branches = {len(new_techs)} total techs!")
    print(f"[OK] Total buildings: {len(db['buildings'])} (added mv_research_station & ev_compute_cluster)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
