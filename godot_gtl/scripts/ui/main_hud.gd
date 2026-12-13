extends Control
## MainHUD: Industrial Schematic Factory HUD with Integrated Main Menu.
## - Clean, mathematically disjoint layout zones (zero overlap at 1024x640 .. 4K)
## - Full-width 40px top industrial status & command bar
## - Unified tabbed right inspector dock (Machine GUI / JEI Lookup)
## - Compact centered bottom build dock + responsive sub-tray + bottom-left minimap

const GTTheme = preload("res://scripts/ui/gt_theme.gd")
const MainMenuScript = preload("res://scripts/ui/main_menu.gd")
const JeiPanelScript = preload("res://scripts/ui/jei_panel.gd")
const GtMachineGuiScript = preload("res://scripts/ui/gt_machine_gui.gd")
const TechTreePanelScript = preload("res://scripts/ui/tech_tree_panel.gd")
const MinimapPanelScript = preload("res://scripts/ui/minimap_panel.gd")
const StatsPanelScript = preload("res://scripts/ui/stats_panel.gd")
const OnboardingGuideScript = preload("res://scripts/ui/onboarding_guide.gd")

const CATEGORIES := [
	{"id": "source", "label": "矿脉", "fkey": "F1", "icon": "cat_source"},
	{"id": "logistics", "label": "仓库", "fkey": "F2", "icon": "cat_logistics"},
	{"id": "power", "label": "动力", "fkey": "F3", "icon": "cat_power"},
	{"id": "ulv", "label": "蒸汽", "fkey": "F4", "icon": "cat_ulv"},
	{"id": "lv", "label": "单机", "fkey": "F5", "icon": "cat_lv"},
	{"id": "multiblock", "label": "多方块", "fkey": "F6", "icon": "cat_multiblock"},
	{"id": "endgame", "label": "终局", "fkey": "F7", "icon": "cat_endgame"},
]

const TOP_BAR_H := 44.0
const RIGHT_DOCK_W := 368.0
const MINIMAP_W := 206.0
const MINIMAP_H := 178.0

@export var canvas_path: NodePath

var _canvas: Node2D
var _in_menu: bool = true
var _paused_before_menu: bool = false

# Root containers
var _hud_root: Control
var _main_menu: Control

# Top unified industrial header bar
var _top_bar: PanelContainer
var _menu_btn: Button
var _bp_menu: MenuButton
var _btn_layout: Button
var _btn_stats: Button
var _btn_slots: Button
var _btn_guide: Button
var _lang_btn: Button
var _era_label: Label
var _stats_label: Label
var _net_label: Label
var _pause_btn: Button
var _sfx_btn: Button

# Top-left collapsible tracker (Onboarding Guide + Research + Milestones)
var _tl_col: VBoxContainer
var _guide_card: PanelContainer
var _tl_restore_btn: Button
var _res_cap_lbl: Label
var _tl_hide_btn: Button
var _tl_collapsed: bool = false
var _research_box: VBoxContainer
var _ms_toggle_btn: Button
var _ms_scroll: ScrollContainer
var _milestone_box: VBoxContainer
var _ms_expanded: bool = false

# Bottom compact build dock + responsive sub-tray + tooltip
var _bottom_wrap: VBoxContainer
var _active_cat: String = ""
var _dock_collapsed: bool = false
var _sub_unlocked_only: bool = true
var _sub_tier_filter: int = -1 # -1 = all tiers, >=0 = specific voltage tier index
var _current_entries: Array = []
var _sub_panel: PanelContainer
var _sub_title: Label
var _sub_search: LineEdit
var _sub_tier_btn: MenuButton
var _sub_unlock_btn: Button
var _sub_scroll: ScrollContainer
var _sub_bar: HBoxContainer
var _sub_slot_views: Array = []
var _hovered_entry: Dictionary = {}
var _last_unlocked_count: int = -1
var _cat_panel: PanelContainer
var _dock_restore_btn: Button
var _cat_buttons: Dictionary = {}
var _btn_dismantle: Button
var _btn_quest: Button
var _btn_tech: Button
var _btn_ms: Button
var _btn_wh: Button
var _btn_jei: Button
var _sub_hide_btn: Button
var _wh_title_lbl: Label
var _slots_title_lbl: Label

# Floating hover tooltip (anchored above bottom build bar)
var _tooltip_panel: PanelContainer
var _tooltip_icon: TextureRect
var _tooltip_title: Label
var _tooltip_desc: Label
var _tooltip_cost: Label

# Unified Right Inspector Dock (Machine GUI | JEI)
var _right_dock: PanelContainer
var _right_tab: String = "machine" # "machine" | "jei"
var _rtab_machine_btn: Button
var _rtab_jei_btn: Button
var _gt_gui: PanelContainer
var _jei_panel: PanelContainer

# Bottom-left Minimap
var _minimap: PanelContainer
var _minimap_restore_btn: Button
var _minimap_collapsed: bool = true

# Modals
var _modal_layer: Control
var _tech_tree: PanelContainer
var _quest_modal: PanelContainer
var _milestone_modal: PanelContainer
var _stats_panel: PanelContainer
var _slots_modal: PanelContainer
var _slots_box: VBoxContainer
var _bp_modal: PanelContainer
var _bp_title_lbl: Label
var _bp_name_edit: LineEdit
var _bp_desc_edit: LineEdit
var _bp_save_btn: Button
var _bp_import_btn: Button
var _bp_list_box: VBoxContainer
var _warehouse_modal: PanelContainer
var _warehouse_search: LineEdit
var _warehouse_box: VBoxContainer

# Toast & UI transition tweens
var _toast_label: Label
var _toast_timer: float = 0.0
var _ui_accum: float = 0.0
var _tweens: Dictionary = {}


func _ready() -> void:
	if get_window() != null:
		get_window().content_scale_factor = GTData.get_effective_ui_scale()
	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	theme = GTTheme.get_theme()

	if canvas_path != NodePath():
		_canvas = get_node_or_null(canvas_path)
		if _canvas != null and _canvas.has_signal("tool_mode_changed"):
			_canvas.connect("tool_mode_changed", _on_canvas_tool_mode_changed)
		if _canvas != null and _canvas.has_signal("empty_right_click"):
			_canvas.connect("empty_right_click", _close_sub_tray)

	_build_layout()
	resized.connect(_layout_responsive)
	GTSim.state_changed.connect(_on_sim_state_changed)
	GTSim.node_selected.connect(_on_sim_node_selected)
	GTSim.toast_message.connect(_show_toast)
	GTData.language_changed.connect(_on_language_changed)
	GTData.blueprints_changed.connect(_on_blueprints_changed)

	# Start on the clean Main Menu with simulation paused & canvas input disabled
	_in_menu = true
	GTSim.paused = true
	if _canvas != null:
		_canvas.set("input_enabled", false)
	_hud_root.visible = false
	_main_menu.open_menu(false)
	_apply_language()
	_layout_responsive()
	_refresh_all_hud()


func _process(delta: float) -> void:
	if _toast_timer > 0.0:
		_toast_timer -= delta
		if _toast_timer <= 0.0:
			_toast_label.visible = false
			_toast_label.modulate.a = 1.0
		elif _toast_timer < 0.35:
			_toast_label.modulate.a = clampf(_toast_timer / 0.35, 0.0, 1.0)
	if _in_menu:
		return
	_ui_accum += delta
	if _ui_accum >= 0.35:
		_ui_accum = 0.0
		_refresh_top_bar()
		_refresh_research_tracker()
		_refresh_milestones()
		_refresh_system_badges()
		if _guide_card != null and _guide_card.visible:
			_guide_card.call("refresh")
		if _right_dock.visible and _right_tab == "machine":
			_gt_gui.refresh_live()
		if _warehouse_modal.visible:
			_refresh_warehouse()
		if _stats_panel != null and _stats_panel.visible:
			_stats_panel.refresh()
		if _tech_tree.visible:
			_tech_tree.refresh()
		if _quest_modal != null and _quest_modal.visible:
			_quest_modal.refresh()
		if _milestone_modal != null and _milestone_modal.visible:
			_milestone_modal.refresh()


func _fade_in_ctrl(key: String, ctrl: Control, dur: float = 0.20) -> void:
	if ctrl == null:
		return
	if _tweens.has(key):
		var old_tw: Tween = _tweens[key]
		if old_tw != null and old_tw.is_valid():
			old_tw.kill()
	ctrl.pivot_offset = ctrl.size * 0.5
	ctrl.modulate.a = 0.0
	var tw := create_tween().set_parallel(true)
	tw.tween_property(ctrl, "modulate:a", 1.0, dur * 0.75).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_QUAD)
	if key != "hud_root":
		ctrl.scale = Vector2(0.93, 0.93)
		tw.tween_property(ctrl, "scale", Vector2.ONE, dur).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BACK)
	_tweens[key] = tw


func _enter_game(resume_pause: bool = false) -> void:
	_in_menu = false
	_main_menu.close_menu()
	_hud_root.visible = true
	_fade_in_ctrl("hud_root", _hud_root, 0.18)
	if _canvas != null:
		_canvas.set("input_enabled", true)
	GTSim.paused = _paused_before_menu if resume_pause else false
	_layout_responsive()
	_refresh_all_hud()


func _open_main_menu() -> void:
	_close_all_modals()
	if _canvas != null and _canvas.has_method("clear_tool_mode"):
		_canvas.call("clear_tool_mode")
	_paused_before_menu = GTSim.paused
	GTSim.paused = true
	_in_menu = true
	if _canvas != null:
		_canvas.set("input_enabled", false)
	_hud_root.visible = false
	_main_menu.open_menu(true)


func _close_all_modals() -> void:
	if _tech_tree != null:
		_tech_tree.visible = false
	if _quest_modal != null:
		_quest_modal.visible = false
	if _milestone_modal != null:
		_milestone_modal.visible = false
	if _warehouse_modal != null:
		_warehouse_modal.visible = false
	if _stats_panel != null:
		_stats_panel.visible = false
	if _slots_modal != null:
		_slots_modal.visible = false
	if _bp_modal != null:
		_bp_modal.visible = false


func _on_sim_node_selected(nid: String) -> void:
	if _in_menu:
		return
	if nid == "" or not GTSim.nodes.has(nid):
		if _right_tab == "machine":
			_right_dock.visible = false
			_update_right_clearance()
			_refresh_system_badges()
		return
	_gt_gui.show_node(nid)
	_show_right_dock("machine")


func _on_sim_state_changed() -> void:
	if _in_menu:
		if _main_menu != null and _main_menu.visible:
			_main_menu.refresh()
		return
	_refresh_top_bar()
	_refresh_system_badges()
	if _guide_card != null and _guide_card.visible:
		_guide_card.call("refresh")
	if GTSim.unlocked_techs.size() != _last_unlocked_count:
		_last_unlocked_count = GTSim.unlocked_techs.size()
		_refresh_build_sub_bar()
		_refresh_research_tracker()
		_refresh_milestones()
		if _tech_tree.visible:
			_tech_tree.refresh()
		if _quest_modal != null and _quest_modal.visible:
			_quest_modal.refresh()
		if _milestone_modal != null and _milestone_modal.visible:
			_milestone_modal.refresh()
	else:
		_update_sub_bar_live()


func _refresh_all_hud() -> void:
	_last_unlocked_count = GTSim.unlocked_techs.size()
	_refresh_top_bar()
	_refresh_research_tracker()
	_refresh_milestones()
	_refresh_build_sub_bar()
	_refresh_cat_styles()
	_refresh_system_badges()
	if _guide_card != null and _guide_card.visible:
		_guide_card.call("refresh")
	if _tech_tree.visible:
		_tech_tree.refresh()
	if _quest_modal != null and _quest_modal.visible:
		_quest_modal.refresh()
	if _milestone_modal != null and _milestone_modal.visible:
		_milestone_modal.refresh()


func _on_canvas_tool_mode_changed(_mode: String, _kind: String, _ref_id: String) -> void:
	_update_sub_bar_live()
	_refresh_system_badges()


func _unhandled_key_input(event: InputEvent) -> void:
	if not (event is InputEventKey) or not event.pressed or event.echo:
		return
	var k := (event as InputEventKey).keycode

	if _in_menu:
		if k == KEY_ESCAPE and _main_menu._has_entered_session:
			_enter_game(true)
			get_viewport().set_input_as_handled()
		return

	var focus_owner := get_viewport().gui_get_focus_owner()
	if focus_owner is LineEdit or focus_owner is TextEdit:
		if k == KEY_ESCAPE:
			focus_owner.release_focus()
			get_viewport().set_input_as_handled()
		return

	if k == KEY_ESCAPE:
		if _tech_tree.visible:
			_tech_tree.visible = false
			get_viewport().set_input_as_handled()
			return
		if _quest_modal != null and _quest_modal.visible:
			_quest_modal.visible = false
			get_viewport().set_input_as_handled()
			return
		if _milestone_modal != null and _milestone_modal.visible:
			_milestone_modal.visible = false
			get_viewport().set_input_as_handled()
			return
		if _warehouse_modal.visible:
			_warehouse_modal.visible = false
			get_viewport().set_input_as_handled()
			return
		if _stats_panel != null and _stats_panel.visible:
			_stats_panel.visible = false
			get_viewport().set_input_as_handled()
			return
		if _slots_modal != null and _slots_modal.visible:
			_slots_modal.visible = false
			get_viewport().set_input_as_handled()
			return
		if _canvas != null and str(_canvas.get("tool_mode")) != "normal":
			return
		if _active_cat != "":
			_close_sub_tray()
			get_viewport().set_input_as_handled()
			return
		if _right_dock.visible:
			_close_right_dock()
			get_viewport().set_input_as_handled()
			return
		_open_main_menu()
		get_viewport().set_input_as_handled()
		return
	elif k == KEY_Q:
		_toggle_quest_book()
		get_viewport().set_input_as_handled()
	elif k == KEY_T:
		_toggle_tech_tree()
		get_viewport().set_input_as_handled()
	elif k == KEY_K:
		_toggle_milestones()
		get_viewport().set_input_as_handled()
	elif k == KEY_I:
		_toggle_warehouse()
		get_viewport().set_input_as_handled()
	elif k == KEY_J:
		_toggle_jei()
		get_viewport().set_input_as_handled()
	elif k == KEY_C and not (event as InputEventKey).ctrl_pressed:
		_clone_selected_node()
		get_viewport().set_input_as_handled()
	elif k == KEY_P:
		_toggle_stats_panel()
		get_viewport().set_input_as_handled()
	elif k == KEY_L:
		_run_auto_layout()
		get_viewport().set_input_as_handled()
	elif k == KEY_M:
		_set_minimap_collapsed(not _minimap_collapsed)
		GTSfx.play_sfx("click")
		get_viewport().set_input_as_handled()
	elif k == KEY_TAB:
		_set_tl_collapsed(not _tl_collapsed)
		GTSfx.play_sfx("click")
		get_viewport().set_input_as_handled()
	elif k == KEY_SPACE:
		GTSim.paused = not GTSim.paused
		_refresh_top_bar()
		_show_toast("模拟已暂停" if GTSim.paused else "继续模拟")
		get_viewport().set_input_as_handled()
	elif k >= KEY_F1 and k <= KEY_F7:
		var idx: int = int(k - KEY_F1)
		if idx < CATEGORIES.size():
			_select_category(str(CATEGORIES[idx]["id"]))
			get_viewport().set_input_as_handled()
	elif k >= KEY_1 and k <= KEY_9:
		if _sub_panel.visible and not _tech_tree.visible and not _warehouse_modal.visible:
			var idx: int = int(k - KEY_1)
			if idx < _current_entries.size():
				_arm_entry(_current_entries[idx])
				get_viewport().set_input_as_handled()


func _build_layout() -> void:
	_hud_root = Control.new()
	_hud_root.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	_hud_root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_hud_root)

	# =========================================================================
	# 1. Unified Full-Width Top Industrial Status & Command Bar (height: 40px)
	# =========================================================================
	_top_bar = PanelContainer.new()
	_top_bar.anchor_left = 0.0
	_top_bar.anchor_right = 1.0
	_top_bar.anchor_top = 0.0
	_top_bar.anchor_bottom = 0.0
	_top_bar.offset_top = 0
	_top_bar.offset_bottom = TOP_BAR_H
	var tb_st := StyleBoxFlat.new()
	tb_st.bg_color = GTTheme.BG_HEADER
	tb_st.border_color = GTTheme.BORDER_NORMAL
	tb_st.border_width_bottom = 1
	tb_st.content_margin_left = 10
	tb_st.content_margin_right = 10
	tb_st.content_margin_top = 4
	tb_st.content_margin_bottom = 4
	_top_bar.add_theme_stylebox_override("panel", tb_st)
	_hud_root.add_child(_top_bar)

	var top_hb := HBoxContainer.new()
	top_hb.add_theme_constant_override("separation", 8)
	_top_bar.add_child(top_hb)

	_menu_btn = Button.new()
	_menu_btn.text = "主菜单"
	_menu_btn.tooltip_text = "返回主菜单 (Esc)"
	_menu_btn.custom_minimum_size = Vector2(58, 28)
	_menu_btn.add_theme_font_size_override("font_size", 13)
	_menu_btn.pressed.connect(_open_main_menu)
	top_hb.add_child(_menu_btn)

	top_hb.add_child(VSeparator.new())

	_era_label = Label.new()
	_era_label.add_theme_font_size_override("font_size", 12)
	_era_label.add_theme_color_override("font_color", GTTheme.TEXT_AMBER)
	top_hb.add_child(_era_label)

	top_hb.add_child(VSeparator.new())

	_stats_label = Label.new()
	_stats_label.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_stats_label.add_theme_font_size_override("font_size", 13)
	_stats_label.add_theme_color_override("font_color", GTTheme.TEXT_PRIMARY)
	GTTheme.apply_clip(_stats_label)
	top_hb.add_child(_stats_label)

	_net_label = Label.new()
	_net_label.add_theme_font_size_override("font_size", 13)
	_net_label.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
	top_hb.add_child(_net_label)

	top_hb.add_child(VSeparator.new())

	_pause_btn = Button.new()
	_pause_btn.text = "运行中"
	_pause_btn.icon = GTData.get_ui_icon("ui_pause")
	_pause_btn.expand_icon = true
	_pause_btn.custom_minimum_size = Vector2(74, 28)
	_pause_btn.add_theme_font_size_override("font_size", 13)
	_pause_btn.pressed.connect(func():
		GTSim.paused = not GTSim.paused
		_refresh_top_bar()
	)
	top_hb.add_child(_pause_btn)

	_bp_menu = MenuButton.new()
	_bp_menu.text = "蓝图 ▾"
	_bp_menu.icon = GTData.get_ui_icon("ui_demo")
	_bp_menu.expand_icon = true
	_bp_menu.flat = false
	_bp_menu.custom_minimum_size = Vector2(96, 28)
	_bp_menu.add_theme_font_size_override("font_size", 13)
	var bp_pop := _bp_menu.get_popup()
	bp_pop.id_pressed.connect(_on_bp_menu_id)
	_rebuild_bp_menu()
	top_hb.add_child(_bp_menu)

	_btn_layout = _add_small_btn(top_hb, "整理", "按产线拓扑自动整理节点 (L)", _run_auto_layout)
	_btn_stats = _add_small_btn(top_hb, "统计", "电网与产能统计面板 (P)", _toggle_stats_panel)
	_btn_slots = _add_small_btn(top_hb, "存档", "多槽位存档管理", _toggle_slots_modal)
	_btn_guide = _add_small_btn(top_hb, "引导", "展开或隐藏新手步骤引导", _toggle_onboarding_guide)

	_sfx_btn = Button.new()
	_sfx_btn.text = "音效开"
	_sfx_btn.tooltip_text = "开关操作提示音效"
	_sfx_btn.custom_minimum_size = Vector2(54, 28)
	_sfx_btn.add_theme_font_size_override("font_size", 13)
	_sfx_btn.pressed.connect(func():
		GTSfx.muted = not GTSfx.muted
		_sfx_btn.text = GTData.tr_ui("静音" if GTSfx.muted else "音效开")
		if not GTSfx.muted:
			GTSfx.play_sfx("click")
	)
	top_hb.add_child(_sfx_btn)

	_lang_btn = Button.new()
	_lang_btn.text = "中/日"
	_lang_btn.tooltip_text = "切换中文 / 日本語"
	_lang_btn.custom_minimum_size = Vector2(46, 28)
	_lang_btn.add_theme_font_size_override("font_size", 13)
	_lang_btn.pressed.connect(func():
		GTSfx.play_sfx("click")
		GTData.toggle_lang()
	)
	top_hb.add_child(_lang_btn)

	# =========================================================================
	# 2. Top-Left Collapsible Research & Milestone Tracker (width: 264px)
	# =========================================================================
	_tl_col = VBoxContainer.new()
	_tl_col.offset_left = 10
	_tl_col.offset_top = TOP_BAR_H + 8
	_tl_col.offset_right = 282
	_tl_col.add_theme_constant_override("separation", 6)
	_tl_col.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_hud_root.add_child(_tl_col)

	_guide_card = OnboardingGuideScript.new()
	_guide_card.arm_building_requested.connect(_arm_building_by_id)
	_guide_card.arm_deposit_requested.connect(_arm_deposit_by_id)
	_guide_card.open_quest_requested.connect(_toggle_quest_book)
	_guide_card.open_tech_requested.connect(func(tid: String):
		_close_all_modals()
		_tech_tree.open_panel(tid)
		_fade_in_ctrl("tech_tree", _tech_tree, 0.20)
	)
	_guide_card.open_jei_requested.connect(_open_jei_item)
	_guide_card.dismiss_requested.connect(func(): _refresh_system_badges())
	_tl_col.add_child(_guide_card)

	var res_panel := PanelContainer.new()
	res_panel.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_PANEL, GTTheme.BORDER_NORMAL, 2, 10, 8, 12))
	_tl_col.add_child(res_panel)

	var res_outer := VBoxContainer.new()
	res_outer.add_theme_constant_override("separation", 5)
	res_panel.add_child(res_outer)

	var res_top := HBoxContainer.new()
	res_top.add_theme_constant_override("separation", 4)
	res_outer.add_child(res_top)

	_res_cap_lbl = Label.new()
	_res_cap_lbl.text = "当前研发目标"
	_res_cap_lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_res_cap_lbl.add_theme_font_size_override("font_size", 13)
	_res_cap_lbl.add_theme_color_override("font_color", GTTheme.TEXT_MUTED)
	res_top.add_child(_res_cap_lbl)

	_tl_hide_btn = Button.new()
	_tl_hide_btn.text = "收起"
	_tl_hide_btn.tooltip_text = "折叠左侧面板 (Tab)"
	_tl_hide_btn.add_theme_font_size_override("font_size", 12)
	GTTheme.apply_button_variant(_tl_hide_btn, "ghost")
	_tl_hide_btn.pressed.connect(func():
		_set_tl_collapsed(true)
		GTSfx.play_sfx("click")
	)
	res_top.add_child(_tl_hide_btn)

	_research_box = VBoxContainer.new()
	_research_box.add_theme_constant_override("separation", 4)
	res_outer.add_child(_research_box)

	# Collapsible Milestone Card
	var ms_panel := PanelContainer.new()
	ms_panel.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_PANEL, GTTheme.BORDER_SUBTLE, 1, 8, 5))
	_tl_col.add_child(ms_panel)

	var ms_vb := VBoxContainer.new()
	ms_vb.add_theme_constant_override("separation", 4)
	ms_panel.add_child(ms_vb)

	_ms_toggle_btn = Button.new()
	_ms_toggle_btn.alignment = HORIZONTAL_ALIGNMENT_LEFT
	_ms_toggle_btn.add_theme_font_size_override("font_size", 13)
	GTTheme.apply_button_variant(_ms_toggle_btn, "ghost")
	GTTheme.apply_clip(_ms_toggle_btn)
	_ms_toggle_btn.pressed.connect(func():
		_ms_expanded = not _ms_expanded
		_ms_scroll.visible = _ms_expanded
		_refresh_milestones()
	)
	ms_vb.add_child(_ms_toggle_btn)

	_ms_scroll = ScrollContainer.new()
	_ms_scroll.custom_minimum_size = Vector2(0, 136)
	_ms_scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	_ms_scroll.visible = _ms_expanded
	ms_vb.add_child(_ms_scroll)

	_milestone_box = VBoxContainer.new()
	_milestone_box.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_milestone_box.add_theme_constant_override("separation", 2)
	_ms_scroll.add_child(_milestone_box)

	# Compact restore pill when left column is collapsed
	_tl_restore_btn = Button.new()
	_tl_restore_btn.visible = false
	_tl_restore_btn.offset_left = 10
	_tl_restore_btn.offset_top = TOP_BAR_H + 8
	_tl_restore_btn.offset_right = 152
	_tl_restore_btn.offset_bottom = TOP_BAR_H + 36
	_tl_restore_btn.alignment = HORIZONTAL_ALIGNMENT_LEFT
	_tl_restore_btn.text = "展开研发追踪 (Tab)"
	_tl_restore_btn.add_theme_font_size_override("font_size", 13)
	_tl_restore_btn.pressed.connect(func():
		_set_tl_collapsed(false)
		GTSfx.play_sfx("click")
	)
	_hud_root.add_child(_tl_restore_btn)

	# =========================================================================
	# 3. Unified Tabbed Right Inspector Dock (Machine GUI | JEI Lookup)
	# =========================================================================
	_right_dock = PanelContainer.new()
	_right_dock.visible = false
	_right_dock.clip_contents = true
	_right_dock.anchor_left = 1.0
	_right_dock.anchor_right = 1.0
	_right_dock.anchor_top = 0.0
	_right_dock.anchor_bottom = 1.0
	_right_dock.offset_left = -(RIGHT_DOCK_W + 10.0)
	_right_dock.offset_right = -10.0
	_right_dock.offset_top = TOP_BAR_H + 8.0
	_right_dock.offset_bottom = -64.0
	_right_dock.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_PANEL, GTTheme.BORDER_STRONG, 1, 8, 8))
	_hud_root.add_child(_right_dock)

	var rd_vb := VBoxContainer.new()
	rd_vb.add_theme_constant_override("separation", 6)
	_right_dock.add_child(rd_vb)

	var rd_tabs := HBoxContainer.new()
	rd_tabs.add_theme_constant_override("separation", 4)
	rd_vb.add_child(rd_tabs)

	_rtab_machine_btn = Button.new()
	_rtab_machine_btn.text = "机器配置"
	_rtab_machine_btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_rtab_machine_btn.custom_minimum_size = Vector2(0, 28)
	_rtab_machine_btn.add_theme_font_size_override("font_size", 12)
	_rtab_machine_btn.pressed.connect(func(): _show_right_dock("machine"))
	rd_tabs.add_child(_rtab_machine_btn)

	_rtab_jei_btn = Button.new()
	_rtab_jei_btn.text = "JEI 配方 (J)"
	_rtab_jei_btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_rtab_jei_btn.custom_minimum_size = Vector2(0, 28)
	_rtab_jei_btn.add_theme_font_size_override("font_size", 12)
	_rtab_jei_btn.pressed.connect(func(): _show_right_dock("jei"))
	rd_tabs.add_child(_rtab_jei_btn)

	var rd_close := Button.new()
	rd_close.text = "×"
	rd_close.tooltip_text = "关闭右侧面板"
	rd_close.custom_minimum_size = Vector2(28, 28)
	rd_close.add_theme_font_size_override("font_size", 13)
	rd_close.pressed.connect(_close_right_dock)
	rd_tabs.add_child(rd_close)

	rd_vb.add_child(HSeparator.new())

	_gt_gui = GtMachineGuiScript.new()
	_gt_gui.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_gt_gui.size_flags_vertical = Control.SIZE_EXPAND_FILL
	_gt_gui.inspect_item_requested.connect(_open_jei_item)
	_gt_gui.close_requested.connect(_close_right_dock)
	rd_vb.add_child(_gt_gui)

	_jei_panel = JeiPanelScript.new()
	_jei_panel.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_jei_panel.size_flags_vertical = Control.SIZE_EXPAND_FILL
	_jei_panel.visible = false
	rd_vb.add_child(_jei_panel)

	# =========================================================================
	# 4. Bottom-Center Compact Industrial Build Dock + Responsive Sub-Tray
	# =========================================================================
	_bottom_wrap = VBoxContainer.new()
	_bottom_wrap.anchor_left = 0.5
	_bottom_wrap.anchor_right = 0.5
	_bottom_wrap.anchor_top = 1.0
	_bottom_wrap.anchor_bottom = 1.0
	_bottom_wrap.offset_left = -460
	_bottom_wrap.offset_right = 460
	_bottom_wrap.offset_top = -270
	_bottom_wrap.offset_bottom = -8
	_bottom_wrap.alignment = BoxContainer.ALIGNMENT_END
	_bottom_wrap.add_theme_constant_override("separation", 5)
	_bottom_wrap.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_hud_root.add_child(_bottom_wrap)

	# 4a. Non-blocking Hover Tooltip (detached from _bottom_wrap so showing/hiding NEVER shifts the build dock!)
	_tooltip_panel = PanelContainer.new()
	_tooltip_panel.visible = false
	_tooltip_panel.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_tooltip_panel.anchor_left = 0.5
	_tooltip_panel.anchor_right = 0.5
	_tooltip_panel.anchor_top = 1.0
	_tooltip_panel.anchor_bottom = 1.0
	_tooltip_panel.grow_horizontal = Control.GROW_DIRECTION_BOTH
	_tooltip_panel.grow_vertical = Control.GROW_DIRECTION_BEGIN
	_tooltip_panel.offset_left = -220
	_tooltip_panel.offset_right = 220
	_tooltip_panel.offset_top = -250
	_tooltip_panel.offset_bottom = -188
	_tooltip_panel.custom_minimum_size = Vector2(400, 0)
	_tooltip_panel.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_PANEL, GTTheme.BORDER_STRONG, 2, 12, 9, 12))
	_hud_root.add_child(_tooltip_panel)

	var t_hb := HBoxContainer.new()
	t_hb.mouse_filter = Control.MOUSE_FILTER_IGNORE
	t_hb.add_theme_constant_override("separation", 10)
	_tooltip_panel.add_child(t_hb)

	_tooltip_icon = TextureRect.new()
	_tooltip_icon.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_tooltip_icon.custom_minimum_size = Vector2(38, 38)
	_tooltip_icon.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_tooltip_icon.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	t_hb.add_child(_tooltip_icon)

	var t_vb := VBoxContainer.new()
	t_vb.mouse_filter = Control.MOUSE_FILTER_IGNORE
	t_vb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	t_vb.add_theme_constant_override("separation", 2)
	t_hb.add_child(t_vb)

	_tooltip_title = Label.new()
	_tooltip_title.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_tooltip_title.add_theme_font_size_override("font_size", 12)
	_tooltip_title.add_theme_color_override("font_color", GTTheme.TEXT_PRIMARY)
	t_vb.add_child(_tooltip_title)

	_tooltip_desc = Label.new()
	_tooltip_desc.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_tooltip_desc.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_tooltip_desc.add_theme_font_size_override("font_size", 13)
	_tooltip_desc.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
	t_vb.add_child(_tooltip_desc)

	_tooltip_cost = Label.new()
	_tooltip_cost.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_tooltip_cost.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_tooltip_cost.add_theme_font_size_override("font_size", 13)
	t_vb.add_child(_tooltip_cost)

	# 4b. Upper Sub-Items Build Tray (expands on F1-F7, dynamically sized to fit screen)
	_sub_panel = PanelContainer.new()
	_sub_panel.visible = false
	_sub_panel.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	_sub_panel.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_PANEL, GTTheme.BORDER_STRONG, 1, 8, 6))
	_bottom_wrap.add_child(_sub_panel)

	var sub_vb := VBoxContainer.new()
	sub_vb.add_theme_constant_override("separation", 5)
	_sub_panel.add_child(sub_vb)

	var sub_hdr := HBoxContainer.new()
	sub_hdr.add_theme_constant_override("separation", 6)
	sub_vb.add_child(sub_hdr)

	_sub_title = Label.new()
	_sub_title.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_sub_title.add_theme_font_size_override("font_size", 13)
	_sub_title.add_theme_color_override("font_color", GTTheme.TEXT_AMBER)
	GTTheme.apply_clip(_sub_title)
	sub_hdr.add_child(_sub_title)

	_sub_search = LineEdit.new()
	_sub_search.placeholder_text = "筛选设备..."
	_sub_search.custom_minimum_size = Vector2(124, 24)
	_sub_search.clear_button_enabled = true
	_sub_search.add_theme_font_size_override("font_size", 13)
	_sub_search.text_changed.connect(func(_t: String): _refresh_build_sub_bar())
	sub_hdr.add_child(_sub_search)

	_sub_tier_btn = MenuButton.new()
	_sub_tier_btn.text = "阶段: 全部 ▾"
	_sub_tier_btn.flat = false
	_sub_tier_btn.custom_minimum_size = Vector2(92, 24)
	_sub_tier_btn.add_theme_font_size_override("font_size", 12)
	_sub_tier_btn.get_popup().id_pressed.connect(func(tid: int):
		GTSfx.play_sfx("click")
		_sub_tier_filter = -1 if tid >= 999 else tid
		_refresh_build_sub_bar()
	)
	sub_hdr.add_child(_sub_tier_btn)

	_sub_unlock_btn = Button.new()
	_sub_unlock_btn.text = "仅已解锁"
	_sub_unlock_btn.add_theme_font_size_override("font_size", 12)
	GTTheme.apply_button_variant(_sub_unlock_btn, "active")
	_sub_unlock_btn.pressed.connect(func():
		GTSfx.play_sfx("click")
		_sub_unlocked_only = not _sub_unlocked_only
		var is_ja_u := (GTData.lang == "ja")
		_sub_unlock_btn.text = ("解放済のみ" if is_ja_u else "仅已解锁") if _sub_unlocked_only else ("未解放も表示" if is_ja_u else "含未解锁")
		GTTheme.apply_button_variant(_sub_unlock_btn, "active" if _sub_unlocked_only else "neutral")
		_sub_tier_filter = -1
		_refresh_build_sub_bar()
	)
	sub_hdr.add_child(_sub_unlock_btn)

	_sub_hide_btn = Button.new()
	_sub_hide_btn.text = "收起"
	_sub_hide_btn.tooltip_text = "收起子栏 (Esc / 右键)"
	_sub_hide_btn.add_theme_font_size_override("font_size", 12)
	GTTheme.apply_button_variant(_sub_hide_btn, "ghost")
	_sub_hide_btn.pressed.connect(_close_sub_tray)
	sub_hdr.add_child(_sub_hide_btn)

	_sub_scroll = ScrollContainer.new()
	_sub_scroll.custom_minimum_size = Vector2(720, 74)
	_sub_scroll.vertical_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	_sub_scroll.gui_input.connect(_on_sub_scroll_input)
	sub_vb.add_child(_sub_scroll)

	_sub_bar = HBoxContainer.new()
	_sub_bar.add_theme_constant_override("separation", 4)
	_sub_scroll.add_child(_sub_bar)

	# 4c. Compact Single-Row Category & System Dock (~740px wide, clear of minimap!)
	_cat_panel = PanelContainer.new()
	_cat_panel.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	_cat_panel.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_HEADER, GTTheme.BORDER_STRONG, 1, 6, 5))
	_bottom_wrap.add_child(_cat_panel)

	var cat_hb := HBoxContainer.new()
	cat_hb.add_theme_constant_override("separation", 4)
	cat_hb.alignment = BoxContainer.ALIGNMENT_CENTER
	_cat_panel.add_child(cat_hb)

	for cdef in CATEGORIES:
		var cid: String = str(cdef["id"])
		var b := _make_dock_button(str(cdef["label"]), str(cdef["fkey"]), GTData.get_ui_icon(str(cdef["icon"])), 58)
		b.pressed.connect(func(): _select_category(cid))
		cat_hb.add_child(b)
		_cat_buttons[cid] = b

	cat_hb.add_child(VSeparator.new())

	_btn_dismantle = _make_dock_button("拆除", "X", GTData.get_ui_icon("ui_dismantle"), 54)
	_btn_dismantle.pressed.connect(func():
		if _canvas != null and _canvas.has_method("toggle_dismantle"):
			_canvas.call("toggle_dismantle")
	)
	cat_hb.add_child(_btn_dismantle)

	_btn_quest = _make_dock_button("任务", "Q", GTData.get_ui_icon("ui_quest"), 56)
	_btn_quest.pressed.connect(_toggle_quest_book)
	cat_hb.add_child(_btn_quest)

	_btn_tech = _make_dock_button("科技", "T", GTData.get_ui_icon("ui_tech"), 54)
	_btn_tech.pressed.connect(_toggle_tech_tree)
	cat_hb.add_child(_btn_tech)

	_btn_ms = _make_dock_button("里程", "K", GTData.get_ui_icon("ui_demo"), 56)
	_btn_ms.pressed.connect(_toggle_milestones)
	cat_hb.add_child(_btn_ms)

	_btn_wh = _make_dock_button("仓库", "I", GTData.get_ui_icon("ui_warehouse"), 54)
	_btn_wh.pressed.connect(_toggle_warehouse)
	cat_hb.add_child(_btn_wh)

	_btn_jei = _make_dock_button("JEI", "J", GTData.get_ui_icon("ui_jei"), 52)
	_btn_jei.pressed.connect(_toggle_jei)
	cat_hb.add_child(_btn_jei)

	var fold_btn := Button.new()
	fold_btn.text = "▾"
	fold_btn.tooltip_text = "收起底部建造栏"
	fold_btn.custom_minimum_size = Vector2(24, 40)
	fold_btn.add_theme_font_size_override("font_size", 13)
	fold_btn.pressed.connect(func(): _set_dock_collapsed(true))
	cat_hb.add_child(fold_btn)

	_dock_restore_btn = Button.new()
	_dock_restore_btn.visible = false
	_dock_restore_btn.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	_dock_restore_btn.text = "展开建造栏 (F1–F7)"
	_dock_restore_btn.custom_minimum_size = Vector2(156, 26)
	_dock_restore_btn.add_theme_font_size_override("font_size", 13)
	_dock_restore_btn.pressed.connect(func(): _set_dock_collapsed(false))
	_bottom_wrap.add_child(_dock_restore_btn)

	# 4d. Bottom-Left Minimap (width 206px, strictly clear of centered dock)
	_minimap = MinimapPanelScript.new()
	_minimap.canvas_ref = _canvas
	_minimap.visible = not _minimap_collapsed
	_minimap.anchor_left = 0.0
	_minimap.anchor_right = 0.0
	_minimap.anchor_top = 1.0
	_minimap.anchor_bottom = 1.0
	_minimap.offset_left = 10
	_minimap.offset_right = 10 + MINIMAP_W
	_minimap.offset_top = -(10 + MINIMAP_H)
	_minimap.offset_bottom = -10
	_minimap.collapse_requested.connect(func():
		_set_minimap_collapsed(true)
		GTSfx.play_sfx("click")
	)
	_hud_root.add_child(_minimap)

	_minimap_restore_btn = Button.new()
	_minimap_restore_btn.visible = _minimap_collapsed
	_minimap_restore_btn.text = "小地图 (M)"
	_minimap_restore_btn.anchor_left = 0.0
	_minimap_restore_btn.anchor_right = 0.0
	_minimap_restore_btn.anchor_top = 1.0
	_minimap_restore_btn.anchor_bottom = 1.0
	_minimap_restore_btn.offset_left = 10
	_minimap_restore_btn.offset_right = 114
	_minimap_restore_btn.offset_top = -36
	_minimap_restore_btn.offset_bottom = -10
	_minimap_restore_btn.add_theme_font_size_override("font_size", 13)
	_minimap_restore_btn.pressed.connect(func():
		_set_minimap_collapsed(false)
		GTSfx.play_sfx("click")
	)
	_hud_root.add_child(_minimap_restore_btn)

	# =========================================================================
	# 5. Modals Layer (Tech Tree, Warehouse, Stats, Save Slots)
	# =========================================================================
	_modal_layer = Control.new()
	_modal_layer.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	_modal_layer.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_hud_root.add_child(_modal_layer)

	_tech_tree = TechTreePanelScript.new()
	_tech_tree.panel_mode = "tech"
	_tech_tree.inspect_item_requested.connect(_open_jei_item)
	_tech_tree.track_tech_requested.connect(func(_tid: String): _refresh_research_tracker())
	_tech_tree.build_machine_requested.connect(_arm_building_by_id)
	_modal_layer.add_child(_tech_tree)

	_quest_modal = TechTreePanelScript.new()
	_quest_modal.panel_mode = "quest"
	_quest_modal.inspect_item_requested.connect(_open_jei_item)
	_quest_modal.build_machine_requested.connect(_arm_building_by_id)
	_modal_layer.add_child(_quest_modal)

	_milestone_modal = TechTreePanelScript.new()
	_milestone_modal.panel_mode = "milestone"
	_milestone_modal.inspect_item_requested.connect(_open_jei_item)
	_milestone_modal.build_machine_requested.connect(_arm_building_by_id)
	_modal_layer.add_child(_milestone_modal)

	_warehouse_modal = _make_warehouse_modal()
	_warehouse_box = _warehouse_modal.get_meta("body") as VBoxContainer

	_stats_panel = StatsPanelScript.new()
	_stats_panel.inspect_item_requested.connect(_open_jei_item)
	_modal_layer.add_child(_stats_panel)

	_slots_modal = _make_slots_modal()
	_slots_box = _slots_modal.get_meta("body") as VBoxContainer

	_bp_modal = _make_bp_modal()

	# =========================================================================
	# 6. Toast Banner (safely below the 40px top bar, centered)
	# =========================================================================
	_toast_label = Label.new()
	_toast_label.anchor_left = 0.5
	_toast_label.anchor_right = 0.5
	_toast_label.offset_left = -240
	_toast_label.offset_right = 240
	_toast_label.offset_top = TOP_BAR_H + 8
	_toast_label.offset_bottom = TOP_BAR_H + 38
	_toast_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_toast_label.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	_toast_label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_toast_label.visible = false
	_toast_label.add_theme_font_size_override("font_size", 12)
	_toast_label.add_theme_color_override("font_color", GTTheme.TEXT_PRIMARY)
	_toast_label.add_theme_stylebox_override("normal", GTTheme.panel_box(GTTheme.BG_PANEL, GTTheme.ACCENT_AMBER, 2, 14, 6, 12))
	_hud_root.add_child(_toast_label)

	# =========================================================================
	# 7. Main Menu Overlay (topmost layer)
	# =========================================================================
	_main_menu = MainMenuScript.new()
	_main_menu.continue_game_requested.connect(func():
		_enter_game(_main_menu._has_entered_session)
	)
	_main_menu.new_game_requested.connect(func():
		GTSim.new_game()
		GTSim.selected_node_id = ""
		_close_right_dock()
		if _guide_card != null:
			_guide_card.call("set_dismissed", false)
		_set_tl_collapsed(false)
		_enter_game(false)
		if _canvas != null and _canvas.has_method("fit_all_nodes"):
			_canvas.call("fit_all_nodes")
	)
	_main_menu.load_slot_requested.connect(func(slot_idx: int):
		if GTSim.load_game(slot_idx):
			_close_right_dock()
			_enter_game(false)
			if _canvas != null and _canvas.has_method("fit_all_nodes"):
				_canvas.call("fit_all_nodes")
	)
	_main_menu.deploy_demo_requested.connect(func(demo_id: int):
		_deploy_demo_by_id(demo_id)
		_close_right_dock()
		_enter_game(false)
	)
	_main_menu.deploy_custom_bp_requested.connect(func(bp_id: String):
		_close_right_dock()
		_enter_game(_main_menu._has_entered_session)
		_deploy_custom_bp_by_id(bp_id)
	)
	add_child(_main_menu)


func _deploy_demo_by_id(id: int) -> void:
	if id == 0:
		GTSim.deploy_demo_schematic()
		if _canvas != null and _canvas.has_method("focus_world"):
			_canvas.call("focus_world", Vector2(540, 340))
	elif id == 1:
		GTSim.deploy_mv_petro_showcase()
		if _canvas != null and _canvas.has_method("focus_world"):
			_canvas.call("focus_world", Vector2(760, 840))
	elif id == 2:
		GTSim.deploy_uv_fusion_showcase()
		if _canvas != null and _canvas.has_method("focus_world"):
			_canvas.call("focus_world", Vector2(780, -280))
	elif id == 3:
		GTSim.deploy_max16_showcase()
		if _canvas != null and _canvas.has_method("focus_world"):
			_canvas.call("focus_world", Vector2(780, 1280))


func _on_blueprints_changed() -> void:
	_rebuild_bp_menu()
	if _bp_modal != null and _bp_modal.visible:
		_refresh_bp_modal()
	if _main_menu != null and _main_menu.visible:
		_main_menu.refresh()


func _rebuild_bp_menu() -> void:
	if _bp_menu == null:
		return
	var is_ja := (GTData.lang == "ja")
	var pop := _bp_menu.get_popup()
	pop.clear()
	pop.add_item("カスタム設計図を管理 / 追加…" if is_ja else "管理自定义蓝图 / 新增蓝图…", 100)
	pop.add_item("現在の選択・工場を設計図に保存" if is_ja else "快速保存选中 / 当前工厂为蓝图", 101)
	if not GTData.custom_blueprints.is_empty():
		pop.add_separator("マイ設計図" if is_ja else "我的自定义蓝图")
		for i in range(GTData.custom_blueprints.size()):
			var bp: Dictionary = GTData.custom_blueprints[i]
			var bname: String = str(bp.get("name", "Blueprint"))
			var ncnt: int = int(bp.get("node_count", 0))
			var lbl: String = ("★ %s (%d ノード)" if is_ja else "★ %s (%d 节点)") % [bname, ncnt]
			pop.add_item(lbl, 200 + i)
	pop.add_separator("サンプル設計図" if is_ja else "官方示范蓝图")
	pop.add_item(GTData.tr_ui("ULV — LV 基础四线示范"), 0)
	pop.add_item(GTData.tr_ui("MV — HV 石化乙烯 / PTFE 示范"), 1)
	pop.add_item(GTData.tr_ui("LuV — UV 核聚变中子素示范"), 2)
	pop.add_item(GTData.tr_ui("MAX+16 超限终局示范"), 3)


func _on_bp_menu_id(id: int) -> void:
	GTSfx.play_sfx("click")
	if id == 100:
		_toggle_bp_modal()
	elif id == 101:
		_quick_save_current_blueprint()
	elif id >= 200:
		var idx: int = id - 200
		if idx >= 0 and idx < GTData.custom_blueprints.size():
			var bp: Dictionary = GTData.custom_blueprints[idx]
			_deploy_custom_bp_by_id(str(bp.get("id", "")))
	else:
		_deploy_demo_by_id(id)


func _collect_canvas_bp_ids() -> Array:
	var ids: Array = []
	if _canvas != null and _canvas.has_method("get_selected_node_ids"):
		var sel_raw: Variant = _canvas.call("get_selected_node_ids")
		if typeof(sel_raw) == TYPE_ARRAY:
			ids = sel_raw
	if ids.is_empty():
		for k in GTSim.nodes.keys():
			ids.append(str(k))
	return ids


func _quick_save_current_blueprint(custom_name: String = "", custom_desc: String = "") -> bool:
	var is_ja := (GTData.lang == "ja")
	var ids: Array = _collect_canvas_bp_ids()
	if ids.is_empty():
		_show_toast("キャンバスにノードがありません。先に設備を配置してください。" if is_ja else "当前画布没有节点，请先建造至少一个设备再保存蓝图")
		return false
	var bp_str: String = GTSim.export_blueprint_string(ids)
	if bp_str == "":
		return false
	var entry: Dictionary = GTData.add_custom_blueprint(custom_name, bp_str, custom_desc)
	if entry.is_empty():
		return false
	GTSfx.play_sfx("build")
	var msg_fmt: String = "設計図を保存しました：%s（%d ノード）" if is_ja else "已保存自定义蓝图：%s（%d 个节点）"
	_show_toast(msg_fmt % [str(entry.get("name", "")), int(entry.get("node_count", 0))])
	return true


func _deploy_custom_bp_by_id(bp_id: String) -> void:
	var is_ja := (GTData.lang == "ja")
	var bp: Dictionary = GTData.get_custom_blueprint(bp_id)
	if bp.is_empty():
		_show_toast("設計図が見つかりません" if is_ja else "未找到该自定义蓝图")
		return
	var anchor := Vector2(540, 340)
	if _canvas != null and _canvas.has_method("get_view_center_world"):
		var c_raw: Variant = _canvas.call("get_view_center_world")
		if typeof(c_raw) == TYPE_VECTOR2:
			anchor = c_raw
	var spawned: Array = GTSim.paste_blueprint_string(str(bp.get("data", "")), anchor)
	if not spawned.is_empty():
		if _canvas != null and _canvas.has_method("select_nodes"):
			_canvas.call("select_nodes", spawned)
		GTSfx.play_sfx("build")
		var msg_fmt: String = "設計図「%s」を配置しました（%d ノード）" if is_ja else "已部署自定义蓝图「%s」（%d 个节点）"
		_show_toast(msg_fmt % [str(bp.get("name", "")), spawned.size()])


func _make_bp_modal() -> PanelContainer:
	var p := PanelContainer.new()
	p.visible = false
	p.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_PANEL, GTTheme.BORDER_STRONG, 2, 14, 12, 14))
	_modal_layer.add_child(p)

	var vb := VBoxContainer.new()
	vb.add_theme_constant_override("separation", 10)
	p.add_child(vb)

	var hb := HBoxContainer.new()
	vb.add_child(hb)
	_bp_title_lbl = Label.new()
	_bp_title_lbl.text = "自定义蓝图库管理"
	_bp_title_lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_bp_title_lbl.add_theme_font_size_override("font_size", 15)
	_bp_title_lbl.add_theme_color_override("font_color", GTTheme.TEXT_AMBER)
	hb.add_child(_bp_title_lbl)
	var cb := Button.new()
	cb.text = GTData.tr_ui("关闭")
	cb.add_theme_font_size_override("font_size", 13)
	cb.pressed.connect(func(): p.visible = false)
	hb.add_child(cb)
	p.set_meta("close_btn", cb)

	# Add / Import card
	var add_card := PanelContainer.new()
	add_card.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_CARD, GTTheme.ACCENT_AMBER_DIM, 1, 12, 10, 12))
	vb.add_child(add_card)

	var avb := VBoxContainer.new()
	avb.add_theme_constant_override("separation", 8)
	add_card.add_child(avb)

	var row1 := HBoxContainer.new()
	row1.add_theme_constant_override("separation", 8)
	avb.add_child(row1)

	_bp_name_edit = LineEdit.new()
	_bp_name_edit.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_bp_name_edit.custom_minimum_size = Vector2(180, 32)
	_bp_name_edit.add_theme_font_size_override("font_size", 13)
	row1.add_child(_bp_name_edit)

	_bp_desc_edit = LineEdit.new()
	_bp_desc_edit.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_bp_desc_edit.custom_minimum_size = Vector2(180, 32)
	_bp_desc_edit.add_theme_font_size_override("font_size", 13)
	row1.add_child(_bp_desc_edit)

	var row2 := HBoxContainer.new()
	row2.add_theme_constant_override("separation", 8)
	avb.add_child(row2)

	_bp_save_btn = Button.new()
	_bp_save_btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_bp_save_btn.custom_minimum_size = Vector2(0, 32)
	_bp_save_btn.add_theme_font_size_override("font_size", 13)
	GTTheme.apply_button_variant(_bp_save_btn, "active")
	_bp_save_btn.pressed.connect(func():
		if _quick_save_current_blueprint(_bp_name_edit.text, _bp_desc_edit.text):
			_bp_name_edit.text = ""
			_bp_desc_edit.text = ""
			_refresh_bp_modal()
	)
	row2.add_child(_bp_save_btn)

	_bp_import_btn = Button.new()
	_bp_import_btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_bp_import_btn.custom_minimum_size = Vector2(0, 32)
	_bp_import_btn.add_theme_font_size_override("font_size", 13)
	GTTheme.apply_button_variant(_bp_import_btn, "steel")
	_bp_import_btn.pressed.connect(func():
		var is_ja := (GTData.lang == "ja")
		var clip: String = DisplayServer.clipboard_get().strip_edges()
		if not clip.begins_with("GTLBP1:"):
			_show_toast("クリップボードに有効な GTLBP1 設計図文字列がありません" if is_ja else "剪贴板中未检测到有效的 GTLBP1 蓝图字符串（请先 Ctrl+C 复制）")
			return
		var entry: Dictionary = GTData.add_custom_blueprint(_bp_name_edit.text, clip, _bp_desc_edit.text)
		if entry.is_empty():
			_show_toast("設計図の解析に失敗しました" if is_ja else "蓝图格式解析失败，无法导入")
			return
		_bp_name_edit.text = ""
		_bp_desc_edit.text = ""
		GTSfx.play_sfx("build")
		_show_toast(("設計図をインポートしました：" if is_ja else "已从剪贴板导入蓝图：") + str(entry.get("name", "")))
		_refresh_bp_modal()
	)
	row2.add_child(_bp_import_btn)

	var sc := ScrollContainer.new()
	sc.size_flags_vertical = Control.SIZE_EXPAND_FILL
	sc.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	vb.add_child(sc)

	_bp_list_box = VBoxContainer.new()
	_bp_list_box.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_bp_list_box.add_theme_constant_override("separation", 8)
	sc.add_child(_bp_list_box)
	return p


func _toggle_bp_modal() -> void:
	if _bp_modal == null:
		return
	var show_it := not _bp_modal.visible
	_close_all_modals()
	_bp_modal.visible = show_it
	if show_it:
		_refresh_bp_modal()
		_fade_in_ctrl("bp", _bp_modal, 0.13)


func _refresh_bp_modal() -> void:
	if _bp_list_box == null:
		return
	var is_ja := (GTData.lang == "ja")
	if _bp_title_lbl != null:
		_bp_title_lbl.text = "カスタム設計図ライブラリ" if is_ja else "自定义蓝图库管理"
	if _bp_name_edit != null:
		_bp_name_edit.placeholder_text = "設計図名（例：青銅製錬モジュール）" if is_ja else "蓝图名称（如：青铜熔炼模块）"
	if _bp_desc_edit != null:
		_bp_desc_edit.placeholder_text = "メモ（任意）" if is_ja else "备注说明（可选）"
	var sel_ids: Array = []
	if _canvas != null and _canvas.has_method("get_selected_node_ids"):
		var sel_raw: Variant = _canvas.call("get_selected_node_ids")
		if typeof(sel_raw) == TYPE_ARRAY:
			sel_ids = sel_raw
	if _bp_save_btn != null:
		if not sel_ids.is_empty():
			_bp_save_btn.text = ("+ 選択中の %d ノードを保存" if is_ja else "+ 保存框选的 %d 个节点") % sel_ids.size()
		else:
			_bp_save_btn.text = ("+ 現在の工場全体 (%d) を保存" if is_ja else "+ 保存当前整座工厂 (%d 节点)") % GTSim.nodes.size()
	if _bp_import_btn != null:
		_bp_import_btn.text = "+ クリップボードから追加 (GTLBP1)" if is_ja else "+ 从剪贴板导入 (GTLBP1)"

	for c in _bp_list_box.get_children():
		c.queue_free()

	if GTData.custom_blueprints.is_empty():
		var empty_card := PanelContainer.new()
		empty_card.add_theme_stylebox_override("panel", GTTheme.recessed_box(14, 16))
		_bp_list_box.add_child(empty_card)
		var el := Label.new()
		el.text = "カスタム設計図はまだありません。\n上のボタンから「現在の工場を保存」または「クリップボード (Ctrl+C) から追加」できます。" if is_ja else "还没有自定义蓝图。\n点击上方按钮即可将当前框选/整座工厂保存为蓝图，或直接从剪贴板导入 GTLBP1 字符串。"
		el.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		el.add_theme_font_size_override("font_size", 13)
		el.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		empty_card.add_child(el)
		return

	for bp_raw in GTData.custom_blueprints:
		var bp: Dictionary = bp_raw
		var bid: String = str(bp.get("id", ""))
		var bname: String = str(bp.get("name", "Blueprint"))
		var bdesc: String = str(bp.get("desc", ""))
		var bdata: String = str(bp.get("data", ""))
		var ncnt: int = int(bp.get("node_count", 0))
		var wcnt: int = int(bp.get("wire_count", 0))
		var created: String = str(bp.get("created_at", ""))

		var card := PanelContainer.new()
		card.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_CARD, GTTheme.BORDER_NORMAL, 1, 12, 10, 12))
		_bp_list_box.add_child(card)

		var row := HBoxContainer.new()
		row.add_theme_constant_override("separation", 8)
		card.add_child(row)

		var info := VBoxContainer.new()
		info.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		info.add_theme_constant_override("separation", 3)
		row.add_child(info)

		var tl := Label.new()
		tl.text = "%s   [%d %s · %d %s]" % [bname, ncnt, "ノード" if is_ja else "节点", wcnt, "配線" if is_ja else "连线"]
		tl.add_theme_font_size_override("font_size", 14)
		tl.add_theme_color_override("font_color", GTTheme.TEXT_PRIMARY)
		info.add_child(tl)

		var meta_txt: String = bdesc if bdesc != "" else (("作成: " if is_ja else "创建于: ") + created)
		if bdesc != "" and created != "":
			meta_txt = "%s  ·  %s" % [bdesc, created]
		var dl := Label.new()
		dl.text = meta_txt
		dl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		dl.add_theme_font_size_override("font_size", 12)
		dl.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		info.add_child(dl)

		var b_deploy := Button.new()
		b_deploy.text = "配置" if is_ja else "部署"
		b_deploy.custom_minimum_size = Vector2(64, 30)
		b_deploy.size_flags_vertical = Control.SIZE_SHRINK_CENTER
		b_deploy.add_theme_font_size_override("font_size", 13)
		GTTheme.apply_button_variant(b_deploy, "active")
		b_deploy.pressed.connect(func():
			_bp_modal.visible = false
			_deploy_custom_bp_by_id(bid)
		)
		row.add_child(b_deploy)

		var b_copy := Button.new()
		b_copy.text = "コピー" if is_ja else "复制"
		b_copy.custom_minimum_size = Vector2(64, 30)
		b_copy.size_flags_vertical = Control.SIZE_SHRINK_CENTER
		b_copy.add_theme_font_size_override("font_size", 13)
		GTTheme.apply_button_variant(b_copy, "steel")
		b_copy.pressed.connect(func():
			DisplayServer.clipboard_set(bdata)
			GTSfx.play_sfx("click")
			_show_toast(("設計図文字列をコピーしました（Ctrl+V で貼付可）" if is_ja else "已复制蓝图字符串到剪贴板（可按 Ctrl+V 粘贴）"))
		)
		row.add_child(b_copy)

		var b_del := Button.new()
		b_del.text = "削除" if is_ja else "删除"
		b_del.custom_minimum_size = Vector2(60, 30)
		b_del.size_flags_vertical = Control.SIZE_SHRINK_CENTER
		b_del.add_theme_font_size_override("font_size", 13)
		GTTheme.apply_button_variant(b_del, "danger")
		b_del.pressed.connect(func():
			GTSfx.play_sfx("click")
			GTData.delete_custom_blueprint(bid)
			_show_toast(("設計図を削除しました：" if is_ja else "已删除自定义蓝图：") + bname)
		)
		row.add_child(b_del)


func _layout_responsive() -> void:
	var vp: Vector2 = get_viewport_rect().size
	if vp.x <= 0.0 or vp.y <= 0.0:
		vp = Vector2(1440, 900)

	# Hide secondary network telemetry text on narrow screens so top bar never cramps
	if _net_label != null:
		_net_label.visible = vp.x >= 1220.0

	# Keep bottom-left Minimap strictly clear of the centered bottom dock on narrow screens (<1220px)
	var minimap_bottom: float = -64.0 if (vp.x < 1220.0 and not _dock_collapsed) else -10.0
	if _minimap != null:
		_minimap.offset_top = minimap_bottom - MINIMAP_H
		_minimap.offset_bottom = minimap_bottom
	if _minimap_restore_btn != null:
		_minimap_restore_btn.offset_top = minimap_bottom - 26.0
		_minimap_restore_btn.offset_bottom = minimap_bottom

	# Dynamically size bottom sub-tray so it NEVER overlaps the minimap or overflows screen edges
	var left_guard: float = (MINIMAP_W + 24.0) if not _minimap_collapsed else 128.0
	var max_sub_w: float = clampf(vp.x - left_guard * 2.0 - 24.0, 420.0, 820.0)
	if _sub_scroll != null:
		_sub_scroll.custom_minimum_size.x = max_sub_w
	if _bottom_wrap != null:
		var bw_half: float = minf(maxf(max_sub_w * 0.5 + 24.0, 400.0), vp.x * 0.5 - 8.0)
		_bottom_wrap.offset_left = -bw_half
		_bottom_wrap.offset_right = bw_half

	# Keep Right Dock width bounded cleanly even on narrower windows
	if _right_dock != null:
		var rd_w: float = clampf(RIGHT_DOCK_W, 300.0, vp.x * 0.36)
		_right_dock.offset_left = -(rd_w + 10.0)
		_right_dock.offset_right = -10.0

	# Clamp modals strictly inside viewport with 24px margin
	_fit_centered_modal(_warehouse_modal, 720.0, 520.0, vp)
	_fit_centered_modal(_slots_modal, 580.0, 360.0, vp)
	_fit_centered_modal(_bp_modal, 680.0, 540.0, vp)
	if _stats_panel != null and _stats_panel.has_method("fit_viewport"):
		_stats_panel.fit_viewport(vp)

	_update_right_clearance()


func _fit_centered_modal(modal: Control, target_w: float, target_h: float, vp: Vector2) -> void:
	if modal == null:
		return
	var w: float = minf(target_w, vp.x - 48.0)
	var h: float = minf(target_h, vp.y - 64.0)
	modal.anchor_left = 0.5
	modal.anchor_right = 0.5
	modal.anchor_top = 0.5
	modal.anchor_bottom = 0.5
	modal.offset_left = -w * 0.5
	modal.offset_right = w * 0.5
	modal.offset_top = -h * 0.5
	modal.offset_bottom = h * 0.5


func _make_dock_button(lbl_txt: String, key_txt: String, icon_tex: Texture2D, min_w: int = 56) -> Button:
	var b := Button.new()
	b.custom_minimum_size = Vector2(min_w, 40)
	b.icon = icon_tex
	b.expand_icon = true
	b.alignment = HORIZONTAL_ALIGNMENT_LEFT
	b.add_theme_font_size_override("font_size", 12)
	b.text = "%s\n%s" % [lbl_txt, key_txt]
	GTTheme.apply_clip(b)
	return b


func _add_small_btn(parent: Node, txt: String, tip: String, cb: Callable) -> Button:
	var b := Button.new()
	b.text = txt
	b.tooltip_text = tip
	b.custom_minimum_size = Vector2(46, 28)
	b.add_theme_font_size_override("font_size", 13)
	b.pressed.connect(cb)
	parent.add_child(b)
	return b


func _make_warehouse_modal() -> PanelContainer:
	var p := PanelContainer.new()
	p.visible = false
	p.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_PANEL, GTTheme.BORDER_STRONG, 1, 12, 10))
	_modal_layer.add_child(p)

	var vb := VBoxContainer.new()
	vb.add_theme_constant_override("separation", 8)
	p.add_child(vb)

	var hb := HBoxContainer.new()
	vb.add_child(hb)
	_wh_title_lbl = Label.new()
	_wh_title_lbl.text = "中央仓库库存 (I)"
	_wh_title_lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_wh_title_lbl.add_theme_font_size_override("font_size", 14)
	_wh_title_lbl.add_theme_color_override("font_color", GTTheme.TEXT_AMBER)
	hb.add_child(_wh_title_lbl)
	var cb := Button.new()
	cb.text = GTData.tr_ui("关闭")
	cb.pressed.connect(func(): p.visible = false)
	hb.add_child(cb)
	p.set_meta("close_btn", cb)

	_warehouse_search = LineEdit.new()
	_warehouse_search.placeholder_text = "搜索仓库物品或流体（点击直达 JEI）..."
	_warehouse_search.clear_button_enabled = true
	_warehouse_search.add_theme_font_size_override("font_size", 12)
	_warehouse_search.text_changed.connect(func(_t: String): _refresh_warehouse())
	vb.add_child(_warehouse_search)

	var sc := ScrollContainer.new()
	sc.size_flags_vertical = Control.SIZE_EXPAND_FILL
	sc.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	vb.add_child(sc)
	var body := VBoxContainer.new()
	body.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	body.add_theme_constant_override("separation", 4)
	sc.add_child(body)
	p.set_meta("body", body)
	return p


func _show_right_dock(tab_name: String) -> void:
	var was_hidden := not _right_dock.visible
	_right_tab = tab_name
	_right_dock.visible = true
	if was_hidden:
		_fade_in_ctrl("right_dock", _right_dock, 0.14)
	_gt_gui.visible = (tab_name == "machine")
	_jei_panel.visible = (tab_name == "jei")
	GTTheme.apply_button_variant(_rtab_machine_btn, "active" if tab_name == "machine" else "neutral")
	GTTheme.apply_button_variant(_rtab_jei_btn, "active" if tab_name == "jei" else "neutral")
	if tab_name == "machine":
		if GTSim.selected_node_id != "" and GTSim.nodes.has(GTSim.selected_node_id):
			_gt_gui.show_node(GTSim.selected_node_id)
		else:
			_gt_gui.show_empty_hint()
	else:
		_jei_panel.refresh_stock()
	_update_right_clearance()
	_refresh_system_badges()


func _close_right_dock() -> void:
	_right_dock.visible = false
	_update_right_clearance()
	_refresh_system_badges()


func _open_jei_item(iid: String) -> void:
	_jei_panel.show_item(iid)
	_show_right_dock("jei")


func _toggle_jei() -> void:
	if _right_dock.visible and _right_tab == "jei":
		_close_right_dock()
	else:
		_show_right_dock("jei")


func _toggle_tech_tree() -> void:
	if _tech_tree.visible:
		_tech_tree.visible = false
	else:
		_close_all_modals()
		_tech_tree.open_panel()
		_fade_in_ctrl("tech_tree", _tech_tree, 0.14)


func _toggle_quest_book() -> void:
	if _quest_modal.visible:
		_quest_modal.visible = false
	else:
		_close_all_modals()
		_quest_modal.open_quest_book()
		_fade_in_ctrl("quest_modal", _quest_modal, 0.14)


func _toggle_milestones() -> void:
	if _milestone_modal.visible:
		_milestone_modal.visible = false
	else:
		_close_all_modals()
		_milestone_modal.open_milestones()
		_fade_in_ctrl("milestone_modal", _milestone_modal, 0.14)


func _toggle_warehouse() -> void:
	var show_it := not _warehouse_modal.visible
	_close_all_modals()
	_warehouse_modal.visible = show_it
	if show_it:
		_refresh_warehouse()
		_fade_in_ctrl("warehouse", _warehouse_modal, 0.13)


func _toggle_stats_panel() -> void:
	if _stats_panel == null:
		return
	var show_it := not _stats_panel.visible
	_close_all_modals()
	_stats_panel.visible = show_it
	if show_it:
		_stats_panel.refresh()
		_fade_in_ctrl("stats", _stats_panel, 0.13)


func _run_auto_layout() -> void:
	GTSim.auto_layout_graph()
	if _canvas != null and _canvas.has_method("fit_all_nodes"):
		_canvas.call("fit_all_nodes")


func _make_slots_modal() -> PanelContainer:
	var p := PanelContainer.new()
	p.visible = false
	p.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_PANEL, GTTheme.BORDER_STRONG, 1, 12, 10))
	_modal_layer.add_child(p)

	var vb := VBoxContainer.new()
	vb.add_theme_constant_override("separation", 8)
	p.add_child(vb)

	var hb := HBoxContainer.new()
	vb.add_child(hb)
	_slots_title_lbl = Label.new()
	_slots_title_lbl.text = "存档槽位管理"
	_slots_title_lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_slots_title_lbl.add_theme_font_size_override("font_size", 14)
	_slots_title_lbl.add_theme_color_override("font_color", GTTheme.TEXT_AMBER)
	hb.add_child(_slots_title_lbl)
	var cb := Button.new()
	cb.text = GTData.tr_ui("关闭")
	cb.pressed.connect(func(): p.visible = false)
	hb.add_child(cb)
	p.set_meta("close_btn", cb)

	var sc := ScrollContainer.new()
	sc.size_flags_vertical = Control.SIZE_EXPAND_FILL
	sc.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	vb.add_child(sc)

	var body := VBoxContainer.new()
	body.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	body.add_theme_constant_override("separation", 8)
	sc.add_child(body)
	p.set_meta("body", body)
	return p


func _toggle_slots_modal() -> void:
	if _slots_modal == null:
		return
	var show_it := not _slots_modal.visible
	_close_all_modals()
	_slots_modal.visible = show_it
	if show_it:
		_refresh_slots_modal()
		_fade_in_ctrl("slots", _slots_modal, 0.13)


func _refresh_slots_modal() -> void:
	if _slots_box == null:
		return
	for c in _slots_box.get_children():
		c.queue_free()
	for s_idx: int in [1, 2, 3]:
		var meta: Dictionary = GTSim.get_slot_meta(s_idx)
		var exists: bool = bool(meta.get("exists", false))
		var is_cur: bool = (GTSim.active_slot == s_idx)

		var card := PanelContainer.new()
		card.add_theme_stylebox_override("panel", GTTheme.panel_box(
			GTTheme.BG_CARD,
			GTTheme.ACCENT_AMBER_DIM if is_cur else GTTheme.BORDER_NORMAL,
			1, 10, 8
		))
		_slots_box.add_child(card)

		var row := HBoxContainer.new()
		row.add_theme_constant_override("separation", 6)
		card.add_child(row)

		var info := VBoxContainer.new()
		info.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		row.add_child(info)

		var l1 := Label.new()
		var is_ja := (GTData.lang == "ja")
		var cur_tag := ("  [現在]" if is_ja else "  [当前]") if is_cur else ""
		l1.text = ("スロット #%d%s" if is_ja else "存档槽 #%d%s") % [s_idx, cur_tag]
		l1.add_theme_font_size_override("font_size", 12)
		l1.add_theme_color_override("font_color", GTTheme.TEXT_AMBER if is_cur else GTTheme.TEXT_PRIMARY)
		info.add_child(l1)

		var l2 := Label.new()
		if exists:
			var meta_fmt := "電圧 %s · ノード %d · 技術 %d · クエスト %d · %d秒" if is_ja else "电压 %s · 节点 %d · 科技 %d · 任务 %d · %d秒"
			l2.text = meta_fmt % [
				str(meta.get("tier_name", "ULV")),
				int(meta.get("nodes", 0)),
				int(meta.get("techs", 0)),
				int(meta.get("quests", 0)),
				int(meta.get("sim_seconds", 0)),
			]
		else:
			l2.text = GTData.tr_ui("空槽位")
		l2.add_theme_font_size_override("font_size", 13)
		l2.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		GTTheme.apply_clip(l2)
		info.add_child(l2)

		var cap_s: int = s_idx
		var b_save := Button.new()
		b_save.text = GTData.tr_ui("保存")
		b_save.add_theme_font_size_override("font_size", 13)
		b_save.pressed.connect(func():
			GTSim.save_game(false, cap_s)
			_refresh_slots_modal()
		)
		row.add_child(b_save)

		var b_load := Button.new()
		b_load.text = GTData.tr_ui("读取")
		b_load.disabled = not exists
		b_load.add_theme_font_size_override("font_size", 13)
		b_load.pressed.connect(func():
			if GTSim.load_game(cap_s):
				_slots_modal.visible = false
				if _canvas != null and _canvas.has_method("fit_all_nodes"):
					_canvas.call("fit_all_nodes")
		)
		row.add_child(b_load)

		var b_del := Button.new()
		b_del.text = GTData.tr_ui("清空")
		b_del.disabled = not exists
		b_del.add_theme_font_size_override("font_size", 13)
		if exists:
			GTTheme.apply_button_variant(b_del, "danger")
		b_del.pressed.connect(func():
			GTSim.delete_slot(cap_s)
			_refresh_slots_modal()
		)
		row.add_child(b_del)


func _on_language_changed(_new_lang: String) -> void:
	_apply_language()
	_refresh_all_hud()
	if _gt_gui != null and GTSim.selected_node_id != "" and GTSim.nodes.has(GTSim.selected_node_id):
		_gt_gui.call("show_node", GTSim.selected_node_id)
	elif _gt_gui != null:
		_gt_gui.call("show_empty_hint")
	if _jei_panel != null and _jei_panel.has_method("apply_language"):
		_jei_panel.call("apply_language")
	if _tech_tree != null and _tech_tree.has_method("apply_language"):
		_tech_tree.call("apply_language")
	if _quest_modal != null and _quest_modal.has_method("apply_language"):
		_quest_modal.call("apply_language")
	if _milestone_modal != null and _milestone_modal.has_method("apply_language"):
		_milestone_modal.call("apply_language")
	if _stats_panel != null and _stats_panel.has_method("apply_language"):
		_stats_panel.call("apply_language")
	if _minimap != null and _minimap.has_method("apply_language"):
		_minimap.call("apply_language")
	if _guide_card != null and _guide_card.has_method("apply_language"):
		_guide_card.call("apply_language")
	if _warehouse_modal != null and _warehouse_modal.visible:
		_refresh_warehouse()
	if _slots_modal != null and _slots_modal.visible:
		_refresh_slots_modal()
	if _canvas != null:
		_canvas.queue_redraw()


func _apply_language() -> void:
	var is_ja := (GTData.lang == "ja")
	if _menu_btn != null:
		_menu_btn.text = GTData.tr_ui("主菜单")
	if _bp_menu != null:
		_bp_menu.text = "設計図 ▾" if is_ja else "蓝图 ▾"
		_rebuild_bp_menu()
	if _bp_modal != null and _bp_modal.visible:
		_refresh_bp_modal()
	if _bp_modal != null and _bp_modal.has_meta("close_btn"):
		(_bp_modal.get_meta("close_btn") as Button).text = GTData.tr_ui("关闭")
	if _bp_title_lbl != null:
		_bp_title_lbl.text = "カスタム設計図ライブラリ" if is_ja else "自定义蓝图库管理"
	if _btn_layout != null:
		_btn_layout.text = GTData.tr_ui("整理")
	if _btn_stats != null:
		_btn_stats.text = GTData.tr_ui("统计")
	if _btn_slots != null:
		_btn_slots.text = GTData.tr_ui("存档")
	if _btn_guide != null:
		_btn_guide.text = "ガイド" if is_ja else "引导"
	if _sfx_btn != null:
		_sfx_btn.text = GTData.tr_ui("静音" if GTSfx.muted else "音效开")
	if _lang_btn != null:
		_lang_btn.text = "日本語" if is_ja else "中文"
	if _res_cap_lbl != null:
		_res_cap_lbl.text = GTData.tr_ui("当前研发目标")
	if _tl_hide_btn != null:
		_tl_hide_btn.text = GTData.tr_ui("收起")
	if _tl_restore_btn != null:
		_tl_restore_btn.text = GTData.tr_ui("展开研发追踪 (Tab)")
	if _rtab_machine_btn != null:
		_rtab_machine_btn.text = GTData.tr_ui("机器配置")
	if _rtab_jei_btn != null:
		_rtab_jei_btn.text = GTData.tr_ui("JEI 配方 (J)")
	if _sub_search != null:
		_sub_search.placeholder_text = GTData.tr_ui("筛选设备...")
	if _sub_unlock_btn != null:
		_sub_unlock_btn.text = ("解放済のみ" if is_ja else "仅已解锁") if _sub_unlocked_only else ("未解放も表示" if is_ja else "含未解锁")
	if _sub_tier_btn != null:
		_update_tier_filter_button()
	if _sub_hide_btn != null:
		_sub_hide_btn.text = GTData.tr_ui("收起")
	if _dock_restore_btn != null:
		_dock_restore_btn.text = GTData.tr_ui("展开建造栏 (F1–F7)")
	if _minimap_restore_btn != null:
		_minimap_restore_btn.text = GTData.tr_ui("小地图 (M)")
	if _wh_title_lbl != null:
		_wh_title_lbl.text = GTData.tr_ui("中央仓库库存 (I)")
	if _warehouse_modal != null and _warehouse_modal.has_meta("close_btn"):
		(_warehouse_modal.get_meta("close_btn") as Button).text = GTData.tr_ui("关闭")
	if _warehouse_search != null:
		_warehouse_search.placeholder_text = GTData.tr_ui("搜索仓库物品或流体（点击直达 JEI）...")
	if _slots_title_lbl != null:
		_slots_title_lbl.text = GTData.tr_ui("存档槽位管理")
	if _slots_modal != null and _slots_modal.has_meta("close_btn"):
		(_slots_modal.get_meta("close_btn") as Button).text = GTData.tr_ui("关闭")
	for cdef in CATEGORIES:
		var cid: String = str(cdef["id"])
		if _cat_buttons.has(cid):
			var cb: Button = _cat_buttons[cid]
			cb.text = "%s\n%s" % [GTData.tr_ui(str(cdef["label"])), str(cdef["fkey"])]
	if _btn_dismantle != null:
		_btn_dismantle.text = "%s\nX" % GTData.tr_ui("拆除")
	if _btn_tech != null:
		_btn_tech.text = "%s\nT" % GTData.tr_ui("科技")
	if _btn_ms != null:
		_btn_ms.text = "%s\nK" % ("里程" if not is_ja else "目標")
	if _btn_wh != null:
		_btn_wh.text = "%s\nI" % GTData.tr_ui("仓库")


func _show_toast(msg: String) -> void:
	if _in_menu:
		return
	_toast_label.text = GTData.tr_ui(msg)
	_toast_label.visible = true
	_toast_timer = 3.0
	_fade_in_ctrl("toast", _toast_label, 0.12)


func _select_category(cat_id: String) -> void:
	if _dock_collapsed:
		_set_dock_collapsed(false)
	if _active_cat == cat_id and _sub_panel.visible:
		_close_sub_tray()
		return
	var was_hidden := not _sub_panel.visible
	_active_cat = cat_id
	_tooltip_panel.visible = false
	_sub_panel.visible = true
	if was_hidden:
		_fade_in_ctrl("sub_panel", _sub_panel, 0.12)
	if _sub_search != null:
		_sub_search.text = ""
	_sub_tier_filter = -1
	if _sub_scroll != null:
		_sub_scroll.scroll_horizontal = 0
	_refresh_build_sub_bar()
	_refresh_cat_styles()
	_layout_responsive()


func _on_sub_scroll_input(event: InputEvent) -> void:
	if event is InputEventMouseButton:
		var mb := event as InputEventMouseButton
		if mb.pressed and (mb.button_index == MOUSE_BUTTON_WHEEL_UP or mb.button_index == MOUSE_BUTTON_WHEEL_DOWN):
			var delta_x := -120 if mb.button_index == MOUSE_BUTTON_WHEEL_UP else 120
			_sub_scroll.scroll_horizontal = maxi(0, _sub_scroll.scroll_horizontal + delta_x)
			get_viewport().set_input_as_handled()


func _clone_selected_node() -> void:
	if GTSim.selected_node_id == "" or not GTSim.nodes.has(GTSim.selected_node_id):
		_show_toast("请先选中一个节点，再按 C 克隆建造")
		return
	var nd: Dictionary = GTSim.nodes[GTSim.selected_node_id]
	var kind: String = str(nd.get("kind", ""))
	var ref_id: String = str(nd.get("ref_id", ""))
	if kind == "building":
		_arm_building_by_id(ref_id)
	elif _canvas != null and _canvas.has_method("arm_place"):
		_canvas.call("arm_place", kind, ref_id)
		_show_toast("克隆建造：%s（左键放置 / 右键取消）" % ref_id)


func _arm_building_by_id(bid: String) -> void:
	if not GTData.buildings_by_id.has(bid):
		return
	var b: Dictionary = GTData.buildings_by_id[bid]
	var entry := _entry_from_building(b)
	_arm_entry(entry)


func _arm_deposit_by_id(dep_id: String) -> void:
	if _canvas != null and _canvas.has_method("arm_place"):
		_canvas.call("arm_place", "deposit", dep_id)
		var dname: String = GTData.tr_ui(str(GTData.deposits_by_id.get(dep_id, {}).get("name", dep_id)))
		var is_ja := (GTData.lang == "ja")
		_show_toast(("鉱脈配置：%s（左クリック配置 / Shift連続 / 右クリック解除）" if is_ja else "放置矿脉：%s（左键放置 / Shift 连续 / 右键取消）") % dname)


func _toggle_onboarding_guide() -> void:
	if _guide_card == null:
		return
	if _tl_collapsed:
		_set_tl_collapsed(false)
		_guide_card.call("set_dismissed", false)
	else:
		var was_dis: bool = bool(_guide_card.call("is_dismissed"))
		_guide_card.call("set_dismissed", not was_dis)
	_refresh_system_badges()


func _close_sub_tray() -> void:
	_active_cat = ""
	_sub_panel.visible = false
	_tooltip_panel.visible = false
	_hovered_entry = {}
	_sub_slot_views.clear()
	_current_entries.clear()
	_refresh_cat_styles()
	_update_right_clearance()


func _set_dock_collapsed(collapsed: bool) -> void:
	_dock_collapsed = collapsed
	if collapsed:
		_close_sub_tray()
	_cat_panel.visible = not collapsed
	_dock_restore_btn.visible = collapsed
	_layout_responsive()


func _set_tl_collapsed(collapsed: bool) -> void:
	_tl_collapsed = collapsed
	if _tl_col != null:
		_tl_col.visible = not collapsed
	if _tl_restore_btn != null:
		_tl_restore_btn.visible = collapsed


func _set_minimap_collapsed(collapsed: bool) -> void:
	_minimap_collapsed = collapsed
	if _minimap != null:
		_minimap.visible = not collapsed
	if _minimap_restore_btn != null:
		_minimap_restore_btn.visible = collapsed
	_layout_responsive()


func _update_right_clearance() -> void:
	if _right_dock == null:
		return
	if _dock_collapsed:
		_right_dock.offset_bottom = -42
	elif _sub_panel != null and _sub_panel.visible:
		_right_dock.offset_bottom = -176
	else:
		_right_dock.offset_bottom = -64


func _refresh_cat_styles() -> void:
	for cid in _cat_buttons.keys():
		var b: Button = _cat_buttons[cid]
		var is_on := (str(cid) == _active_cat and _sub_panel.visible)
		GTTheme.apply_button_variant(b, "active" if is_on else "neutral")


func _refresh_system_badges() -> void:
	if _canvas != null:
		var mode: String = str(_canvas.get("tool_mode"))
		GTTheme.apply_button_variant(_btn_dismantle, "danger" if mode == "dismantle" else "neutral")
	var any_ready := false
	for t in GTData.techs:
		if GTSim.can_research(str(t["id"])):
			any_ready = true
			break
	var claimable: int = GTSim.count_claimable_quests()
	if _btn_quest != null:
		GTTheme.apply_button_variant(_btn_quest, "primary" if claimable > 0 else "neutral")
		var q_lbl := GTData.tr_ui("任务")
		_btn_quest.text = ("%s·%d\nQ" % [q_lbl, claimable]) if claimable > 0 else ("%s\nQ" % q_lbl)
	GTTheme.apply_button_variant(_btn_tech, "success" if any_ready else "neutral")
	var jei_on := _right_dock.visible and _right_tab == "jei"
	GTTheme.apply_button_variant(_btn_jei, "active" if jei_on else "neutral")
	if _btn_guide != null and _guide_card != null:
		var g_on := (not _tl_collapsed) and _guide_card.visible
		GTTheme.apply_button_variant(_btn_guide, "active" if g_on else "neutral")


func _refresh_top_bar() -> void:
	var is_ja := (GTData.lang == "ja")
	_era_label.text = "%s [%s]" % [GTData.tr_ui(GTSim.current_era()), GTData.tier_name(GTSim.peak_tier)]
	_era_label.add_theme_color_override("font_color", GTData.tier_color(GTSim.peak_tier))
	var stats_fmt := "ノード %d · 配線 %d  |  蒸気 +%d/-%d  |  電力 +%s/-%s EU/s" if is_ja else "节点 %d · 连线 %d  |  汽 +%d/-%d  |  电 +%s/-%s EU/s"
	_stats_label.text = stats_fmt % [
		GTSim.nodes.size(), GTSim.wires.size(),
		int(GTSim.steam_gen_s), int(GTSim.steam_use_s),
		GTData.format_eu(GTSim.lv_eu_gen_s), GTData.format_eu(GTSim.lv_eu_use_s),
	]
	if _net_label != null:
		var cl_s: String = GTData.tr_ui("无菌" if GTSim.cleanroom_level >= 2 else ("超净" if GTSim.cleanroom_level == 1 else "常规"))
		var net_fmt := "無線 %s · 演算 %d/%d · %s" if is_ja else "无线 %s · 算力 %d/%d · %s"
		_net_label.text = net_fmt % [
			GTData.format_eu(GTSim.wireless_eu_pool),
			GTSim.cwu_gen, GTSim.cwu_use, cl_s,
		]
	if _pause_btn != null:
		_pause_btn.text = GTData.tr_ui("已暂停" if GTSim.paused else "运行中")
		GTTheme.apply_button_variant(_pause_btn, "primary" if GTSim.paused else "success")


func _refresh_research_tracker() -> void:
	for c in _research_box.get_children():
		c.queue_free()

	var tid: String = GTSim.active_research_id if (GTSim.active_research_id != "" and GTData.techs_by_id.has(GTSim.active_research_id)) else _tech_tree.get_next_recommended_tech()
	if not GTData.techs_by_id.has(tid):
		return
	var t: Dictionary = GTData.techs_by_id[tid]
	var done := GTSim.unlocked_techs.has(tid)
	var is_active_res: bool = (GTSim.active_research_id == tid)
	var can := GTSim.can_research(tid)
	var need_rp: float = GTSim.get_tech_cwu_cost(tid)

	var top := HBoxContainer.new()
	top.add_theme_constant_override("separation", 8)
	_research_box.add_child(top)

	var ic := TextureRect.new()
	ic.texture = GTData.get_tech_icon(tid)
	ic.custom_minimum_size = Vector2(32, 32)
	ic.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	ic.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	top.add_child(ic)

	var vb := VBoxContainer.new()
	vb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	vb.add_theme_constant_override("separation", 3)
	top.add_child(vb)

	var hdr := Label.new()
	var is_ja := (GTData.lang == "ja")
	var done_p := "全技術研究完了" if is_ja else "全部完成"
	var res_p := "研究中：" if is_ja else "算力研究中："
	var can_p := "解放可能：" if is_ja else "可解锁："
	hdr.text = (done_p if done else (res_p if is_active_res else (can_p if can else ""))) + GTData.tr_ui(str(t["name"]))
	hdr.add_theme_font_size_override("font_size", 12)
	hdr.add_theme_color_override("font_color", Color(0.46, 0.24, 0.78, 1.0) if is_active_res else (GTTheme.ACCENT_OK if can else (GTTheme.TEXT_AMBER if done else GTTheme.TEXT_PRIMARY)))
	GTTheme.apply_clip(hdr)
	vb.add_child(hdr)

	var cost: Dictionary = t.get("cost", {})
	var pct := 1.0
	if is_active_res:
		pct = GTSim.get_tech_rp_progress(tid)
	elif not done and not cost.is_empty():
		var acc := 0.0
		for k in cost.keys():
			acc += clampf(float(GTSim.qty(str(k))) / maxf(1.0, float(cost[k])), 0.0, 1.0)
		pct = acc / float(cost.size())

	var pb := ProgressBar.new()
	pb.max_value = 100.0
	pb.value = pct * 100.0
	pb.show_percentage = false
	pb.custom_minimum_size = Vector2(0, 7)
	vb.add_child(pb)

	var foot := HBoxContainer.new()
	foot.add_theme_constant_override("separation", 6)
	_research_box.add_child(foot)

	var sub := Label.new()
	sub.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	sub.add_theme_font_size_override("font_size", 12)
	sub.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
	if is_active_res:
		var eta_s: float = GTSim.get_tech_eta_seconds(tid)
		if GTSim.cwu_gen <= 0:
			sub.text = "等待算力 (0 CWU/s · 需研究站)" if not is_ja else "算力待ち (0 CWU/s)"
			sub.add_theme_color_override("font_color", GTTheme.ACCENT_DANGER)
		else:
			sub.text = "%d/%d RP · +%d CWU/s · %ds" % [int(GTSim.active_research_rp), int(need_rp), GTSim.cwu_gen, maxi(1, int(ceil(eta_s)))]
			sub.add_theme_color_override("font_color", Color(0.42, 0.22, 0.74, 1.0))
	elif done:
		sub.text = ("進捗 %d/%d" if is_ja else "进度 %d/%d") % [GTSim.unlocked_techs.size(), GTData.techs.size()]
	else:
		var rp_s: String = (" · %d RP" % int(need_rp)) if need_rp > 0.0 else ""
		sub.text = GTData.format_qty(cost) + rp_s
	GTTheme.apply_clip(sub)
	foot.add_child(sub)

	if is_active_res:
		var tb := Button.new()
		tb.text = GTData.tr_ui("科技树")
		tb.add_theme_font_size_override("font_size", 12)
		tb.pressed.connect(func(): _tech_tree.open_panel(tid))
		foot.add_child(tb)
	elif can:
		var rb := Button.new()
		rb.text = ("开始研究" if not is_ja else "研究開始") if need_rp > 0.0 else GTData.tr_ui("解锁")
		rb.add_theme_font_size_override("font_size", 13)
		GTTheme.apply_button_variant(rb, "success")
		rb.pressed.connect(func(): GTSim.research_tech(tid))
		foot.add_child(rb)
	else:
		var tb := Button.new()
		tb.text = GTData.tr_ui("科技树")
		tb.add_theme_font_size_override("font_size", 12)
		tb.pressed.connect(func(): _tech_tree.open_panel(tid))
		foot.add_child(tb)


func _refresh_milestones() -> void:
	for c in _milestone_box.get_children():
		c.queue_free()
	var done_cnt := 0
	for ms in GTData.milestones:
		var target: String = str(ms["target"])
		var need: int = int(ms.get("count", 1))
		var have: int = GTSim.qty(target)
		var done := have >= need
		if done:
			done_cnt += 1
		var b := Button.new()
		b.alignment = HORIZONTAL_ALIGNMENT_LEFT
		b.icon = GTData.get_item_icon(target)
		b.expand_icon = true
		b.custom_minimum_size = Vector2(0, 24)
		b.add_theme_font_size_override("font_size", 13)
		GTTheme.apply_button_variant(b, "ghost")
		GTTheme.apply_clip(b)
		b.text = "[%s] %s (%d/%d)" % [str(ms["tier"]), GTData.tr_ui(str(ms["title"])), mini(have, need), need]
		b.add_theme_color_override("font_color", GTTheme.ACCENT_OK if done else GTTheme.TEXT_SECONDARY)
		b.pressed.connect(func(): _open_jei_item(target))
		_milestone_box.add_child(b)
	var ms_lbl := "マイルストーン" if GTData.lang == "ja" else "主线里程碑"
	_ms_toggle_btn.text = "%s %s (%d/%d)" % ["▾" if _ms_expanded else "▸", ms_lbl, done_cnt, GTData.milestones.size()]


func _build_entries_for_category(cat_id: String) -> Array:
	var out: Array = []
	if cat_id == "source":
		for bid in ["water_pump", "air_collector"]:
			if GTData.buildings_by_id.has(bid):
				out.append(_entry_from_building(GTData.buildings_by_id[bid]))
		for dep in GTData.deposits:
			var did: String = str(dep["id"])
			var dname: String = GTData.tr_ui(str(dep["name"]))
			var ddesc: String = ("%s 採掘源を配置し、右側出力ポートを製錬炉・機械・倉庫へ接続します。" % dname) if GTData.lang == "ja" else ("部署 %s 采掘源，将右侧输出口连入熔炉、机器或仓库。" % dname)
			out.append({
				"kind": "deposit",
				"ref_id": did,
				"name": dname,
				"short": dname,
				"desc": ddesc,
				"cost": {"iron_ingot": 4, "wood": 4},
				"icon": GTData.get_item_icon(did),
				"unlocked": true,
				"gate_name": "",
				"badge": GTData.tr_ui("采集"),
			})
		return out

	if cat_id == "logistics":
		var is_ja := (GTData.lang == "ja")
		out.append({
			"kind": "hub_in",
			"ref_id": "item",
			"name": "物品専用入庫口 (×3)" if is_ja else "物品专用入库口 (×3)",
			"short": "物品入库" if not is_ja else "物品入庫",
			"desc": "3 つの固体物品専用ポートで鉱石・インゴット・部品を中央倉庫へ高速搬入。" if is_ja else "3 个独立固体物品输入口，专收矿石、金属锭与元件直入中央仓库。",
			"cost": {"iron_ingot": 3, "wood": 3},
			"icon": GTData.get_ui_icon("cat_logistics"),
			"unlocked": true,
			"gate_name": "",
			"badge": "×3",
		})
		out.append({
			"kind": "hub_in",
			"ref_id": "fluid",
			"name": "流体専用入庫口 (×3)" if is_ja else "流体专用入库口 (×3)",
			"short": "流体入库" if not is_ja else "流体入庫",
			"desc": "3 つの流体・液体専用ポートで水・原油・薬液を中央倉庫へ高速搬入。" if is_ja else "3 个独立流体/液体输入口，专收水、原油与化工流体，彻底与物品分流。",
			"cost": {"iron_ingot": 3, "wood": 3},
			"icon": GTData.get_item_icon("f_water"),
			"unlocked": true,
			"gate_name": "",
			"badge": "×3",
		})
		out.append({
			"kind": "building",
			"ref_id": "hub",
			"name": "総合4ポート入庫ハブ" if is_ja else "综合四口入库总站",
			"short": "四口总站" if not is_ja else "4口ハブ",
			"desc": "物品×2＋流体×2 の計4ポートで中央倉庫へ一括搬入します。" if is_ja else "2 物品口 + 2 流体口共 4 端口，一站式高速汇入中央仓库。",
			"cost": GTData.buildings_by_id.get("hub", {}).get("cost", {"iron_ingot": 4, "wood": 4}),
			"icon": GTData.get_building_icon("hub"),
			"unlocked": true,
			"gate_name": "",
			"badge": "×4",
		})
		out.append({
			"kind": "hub_out",
			"ref_id": "iron_ingot",
			"name": "倉庫・物品専用搬出口" if is_ja else "仓库·物品专用出库口",
			"short": "物品出库" if not is_ja else "物品搬出",
			"desc": "中央倉庫から指定した固体アイテムを搬出（ノード選択後に右パネルで変更）。" if is_ja else "从中央仓库精准输出指定固体物品（点击节点在右侧切换物料）。",
			"cost": {"iron_ingot": 2, "wood": 2},
			"icon": GTData.get_item_icon("iron_ingot"),
			"unlocked": true,
			"gate_name": "",
			"badge": "出库" if not is_ja else "搬出",
		})
		out.append({
			"kind": "hub_out_fluid",
			"ref_id": "f_water",
			"name": "倉庫・流体専用搬出口" if is_ja else "仓库·流体专用出库口",
			"short": "流体出库" if not is_ja else "流体搬出",
			"desc": "中央倉庫から指定した流体・液体を搬出（ノード選択後に右パネルで変更）。" if is_ja else "从中央仓库精准输出指定流体/液体（点击节点在右侧切换流体）。",
			"cost": {"iron_ingot": 2, "wood": 2},
			"icon": GTData.get_item_icon("f_water"),
			"unlocked": true,
			"gate_name": "",
			"badge": "流体",
		})
		out.append({
			"kind": "circuit_ctrl",
			"ref_id": "1",
			"name": "プログラム回路コントローラ (1〜32)" if is_ja else "编程电路控制器 (1~32号)",
			"short": "编程电路" if not is_ja else "回路1~32",
			"desc": "これ 1 つで 1〜32 番を自在に切替！カード右上の小ステッカーや右パネルから番号変更し、紫の配線で機械に接続できます。" if is_ja else "唯一通用组件！直接在节点小贴纸或右侧面板切换 1~32 号电路，拖出紫色信号线连接任意机器（附带 +10% 加速）。",
			"cost": {"iron_ingot": 2, "copper_ingot": 2},
			"icon": GTData.get_item_icon("lv_circuit"),
			"unlocked": true,
			"gate_name": "",
			"badge": "#1~32",
		})
		out.append({
			"kind": "splitter",
			"ref_id": "item",
			"name": "物品スプリッター (1→3 均等分配)" if is_ja else "物品分流器 (1→3 均分)",
			"short": "物品分流" if not is_ja else "物品分配",
			"desc": "1 本の物品ラインを最大 3 方向へ自動で均等・循環分配します。" if is_ja else "将 1 路物品自动均分/循环输送到最多 3 台机器或下游节点。",
			"cost": {"iron_ingot": 3, "wood": 2},
			"icon": GTData.get_ui_icon("cat_logistics"),
			"unlocked": true,
			"gate_name": "",
			"badge": "1→3",
		})
		out.append({
			"kind": "merger",
			"ref_id": "item",
			"name": "物品マージャー (3→1 合流)" if is_ja else "物品合并器 (3→1 汇合)",
			"short": "物品合并" if not is_ja else "物品合流",
			"desc": "最大 3 系統の物品ラインを 1 つの出力ポートへ合流します。" if is_ja else "将最多 3 路物品汇合到 1 条总输出线送入机器或仓库。",
			"cost": {"iron_ingot": 3, "wood": 2},
			"icon": GTData.get_ui_icon("cat_logistics"),
			"unlocked": true,
			"gate_name": "",
			"badge": "3→1",
		})
		out.append({
			"kind": "splitter",
			"ref_id": "fluid",
			"name": "流体スプリッター (1→3 均等分配)" if is_ja else "流体分流器 (1→3 均分)",
			"short": "流体分流" if not is_ja else "流体分配",
			"desc": "1 本の流体パイプを最大 3 方向へ自動で均等・循環分配します。" if is_ja else "将 1 路液体/流体自动均分输送到最多 3 台机器或锅炉。",
			"cost": {"iron_ingot": 3, "wood": 2},
			"icon": GTData.get_item_icon("f_water"),
			"unlocked": true,
			"gate_name": "",
			"badge": "1→3",
		})
		out.append({
			"kind": "merger",
			"ref_id": "fluid",
			"name": "流体マージャー (3→1 合流)" if is_ja else "流体合并器 (3→1 汇合)",
			"short": "流体合并" if not is_ja else "流体合流",
			"desc": "最大 3 系統の流体パイプを 1 つの出力ポートへ合流します。" if is_ja else "将最多 3 路流体汇合到 1 条总管道输出。",
			"cost": {"iron_ingot": 3, "wood": 2},
			"icon": GTData.get_item_icon("f_water"),
			"unlocked": true,
			"gate_name": "",
			"badge": "3→1",
		})
		return out

	for b in GTData.buildings:
		var bid: String = str(b["id"])
		if bid == "belt" or bid == "pipe" or bid == "miner" or bid == "hub":
			continue
		if str(b.get("group", "")) != cat_id:
			continue
		out.append(_entry_from_building(b))
	out.sort_custom(func(a: Dictionary, b: Dictionary) -> bool:
		var ta: int = int(a.get("tier", 0))
		var tb: int = int(b.get("tier", 0))
		if ta != tb:
			return ta < tb
		return int(a.get("max_tier", 0)) < int(b.get("max_tier", 0))
	)
	return out


func _entry_from_building(b: Dictionary) -> Dictionary:
	var bid: String = str(b["id"])
	var gate: String = str(b.get("gate", ""))
	var unlocked := GTSim.is_tech_unlocked(gate)
	var gate_tier: int = int(GTData.techs_by_id.get(gate, {}).get("tier", 0))
	var max_tier: int = int(b.get("maxTier", gate_tier))
	var full_name: String = GTData.tr_ui(str(b["name"]))
	var short_name := full_name.replace(" (ULV)", "").replace(" (EBF · 1800K)", "").replace("LV ", "")
	if short_name.length() > 5:
		short_name = short_name.substr(0, 5)
	return {
		"kind": "building",
		"ref_id": bid,
		"name": full_name,
		"short": short_name,
		"desc": GTData.tr_ui(str(b.get("desc", ""))),
		"cost": b.get("cost", {}),
		"icon": GTData.get_building_icon(bid),
		"unlocked": unlocked,
		"gate_name": GTData.tr_ui(str(GTData.techs_by_id.get(gate, {}).get("name", gate))),
		"tier": gate_tier,
		"max_tier": max_tier,
		"badge": GTData.tier_name(gate_tier),
	}


func _update_tier_filter_button(avail_tiers: Array = []) -> void:
	if _sub_tier_btn == null:
		return
	var is_ja := (GTData.lang == "ja")
	if _sub_tier_filter < 0:
		_sub_tier_btn.text = "段階: すべて ▾" if is_ja else "阶段: 全部 ▾"
		GTTheme.apply_button_variant(_sub_tier_btn, "neutral")
	else:
		_sub_tier_btn.text = ("段階: %s ▾" if is_ja else "阶段: %s ▾") % GTData.tier_name(_sub_tier_filter)
		GTTheme.apply_button_variant(_sub_tier_btn, "active")
	if avail_tiers.is_empty():
		return
	var pop := _sub_tier_btn.get_popup()
	pop.clear()
	pop.add_item("すべての段階" if is_ja else "全部阶段", 999)
	pop.add_separator()
	for t_raw in avail_tiers:
		var t_idx: int = int(t_raw)
		pop.add_item(GTData.tier_name(t_idx), t_idx)


func _refresh_build_sub_bar() -> void:
	for c in _sub_bar.get_children():
		c.queue_free()
	_sub_slot_views.clear()
	if _active_cat == "" or not _sub_panel.visible:
		_current_entries = []
		return
	var all_entries: Array = _build_entries_for_category(_active_cat)
	var query: String = _sub_search.text.strip_edges().to_lower() if _sub_search != null else ""

	# Collect available tiers in this category (respecting unlocked-only toggle)
	var tier_set: Dictionary = {}
	for e_raw in all_entries:
		var e: Dictionary = e_raw
		if _sub_unlocked_only and not bool(e["unlocked"]):
			continue
		if e.has("tier"):
			tier_set[int(e["tier"])] = true
	var avail_tiers: Array = tier_set.keys()
	avail_tiers.sort()
	if _sub_tier_filter >= 0 and not tier_set.has(_sub_tier_filter):
		_sub_tier_filter = -1
	if _sub_tier_btn != null:
		_sub_tier_btn.visible = avail_tiers.size() > 1
		_update_tier_filter_button(avail_tiers)

	_current_entries = []
	for e_raw in all_entries:
		var e: Dictionary = e_raw
		if _sub_unlocked_only and not bool(e["unlocked"]):
			continue
		if _sub_tier_filter >= 0:
			var et: int = int(e.get("tier", -1))
			if et != _sub_tier_filter:
				continue
		if query != "":
			var hay: String = (str(e["name"]) + " " + str(e["ref_id"]) + " " + str(e["desc"])).to_lower()
			if not hay.contains(query):
				continue
		_current_entries.append(e)

	for cdef in CATEGORIES:
		if str(cdef["id"]) == _active_cat:
			var sub_hint_s := "1–9 建設 · C 複製" if GTData.lang == "ja" else "1–9 建造 · C 克隆"
			_sub_title.text = "[%s] %s (%d/%d)  ·  %s" % [str(cdef["fkey"]), GTData.tr_ui(str(cdef["label"])), _current_entries.size(), all_entries.size(), sub_hint_s]
			break

	if _current_entries.is_empty():
		var empty_l := Label.new()
		empty_l.text = "現在の段階ではこの分類に解放済みの設備がありません（右上の「未解放も表示」または段階フィルタ切替で確認できます）" if GTData.lang == "ja" else "当前阶段此分类暂未解锁设备（可在科技树 T 解锁，或点击右上角「仅已解锁」切换预览）"
		empty_l.custom_minimum_size = Vector2(560, 56)
		empty_l.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
		empty_l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		empty_l.add_theme_font_size_override("font_size", 13)
		empty_l.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		_sub_bar.add_child(empty_l)
		return

	var armed_mode := ""
	var armed_kind := ""
	var armed_ref := ""
	if _canvas != null:
		armed_mode = str(_canvas.get("tool_mode"))
		armed_kind = str(_canvas.get("place_kind"))
		armed_ref = str(_canvas.get("place_ref_id"))

	for i in range(_current_entries.size()):
		var entry: Dictionary = _current_entries[i]
		var is_armed := (armed_mode == "place" and armed_kind == str(entry["kind"]) and armed_ref == str(entry["ref_id"]))
		var unlocked: bool = bool(entry["unlocked"])
		var affordable := unlocked and GTSim.has_cost(entry["cost"])

		var slot := PanelContainer.new()
		slot.custom_minimum_size = Vector2(66, 64)
		var border := GTTheme.ACCENT_AMBER if is_armed else (GTTheme.BORDER_NORMAL if affordable else (GTTheme.ACCENT_DANGER if unlocked else GTTheme.BORDER_SUBTLE))
		var bg := GTTheme.ACCENT_AMBER_BG if is_armed else GTTheme.BG_RECESSED
		slot.add_theme_stylebox_override("panel", GTTheme.panel_box(bg, border, 2, 3, 2))
		_sub_bar.add_child(slot)

		var btn := Button.new()
		btn.flat = true
		btn.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
		var cap_entry: Dictionary = entry
		btn.pressed.connect(func(): _arm_entry(cap_entry))
		btn.mouse_entered.connect(func(): _show_entry_tooltip(cap_entry))
		btn.mouse_exited.connect(func(): _hide_entry_tooltip(cap_entry))
		slot.add_child(btn)

		var vb := VBoxContainer.new()
		vb.mouse_filter = Control.MOUSE_FILTER_IGNORE
		vb.alignment = BoxContainer.ALIGNMENT_CENTER
		vb.add_theme_constant_override("separation", 1)
		slot.add_child(vb)

		var top_r := HBoxContainer.new()
		top_r.mouse_filter = Control.MOUSE_FILTER_IGNORE
		vb.add_child(top_r)

		var hk := Label.new()
		hk.mouse_filter = Control.MOUSE_FILTER_IGNORE
		hk.text = str(i + 1) if i < 9 else ""
		hk.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		hk.add_theme_font_size_override("font_size", 11)
		hk.add_theme_color_override("font_color", GTTheme.TEXT_MUTED)
		top_r.add_child(hk)

		var bdg := Label.new()
		bdg.mouse_filter = Control.MOUSE_FILTER_IGNORE
		bdg.text = str(entry["badge"]) if unlocked else GTData.tr_ui("锁")
		bdg.add_theme_font_size_override("font_size", 11)
		var tier_idx: int = int(entry.get("tier", -1))
		bdg.add_theme_color_override("font_color", GTTheme.TEXT_MUTED if not unlocked else (GTData.tier_color(tier_idx) if tier_idx >= 0 else GTTheme.TEXT_AMBER))
		top_r.add_child(bdg)

		var icon_tr := TextureRect.new()
		icon_tr.mouse_filter = Control.MOUSE_FILTER_IGNORE
		icon_tr.texture = entry["icon"]
		icon_tr.custom_minimum_size = Vector2(30, 30)
		icon_tr.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
		icon_tr.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		icon_tr.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		icon_tr.modulate = Color(1, 1, 1, 0.30) if not unlocked else (Color.WHITE if affordable else Color(1.0, 0.65, 0.62, 0.85))
		vb.add_child(icon_tr)
		_sub_slot_views.append({"slot": slot, "icon": icon_tr, "entry": entry})

		var nl := Label.new()
		nl.mouse_filter = Control.MOUSE_FILTER_IGNORE
		nl.text = str(entry["short"])
		nl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		GTTheme.apply_clip(nl)
		nl.add_theme_font_size_override("font_size", 12)
		nl.add_theme_color_override("font_color", GTTheme.TEXT_PRIMARY if unlocked else GTTheme.TEXT_MUTED)
		vb.add_child(nl)


func _arm_entry(entry: Dictionary) -> void:
	var is_ja := (GTData.lang == "ja")
	if not bool(entry["unlocked"]):
		_show_toast(("先に研究が必要：" if is_ja else "需先研究科技：") + str(entry["gate_name"]))
		return
	if _canvas != null and _canvas.has_method("arm_place"):
		_canvas.call("arm_place", str(entry["kind"]), str(entry["ref_id"]))
		var msg_fmt := "建設：%s（左クリック配置 / Shift連続 / 右クリック解除）" if is_ja else "建造：%s（左键放置 / Shift 连续 / 右键取消）"
		_show_toast(msg_fmt % str(entry["name"]))


func _show_entry_tooltip(entry: Dictionary) -> void:
	var is_ja := (GTData.lang == "ja")
	_hovered_entry = entry
	_tooltip_icon.texture = entry["icon"]
	_tooltip_title.text = str(entry["name"])
	_tooltip_desc.text = str(entry["desc"])
	if not bool(entry["unlocked"]):
		_tooltip_cost.text = ("未解放 · 技術ツリー (T) で先に研究：%s" if is_ja else "未解锁 · 需先在科技树 (T) 研究：%s") % str(entry["gate_name"])
		_tooltip_cost.add_theme_color_override("font_color", GTTheme.ACCENT_WARN)
	else:
		var cost: Dictionary = entry["cost"]
		var parts: PackedStringArray = []
		var all_ok := true
		for k in cost.keys():
			var iid: String = str(k)
			var need: int = int(cost[k])
			var have: int = GTSim.qty(iid)
			if have < need:
				all_ok = false
			parts.append("%s %d/%d" % [GTData.item_name(iid), have, need])
		_tooltip_cost.text = ("コスト：" if is_ja else "造价：") + "  ".join(parts)
		_tooltip_cost.add_theme_color_override("font_color", GTTheme.ACCENT_OK if all_ok else GTTheme.ACCENT_DANGER)
	_tooltip_panel.visible = true
	call_deferred("_position_tooltip")


func _position_tooltip() -> void:
	if _tooltip_panel == null or not _tooltip_panel.visible:
		return
	var vp_h: float = get_viewport_rect().size.y
	var anchor_y: float = vp_h - 188.0
	if _sub_panel != null and _sub_panel.visible:
		anchor_y = _sub_panel.global_position.y - 8.0
	elif _cat_panel != null and _cat_panel.visible:
		anchor_y = _cat_panel.global_position.y - 8.0
	var th: float = maxf(64.0, _tooltip_panel.get_combined_minimum_size().y)
	var bottom_off: float = anchor_y - vp_h
	_tooltip_panel.offset_bottom = bottom_off
	_tooltip_panel.offset_top = bottom_off - th


func _hide_entry_tooltip(entry: Dictionary) -> void:
	if str(_hovered_entry.get("kind", "")) == str(entry.get("kind", "")) and str(_hovered_entry.get("ref_id", "")) == str(entry.get("ref_id", "")):
		_hovered_entry = {}
		_tooltip_panel.visible = false


func _update_sub_bar_live() -> void:
	if not _sub_panel.visible or _sub_slot_views.is_empty():
		return
	var armed_mode := ""
	var armed_kind := ""
	var armed_ref := ""
	if _canvas != null:
		armed_mode = str(_canvas.get("tool_mode"))
		armed_kind = str(_canvas.get("place_kind"))
		armed_ref = str(_canvas.get("place_ref_id"))
	for sv_raw in _sub_slot_views:
		var sv: Dictionary = sv_raw
		var slot: PanelContainer = sv["slot"]
		var icon_tr: TextureRect = sv["icon"]
		var entry: Dictionary = sv["entry"]
		if not is_instance_valid(slot) or not is_instance_valid(icon_tr):
			continue
		var is_armed := (armed_mode == "place" and armed_kind == str(entry["kind"]) and armed_ref == str(entry["ref_id"]))
		var unlocked: bool = bool(entry["unlocked"])
		var affordable := unlocked and GTSim.has_cost(entry["cost"])
		var border := GTTheme.ACCENT_AMBER if is_armed else (GTTheme.BORDER_NORMAL if affordable else (GTTheme.ACCENT_DANGER if unlocked else GTTheme.BORDER_SUBTLE))
		var bg := GTTheme.ACCENT_AMBER_BG if is_armed else GTTheme.BG_RECESSED
		slot.add_theme_stylebox_override("panel", GTTheme.panel_box(bg, border, 2, 3, 2))
		icon_tr.modulate = Color(1, 1, 1, 0.30) if not unlocked else (Color.WHITE if affordable else Color(1.0, 0.65, 0.62, 0.85))
	if _tooltip_panel.visible and not _hovered_entry.is_empty():
		_show_entry_tooltip(_hovered_entry)


func _refresh_warehouse() -> void:
	for c in _warehouse_box.get_children():
		c.queue_free()
	var query: String = _warehouse_search.text.strip_edges().to_lower() if _warehouse_search != null else ""
	var rows: Array = []
	for it in GTData.items:
		var iid: String = str(it["id"])
		var q: int = GTSim.qty(iid)
		var r: float = float(GTSim.rates.get(iid, 0.0))
		if query == "" and q <= 0 and absf(r) < 0.05:
			continue
		if query != "":
			var hay: String = (str(it["name"]) + " " + GTData.item_name(iid) + " " + iid).to_lower()
			if not hay.contains(query):
				continue
		rows.append({"id": iid, "name": GTData.item_name(iid), "qty": q, "rate": r})
	rows.sort_custom(func(a: Dictionary, b: Dictionary) -> bool: return int(a["qty"]) > int(b["qty"]))
	var cap: int = mini(rows.size(), 80)
	for idx in range(cap):
		var row: Dictionary = rows[idx]
		var iid: String = str(row["id"])
		var q: int = int(row["qty"])
		var r: float = float(row["rate"])
		var btn := Button.new()
		btn.alignment = HORIZONTAL_ALIGNMENT_LEFT
		GTData.apply_item_icon_to_button(btn, iid)
		btn.expand_icon = true
		btn.custom_minimum_size = Vector2(0, 30)
		btn.add_theme_font_size_override("font_size", 12)
		GTTheme.apply_clip(btn)
		var rtxt := ("  (%+.1f/s)" % r) if absf(r) >= 0.05 else ""
		btn.text = "%s：%d%s" % [str(row["name"]), q, rtxt]
		btn.pressed.connect(func():
			_warehouse_modal.visible = false
			_open_jei_item(iid)
		)
		_warehouse_box.add_child(btn)
	if rows.size() > cap:
		var more_lbl := Label.new()
		more_lbl.text = ("他に %d 件一致（計 %d 件）、キーワードで絞り込んでください" if GTData.lang == "ja" else "还有 %d 项匹配（共 %d 项），请输入关键词筛选") % [rows.size() - cap, rows.size()]
		more_lbl.add_theme_font_size_override("font_size", 13)
		more_lbl.add_theme_color_override("font_color", GTTheme.TEXT_MUTED)
		_warehouse_box.add_child(more_lbl)
	if rows.is_empty():
		var l := Label.new()
		l.text = GTData.tr_ui("未找到匹配物品" if query != "" else "仓库暂无存货")
		l.add_theme_color_override("font_color", GTTheme.TEXT_MUTED)
		_warehouse_box.add_child(l)
