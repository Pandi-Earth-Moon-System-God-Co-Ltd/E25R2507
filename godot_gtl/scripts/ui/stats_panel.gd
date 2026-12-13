class_name StatsPanel
extends PanelContainer
## Industrial Power Grid & Production Throughput Statistics Modal (P key).
## Dynamically fits any viewport size without overflowing screen edges.

const GTTheme = preload("res://scripts/ui/gt_theme.gd")

signal inspect_item_requested(item_id: String)

var _eu_chart: _LineChart
var _steam_chart: _LineChart
var _prod_box: VBoxContainer
var _cons_box: VBoxContainer
var _summary_lbl: Label
var _title_lbl: Label
var _close_btn: Button
var _prod_hdr_lbl: Label
var _cons_hdr_lbl: Label


class _LineChart extends Control:
	var title_txt: String = ""
	var unit_eu: bool = true
	var series_a: Array = []
	var series_b: Array = []
	var col_a: Color = GTTheme.ACCENT_OK
	var col_b: Color = GTTheme.ACCENT_AMBER
	var lbl_a: String = "产出"
	var lbl_b: String = "消耗"

	func _init() -> void:
		custom_minimum_size = Vector2(220, 136)
		clip_contents = true

	func _draw() -> void:
		var font := GTTheme.get_ui_font()
		draw_rect(Rect2(Vector2.ZERO, size), GTTheme.BG_RECESSED, true)
		draw_rect(Rect2(Vector2.ZERO, size), GTTheme.BORDER_SUBTLE, false, 1.0)

		var pad_l := 10.0
		var pad_r := 10.0
		var pad_t := 26.0
		var pad_b := 14.0
		var cw := maxf(40.0, size.x - pad_l - pad_r)
		var ch := maxf(30.0, size.y - pad_t - pad_b)

		var max_v := 1.0
		for v in series_a:
			max_v = maxf(max_v, float(v))
		for v in series_b:
			max_v = maxf(max_v, float(v))
		max_v *= 1.15

		for i in range(4):
			var gy := pad_t + ch * float(i) / 3.0
			draw_line(Vector2(pad_l, gy), Vector2(size.x - pad_r, gy), Color(0.80, 0.85, 0.91, 0.72), 1.0)

		_draw_series(series_a, max_v, col_a, pad_l, pad_t, cw, ch)
		_draw_series(series_b, max_v, col_b, pad_l, pad_t, cw, ch)

		var last_a: float = float(series_a[series_a.size() - 1]) if not series_a.is_empty() else 0.0
		var last_b: float = float(series_b[series_b.size() - 1]) if not series_b.is_empty() else 0.0
		var fa: String = (GTData.format_eu(last_a) + " EU/s") if unit_eu else ("%d mB/s" % int(last_a))
		var fb: String = (GTData.format_eu(last_b) + " EU/s") if unit_eu else ("%d mB/s" % int(last_b))
		draw_string(font, Vector2(pad_l, 17), title_txt, HORIZONTAL_ALIGNMENT_LEFT, cw * 0.42, 11, GTTheme.TEXT_PRIMARY)
		draw_string(font, Vector2(pad_l + cw * 0.36, 17), "%s %s  %s %s" % [lbl_a, fa, lbl_b, fb], HORIZONTAL_ALIGNMENT_RIGHT, cw * 0.64, 10, GTTheme.TEXT_SECONDARY)

	func _draw_series(arr: Array, max_v: float, col: Color, pad_l: float, pad_t: float, cw: float, ch: float) -> void:
		if arr.size() < 2:
			return
		var pts := PackedVector2Array()
		var n := arr.size()
		for i in range(n):
			var x: float = pad_l + cw * float(i) / float(n - 1)
			var y: float = pad_t + ch * (1.0 - clampf(float(arr[i]) / max_v, 0.0, 1.0))
			pts.append(Vector2(x, y))
		draw_polyline(pts, col, 2.0, true)


func _ready() -> void:
	visible = false
	add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_PANEL, GTTheme.BORDER_STRONG, 1, 12, 10))
	fit_viewport(Vector2(1440, 900))

	var vb := VBoxContainer.new()
	vb.add_theme_constant_override("separation", 8)
	add_child(vb)

	var hdr := HBoxContainer.new()
	hdr.add_theme_constant_override("separation", 8)
	vb.add_child(hdr)

	_title_lbl = Label.new()
	_title_lbl.text = "电网与产线吞吐统计 (P)"
	_title_lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_title_lbl.add_theme_font_size_override("font_size", 14)
	_title_lbl.add_theme_color_override("font_color", GTTheme.TEXT_AMBER)
	hdr.add_child(_title_lbl)

	_summary_lbl = Label.new()
	_summary_lbl.add_theme_font_size_override("font_size", 11)
	_summary_lbl.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
	hdr.add_child(_summary_lbl)

	_close_btn = Button.new()
	_close_btn.text = "关闭"
	_close_btn.pressed.connect(func(): visible = false)
	hdr.add_child(_close_btn)

	var charts := HBoxContainer.new()
	charts.add_theme_constant_override("separation", 8)
	vb.add_child(charts)

	_eu_chart = _LineChart.new()
	_eu_chart.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_eu_chart.title_txt = "电网功率 (60s)"
	_eu_chart.unit_eu = true
	_eu_chart.lbl_a = "发电"
	_eu_chart.lbl_b = "耗电"
	charts.add_child(_eu_chart)

	_steam_chart = _LineChart.new()
	_steam_chart.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_steam_chart.title_txt = "蒸汽管网 (60s)"
	_steam_chart.unit_eu = false
	_steam_chart.col_a = GTTheme.ACCENT_STEEL
	_steam_chart.col_b = GTTheme.ACCENT_DANGER
	_steam_chart.lbl_a = "产汽"
	_steam_chart.lbl_b = "耗汽"
	charts.add_child(_steam_chart)

	var lists := HBoxContainer.new()
	lists.size_flags_vertical = Control.SIZE_EXPAND_FILL
	lists.add_theme_constant_override("separation", 8)
	vb.add_child(lists)

	_prod_box = _make_rate_col(lists, "实时净产出 (+/s · 点击查 JEI)", GTTheme.ACCENT_OK, true)
	_cons_box = _make_rate_col(lists, "实时净消耗 (-/s · 点击查 JEI)", GTTheme.ACCENT_DANGER, false)
	apply_language()


func apply_language() -> void:
	if _title_lbl != null:
		_title_lbl.text = GTData.tr_ui("电网与产线吞吐统计 (P)")
	if _close_btn != null:
		_close_btn.text = GTData.tr_ui("关闭")
	if _eu_chart != null:
		_eu_chart.title_txt = GTData.tr_ui("电网功率 (60s)")
		_eu_chart.lbl_a = GTData.tr_ui("发电")
		_eu_chart.lbl_b = GTData.tr_ui("耗电")
		_eu_chart.queue_redraw()
	if _steam_chart != null:
		_steam_chart.title_txt = GTData.tr_ui("蒸汽管网 (60s)")
		_steam_chart.lbl_a = GTData.tr_ui("产汽")
		_steam_chart.lbl_b = GTData.tr_ui("耗汽")
		_steam_chart.queue_redraw()
	if _prod_hdr_lbl != null:
		_prod_hdr_lbl.text = GTData.tr_ui("实时净产出 (+/s · 点击查 JEI)")
	if _cons_hdr_lbl != null:
		_cons_hdr_lbl.text = GTData.tr_ui("实时净消耗 (-/s · 点击查 JEI)")
	if visible:
		refresh()


func fit_viewport(vp: Vector2) -> void:
	var w: float = minf(820.0, vp.x - 48.0)
	var h: float = minf(540.0, vp.y - 64.0)
	anchor_left = 0.5
	anchor_right = 0.5
	anchor_top = 0.5
	anchor_bottom = 0.5
	offset_left = -w * 0.5
	offset_right = w * 0.5
	offset_top = -h * 0.5
	offset_bottom = h * 0.5


func _make_rate_col(parent: Control, hdr_txt: String, col: Color, is_prod: bool) -> VBoxContainer:
	var p := PanelContainer.new()
	p.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	p.size_flags_vertical = Control.SIZE_EXPAND_FILL
	p.add_theme_stylebox_override("panel", GTTheme.recessed_box(8, 7))
	parent.add_child(p)

	var vb := VBoxContainer.new()
	vb.add_theme_constant_override("separation", 5)
	p.add_child(vb)

	var l := Label.new()
	l.text = hdr_txt
	l.add_theme_font_size_override("font_size", 11)
	l.add_theme_color_override("font_color", col)
	vb.add_child(l)
	if is_prod:
		_prod_hdr_lbl = l
	else:
		_cons_hdr_lbl = l

	var sc := ScrollContainer.new()
	sc.size_flags_vertical = Control.SIZE_EXPAND_FILL
	sc.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	vb.add_child(sc)

	var body := VBoxContainer.new()
	body.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	body.add_theme_constant_override("separation", 3)
	sc.add_child(body)
	return body


func refresh() -> void:
	if not visible:
		return
	var active_n := 0
	for nd in GTSim.nodes.values():
		if bool(nd.get("active", false)):
			active_n += 1
	var is_ja := (GTData.lang == "ja")
	_summary_lbl.text = ("稼働ノード %d/%d · 経過 %d 秒" if is_ja else "运行节点 %d/%d · 已运行 %d 秒") % [active_n, GTSim.nodes.size(), int(GTSim.sim_seconds)]

	_eu_chart.series_a = GTSim.history_eu_gen
	_eu_chart.series_b = GTSim.history_eu_use
	_eu_chart.queue_redraw()
	_steam_chart.series_a = GTSim.history_steam_gen
	_steam_chart.series_b = GTSim.history_steam_use
	_steam_chart.queue_redraw()

	for c in _prod_box.get_children():
		c.queue_free()
	for c in _cons_box.get_children():
		c.queue_free()

	var pos_rows: Array = []
	var neg_rows: Array = []
	for k in GTSim.rates.keys():
		var rv: float = float(GTSim.rates[k])
		if rv >= 0.05:
			pos_rows.append({"id": str(k), "rate": rv})
		elif rv <= -0.05:
			neg_rows.append({"id": str(k), "rate": rv})
	pos_rows.sort_custom(func(a: Dictionary, b: Dictionary) -> bool: return float(a["rate"]) > float(b["rate"]))
	neg_rows.sort_custom(func(a: Dictionary, b: Dictionary) -> bool: return float(a["rate"]) < float(b["rate"]))

	_fill_rate_list(_prod_box, pos_rows, GTTheme.ACCENT_OK, GTData.tr_ui("暂无净产出"))
	_fill_rate_list(_cons_box, neg_rows, GTTheme.ACCENT_DANGER, GTData.tr_ui("暂无净消耗"))


func _fill_rate_list(box: VBoxContainer, rows: Array, col: Color, empty_txt: String) -> void:
	if rows.is_empty():
		var l := Label.new()
		l.text = empty_txt
		l.add_theme_font_size_override("font_size", 11)
		l.add_theme_color_override("font_color", GTTheme.TEXT_MUTED)
		box.add_child(l)
		return
	var cap: int = mini(rows.size(), 16)
	for i in range(cap):
		var row: Dictionary = rows[i]
		var iid: String = str(row["id"])
		var rv: float = float(row["rate"])
		var btn := Button.new()
		btn.alignment = HORIZONTAL_ALIGNMENT_LEFT
		btn.icon = GTData.get_item_icon(iid)
		btn.expand_icon = true
		btn.custom_minimum_size = Vector2(0, 26)
		btn.add_theme_font_size_override("font_size", 11)
		btn.add_theme_color_override("font_color", col)
		GTTheme.apply_clip(btn)
		var inv_tag := "在庫" if GTData.lang == "ja" else "库"
		btn.text = "%s  %+.1f/s  (%s %d)" % [GTData.item_name(iid), rv, inv_tag, GTSim.qty(iid)]
		btn.pressed.connect(func():
			visible = false
			inspect_item_requested.emit(iid)
		)
		box.add_child(btn)
