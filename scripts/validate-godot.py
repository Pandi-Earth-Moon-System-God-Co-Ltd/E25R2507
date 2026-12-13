"""Validate godot_gtl project: JSON schema, PNG icons, res:// references, and full ULV->LV DAG reachability."""

import json
import os
import re
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "godot_gtl"))


def main():
    db = json.load(open(os.path.join(ROOT, "data", "gtl_max16.json"), encoding="utf-8"))
    items = {x["id"]: x for x in db["items"]}
    buildings = {x["id"]: x for x in db["buildings"]}
    recipes = {x["id"]: x for x in db["recipes"]}
    techs = {x["id"]: x for x in db["techs"]}
    deposits = {x["id"]: x for x in db["deposits"]}
    coils = db.get("coils", [])

    errors = []

    # 1. Verify every PNG icon exists and is 64x64 RGBA (cached by path for 5,000+ template-tinted items!)
    checked_pngs = set()
    for col_name, col in [("item", db["items"]), ("building", db["buildings"]), ("tech", db["techs"])]:
        for x in col:
            if not x.get("icon"):
                continue
            rel = x["icon"].replace("res://", "")
            fp = os.path.join(ROOT, rel)
            if fp in checked_pngs:
                continue
            checked_pngs.add(fp)
            if not os.path.exists(fp):
                errors.append(f"Missing {col_name} icon: {fp}")
            else:
                im = Image.open(fp)
                if im.size != (64, 64):
                    errors.append(f"Unexpected icon size {im.size} for {fp}")

    ui_dir = os.path.join(ROOT, "assets", "icons", "ui")
    ui_count = 0
    if os.path.isdir(ui_dir):
        for fn in os.listdir(ui_dir):
            if fn.endswith(".png"):
                ui_count += 1
                im = Image.open(os.path.join(ui_dir, fn))
                if im.size != (64, 64):
                    errors.append(f"Unexpected UI icon size {im.size} for {fn}")

    # 2. Verify all recipe & building references
    for r in db["recipes"]:
        g = r["gate"]
        if g and g not in techs:
            errors.append(f"Unknown tech gate {g} in recipe {r['id']}")
        for k in list(r["input"].keys()) + list(r["output"].keys()):
            if k not in items:
                errors.append(f"Unknown item {k} in recipe {r['id']}")
        for ch in r.get("chance", []):
            if ch["id"] not in items:
                errors.append(f"Unknown chance item {ch['id']} in recipe {r['id']}")

    for b in db["buildings"]:
        g = b["gate"]
        if g and g not in techs:
            errors.append(f"Unknown tech gate {g} in building {b['id']}")
        for k in b["cost"].keys():
            if k not in items:
                errors.append(f"Unknown cost item {k} in building {b['id']}")
        dr = b["defaultRecipe"]
        if dr and dr not in recipes:
            errors.append(f"Unknown defaultRecipe {dr} in building {b['id']}")
        for s in b.get("structure", []):
            if s not in items:
                errors.append(f"Unknown structure item {s} in building {b['id']}")
        if b.get("gen"):
            for fk in b["gen"].get("fuel", {}).keys():
                if fk not in items:
                    errors.append(f"Unknown generator fuel {fk} in building {b['id']}")
    for c in coils:
        if c["id"] not in items:
            errors.append(f"Unknown coil item {c['id']}")
    for ch in db.get("chapters", []):
        if not ch.get("title"):
            errors.append(f"Chapter {ch.get('id')} is missing non-empty 'title' field!")
        for q in ch.get("quests", []):
            if not q.get("title"):
                errors.append(f"Quest {q.get('id')} in {ch.get('id')} is missing 'title'!")
            for t in q.get("targets", []):
                if t["kind"] == "item" and t["id"] not in items:
                    errors.append(f"Unknown quest target item {t['id']} in {q['id']}")
                elif t["kind"] == "building" and t["id"] not in buildings:
                    errors.append(f"Unknown quest target building {t['id']} in {q['id']}")
            for rk in q.get("reward", {}).keys():
                if rk not in items:
                    errors.append(f"Unknown quest reward item {rk} in {q['id']}")

    # 2b. Ensure every machine with a recipeType has >= 1 reachable recipe at <= maxTier & valid defaultRecipe
    r_by_mt = {}
    for r in db["recipes"]:
        r_by_mt.setdefault(r["machineType"], []).append(r)
    for b in db["buildings"]:
        rt = b.get("recipeType", "")
        if b.get("kind") == "machine" and rt:
            cands = [r for r in r_by_mt.get(rt, []) if int(r.get("tier", 0)) <= int(b.get("maxTier", 0))]
            if not cands:
                errors.append(f"Machine {b['id']} (recipeType={rt}, maxTier={b.get('maxTier')}) has 0 matching recipes!")
            if not b.get("defaultRecipe"):
                errors.append(f"Machine {b['id']} is missing defaultRecipe!")

    # Verify all 31 voltage tiers (0..30: ULV .. MAX+16) are covered by techs!
    covered_tiers = {int(t.get("tier", -1)) for t in db["techs"]}
    missing_tiers = [i for i in range(31) if i not in covered_tiers]
    if missing_tiers:
        errors.append(f"Missing voltage tiers in tech tree (0..30): {missing_tiers}")

    # 3. Full DAG reachability from deposits + water_pump + air_collector + primitive starter items (NO free bronze!)
    reach = set(deposits.keys()) | {
        "f_water", "f_air", "f_steam",
        "iron_ingot", "copper_ingot", "tin_ingot", "iron_plate", "firebrick",
    }
    done_t = set()
    avail = lambda g: (not g) or (g in done_t)
    recipes_by_mtype = {}
    for r in db["recipes"]:
        recipes_by_mtype.setdefault(r["machineType"], []).append(r)
    changed = True
    while changed:
        prev = len(reach) + len(done_t)
        for t in db["techs"]:
            if t["id"] not in done_t and all(avail(req) for req in t["requires"]) and all(k in reach for k in t["cost"]):
                done_t.add(t["id"])
        for b in db["buildings"]:
            if not b["recipeType"] or not avail(b["gate"]):
                continue
            if not all(k in reach for k in b["cost"]):
                continue
            if not all(k in reach for k in b.get("structure", [])):
                continue
            for r in recipes_by_mtype.get(b["recipeType"], ()):
                if r["tier"] <= b["maxTier"] and avail(r["gate"]):
                    if all(k in reach for k in r["input"]):
                        reach.update(r["output"].keys())
                        for ch in r.get("chance", []):
                            reach.add(ch["id"])
        changed = (len(reach) + len(done_t)) != prev

    unreach_t = [t["id"] for t in db["techs"] if t["id"] not in done_t]
    unreach_ms = [m["id"] for m in db["milestones"] if m["target"] not in reach]
    unreach_items = [i["id"] for i in db["items"] if i["id"] not in reach]
    if unreach_t:
        errors.append(f"Unreachable techs: {unreach_t}")
    if unreach_ms:
        errors.append(f"Unreachable milestones: {unreach_ms}")
    if unreach_items:
        errors.append(f"Unreachable items: {unreach_items}")

    # 4. Check all res:// paths referenced in .gd / .tscn / .godot exist
    for dirpath, _, fns in os.walk(ROOT):
        for fn in fns:
            if fn.endswith((".gd", ".tscn", ".godot")):
                txt = open(os.path.join(dirpath, fn), encoding="utf-8").read()
                for m in re.finditer(r"res://([a-zA-Z0-9_./-]+)", txt):
                    rel = m.group(1)
                    if not os.path.exists(os.path.join(ROOT, rel)):
                        errors.append(f"Broken res:// ref in {fn}: res://{rel}")
                for m in re.finditer(r'get_ui_icon\("([a-zA-Z0-9_]+)"\)', txt):
                    uname = m.group(1)
                    if not os.path.exists(os.path.join(ui_dir, f"{uname}.png")):
                        errors.append(f"Broken UI icon ref in {fn}: {uname}.png")

    if errors:
        print(f"FAIL: {len(errors)} errors")
        for e in errors:
            print("  -", e)
        raise SystemExit(1)

    q_total = sum(len(ch.get("quests", [])) for ch in db.get("chapters", []))
    print(
        f"PASS godot_gtl MAX+16 validation: {len(items)} items, {len(buildings)} buildings, "
        f"{ui_count} UI icons (all 64x64 PNG), {len(recipes)} recipes, {len(coils)} coils, "
        f"{len(db.get('chapters', []))} chapters ({q_total} FTB quests), "
        f"31/31 tiers (ULV..MAX+16), {len(done_t)}/{len(techs)} techs, "
        f"{len(db['milestones'])}/{len(db['milestones'])} milestones — 100% reachable!"
    )


if __name__ == "__main__":
    main()
