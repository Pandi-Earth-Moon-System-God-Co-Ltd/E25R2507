extends Control
## Industrial Title Screen & Main Menu for GTL Infinity Industry.
## Clean drafting-table schematic backdrop, left command column, right contextual panel.

const GTTheme = preload("res://scripts/ui/gt_theme.gd")

signal continue_game_requested
signal new_game_requested
signal load_slot_requested(slot_idx: int)
signal deploy_demo_requested(demo_id: int)

var _has_entered_session: bool = false
var _active_page: String = "overview" # overview | saves | demos | settings
var _shell: PanelContainer
var _btn_continue: Button
var _btn_new: Button
var _btn_saves: Button
var _btn_demos: Button
var _btn_settings: Button
var _btn_quit: Button
var _btn_lang_zh: Button
var _btn_lang_ja: Button
var _btn_overview: Button
var _title_lbl: Label
var _sub_lbl: Label
var _data_info_lbl: Label
var _right_title: Label
var _right_body: VBoxContainer


class _MenuBackdrop extends Control:
	var _t: float = 0.0

	func _init() -> void:
		set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
		mouse_filter = Control.MOUSE_FILTER_IGNORE

	func _process(delta: float) -> void:
		if not is_visible_in_tree():
			return
		_t += delta
		queue_redraw()

	func _draw() -> void:
		var font := GTTheme.get_ui_font()
		# Bright clean alabaster drafting backdrop
		draw_rect(Rect2(Vector2.ZERO, size), GTTheme.BG_CANVAS, true)

		# Soft airy drafting grid (64px major, 32px minor)
		var step := 64.0
		var x := 0.0
		while x < size.x:
			draw_line(Vector2(x, 0), Vector2(x, size.y), Color(0.82, 0.86, 0.92, 0.72), 1.0)
			if x + 32.0 < size.x:
				draw_line(Vector2(x + 32.0, 0), Vector2(x + 32.0, size.y), Color(0.86, 0.89, 0.94, 0.42), 1.0)
			x += step
		var y := 0.0
		while y < size.y:
			draw_line(Vector2(0, y), Vector2(size.x, y), Color(0.82, 0.86, 0.92, 0.72), 1.0)
			if y + 32.0 < size.y:
				draw_line(Vector2(0, y + 32.0), Vector2(size.x, y + 32.0), Color(0.86, 0.89, 0.94, 0.42), 1.0)
			y += step

		# Cheerful schematic bus traces in margins
		var trace_col := Color(0.75, 0.81, 0.89, 0.72)
		var amber_trace := Color(0.93, 0.59, 0.14, 0.52)
		var y1 := size.y * 0.14
		var y2 := size.y * 0.86
		draw_line(Vector2(28, y1), Vector2(size.x - 28, y1), trace_col, 1.4)
		draw_line(Vector2(28, y2), Vector2(size.x - 28, y2), trace_col, 1.4)

		# Moving signal pulses along top & bottom bus lines
		var span := maxf(100.0, size.x - 56.0)
		var px1 := 28.0 + fmod(_t * 72.0, span)
		draw_line(Vector2(maxf(28.0, px1 - 54.0), y1), Vector2(px1, y1), amber_trace, 3.0)
		draw_circle(Vector2(px1, y1), 3.6, Color(0.93, 0.59, 0.14, 0.85))

		var px2 := (size.x - 28.0) - fmod(_t * 58.0 + span * 0.4, span)
		draw_line(Vector2(px2, y2), Vector2(minf(size.x - 28.0, px2 + 54.0), y2), Color(0.22, 0.52, 0.84, 0.50), 3.0)
		draw_circle(Vector2(px2, y2), 3.6, Color(0.22, 0.52, 0.84, 0.82))

		# Technical corner registration marks
		var m := 20.0
		var l := 14.0
		var mc := Color(0.58, 0.66, 0.76, 0.75)
		for corner in [
			[Vector2(m, m), Vector2(1, 0), Vector2(0, 1)],
			[Vector2(size.x - m, m), Vector2(-1, 0), Vector2(0, 1)],
			[Vector2(m, size.y - m), Vector2(1, 0), Vector2(0, -1)],
			[Vector2(size.x - m, size.y - m), Vector2(-1, 0), Vector2(0, -1)],
		]:
			var c: Vector2 = corner[0]
			draw_line(c, c + Vector2(corner[1]) * l, mc, 2.0)
			draw_line(c, c + Vector2(corner[2]) * l, mc, 2.0)

		# Crisp voltage tier ruler along right edge
		var tiers := ["ULV", "LV", "MV", "HV", "EV", "IV", "LuV", "ZPM", "UV", "UHV", "UEV", "UIV", "UXV", "OpV", "MAX"]
		if size.x >= 980.0:
			var rx := size.x - 46.0
			var top_y := y1 + 24.0
			var avail_h := maxf(120.0, y2 - y1 - 48.0)
			for i in range(tiers.size()):
				var ty := top_y + avail_h * float(i) / float(tiers.size() - 1)
				draw_line(Vector2(rx - 8.0, ty), Vector2(rx - 2.0, ty), Color(0.68, 0.75, 0.84, 0.65), 1.2)
				draw_string(font, Vector2(rx + 2.0, ty + 3.0), tiers[i], HORIZONTAL_ALIGNMENT_LEFT, 36.0, 9, Color(0.50, 0.58, 0.68, 0.72))

		# Rotating pastel-industrial gears in background corners
		_draw_draft_gear(Vector2(76.0, y1 + 72.0), 26.0, _t * 0.35, Color(0.68, 0.75, 0.85, 0.55))
		_draw_draft_gear(Vector2(114.0, y1 + 104.0), 16.0, -_t * 0.56, Color(0.93, 0.62, 0.18, 0.45))
		_draw_draft_gear(Vector2(size.x - 104.0, y2 - 68.0), 24.0, -_t * 0.30, Color(0.68, 0.75, 0.85, 0.52))

		if size.x >= 1100.0:
			var lx := 42.0
			var pts_l := PackedVector2Array([
				Vector2(lx, y1 + 130.0),
				Vector2(lx, y2 - 70.0),
				Vector2(lx + 44.0, y2 - 70.0),
			])
			draw_polyline(pts_l, Color(0.72, 0.78, 0.87, 0.58), 1.6, true)
			var ly_pulse := lerpf(y1 + 130.0, y2 - 70.0, fmod(_t * 0.22, 1.0))
			draw_circle(Vector2(lx, ly_pulse), 3.0, Color(0.93, 0.59, 0.14, 0.75))

		draw_string(font, Vector2(28, size.y - 26), "GTL-10 // SCHEMATIC FACTORY ENGINE", HORIZONTAL_ALIGNMENT_LEFT, 320.0, 10, Color(0.48, 0.56, 0.66, 0.80))
		draw_string(font, Vector2(size.x - 280, size.y - 26), "GODOT 4 · DETERMINISTIC 5HZ SIM", HORIZONTAL_ALIGNMENT_RIGHT, 252.0, 10, Color(0.48, 0.56, 0.66, 0.80))

	func _draw_draft_gear(center: Vector2, radius: float, angle: float, col: Color) -> void:
		var teeth := 10
		for i in range(teeth):
			var a := angle + TAU * float(i) / float(teeth)
			var dir := Vector2(cos(a), sin(a))
			draw_line(center + dir * (radius * 0.78), center + dir * (radius * 1.12), col, 2.2, true)
		draw_arc(center, radius * 0.80, 0.0, TAU, 24, col, 1.4, true)
		draw_arc(center, radius * 0.36, 0.0, TAU, 16, col, 1.1, true)
		for i in range(4):
			var a := angle + PI * 0.5 * float(i)
			var dir := Vector2(cos(a), sin(a))
			draw_line(center + dir * (radius * 0.36), center + dir * (radius * 0.78), col, 1.1, true)


func _ready() -> void:
	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	mouse_filter = Control.MOUSE_FILTER_STOP
	theme = GTTheme.get_theme()
	_build_ui()
	resized.connect(_layout_shell)
	GTData.language_changed.connect(func(_l: String): refresh())
	call_deferred("_layout_shell")
	refresh()


func open_menu(from_active_session: bool = false) -> void:
	_has_entered_session = from_active_session
	_active_page = "overview"
	visible = true
	_layout_shell()
	refresh()
	modulate.a = 1.0
	if _shell != null:
		GTTheme.pop_in(_shell, 0.24)


func close_menu() -> void:
	_has_entered_session = true
	visible = false


func _build_ui() -> void:
	var bg := _MenuBackdrop.new()
	add_child(bg)

	_shell = PanelContainer.new()
	_shell.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_PANEL, GTTheme.BORDER_NORMAL, 2, 0, 0, 16))
	add_child(_shell)

	var split := HBoxContainer.new()
	split.add_theme_constant_override("separation", 0)
	_shell.add_child(split)

	# -------------------------------------------------------------------------
	# Left Column: Title Block + Primary Navigation
	# -------------------------------------------------------------------------
	var left_panel := PanelContainer.new()
	left_panel.custom_minimum_size = Vector2(296, 0)
	left_panel.size_flags_vertical = Control.SIZE_EXPAND_FILL
	var left_sb := StyleBoxFlat.new()
	left_sb.bg_color = Color(0.962, 0.974, 0.992, 1.0)
	left_sb.corner_radius_top_left = 15
	left_sb.corner_radius_bottom_left = 15
	left_sb.content_margin_left = 22
	left_sb.content_margin_right = 22
	left_sb.content_margin_top = 22
	left_sb.content_margin_bottom = 22
	left_panel.add_theme_stylebox_override("panel", left_sb)
	split.add_child(left_panel)

	var left_vb := VBoxContainer.new()
	left_vb.add_theme_constant_override("separation", 10)
	left_panel.add_child(left_vb)

	# Title Header
	var tag := Label.new()
	tag.text = "GREGTECH LEISURE · GTL10"
	tag.add_theme_font_size_override("font_size", 10)
	tag.add_theme_color_override("font_color", GTTheme.ACCENT_AMBER)
	left_vb.add_child(tag)

	_title_lbl = Label.new()
	_title_lbl.text = "无限工业"
	_title_lbl.add_theme_font_size_override("font_size", 34)
	_title_lbl.add_theme_color_override("font_color", GTTheme.TEXT_PRIMARY)
	left_vb.add_child(_title_lbl)

	_sub_lbl = Label.new()
	_sub_lbl.text = "格雷科技节点连线建厂模拟"
	_sub_lbl.add_theme_font_size_override("font_size", 14)
	_sub_lbl.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
	left_vb.add_child(_sub_lbl)

	var accent_bar := ColorRect.new()
	accent_bar.color = GTTheme.ACCENT_AMBER
	accent_bar.custom_minimum_size = Vector2(0, 2)
	left_vb.add_child(accent_bar)

	# Quick Language Switcher [ 中文 | 日本語 ]
	var lang_hb := HBoxContainer.new()
	lang_hb.add_theme_constant_override("separation", 6)
	left_vb.add_child(lang_hb)

	_btn_lang_zh = Button.new()
	_btn_lang_zh.text = "中文"
	_btn_lang_zh.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_btn_lang_zh.custom_minimum_size = Vector2(0, 26)
	_btn_lang_zh.add_theme_font_size_override("font_size", 11)
	_btn_lang_zh.pressed.connect(func():
		GTSfx.play_sfx("click")
		GTData.set_lang("zh")
	)
	lang_hb.add_child(_btn_lang_zh)

	_btn_lang_ja = Button.new()
	_btn_lang_ja.text = "日本語"
	_btn_lang_ja.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_btn_lang_ja.custom_minimum_size = Vector2(0, 26)
	_btn_lang_ja.add_theme_font_size_override("font_size", 11)
	_btn_lang_ja.pressed.connect(func():
		GTSfx.play_sfx("click")
		GTData.set_lang("ja")
	)
	lang_hb.add_child(_btn_lang_ja)

	# Navigation Buttons
	_btn_continue = _make_nav_btn("继续工厂", "primary")
	_btn_continue.pressed.connect(func():
		GTSfx.play_sfx("click")
		continue_game_requested.emit()
	)
	left_vb.add_child(_btn_continue)

	_btn_new = _make_nav_btn("新建工厂", "neutral")
	_btn_new.pressed.connect(func():
		GTSfx.play_sfx("click")
		new_game_requested.emit()
	)
	left_vb.add_child(_btn_new)

	_btn_saves = _make_nav_btn("存档管理", "neutral")
	_btn_saves.pressed.connect(func():
		GTSfx.play_sfx("click")
		_active_page = "saves"
		refresh()
	)
	left_vb.add_child(_btn_saves)

	_btn_demos = _make_nav_btn("示范蓝图", "neutral")
	_btn_demos.pressed.connect(func():
		GTSfx.play_sfx("click")
		_active_page = "demos"
		refresh()
	)
	left_vb.add_child(_btn_demos)

	_btn_settings = _make_nav_btn("设置与键位", "neutral")
	_btn_settings.pressed.connect(func():
		GTSfx.play_sfx("click")
		_active_page = "settings"
		refresh()
	)
	left_vb.add_child(_btn_settings)

	var flex_sp := Control.new()
	flex_sp.size_flags_vertical = Control.SIZE_EXPAND_FILL
	left_vb.add_child(flex_sp)

	_data_info_lbl = Label.new()
	_data_info_lbl.add_theme_font_size_override("font_size", 10)
	_data_info_lbl.add_theme_color_override("font_color", GTTheme.TEXT_MUTED)
	left_vb.add_child(_data_info_lbl)

	left_vb.add_child(HSeparator.new())

	_btn_quit = _make_nav_btn("退出游戏", "neutral")
	_btn_quit.custom_minimum_size = Vector2(0, 34)
	_btn_quit.pressed.connect(func():
		if _has_entered_session:
			GTSim.save_game(true)
		get_tree().quit()
	)
	left_vb.add_child(_btn_quit)

	# Vertical divider
	split.add_child(VSeparator.new())

	# -------------------------------------------------------------------------
	# Right Column: Contextual Content Area
	# -------------------------------------------------------------------------
	var right_panel := PanelContainer.new()
	right_panel.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	right_panel.size_flags_vertical = Control.SIZE_EXPAND_FILL
	right_panel.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_PANEL, Color(0, 0, 0, 0), 0, 22, 20, 0))
	split.add_child(right_panel)

	var right_vb := VBoxContainer.new()
	right_vb.add_theme_constant_override("separation", 12)
	right_panel.add_child(right_vb)

	var r_hdr := HBoxContainer.new()
	right_vb.add_child(r_hdr)

	_right_title = Label.new()
	_right_title.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_right_title.add_theme_font_size_override("font_size", 16)
	_right_title.add_theme_color_override("font_color", GTTheme.TEXT_PRIMARY)
	r_hdr.add_child(_right_title)

	_btn_overview = Button.new()
	_btn_overview.text = "概览"
	_btn_overview.add_theme_font_size_override("font_size", 11)
	GTTheme.apply_button_variant(_btn_overview, "ghost")
	_btn_overview.pressed.connect(func():
		_active_page = "overview"
		refresh()
	)
	r_hdr.add_child(_btn_overview)

	right_vb.add_child(HSeparator.new())

	var sc := ScrollContainer.new()
	sc.size_flags_vertical = Control.SIZE_EXPAND_FILL
	sc.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	right_vb.add_child(sc)

	_right_body = VBoxContainer.new()
	_right_body.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_right_body.add_theme_constant_override("separation", 10)
	sc.add_child(_right_body)


func _make_nav_btn(lbl: String, variant: String) -> Button:
	var b := Button.new()
	b.text = lbl
	b.alignment = HORIZONTAL_ALIGNMENT_LEFT
	b.custom_minimum_size = Vector2(0, 40)
	b.add_theme_font_size_override("font_size", 13)
	GTTheme.apply_button_variant(b, variant)
	GTTheme.apply_clip(b)
	return b


func _layout_shell() -> void:
	if _shell == null:
		return
	var vp: Vector2 = get_viewport_rect().size
	if vp.x <= 0.0 or vp.y <= 0.0:
		vp = Vector2(1440, 900)
	var w: float = clampf(vp.x - 100.0, 880.0, 1140.0)
	var h: float = clampf(vp.y - 84.0, 560.0, 720.0)
	w = minf(w, vp.x - 32.0)
	h = minf(h, vp.y - 32.0)
	_shell.anchor_left = 0.5
	_shell.anchor_right = 0.5
	_shell.anchor_top = 0.5
	_shell.anchor_bottom = 0.5
	_shell.offset_left = -w * 0.5
	_shell.offset_right = w * 0.5
	_shell.offset_top = -h * 0.5
	_shell.offset_bottom = h * 0.5


func refresh() -> void:
	if _right_body == null:
		return
	var is_ja := (GTData.lang == "ja")
	if _title_lbl != null:
		_title_lbl.text = GTData.tr_ui("无限工业")
	if _sub_lbl != null:
		_sub_lbl.text = GTData.tr_ui("格雷科技节点连线建厂模拟")
	if _btn_lang_zh != null:
		GTTheme.apply_button_variant(_btn_lang_zh, "active" if not is_ja else "neutral")
	if _btn_lang_ja != null:
		GTTheme.apply_button_variant(_btn_lang_ja, "active" if is_ja else "neutral")
	if _btn_continue != null:
		if _has_entered_session:
			_btn_continue.text = GTData.tr_ui("返回当前工厂")
		elif GTSim.has_any_save():
			_btn_continue.text = ("工場を再開 (スロット #%d)" if is_ja else "继续工厂 (槽位 #%d)") % GTSim.active_slot
		else:
			_btn_continue.text = GTData.tr_ui("进入工厂")
	if _btn_new != null:
		_btn_new.text = GTData.tr_ui("新建工厂")
	if _btn_saves != null:
		_btn_saves.text = GTData.tr_ui("存档管理")
	if _btn_demos != null:
		_btn_demos.text = GTData.tr_ui("示范蓝图")
	if _btn_settings != null:
		_btn_settings.text = GTData.tr_ui("设置与键位")
	if _btn_quit != null:
		_btn_quit.text = GTData.tr_ui("退出游戏")
	if _btn_overview != null:
		_btn_overview.text = GTData.tr_ui("概览")
	if _data_info_lbl != null:
		if is_ja:
			_data_info_lbl.text = "収録データ：%d アイテム · %d レシピ · %d 設備\n電圧範囲：ULV — MAX (15段階) + 超限拡張" % [
				GTData.items.size(), GTData.recipes.size(), GTData.buildings.size()
			]
		else:
			_data_info_lbl.text = "目录数据：%d 物品 · %d 配方 · %d 设备\n阶段范围：ULV — MAX (15 阶) + 超限扩展" % [
				GTData.items.size(), GTData.recipes.size(), GTData.buildings.size()
			]

	GTTheme.apply_button_variant(_btn_saves, "active" if _active_page == "saves" else "neutral")
	GTTheme.apply_button_variant(_btn_demos, "active" if _active_page == "demos" else "neutral")
	GTTheme.apply_button_variant(_btn_settings, "active" if _active_page == "settings" else "neutral")

	for c in _right_body.get_children():
		c.queue_free()

	if _active_page == "saves":
		_build_saves_page()
	elif _active_page == "demos":
		_build_demos_page()
	elif _active_page == "settings":
		_build_settings_page()
	else:
		_build_overview_page()


func _build_overview_page() -> void:
	var is_ja := (GTData.lang == "ja")
	_right_title.text = GTData.tr_ui("当前工厂概况")

	var card := PanelContainer.new()
	card.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_CARD, GTTheme.BORDER_NORMAL, 1, 14, 12))
	_right_body.add_child(card)

	var cvb := VBoxContainer.new()
	cvb.add_theme_constant_override("separation", 8)
	card.add_child(cvb)

	var top_hb := HBoxContainer.new()
	top_hb.add_theme_constant_override("separation", 10)
	cvb.add_child(top_hb)

	var era_l := Label.new()
	era_l.text = "%s  [%s]" % [GTData.tr_ui(GTSim.current_era()), GTData.tier_name(GTSim.peak_tier)]
	era_l.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	era_l.add_theme_font_size_override("font_size", 15)
	era_l.add_theme_color_override("font_color", GTTheme.TEXT_AMBER)
	GTTheme.apply_clip(era_l)
	top_hb.add_child(era_l)

	var slot_tag := Label.new()
	slot_tag.text = ("スロット #%d" if is_ja else "存档槽 #%d") % GTSim.active_slot
	slot_tag.add_theme_font_size_override("font_size", 11)
	slot_tag.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
	top_hb.add_child(slot_tag)

	var grid := GridContainer.new()
	grid.columns = 4
	grid.add_theme_constant_override("h_separation", 8)
	grid.add_theme_constant_override("v_separation", 6)
	cvb.add_child(grid)

	_add_metric_box(grid, GTData.tr_ui("工厂节点"), "%d" % GTSim.nodes.size())
	_add_metric_box(grid, GTData.tr_ui("物理连线"), "%d" % GTSim.wires.size())
	_add_metric_box(grid, GTData.tr_ui("已研科技"), "%d / %d" % [GTSim.unlocked_techs.size(), GTData.techs.size()])
	_add_metric_box(grid, GTData.tr_ui("已领任务"), "%d" % GTSim.claimed_quests.size())

	var enter_hb := HBoxContainer.new()
	enter_hb.add_theme_constant_override("separation", 8)
	cvb.add_child(enter_hb)

	var go_btn := Button.new()
	go_btn.text = GTData.tr_ui("返回工厂视图" if _has_entered_session else "进入当前工厂")
	go_btn.custom_minimum_size = Vector2(140, 34)
	go_btn.add_theme_font_size_override("font_size", 12)
	GTTheme.apply_button_variant(go_btn, "primary")
	go_btn.pressed.connect(func():
		GTSfx.play_sfx("click")
		continue_game_requested.emit()
	)
	enter_hb.add_child(go_btn)

	if _has_entered_session:
		var save_btn := Button.new()
		save_btn.text = GTData.tr_ui("保存进度")
		save_btn.custom_minimum_size = Vector2(100, 34)
		save_btn.add_theme_font_size_override("font_size", 12)
		save_btn.pressed.connect(func():
			GTSim.save_game(false, GTSim.active_slot)
			refresh()
		)
		enter_hb.add_child(save_btn)

	var guide := PanelContainer.new()
	guide.add_theme_stylebox_override("panel", GTTheme.recessed_box(14, 12))
	_right_body.add_child(guide)

	var gvb := VBoxContainer.new()
	gvb.add_theme_constant_override("separation", 8)
	guide.add_child(gvb)

	var gh := Label.new()
	gh.text = "初心者クイックスタート（青銅 → 蒸気 → 終盤）" if is_ja else "新手快速上手路线（青铜 → 蒸汽 → 终局）"
	gh.add_theme_font_size_override("font_size", 15)
	gh.add_theme_color_override("font_color", GTTheme.TEXT_AMBER)
	gvb.add_child(gh)

	var steps_row := HBoxContainer.new()
	steps_row.add_theme_constant_override("separation", 8)
	gvb.add_child(steps_row)

	var step_cards: Array = [
		["01 青銅を精錬", "石の製錬炉と銅・錫鉱脈を配置し、最初の青銅インゴット×8を精錬", GTTheme.ACCENT_AMBER],
		["02 蒸気時代へ", "報酬を受取り蒸気技術を解放、揚水ポンプと燃煤ボイラーを接続", GTTheme.ACCENT_STEEL],
		["03 31段階へ発展", "左上の6段階ガイド・クエスト帳(Q)・JEI(J)で巨大工場を構築", GTTheme.ACCENT_OK],
	] if is_ja else [
		["01 炼制青铜锭", "放置基础熔炉与铜/锡矿脉，切【土法青铜】炼出首批青铜锭 ×8", GTTheme.ACCENT_AMBER],
		["02 解锁蒸汽时代", "任务书 (Q) 领奖并在科技树 (T) 解锁蒸汽，建取水泵与燃煤锅炉", GTTheme.ACCENT_STEEL],
		["03 攀升 31 阶", "跟随左上角 6 步实时引导、任务书与 JEI 轻松扩张工业版图", GTTheme.ACCENT_OK],
	]
	for sc in step_cards:
		var sp := PanelContainer.new()
		sp.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		sp.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_PANEL, sc[2], 2, 10, 8, 10))
		steps_row.add_child(sp)
		var svb := VBoxContainer.new()
		svb.add_theme_constant_override("separation", 4)
		sp.add_child(svb)
		var st := Label.new()
		st.text = str(sc[0])
		st.add_theme_font_size_override("font_size", 14)
		st.add_theme_color_override("font_color", sc[2])
		svb.add_child(st)
		var sd := Label.new()
		sd.text = str(sc[1])
		sd.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		sd.add_theme_font_size_override("font_size", 12)
		sd.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		svb.add_child(sd)

	var tip_l := Label.new()
	tip_l.text = "ヒント：右ドラッグで画面移動 · ホイールで拡大縮小 · 出力丸口から入力丸口へ左ドラッグで配線（進入後は左上ガイドが常時サポートします）" if is_ja else "小贴士：右键拖动画布 · 滚轮缩放 · 从右侧圆口拖到左侧圆口连线（进入工厂后左上角「新手引导」会全程实时带路）"
	tip_l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	tip_l.add_theme_font_size_override("font_size", 12)
	tip_l.add_theme_color_override("font_color", GTTheme.TEXT_MUTED)
	gvb.add_child(tip_l)


func _add_metric_box(parent: Control, k_txt: String, v_txt: String) -> void:
	var p := PanelContainer.new()
	p.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	p.add_theme_stylebox_override("panel", GTTheme.recessed_box(8, 6))
	parent.add_child(p)
	var vb := VBoxContainer.new()
	vb.add_theme_constant_override("separation", 2)
	p.add_child(vb)
	var kl := Label.new()
	kl.text = k_txt
	kl.add_theme_font_size_override("font_size", 10)
	kl.add_theme_color_override("font_color", GTTheme.TEXT_MUTED)
	vb.add_child(kl)
	var vl := Label.new()
	vl.text = v_txt
	vl.add_theme_font_size_override("font_size", 13)
	vl.add_theme_color_override("font_color", GTTheme.TEXT_PRIMARY)
	vb.add_child(vl)


func _build_saves_page() -> void:
	var is_ja := (GTData.lang == "ja")
	_right_title.text = GTData.tr_ui("存档槽位管理")
	for s_idx: int in [1, 2, 3]:
		var meta: Dictionary = GTSim.get_slot_meta(s_idx)
		var exists: bool = bool(meta.get("exists", false))
		var is_cur: bool = (GTSim.active_slot == s_idx)

		var card := PanelContainer.new()
		card.add_theme_stylebox_override("panel", GTTheme.panel_box(
			GTTheme.BG_CARD,
			GTTheme.ACCENT_AMBER_DIM if is_cur else GTTheme.BORDER_NORMAL,
			1, 12, 10
		))
		_right_body.add_child(card)

		var row := HBoxContainer.new()
		row.add_theme_constant_override("separation", 8)
		card.add_child(row)

		var info := VBoxContainer.new()
		info.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		info.add_theme_constant_override("separation", 3)
		row.add_child(info)

		var l1 := Label.new()
		var cur_tag := ("  [現在]" if is_ja else "  [当前]") if is_cur else ""
		l1.text = ("スロット #%d%s" if is_ja else "存档槽 #%d%s") % [s_idx, cur_tag]
		l1.add_theme_font_size_override("font_size", 13)
		l1.add_theme_color_override("font_color", GTTheme.TEXT_AMBER if is_cur else GTTheme.TEXT_PRIMARY)
		info.add_child(l1)

		var l2 := Label.new()
		if exists:
			var fmt := "電圧 %s · ノード %d · 技術 %d · 任務 %d · %d秒" if is_ja else "电压 %s · 节点 %d · 科技 %d · 任务 %d · 时长 %d 秒"
			l2.text = fmt % [
				str(meta.get("tier_name", "ULV")),
				int(meta.get("nodes", 0)),
				int(meta.get("techs", 0)),
				int(meta.get("quests", 0)),
				int(meta.get("sim_seconds", 0)),
			]
		else:
			l2.text = GTData.tr_ui("空槽位")
		l2.add_theme_font_size_override("font_size", 11)
		l2.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		GTTheme.apply_clip(l2)
		info.add_child(l2)

		var cap_s: int = s_idx
		var b_load := Button.new()
		b_load.text = GTData.tr_ui("读取进入")
		b_load.disabled = not exists
		b_load.add_theme_font_size_override("font_size", 11)
		if exists:
			GTTheme.apply_button_variant(b_load, "primary" if is_cur else "neutral")
		b_load.pressed.connect(func():
			GTSfx.play_sfx("click")
			load_slot_requested.emit(cap_s)
		)
		row.add_child(b_load)

		if _has_entered_session:
			var b_save := Button.new()
			b_save.text = GTData.tr_ui("保存至此")
			b_save.add_theme_font_size_override("font_size", 11)
			b_save.pressed.connect(func():
				GTSim.save_game(false, cap_s)
				refresh()
			)
			row.add_child(b_save)

		var b_del := Button.new()
		b_del.text = GTData.tr_ui("清空")
		b_del.disabled = not exists
		b_del.add_theme_font_size_override("font_size", 11)
		if exists:
			GTTheme.apply_button_variant(b_del, "danger")
		b_del.pressed.connect(func():
			GTSim.delete_slot(cap_s)
			refresh()
		)
		row.add_child(b_del)


func _build_demos_page() -> void:
	_right_title.text = GTData.tr_ui("示范产线蓝图")
	var demos := [
		{
			"id": 0,
			"tier": "ULV — LV",
			"title": GTData.tr_ui("基础四线开局示范"),
			"desc": GTData.tr_ui("蒸汽锅炉、青铜合金冶炼、初级电路组装与入库物流闭环。"),
		},
		{
			"id": 1,
			"tier": "MV — HV",
			"title": GTData.tr_ui("石化乙烯 / 聚乙烯 / PTFE 示范"),
			"desc": GTData.tr_ui("原油裂化、蒸馏塔分馏、聚乙烯与聚四氟乙烯连续化工产线。"),
		},
		{
			"id": 2,
			"tier": "LuV — UV",
			"title": GTData.tr_ui("核聚变中子素产线示范"),
			"desc": GTData.tr_ui("聚变反应堆高能等离子体供能与中子素晚期材料合成链。"),
		},
		{
			"id": 3,
			"tier": "MAX+16",
			"title": GTData.tr_ui("超限扩展终局示范"),
			"desc": GTData.tr_ui("体验鸿蒙之眼、超立方核心塔与 36.89 EEU/t 满载供电网络。"),
		},
	]
	for d_raw in demos:
		var d: Dictionary = d_raw
		var card := PanelContainer.new()
		card.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_CARD, GTTheme.BORDER_NORMAL, 1, 12, 10))
		_right_body.add_child(card)

		var row := HBoxContainer.new()
		row.add_theme_constant_override("separation", 10)
		card.add_child(row)

		var vb := VBoxContainer.new()
		vb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		vb.add_theme_constant_override("separation", 3)
		row.add_child(vb)

		var tl := Label.new()
		tl.text = "[%s]  %s" % [str(d["tier"]), str(d["title"])]
		tl.add_theme_font_size_override("font_size", 13)
		tl.add_theme_color_override("font_color", GTTheme.TEXT_PRIMARY)
		vb.add_child(tl)

		var dl := Label.new()
		dl.text = str(d["desc"])
		dl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		dl.add_theme_font_size_override("font_size", 11)
		dl.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		vb.add_child(dl)

		var did: int = int(d["id"])
		var btn := Button.new()
		btn.text = GTData.tr_ui("部署并进入")
		btn.custom_minimum_size = Vector2(96, 32)
		btn.size_flags_vertical = Control.SIZE_SHRINK_CENTER
		btn.add_theme_font_size_override("font_size", 11)
		GTTheme.apply_button_variant(btn, "steel")
		btn.pressed.connect(func():
			GTSfx.play_sfx("click")
			deploy_demo_requested.emit(did)
		)
		row.add_child(btn)


func _build_settings_page() -> void:
	var is_ja := (GTData.lang == "ja")
	_right_title.text = GTData.tr_ui("设置与快捷键")

	var lang_card := PanelContainer.new()
	lang_card.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_CARD, GTTheme.BORDER_NORMAL, 1, 12, 10))
	_right_body.add_child(lang_card)
	var lhb := HBoxContainer.new()
	lhb.add_theme_constant_override("separation", 10)
	lang_card.add_child(lhb)
	var ll := Label.new()
	ll.text = GTData.tr_ui("界面语言 / 言語 (Language)")
	ll.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	ll.add_theme_font_size_override("font_size", 12)
	lhb.add_child(ll)
	var bzh := Button.new()
	bzh.text = "简体中文"
	bzh.custom_minimum_size = Vector2(80, 28)
	bzh.add_theme_font_size_override("font_size", 11)
	GTTheme.apply_button_variant(bzh, "active" if not is_ja else "neutral")
	bzh.pressed.connect(func(): GTData.set_lang("zh"))
	lhb.add_child(bzh)
	var bja := Button.new()
	bja.text = "日本語"
	bja.custom_minimum_size = Vector2(80, 28)
	bja.add_theme_font_size_override("font_size", 11)
	GTTheme.apply_button_variant(bja, "active" if is_ja else "neutral")
	bja.pressed.connect(func(): GTData.set_lang("ja"))
	lhb.add_child(bja)

	var scale_card := PanelContainer.new()
	scale_card.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_CARD, GTTheme.BORDER_NORMAL, 1, 12, 10))
	_right_body.add_child(scale_card)
	var shb := HBoxContainer.new()
	shb.add_theme_constant_override("separation", 8)
	scale_card.add_child(shb)
	var sl := Label.new()
	sl.text = "UI 表示スケール（高精細スケーリング）" if is_ja else "界面清晰度缩放（高分屏适配）"
	sl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	sl.add_theme_font_size_override("font_size", 12)
	shb.add_child(sl)
	var cur_scale: float = get_window().content_scale_factor if get_window() != null else 1.0
	for sc_v: float in [1.0, 1.25, 1.50]:
		var sb := Button.new()
		sb.text = "%d%%" % int(round(sc_v * 100.0))
		sb.custom_minimum_size = Vector2(56, 28)
		sb.add_theme_font_size_override("font_size", 11)
		GTTheme.apply_button_variant(sb, "active" if absf(cur_scale - sc_v) < 0.05 else "neutral")
		var cap_sc: float = sc_v
		sb.pressed.connect(func():
			GTSfx.play_sfx("click")
			if get_window() != null:
				get_window().content_scale_factor = cap_sc
			call_deferred("_layout_shell")
			refresh()
		)
		shb.add_child(sb)

	var audio_card := PanelContainer.new()
	audio_card.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_CARD, GTTheme.BORDER_NORMAL, 1, 12, 10))
	_right_body.add_child(audio_card)

	var ahb := HBoxContainer.new()
	ahb.add_theme_constant_override("separation", 10)
	audio_card.add_child(ahb)

	var al := Label.new()
	al.text = GTData.tr_ui("工业操作音效（建造 / 连线 / 研究提示音）")
	al.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	al.add_theme_font_size_override("font_size", 12)
	ahb.add_child(al)

	var ab := Button.new()
	ab.text = GTData.tr_ui("已静音" if GTSfx.muted else "已开启")
	ab.custom_minimum_size = Vector2(84, 30)
	ab.add_theme_font_size_override("font_size", 11)
	GTTheme.apply_button_variant(ab, "neutral" if GTSfx.muted else "success")
	ab.pressed.connect(func():
		GTSfx.muted = not GTSfx.muted
		if not GTSfx.muted:
			GTSfx.play_sfx("click")
		refresh()
	)
	ahb.add_child(ab)

	var keys_card := PanelContainer.new()
	keys_card.add_theme_stylebox_override("panel", GTTheme.recessed_box(12, 10))
	_right_body.add_child(keys_card)

	var kvb := VBoxContainer.new()
	kvb.add_theme_constant_override("separation", 6)
	keys_card.add_child(kvb)

	var kh := Label.new()
	kh.text = GTData.tr_ui("常用快捷键")
	kh.add_theme_font_size_override("font_size", 12)
	kh.add_theme_color_override("font_color", GTTheme.TEXT_AMBER)
	kvb.add_child(kh)

	var kgrid := GridContainer.new()
	kgrid.columns = 2
	kgrid.add_theme_constant_override("h_separation", 18)
	kgrid.add_theme_constant_override("v_separation", 5)
	kvb.add_child(kgrid)

	for pair in [
		["WASD / 右键拖拽" if not is_ja else "WASD / 右ドラッグ", GTData.tr_ui("平移工厂画布")],
		["鼠标滚轮 / F" if not is_ja else "ホイール / F", GTData.tr_ui("缩放视角 / 居中全览")],
		["F1 – F7 / 1 – 9", GTData.tr_ui("打开建造分类 / 快捷建造")],
		["C / X / Del", GTData.tr_ui("吸管克隆 / 拆除模式 / 删除选中")],
		["Ctrl+C / Ctrl+V", GTData.tr_ui("复制 / 粘贴蓝图字符串")],
		["T / Q / I / J", GTData.tr_ui("科技树 / 任务书 / 仓库 / JEI")],
		["P / M / L", GTData.tr_ui("产能统计 / 小地图 / 自动整理")],
		["Tab / Space / Esc", GTData.tr_ui("折叠左侧 / 暂停模拟 / 主菜单")],
	]:
		var k1 := Label.new()
		k1.text = str(pair[0])
		k1.add_theme_font_size_override("font_size", 11)
		k1.add_theme_color_override("font_color", GTTheme.TEXT_PRIMARY)
		kgrid.add_child(k1)
		var k2 := Label.new()
		k2.text = str(pair[1])
		k2.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		k2.add_theme_font_size_override("font_size", 11)
		k2.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		kgrid.add_child(k2)
