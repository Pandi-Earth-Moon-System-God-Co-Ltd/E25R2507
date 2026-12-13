class_name MinimapPanel
extends PanelContainer
## Interactive Blueprint Minimap (bottom-left, toggleable with M).
## Sized cleanly at 206x178 so it never collides with the centered bottom build dock.

const GTTheme = preload("res://scripts/ui/gt_theme.gd")

signal collapse_requested

var canvas_ref: Node2D
var _radar: _RadarDraw
var _stats_lbl: Label
var _title_lbl: Label
var _fit_btn: Button
var _hide_btn: Button


class _RadarDraw extends Control:
	var owner_panel: MinimapPanel
	var _dragging: bool = false
	var _bounds: Rect2 = Rect2(0, 0, 1200, 800)

	func _init() -> void:
		custom_minimum_size = Vector2(190, 118)
		clip_contents = true
		mouse_filter = Control.MOUSE_FILTER_STOP

	func _process(_delta: float) -> void:
		if is_visible_in_tree():
			queue_redraw()

	func _compute_bounds() -> Rect2:
		if GTSim.nodes.is_empty():
			return Rect2(0, 0, 1200, 800)
		var min_x := INF
		var min_y := INF
		var max_x := -INF
		var max_y := -INF
		for nid in GTSim.nodes.keys():
			var p: Vector2 = GTSim.nodes[nid]["pos"]
			min_x = minf(min_x, p.x)
			min_y = minf(min_y, p.y)
			max_x = maxf(max_x, p.x + 244.0)
			max_y = maxf(max_y, p.y + 140.0)
		var pad := 220.0
		var w := maxf(800.0, (max_x - min_x) + pad * 2.0)
		var h := maxf(540.0, (max_y - min_y) + pad * 2.0)
		return Rect2(min_x - pad, min_y - pad, w, h)

	func _world_to_radar(wp: Vector2) -> Vector2:
		var sx: float = (wp.x - _bounds.position.x) / maxf(1.0, _bounds.size.x)
		var sy: float = (wp.y - _bounds.position.y) / maxf(1.0, _bounds.size.y)
		return Vector2(sx * size.x, sy * size.y)

	func _radar_to_world(rp: Vector2) -> Vector2:
		var nx: float = clampf(rp.x / maxf(1.0, size.x), 0.0, 1.0)
		var ny: float = clampf(rp.y / maxf(1.0, size.y), 0.0, 1.0)
		return Vector2(_bounds.position.x + nx * _bounds.size.x, _bounds.position.y + ny * _bounds.size.y)

	func _jump_camera(rp: Vector2) -> void:
		if owner_panel != null and owner_panel.canvas_ref != null and owner_panel.canvas_ref.has_method("focus_world"):
			owner_panel.canvas_ref.call("focus_world", _radar_to_world(rp))

	func _gui_input(event: InputEvent) -> void:
		if event is InputEventMouseButton:
			var mb := event as InputEventMouseButton
			if mb.button_index == MOUSE_BUTTON_LEFT:
				_dragging = mb.pressed
				if mb.pressed:
					_jump_camera(mb.position)
				accept_event()
		elif event is InputEventMouseMotion and _dragging:
			var mm := event as InputEventMouseMotion
			_jump_camera(mm.position)
			accept_event()

	func _draw() -> void:
		_bounds = _compute_bounds()
		draw_rect(Rect2(Vector2.ZERO, size), GTTheme.BG_RECESSED, true)

		# Subtle bright drafting grid
		for i in range(1, 4):
			var gx := size.x * float(i) / 4.0
			var gy := size.y * float(i) / 4.0
			draw_line(Vector2(gx, 0), Vector2(gx, size.y), Color(0.80, 0.85, 0.92, 0.75), 1.0)
			draw_line(Vector2(0, gy), Vector2(size.x, gy), Color(0.80, 0.85, 0.92, 0.75), 1.0)

		# Wires
		for w in GTSim.wires:
			var fn: String = str(w["from_node"])
			var tn: String = str(w["to_node"])
			if not GTSim.nodes.has(fn) or not GTSim.nodes.has(tn):
				continue
			var p0 := _world_to_radar(Vector2(GTSim.nodes[fn]["pos"]) + Vector2(244.0, 48.0))
			var p1 := _world_to_radar(Vector2(GTSim.nodes[tn]["pos"]) + Vector2(0.0, 48.0))
			var active := float(w.get("last_flow", 0.0)) > 0.0
			draw_line(p0, p1, Color(0.75, 0.62, 0.36, 0.55 if active else 0.20), 1.0)

		# Nodes
		var stalled_cnt := 0
		for nid in GTSim.nodes.keys():
			var nd: Dictionary = GTSim.nodes[nid]
			var rp := _world_to_radar(Vector2(nd["pos"]))
			var rw := maxf(4.0, 244.0 / _bounds.size.x * size.x)
			var rh := maxf(3.0, 96.0 / _bounds.size.y * size.y)
			var active: bool = bool(nd.get("active", false))
			var st: String = str(nd.get("status", ""))
			var is_bottleneck := (not active) and (st.contains("缺") or st.contains("不足") or st.contains("满") or st.contains("炉温") or st.contains("装配"))
			if is_bottleneck:
				stalled_cnt += 1
			var col := GTTheme.ACCENT_AMBER if str(nid) == GTSim.selected_node_id else (GTTheme.ACCENT_OK if active else (GTTheme.ACCENT_DANGER if is_bottleneck else Color(0.58, 0.60, 0.64)))
			draw_rect(Rect2(rp, Vector2(rw, rh)), col, true)

		# Camera Viewport Rectangle
		if owner_panel != null and owner_panel.canvas_ref != null:
			var cam_v: Variant = owner_panel.canvas_ref.get("cam")
			if cam_v is Camera2D:
				var cam := cam_v as Camera2D
				var vp_w: Vector2 = get_viewport_rect().size / cam.zoom
				var tl := _world_to_radar(cam.position - vp_w * 0.5)
				var br := _world_to_radar(cam.position + vp_w * 0.5)
				draw_rect(Rect2(tl, br - tl), Color(0.18, 0.45, 0.78, 0.85), false, 1.5)

		if owner_panel != null and owner_panel._stats_lbl != null:
			var is_ja := (GTData.lang == "ja")
			owner_panel._stats_lbl.text = (("ボトルネック %d · クリック移動" if is_ja else "瓶颈 %d · 点击跳转") % stalled_cnt) if stalled_cnt > 0 else GTData.tr_ui("运行正常 · 点击跳转")
			owner_panel._stats_lbl.add_theme_color_override("font_color", GTTheme.ACCENT_DANGER if stalled_cnt > 0 else GTTheme.TEXT_SECONDARY)


func _ready() -> void:
	add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_PANEL, GTTheme.BORDER_STRONG, 1, 6, 6))

	var vb := VBoxContainer.new()
	vb.add_theme_constant_override("separation", 4)
	add_child(vb)

	var hdr := HBoxContainer.new()
	hdr.add_theme_constant_override("separation", 4)
	vb.add_child(hdr)

	_title_lbl = Label.new()
	_title_lbl.text = "小地图 (M)"
	_title_lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_title_lbl.add_theme_font_size_override("font_size", 13)
	_title_lbl.add_theme_color_override("font_color", GTTheme.TEXT_AMBER)
	hdr.add_child(_title_lbl)

	_fit_btn = Button.new()
	_fit_btn.text = "全览"
	_fit_btn.tooltip_text = "视角居中全览所有节点 (F)"
	_fit_btn.add_theme_font_size_override("font_size", 12)
	_fit_btn.pressed.connect(func():
		if canvas_ref != null and canvas_ref.has_method("fit_all_nodes"):
			canvas_ref.call("fit_all_nodes")
	)
	hdr.add_child(_fit_btn)

	_hide_btn = Button.new()
	_hide_btn.text = "▾"
	_hide_btn.tooltip_text = "收起小地图 (M)"
	_hide_btn.add_theme_font_size_override("font_size", 12)
	_hide_btn.pressed.connect(func(): collapse_requested.emit())
	hdr.add_child(_hide_btn)

	_radar = _RadarDraw.new()
	_radar.owner_panel = self
	vb.add_child(_radar)

	_stats_lbl = Label.new()
	_stats_lbl.add_theme_font_size_override("font_size", 12)
	_stats_lbl.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
	_stats_lbl.text = "点击跳转视角"
	vb.add_child(_stats_lbl)
	apply_language()


func apply_language() -> void:
	if _title_lbl != null:
		_title_lbl.text = GTData.tr_ui("小地图 (M)")
	if _fit_btn != null:
		_fit_btn.text = GTData.tr_ui("全览")
	if _stats_lbl != null:
		_stats_lbl.text = GTData.tr_ui("点击跳转视角")
	if _radar != null:
		_radar.queue_redraw()
