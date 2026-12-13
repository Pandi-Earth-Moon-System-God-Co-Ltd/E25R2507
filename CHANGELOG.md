# Changelog

All notable changes to **GTL Infinity Industry (Godot 4)** are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to semantic versioning.

## [1.2.1] - 2026-12-10

### Added
- **In-Game Japanese Localization (`gt_i18n.gd` + `GTData.language_changed`)**:
  - Added live `简体中文 ⇄ 日本語` toggle in Main Menu navigation, Settings panel, and the HUD top bar, persisted to `user://gtl_settings.json`.
  - Localized all UI modules (`MainMenu`, `MainHUD`, `GtMachineGui`, `JeiPanel`, `TechTreePanel`, `StatsPanel`, `MinimapPanel`) and `NodeCanvas` node titles, ports, badges, and live statuses via cached compositional translation covering 5,404 items and 257 buildings.
- **Complete Japanese Documentation & Presentation Suite (`README_ja.md`, `CHANGELOG_ja.md`, `docs_ja/`)**:
  - Added Japanese game proposal, changelog, 3 team weekly reports, 5 individual daily reports, presentation script, and visual Japanese PPTX with Japanese high-DPI charts and embedded PowerPoint speaker notes.

## [1.2.0] - 2026-12-10

### Added
- **Standalone Main Menu (`main_menu.gd`)**: Added an industrial drafting-table title screen featuring Continue, Blank New Game, 3-Slot Save Management, 4 Showcase Blueprints, Settings & Keybindings, and Quit.
- **Unified Industrial Theme (`gt_theme.gd`)**: Built a custom Godot `Theme` using matte gunmetal charcoal, machined steel borders, and amber accents across all widgets (`Button`, `LineEdit`, `OptionButton`, `PopupMenu`, `ProgressBar`, `ScrollBar`, `Tooltip`).
- **Physical Conduit Rendering & VFX (`node_canvas.gd`)**:
  - Smooth damped zoom-to-cursor and camera glide on focus/fit/minimap jump.
  - Dual-pass conduit casing with distinct per-channel visuals: traveling miniature item icons (`item`), pressurized fluid slugs (`fluid`), steam capsules (`steam`), and high-voltage charge dashes (`eu`).
  - 60 FPS interpolated machine progress bars with animated diagonal hatch stripes, rotating miniature gears, craft completion spark bursts & floating item popups, steam puffs, placement/dismantle VFX, and smooth topological auto-layout glide.
- **UI Micro-Animations**: Smooth fade transitions for Main Menu, Right Inspector Dock, Build Sub-Tray, Modals, and Toasts; 60 FPS animated arrow & progress in Machine GUI; smooth damped era glide in Tech Tree.
- **Simulation VFX Signals (`gt_sim.gd`)**: Added `node_crafted`, `node_spawned`, `node_deleted`, `wire_connected`, and `layout_animated`.

### Changed
- **Collision-Free HUD Architecture (`main_hud.gd`)**:
  - Merged top telemetry and session actions into a single full-width 40px industrial header bar; relocated Toasts below the header bar.
  - Consolidated Machine GUI and JEI Lookup into a unified 368px tabbed Right Inspector Dock (`[机器配置 | JEI 配方]`), collapsed by default on start.
  - Made Build Sub-Tray, Bottom-Left Minimap, Warehouse, Stats, Save Slots, and Tech Tree fully responsive across `1024×640` to `4K` with strict `clip_text` and zero out-of-bounds overflow.
- **Blank New Game**: Removed pre-placed starter nodes and wires from `GTSim.new_game()` so players start on a clean blank canvas with starter warehouse materials.
- **De-AI Copy & Palette Cleanup**: Removed decorative emoji clutter and neon-cyan bordered card styling throughout the HUD, Machine GUI, JEI, Tech Tree, Quest Book, Minimap, and Stats panels.

### Fixed
- Fixed GDScript parse error in `gt_sim.gd` (`can_afford` -> `has_cost`) inside `upgrade_node_parallel()`.
- Fixed Godot 4 `set_anchors_preset(PRESET_FULL_RECT)` offset bug that caused `MainMenu` to collapse to `0×0` at startup by switching all full-rect overlays to `set_anchors_and_offsets_preset(PRESET_FULL_RECT)`.
- Fixed `JeiPanel._ready()` forcing itself visible on launch before user interaction.

## [1.1.0] - 2026-12-10

### Added
- Completed full **ULV → MAX+16 (31 voltage tiers)** content pipeline: 5,404 items/fluids, 257 buildings, 10,689 recipes, 23 EBF coils, 37 tech nodes, 25 FTB quest chapters (299 quests), and 25 milestones.
- Added GTL10 advanced systems: Global Wireless EU Grid, Wireless Honkai Dual-Energy, Parallel Control Hatches (1×–1024×), Assembly Line Research Data Hatches (Lv1–Lv4), CWU/t Computation, Cleanroom tiers, and Maintenance.
- Added EMI recursive raw-material calculator in JEI, 60-second Power/Steam throughput charts (`StatsPanel`), interactive radar minimap (`MinimapPanel`), procedural Web/WAV industrial sound synthesizer (`GTSfx`), 3-slot saves with offline catch-up, and `GTLBP1:` clipboard blueprint copy/paste.
- Added `scripts/validate-godot.py` (100% DAG reachability & icon verification) and `scripts/test-godot-max16.py` (5 Hz physics & 64-bit float EU safety audit).

## [1.0.0] - 2026-12-10

### Added
- Initial Godot 4 (`GL Compatibility`) port of GTL Infinity Industry.
- Implemented deterministic 5 Hz node-graph simulation (`GTSim`), data-driven catalog loader (`GTData`), interactive schematic node-wiring canvas (`NodeCanvas`), Machine GUI (`GtMachineGui`), JEI drawer (`JeiPanel`), and Tech Tree (`TechTreePanel`).
