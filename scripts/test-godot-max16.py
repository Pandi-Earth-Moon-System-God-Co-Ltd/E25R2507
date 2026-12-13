"""End-to-end physics, wiring, MAX+16 64-bit float EU, and GDScript 4.x safety test suite for godot_gtl/."""

import json
import math
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "godot_gtl"))
DB = json.load(open(os.path.join(ROOT, "data", "gtl_max16.json"), encoding="utf-8"))
ITEMS = {x["id"]: x for x in DB["items"]}
BUILDINGS = {x["id"]: x for x in DB["buildings"]}
RECIPES = {x["id"]: x for x in DB["recipes"]}
TECHS = {x["id"]: x for x in DB["techs"]}
COILS = {x["id"]: x for x in DB["coils"]}


def is_fluid(iid: str) -> bool:
    return bool(ITEMS.get(iid, {}).get("fluid", iid.startswith("f_")))


def tier_voltage(t: int) -> float:
    return 8.0 * (4.0 ** max(0, min(30, t)))


def get_node_ports(nd: dict) -> dict:
    ins, outs = [], []
    kind, ref_id = nd["kind"], nd["ref_id"]
    if kind == "deposit":
        ch = "fluid" if is_fluid(ref_id) else "item"
        outs.append({"id": "out_item", "channel": ch, "resource": ref_id})
        return {"inputs": ins, "outputs": outs}
    if kind == "hub_out":
        ch = "fluid" if is_fluid(ref_id) else "item"
        outs.append({"id": "out_hub", "channel": ch, "resource": ref_id})
        return {"inputs": ins, "outputs": outs}
    b = BUILDINGS[ref_id]
    bk = b["kind"]
    if bk == "hub":
        ins.append({"id": "in_item", "channel": "item", "resource": ""})
        ins.append({"id": "in_fluid", "channel": "fluid", "resource": ""})
    elif bk == "water_pump":
        outs.append({"id": "out:f_water", "channel": "fluid", "resource": "f_water"})
    elif bk == "air_collector":
        outs.append({"id": "out:f_air", "channel": "fluid", "resource": "f_air"})
    elif bk == "boiler":
        ins.append({"id": "in:coal", "channel": "item", "resource": "coal"})
        ins.append({"id": "in:f_water", "channel": "fluid", "resource": "f_water"})
        outs.append({"id": "out_steam", "channel": "steam", "resource": "f_steam"})
    elif bk == "generator":
        gen = b["gen"]
        if gen.get("fuel_steam", 0) > 0:
            ins.append({"id": "in_steam", "channel": "steam", "resource": "f_steam"})
        for fk in gen.get("fuel", {}).keys():
            ins.append({"id": "in:" + fk, "channel": "fluid" if is_fluid(fk) else "item", "resource": fk})
        outs.append({"id": "out_eu", "channel": "eu", "resource": "eu"})
    elif bk == "machine":
        r = RECIPES[nd["recipe_id"]]
        for k in r["input"]:
            ins.append({"id": "in:" + k, "channel": "fluid" if is_fluid(k) else "item", "resource": k})
        if r.get("steam", 0) > 0:
            ins.append({"id": "in_steam", "channel": "steam", "resource": "f_steam"})
        if float(r.get("eut", 0.0)) > 0.0:
            ins.append({"id": "in_eu", "channel": "eu", "resource": "eu"})
        for k in r["output"]:
            outs.append({"id": "out:" + k, "channel": "fluid" if is_fluid(k) else "item", "resource": k})
    return {"inputs": ins, "outputs": outs}


def get_eu_cap(nd: dict) -> float:
    if nd["kind"] != "building":
        return 16000.0
    b = BUILDINGS[nd["ref_id"]]
    if b["kind"] == "generator":
        return max(16000.0, float(b["gen"]["eu_per_tick"]) * 400.0)
    if b["kind"] == "machine":
        r_eut = float(RECIPES[nd["recipe_id"]].get("eut", 0.0))
        t_eut = tier_voltage(int(b.get("maxTier", 1)))
        return max(16000.0, max(r_eut, t_eut) * 400.0)
    return 16000.0


def run_max16_physics_sim():
    """Mirror deploy_max16_showcase() from gt_sim.gd and simulate 200 ticks (40 seconds) at 5 Hz."""
    stock = {
        "eternity_module_core": 32,
        "two_way_foil": 32,
        "miracle_crystal": 64,
        "hqdm_coil": 8,
        "maxp15_circuit": 32,
    }

    def mk(nid, kind, ref_id, rec=""):
        return {
            "id": nid, "kind": kind, "ref_id": ref_id, "recipe_id": rec,
            "progress": 0.0, "in_buf": {}, "out_buf": {}, "steam_buf": 0, "eu_buf": 0.0,
        }

    nodes = {
        "gen": mk("gen", "building", "max16_omega_generator"),
        "et": mk("et", "hub_out", "eternity_module_core"),
        "twf": mk("twf", "hub_out", "two_way_foil"),
        "mc": mk("mc", "hub_out", "miracle_crystal"),
        "eoh": mk("eoh", "building", "eye_of_harmony", "r_maxp15_mat"),
        "coil": mk("coil", "hub_out", "hqdm_coil"),
        "c15": mk("c15", "hub_out", "maxp15_circuit"),
        "tower": mk("tower", "building", "hypercube_core_tower", "r_maxp16_mat"),
        "sal": mk("sal", "building", "suprachronal_assembly_line", "sal_maxp16_circuit"),
        "hub": mk("hub", "building", "hub"),
    }
    raw_wires = [
        ("gen", "out_eu", "eoh", "in_eu"),
        ("gen", "out_eu", "tower", "in_eu"),
        ("gen", "out_eu", "sal", "in_eu"),
        ("et", "out_hub", "eoh", "in:eternity_module_core"),
        ("twf", "out_hub", "eoh", "in:two_way_foil"),
        ("mc", "out_hub", "eoh", "in:miracle_crystal"),
        ("eoh", "out:genesis_singularity", "tower", "in:genesis_singularity"),
        ("et", "out_hub", "tower", "in:eternity_module_core"),
        ("coil", "out_hub", "tower", "in:hqdm_coil"),
        ("c15", "out_hub", "tower", "in:maxp15_circuit"),
        ("tower", "out:max16_omega_crown", "hub", "in_item"),
        ("tower", "out:max16_omega_crown", "sal", "in:max16_omega_crown"),
        ("c15", "out_hub", "sal", "in:maxp15_circuit"),
        ("sal", "out:maxp16_circuit", "hub", "in_item"),
    ]
    wires = []
    for fn, fp, tn, tp in raw_wires:
        pout = next((p for p in get_node_ports(nodes[fn])["outputs"] if p["id"] == fp), None)
        pin = next((p for p in get_node_ports(nodes[tn])["inputs"] if p["id"] == tp), None)
        assert pout is not None, f"Missing output port {fn}.{fp}"
        assert pin is not None, f"Missing input port {tn}.{tp}"
        assert pout["channel"] == pin["channel"], f"Channel mismatch {fn}.{fp} -> {tn}.{tp}"
        if pin["resource"] and pout["resource"]:
            assert pin["resource"] == pout["resource"], f"Resource mismatch {fn}.{fp} -> {tn}.{tp}"
        wires.append({"from_node": fn, "from_port": fp, "to_node": tn, "to_port": tp, "channel": pout["channel"], "resource": pout["resource"]})

    dt = 0.2
    port_rr = {}
    for _ in range(200):
        for nd in nodes.values():
            if nd["kind"] == "hub_out":
                rid = nd["ref_id"]
                cur = nd["out_buf"].get(rid, 0)
                have = stock.get(rid, 0)
                if cur < 16 and have > 0:
                    pull = min(16 - cur, min(have, 4))
                    stock[rid] = have - pull
                    nd["out_buf"][rid] = cur + pull
            elif nd["kind"] == "building":
                b = BUILDINGS[nd["ref_id"]]
                bk = b["kind"]
                if bk == "generator":
                    cap = get_eu_cap(nd)
                    eut = float(b["gen"]["eu_per_tick"])
                    nd["eu_buf"] = min(cap, nd["eu_buf"] + eut * 20.0 * dt)
                    assert math.isfinite(nd["eu_buf"]) and nd["eu_buf"] > 0.0
                elif bk == "machine":
                    r = RECIPES[nd["recipe_id"]]
                    if all(nd["in_buf"].get(k, 0) >= v for k, v in r["input"].items()):
                        oc = min(16.0, 2.0 ** max(0, int(b["maxTier"]) - int(r["tier"])))
                        dur = max(0.25, float(r["seconds"]) / oc)
                        need_e = float(r["eut"]) * 20.0 * dt
                        if nd["eu_buf"] >= need_e * 0.99:
                            nd["eu_buf"] = max(0.0, nd["eu_buf"] - need_e)
                            nd["progress"] += dt
                            if nd["progress"] >= dur:
                                for k, v in r["input"].items():
                                    nd["in_buf"][k] -= v
                                for k, v in r["output"].items():
                                    nd["out_buf"][k] = nd["out_buf"].get(k, 0) + v
                                nd["progress"] = 0.0
                elif bk == "hub":
                    for k, v in list(nd["in_buf"].items()):
                        stock[k] = stock.get(k, 0) + v
                    nd["in_buf"].clear()
        by_port = {}
        for w in wires:
            pk = w["from_node"] + "|" + w["from_port"]
            by_port.setdefault(pk, []).append(w)
        for pk, group in by_port.items():
            g_cnt = len(group)
            rr = port_rr.get(pk, 0) % g_cnt
            moved_any = False
            for i in range(g_cnt):
                w = group[(rr + i) % g_cnt]
                src, dst = nodes[w["from_node"]], nodes[w["to_node"]]
                if w["channel"] == "eu":
                    avail = src["eu_buf"]
                    cap_s, cap_d = get_eu_cap(src), get_eu_cap(dst)
                    room = max(0.0, cap_d - dst["eu_buf"])
                    bw = max(cap_s, cap_d) * 0.5 * dt
                    mv = min(avail, min(room, bw))
                    src["eu_buf"] -= mv
                    dst["eu_buf"] += mv
                    assert math.isfinite(mv)
                    if mv > 0.0:
                        moved_any = True
                else:
                    res = w["resource"]
                    avail = src["out_buf"].get(res, 0)
                    if avail > 0:
                        cap = 1000000 if dst["ref_id"] == "hub" else 128
                        room = max(0, cap - dst["in_buf"].get(res, 0))
                        mv = min(avail, min(room, 16))
                        if mv > 0:
                            src["out_buf"][res] -= mv
                            dst["in_buf"][res] = dst["in_buf"].get(res, 0) + mv
                            moved_any = True
            if moved_any and g_cnt > 1:
                port_rr[pk] = (rr + 1) % g_cnt

    assert stock.get("max16_omega_crown", 0) >= 1, f"Expected max16_omega_crown >= 1, got {stock}"
    assert stock.get("maxp16_circuit", 0) >= 2, f"Expected maxp16_circuit >= 2, got {stock}"
    print(f"PASS MAX+16 5Hz physics test: max16_omega_crown={stock['max16_omega_crown']}, maxp16_circuit={stock['maxp16_circuit']}, omega_eu_buf={nodes['gen']['eu_buf']:.3e}")


def run_gdscript_safety_audit():
    scripts_dir = os.path.join(ROOT, "scripts")
    issues = []
    for dp, _, fs in os.walk(scripts_dir):
        for fn in fs:
            if not fn.endswith(".gd"):
                continue
            fp = os.path.join(dp, fn)
            lines = open(fp, encoding="utf-8").read().splitlines()
            for idx, line in enumerate(lines, 1):
                s = line.strip()
                if s.startswith("#"):
                    continue
                # Check for dangerous int() casts on 64-bit float EU fields that overflow int64 at MAX+16
                if re.search(r'\bint\s*\([^)]*(eut|eu_buf|lv_eu_gen_s|lv_eu_use_s|last_flow)', s):
                    issues.append(f"Unsafe int() on MAX+16 float EU in {fn}:{idx}: {s}")
                # Check for Variant := inference on untyped dict/array/call
                if ":=" in s:
                    if re.search(r':=\s*[\w.]+\.get\(', s) or re.search(r':=\s*\w+\.call\(', s):
                        issues.append(f"Variant := inference in {fn}:{idx}: {s}")
    assert not issues, "GDScript audit failed:\n  " + "\n  ".join(issues)

    # Verify zero forbidden packs in gtl_max16.json
    raw_db = open(os.path.join(ROOT, "data", "gtl_max16.json"), encoding="utf-8").read().lower()
    for bad in ("hk3gtl", "sgjourney", "gt_shanhai", "shanhai_dev"):
        assert bad not in raw_db, f"Forbidden pack '{bad}' found in gtl_max16.json!"

    print("PASS GDScript 4.x safety audit & licensing cleanliness check (0 issues)")


if __name__ == "__main__":
    run_max16_physics_sim()
    run_gdscript_safety_audit()
