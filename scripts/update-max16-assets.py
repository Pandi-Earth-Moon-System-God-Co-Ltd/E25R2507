#!/usr/bin/env python3
"""
Update MAX+1..MAX+16 items, circuits, components, fluids, and multiblock machine icons
from the local HK3GTL-1.3.24 texture pack into godot_gtl/assets/icons/ and godot_gtl/data/gtl_max16.json.

Handles:
  - Animated Minecraft vertical sprite strips (crops frame 0: w x w)
  - Pixel-art upscaling (NEAREST for <=32px, LANCZOS for >=64px) to crisp 64x64 RGBA
  - Fluid droplet/capsule masking over HK3GTL fluid textures
  - Multiblock casing + active front overlay compositing for all 41 MAX+1..16 machines
  - Clears template `tint` on items upgraded from grayscale templates to full-color textures
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
HK3_TEX = ROOT / "HK3GTL-1.3.24" / "assets" / "hk3gtl" / "textures"
GODOT_ROOT = ROOT / "godot_gtl"
ITEMS_DIR = GODOT_ROOT / "assets" / "icons" / "items"
MACHINES_DIR = GODOT_ROOT / "assets" / "icons" / "machines"
DB_PATH = GODOT_ROOT / "data" / "gtl_max16.json"
PREVIEW_PATH = Path(r"C:\Users\12635\.gemini\antigravity\brain\d577c140-864c-4c4f-8cbd-7be6f151b665\scratch\max16_assets_preview.png")


def load_frame0(rel_path: str, size: int = 64) -> Image.Image:
    p = HK3_TEX / rel_path
    if not p.is_file():
        raise FileNotFoundError(f"Missing HK3GTL texture: {p}")
    im = Image.open(p).convert("RGBA")
    w, h = im.size
    if h > w and h % w == 0:
        im = im.crop((0, 0, w, w))
    elif w != h:
        s = min(w, h)
        im = im.crop((0, 0, s, s))
    if im.size[0] != size:
        resample = Image.Resampling.NEAREST if im.size[0] <= 32 else Image.Resampling.LANCZOS
        im = im.resize((size, size), resample)
    return im


def make_fluid_icon(rel_path: str, rim_rgb: tuple[int, int, int] = (220, 235, 250)) -> Image.Image:
    """Frame an HK3GTL fluid texture inside a clean rounded glowing capsule (64x64 RGBA)."""
    base = load_frame0(rel_path, 64)
    # Supersampled rounded vial/capsule mask
    ss = 4
    s_hi = 64 * ss
    mask_hi = Image.new("L", (s_hi, s_hi), 0)
    d = ImageDraw.Draw(mask_hi)
    d.rounded_rectangle([6 * ss, 6 * ss, 58 * ss, 58 * ss], radius=18 * ss, fill=255)
    mask = mask_hi.resize((64, 64), Image.Resampling.LANCZOS)

    out = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    clipped = base.copy()
    clipped.putalpha(mask)
    out.alpha_composite(clipped)

    # Crisp glass rim + specular highlight
    rim_hi = Image.new("RGBA", (s_hi, s_hi), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rim_hi)
    rd.rounded_rectangle(
        [6 * ss, 6 * ss, 58 * ss, 58 * ss],
        radius=18 * ss,
        outline=(*rim_rgb, 220),
        width=2 * ss,
    )
    rd.rounded_rectangle(
        [12 * ss, 11 * ss, 30 * ss, 18 * ss],
        radius=4 * ss,
        fill=(255, 255, 255, 115),
    )
    out.alpha_composite(rim_hi.resize((64, 64), Image.Resampling.LANCZOS))
    return out


def make_machine_icon(casing_rel: str, overlay_dir: str, border_rgb: tuple[int, int, int] | None = None) -> Image.Image:
    """Composite a 64x64 HK3GTL machine casing + active front overlay."""
    base = load_frame0(casing_rel, 64)
    ov_dir = HK3_TEX / "block" / "overlay" / overlay_dir
    ov_file = None
    for cand in ("overlay_front_active.png", "overlay_front.png", "front.png"):
        if (ov_dir / cand).is_file():
            ov_file = ov_dir / cand
            break
    if ov_file is None:
        # Try direct file path relative to HK3_TEX
        direct = HK3_TEX / overlay_dir
        if direct.is_file():
            ov_file = direct
        else:
            raise FileNotFoundError(f"No overlay found in {ov_dir}")

    ov = Image.open(ov_file).convert("RGBA")
    w, h = ov.size
    if h > w and h % w == 0:
        ov = ov.crop((0, 0, w, w))
    if ov.size != (64, 64):
        resample = Image.Resampling.NEAREST if ov.size[0] <= 32 else Image.Resampling.LANCZOS
        ov = ov.resize((64, 64), resample)

    out = base.copy()
    out.alpha_composite(ov)
    if border_rgb is not None:
        d = ImageDraw.Draw(out)
        d.rectangle([0, 0, 63, 63], outline=(*border_rgb, 210), width=2)
    return out


def main() -> int:
    if not HK3_TEX.is_dir():
        raise FileNotFoundError(f"HK3GTL-1.3.24 textures not found at {HK3_TEX}")

    ITEMS_DIR.mkdir(parents=True, exist_ok=True)
    MACHINES_DIR.mkdir(parents=True, exist_ok=True)

    db = json.loads(DB_PATH.read_text(encoding="utf-8"))
    items_by_id = {it["id"]: it for it in db["items"]}
    buildings_by_id = {b["id"]: b for b in db["buildings"]}

    updated_items: list[tuple[str, Path]] = []
    updated_machines: list[tuple[str, Path]] = []

    def apply_item_tex(item_id: str, im: Image.Image) -> None:
        if item_id not in items_by_id:
            return
        out_p = ITEMS_DIR / f"{item_id}.png"
        im.save(out_p, "PNG", optimize=True)
        items_by_id[item_id]["icon"] = f"res://assets/icons/items/{item_id}.png"
        items_by_id[item_id].pop("tint", None)
        updated_items.append((item_id, out_p))

    # =========================================================================
    # 1. ALL 128 Super-MAX Components (Abyss/Imaginary/Quantum/Finality 1..4)
    # =========================================================================
    tier_groups = [
        ("abyss",     ["hbv", "hcv", "hdv", "hrv"]),
        ("imaginary", ["qav", "qcv", "qev", "qsv"]),
        ("quantum",   ["icv", "imv", "irv", "iwv"]),
        ("finality",  ["cev", "civ", "wfv", "wsv"]),
    ]
    comp_map = {
        "motor": "electric_motor",
        "piston": "electric_piston",
        "pump": "electric_pump",
        "conveyor": "conveyor_module",
        "robot_arm": "robot_arm",
        "emitter": "emitter",
        "sensor": "sensor",
        "field_generator": "field_generator",
    }
    for family, codes in tier_groups:
        for idx, code in enumerate(codes, start=1):
            for c_key, hk_prefix in comp_map.items():
                iid = f"{family}_{idx}_{c_key}"
                rel = f"item/{family}/components/{hk_prefix}_{code}.png"
                apply_item_tex(iid, load_frame0(rel, 64))

    # =========================================================================
    # 2. ALL 15 Honkai Circuits (ULV .. MAX)
    # =========================================================================
    for tname in ("ulv", "lv", "mv", "hv", "ev", "iv", "luv", "zpm", "uv", "uhv", "uev", "uiv", "uxv", "opv", "max"):
        iid = f"honkai_circuit_{tname}"
        rel = f"item/honkai/circuits/honkai_circuit_{tname}.png"
        apply_item_tex(iid, load_frame0(rel, 64))

    # =========================================================================
    # 3. ALL 16 Stage Circuits + 16 MAX+k Circuits
    # =========================================================================
    step_num = 1
    for family, codes in tier_groups:
        for idx, code in enumerate(codes, start=1):
            # Stage circuit -> processor_mainframe
            apply_item_tex(
                f"{family}_{idx}_circuit",
                load_frame0(f"item/{family}/circuits/{code}_processor_mainframe.png", 64),
            )
            # MAX+k circuit -> computer (distinct silhouette!)
            apply_item_tex(
                f"maxp{step_num}_circuit",
                load_frame0(f"item/{family}/circuits/{code}_computer.png", 64),
            )
            step_num += 1

    # =========================================================================
    # 4. Iconic MAX+1..16 Items, Materials, Cores, Coils & Relics
    # =========================================================================
    direct_item_map = {
        # Stage 1: Abyss / Honkai (MAX+1..+4)
        "raw_honkai_particle":          "item/honkai/raw_honkai_particle.png",
        "honkai_energy_crystal":        "item/honkai/honkai_energy_crystal.png",
        "stabilized_honkai_crystal":    "item/honkai/stabilized_honkai_crystal.png",
        "compressed_honkai_core":       "item/honkai/compressed_honkai_core.png",
        "honkai_fuel_rod":              "item/honkai/dense_honkai_fuel_rod.png",
        "honkai_suppressant":           "item/honkai/honkai_suppressant.png",
        "soulium_precursor_mix":        "item/soulium_nucleation_granule.png",
        "soulium_proto_mass":           "item/stabilized_soulium_proto_mass.png",
        "soulium_ingot":                "item/soulium_ingot.png",
        "oriented_soulium_component":   "item/soulium_anchor_component.png",
        "artifact_void_archives":       "item/abyss/artifact_void_archives.png",
        "abyss_energy_modulator":       "item/abyss/abyss_energy_modulator.png",
        "abyss_data_core":              "item/abyss/abyss_data_core.png",
        "abyss_stable_frame":           "item/abyss/abyss_stable_frame.png",
        "abyss_flux_coil":              "item/abyss/abyss_reactor_core.png",

        # Stage 2: Imaginary (MAX+5..+8)
        "fluid_alloy_ingot":            "item/honkai/fluid_alloy.png",
        "nano_ceramic_plate":           "item/honkai/nano_ceramic.png",
        "phase_transfer_mirror":        "item/honkai/phase_transfer_mirror.png",
        "schicksal_imaginary_core":     "item/honkai/schicksal_imaginary_core.png",
        "anti_entropy_imaginary_core":  "item/honkai/anti_entropy_imaginary_core.png",
        "precivilization_data_frag":    "item/abyss/data_precivilization_fragment.png",
        "imaginary_lattice_casing":     "item/imaginary_anchor_matrix.png",
        "imaginary_weave_core":         "item/multiaxial_worldweave_backplane.png",
        "imaginary_anchor_coil":        "item/triaxial_anchor_interposer.png",

        # Stage 3: Quantum (MAX+9..+12)
        "world_bubble_sample":          "item/stable_simulated_world_bubble.png",
        "einstein_ringmagnet":          "item/honkai/einstein_ringmagnet.png",
        "sc_metal_hydrogen_ingot":      "item/soulium_gradient_foil_pack.png",
        "ancient_will":                 "item/honkai/ancient_will.png",
        "ancient_legacy":               "item/honkai/ancient_legacy.png",
        "divine_key_core":              "item/divine_key_housing.png",
        "quantum_flux_casing":          "item/vacuum_screened_quantum_socket.png",
        "finality_buffer_unit":         "item/honkai/advanced_gaze_buffer_unit.png",
        "quantum_entangle_coil":        "item/differential_resonance_bridge.png",

        # Stage 4: Finality (MAX+13..+16)
        "hyperion_ship_casing":         "item/hyperion_keel_segment.png",
        "finality_dominion_core":       "item/causal_order_dispatch_core.png",
        "civilization_wonder_singularity": "item/civilization_singularity.png",
        "civilization_memory_crystal":  "item/civilization_consensus_archive.png",
        "proof_of_existence_tablet":    "item/civilization_cooperation_archive.png",
        "destiny_thread_bundle":        "item/civilization_cycle_model.png",
        "endgame_resonance_sigil":      "item/civilization_state_checkpoint_core.png",
        "graduation_authority_token":   "item/imitation_hyperion_blueprint.png",
        "finality_convergence_coil":    "item/gravitational_singularity_matrix.png",

        # Core MAX+1..16 Milestone Materials & Cores
        "magmatter_ingot":              "item/soulium_plate.png",
        "eternity_ingot":               "item/honkai/fluid_alloy_block.png",
        "spacetime_singularity":        "item/sealed_real_world_bubble.png",
        "shirabon_ingot":               "item/honkai_crystal_seed.png",
        "supratemporal_engine":         "item/hyperion_thruster_assembly.png",
        "astral_nexus_core":            "item/hyperion_navigation_module.png",
        "spacetime_stasis_core":        "item/bubble_termination_charge.png",
        "hqdm_ingot":                   "item/directional_crystallization_matrix.png",
        "subspace_corridor_core":       "item/hyperion_bridge_module.png",
        "void_essence":                 "item/imitation_void_core.png",
        "rank_derivation_core":         "item/autonomous_fabrication_matrix.png",
        "two_way_foil":                 "item/soulium_data_substrate.png",
        "quantum_weaver_core":          "item/bounded_nano_control_core.png",
        "eternity_module_core":         "item/acousto_optic_tuning_array.png",
        "genesis_singularity":          "item/unstable_simulated_world_bubble.png",
        "max16_omega_crown":            "item/honkai/data_research_package.png",
        "eternity_coil":                "item/abyss/reactor_stabilizer.png",
        "shirabon_coil":                "item/carbon_nanotube_anchoring_mesh.png",
        "hqdm_coil":                    "item/ceramic_magnetic_bearing.png",
        "miracle_crystal":              "item/resonance_texture_seed.png",
        "primordial_coin_sh":           "item/honkai/ancient_legacy.png",
        "finality_agg_hub_core":        "item/abyss/abyss_measurement_array.png",
    }
    for iid, rel in direct_item_map.items():
        apply_item_tex(iid, load_frame0(rel, 64))

    # =========================================================================
    # 5. MAX+1..16 Fluids (clean rounded glass capsule over HK3GTL fluid textures)
    # =========================================================================
    fluid_map = {
        "f_liquid_honkai":          ("block/fluids/fluid.liquid_honkai_energy.png",         (235, 130, 255)),
        "f_abyss_coolant":          ("block/fluids/fluid.honkai_coolant.png",               (110, 215, 255)),
        "f_imaginary_phase_fluid":  ("block/fluids/fluid.imaginary_coupled_honkai_fuel.png",(255, 210, 120)),
        "f_imaginary_lattice_slurry":("block/fluids/fluid.phase_modulation_medium.png",     (180, 160, 255)),
        "f_quantum_sea_fluid":      ("block/fluids/fluid.bubble_confinement_medium.png",    (90, 235, 230)),
        "f_sc_metal_hydrogen":      ("block/fluids/fluid.cryogenic_grid_infiltrant.png",    (140, 230, 255)),
        "f_finality_void_flux":     ("block/fluids/fluid.supercritical_honkai_fuel.png",    (255, 145, 220)),
        "f_grand_convergence_fluid":("block/fluids/fluid.world_stabilization_medium.png",   (255, 240, 170)),
        "f_spatial_fluid":          ("block/fluids/fluid.resonance_growth_solution.png",    (120, 210, 255)),
        "f_miracle_gas":            ("block/fluids/fluid.gaseous_honkai_energy.png",        (255, 220, 130)),
        "f_temporalfluid":          ("block/fluids/fluid.continuity_confined_honkai_fuel.png",(230, 160, 255)),
        "f_primordialmatter":       ("block/fluids/fluid.reconstruction_composition_flux.png",(130, 245, 170)),
        "f_black_dwarf_mtter":      ("block/fluids/fluid.crude_honkai_energy.png",          (140, 150, 175)),
        "f_white_dwarf_mtter":      ("block/fluids/fluid.stabilized_liquid_honkai_energy.png",(245, 248, 255)),
    }
    for fid, (rel, rim) in fluid_map.items():
        apply_item_tex(fid, make_fluid_icon(rel, rim))

    # =========================================================================
    # 6. ALL 41 MAX+1..16 Multiblock Machines (Casing + HK3GTL Active Overlay)
    # =========================================================================
    shell = "block/casings/industrial_controller_shell.png"
    glass = "block/casings/glass_honkai_stabilized.png"
    c_purp = "block/casings/casing_colored_purple.png"
    c_cyan = "block/casings/casing_colored_cyan.png"
    c_blue = "block/casings/casing_colored_blue.png"
    c_mag  = "block/casings/casing_colored_magenta.png"
    c_yel  = "block/casings/casing_colored_yellow.png"
    c_wht  = "block/casings/casing_colored_white.png"
    c_blk  = "block/casings/casing_colored_black.png"
    c_red  = "block/casings/casing_colored_red.png"

    machine_map = {
        # Stage 1: Abyss (MAX+1..+4)
        "soulium_smeltery":              (shell,  "i14_unique_r178", (225, 135, 255)),
        "abyss_research_matrix":         (c_purp, "s01_v2",          (195, 120, 255)),
        "abyss_circuit_foundry":         (shell,  "i15_unique_r178", (180, 130, 255)),
        "void_archives_chamber":         (c_blk,  "s02_unique_r178", (255, 210, 100)),
        "large_honkai_reactor":          (c_mag,  "i21_unique_r178", (255, 110, 210)),
        "primordial_eternal_smelter":    (c_red,  "i16_unique_r178", (255, 165, 95)),
        "antimatter_singularity_gen":    (c_purp, "i22_unique_r178", (220, 120, 255)),
        "forging_heaven_ship":           (c_yel,  "i23_unique_r178", (255, 215, 110)),
        "sea_of_quanta_observatory":     (c_blue, "i24_unique_r178", (95, 195, 255)),

        # Stage 2: Imaginary (MAX+5..+8)
        "imaginary_tree_obs_array":      (c_yel,  "i25_unique_r178", (255, 215, 120)),
        "honkai_phase_purification":     (glass,  "i07_unique_r178", (145, 210, 255)),
        "soulium_superstructure_forge":  (shell,  "i17_unique_r178", (215, 175, 255)),
        "imaginary_circuit_sanctum":     (c_purp, "i18_unique_r178", (210, 145, 255)),
        "hypercube_core_tower":          (c_blk,  "w01_hall",        (165, 195, 255)),
        "imaginary_anchor_device":       (c_blue, "i34_unique_r181", (130, 200, 255)),
        "dual_energy_supply_station":    (c_mag,  "network_injector_appearance_0002_r7", (255, 130, 220)),
        "primordial_causal_matrix":      (c_purp, "w02_appearance_0002_r7", (235, 165, 255)),
        "imaginary_matter_weaver":       (shell,  "i35_unique_r181", (175, 225, 255)),
        "subspace_energy_hub":           (c_cyan, "i36_unique_r181", (100, 235, 245)),
        "microcosm_foundry_supb":        (glass,  "w03_appearance_0002_r7", (255, 220, 130)),
        "imaginary_dream_furnace":       (c_mag,  "w04_appearance_0002_r7", (255, 160, 235)),

        # Stage 3: Quantum (MAX+9..+12)
        "thousand_realms_train":         (c_cyan, "i26_unique_r178", (95, 235, 255)),
        "world_bubble_meltdown":         (c_blue, "i28_unique_r178", (110, 205, 255)),
        "quantum_entangle_computer":     (c_blk,  "s03_unique_r178", (90, 240, 255)),
        "quantum_sc_lattice_factory":    (c_cyan, "i29_unique_r180", (125, 245, 235)),
        "quantum_thought_forge":         (shell,  "i30_unique_r180", (145, 215, 255)),
        "primordial_shaoguang_agg":      (c_yel,  "w05_appearance_0002_r18", (255, 225, 120)),
        "divine_key_gallery":            (c_wht,  "w06_appearance_0002_r18", (255, 210, 115)),
        "quantum_honkai_fusion_ring":    (c_mag,  "i31_unique_r180", (245, 125, 255)),
        "dimension_infinity_gen":        (c_blk,  "i32_unique_r180", (120, 230, 255)),
        "finality_pressure_buffer":      (c_purp, "w07_appearance_0002_r18", (215, 155, 255)),

        # Stage 4: Finality (MAX+13..+16)
        "hyperion_flagship":             (c_wht,  "hyperion_flagship_appearance_0002_r15", (130, 210, 255)),
        "finality_civilization_works":   (c_wht,  "s04_unique_r178", (255, 220, 145)),
        "max16_omega_generator":         (c_blk,  "w15_appearance_0002_r18", (255, 245, 195)),
        "finality_ultimate_forge":       (c_red,  "i42_unique_r182", (255, 185, 110)),
        "honkai_ultimate_fusion_core":   (c_mag,  "i43_unique_r182", (255, 125, 225)),
        "primordial_omega_engine":       (c_yel,  "w10_appearance_0002_r18", (255, 230, 130)),
        "civilization_wonder_sanctum":   (c_wht,  "s05_unique_r178", (255, 235, 165)),
        "destiny_loom_corridor":         (c_purp, "w12_appearance_0002_r18", (235, 175, 255)),
        "grand_convergence_altar":       (c_wht,  "w13_appearance_0002_r18", (255, 240, 175)),
        "graduation_verification_altar": (c_wht,  "w14_appearance_0002_r18", (255, 250, 210)),
    }

    for bid, (casing_rel, ov_dir, border_rgb) in machine_map.items():
        if bid not in buildings_by_id:
            print(f"[WARN] Building id not in db: {bid}")
            continue
        im = make_machine_icon(casing_rel, ov_dir, border_rgb)
        out_p = MACHINES_DIR / f"{bid}.png"
        im.save(out_p, "PNG", optimize=True)
        buildings_by_id[bid]["icon"] = f"res://assets/icons/machines/{bid}.png"
        updated_machines.append((bid, out_p))

    DB_PATH.write_text(json.dumps(db, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    # Build a crisp contact sheet preview of updated machines, circuits, components, items & fluids
    sample_cells: list[tuple[str, Path]] = []
    sample_cells.extend(updated_machines[:16])
    sample_cells.extend([x for x in updated_items if x[0].startswith(("abyss_1_", "imaginary_2_", "quantum_3_", "finality_4_"))][:16])
    sample_cells.extend([x for x in updated_items if x[0].startswith("honkai_circuit_")][:8])
    sample_cells.extend([x for x in updated_items if x[0] in (
        "artifact_void_archives", "soulium_ingot", "schicksal_imaginary_core", "anti_entropy_imaginary_core",
        "world_bubble_sample", "einstein_ringmagnet", "ancient_will", "civilization_wonder_singularity",
        "f_liquid_honkai", "f_abyss_coolant", "f_imaginary_phase_fluid", "f_quantum_sea_fluid",
        "f_finality_void_flux", "f_grand_convergence_fluid", "maxp1_circuit", "maxp16_circuit",
    )][:16])

    cols = 8
    rows = (len(sample_cells) + cols - 1) // cols
    cell = 76
    sheet = Image.new("RGBA", (cols * cell + 24, rows * cell + 24), (244, 246, 250, 255))
    sd = ImageDraw.Draw(sheet)
    for idx, (_name, p) in enumerate(sample_cells):
        r = idx // cols
        c = idx % cols
        x0 = 12 + c * cell + 6
        y0 = 12 + r * cell + 6
        sd.rounded_rectangle([x0 - 4, y0 - 4, x0 + 68, y0 + 68], radius=10, fill=(255, 255, 255, 255), outline=(215, 223, 235, 255))
        icon_im = Image.open(p).convert("RGBA")
        sheet.alpha_composite(icon_im, (x0, y0))
    PREVIEW_PATH.parent.mkdir(parents=True, exist_ok=True)
    sheet.convert("RGB").save(PREVIEW_PATH, "PNG")

    print(f"[OK] Updated {len(updated_items)} MAX+1..16 item/circuit/component/fluid icons from HK3GTL-1.3.24!")
    print(f"[OK] Updated {len(updated_machines)} MAX+1..16 multiblock machine icons from HK3GTL-1.3.24!")
    print(f"[OK] Preview sheet saved to {PREVIEW_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
