class_name TechTreePanel
extends PanelContainer
## Industrial Tech Tree, Quest Book & Milestone Panel (T / Q keys).
## Responsive two-row header prevents horizontal overflow on 1024px+ viewports.

const GTTheme = preload("res://scripts/ui/gt_theme.gd")

signal inspect_item_requested(item_id: String)
signal track_tech_requested(tech_id: String)
signal build_machine_requested(building_id: String)

const NODE_W := 204.0
const NODE_H := 86.0
const COL_STEP := 280.0
const ROW_STEP := 136.0

const ERA_HEADERS := [
	"START · 我的世界原版",
	"ULV · 青铜与蒸汽",
	"ULV · 进阶冶钢",
	"LV · 低压电气",
	"LV · 电子化工",
	"LV→MV · 电力高炉",
	"MV · 中压",
	"HV · 高压",
	"EV · 超高压",
	"IV · 强导压",
	"LuV · 剧差压",
	"ZPM · 零点压",
	"UV · 极限压",
	"UHV · 极高压",
	"UEV · 极超压",
	"UIV · 极巨压",
	"UXV · 极顶压",
	"OpV · 过载压",
	"MAX · 主线终点",
	"扩展 · MAX+1",
	"扩展 · MAX+2",
	"扩展 · MAX+3",
	"扩展 · MAX+4",
	"扩展 · MAX+5",
	"扩展 · MAX+6",
	"扩展 · MAX+7",
	"扩展 · MAX+8",
	"扩展 · MAX+9",
	"扩展 · MAX+10",
	"扩展 · MAX+11",
	"扩展 · MAX+12",
	"扩展 · MAX+13",
	"扩展 · MAX+14",
	"扩展 · MAX+15",
	"扩展 · MAX+16",
]

var panel_mode: String = "tech" # "tech" | "quest" | "milestone" (each instantiated as its own standalone window!)
var selected_tech_id: String = "steam"
var tracked_tech_id: String = ""

var _active_tab: String = "tech"
var _active_chapter_id: String = "ch_mc_vanilla"
var _hdr_icon: TextureRect
var _title_lbl: Label
var _btn_rst: Button
var _btn_close: Button
var _jump_lbl: Label
var _hint_lbl: Label
var _summary_lbl: Label
var _zoom_lbl: Label
var _zoom_controls: HBoxContainer
var _jump_bar: HBoxContainer

var _tech_split: HBoxContainer
var _graph_canvas: _TechGraphCanvas
var _inspector_body: VBoxContainer

var _quest_split: HBoxContainer
var _chapter_list_box: VBoxContainer
var _quest_hdr_lbl: Label
var _quest_desc_lbl: Label
var _btn_claim_all_quests: Button
var _quest_grid: GridContainer

var _ms_scroll: ScrollContainer
var _ms_grid: GridContainer


class _TechGraphCanvas extends Control:
	var owner_panel: TechTreePanel
	var pan: Vector2 = Vector2(36.0, 56.0)
	var zoom_scale: float = 0.90
	var target_pan: Vector2 = Vector2(36.0, 56.0)
	var target_zoom: float = 0.90
	var _gliding: bool = false
	var anim_t: float = 0.0

	var _panning: bool = false
	var _pan_last: Vector2 = Vector2.ZERO
	var _pan_dist: float = 0.0
	var _hover_id: String = ""

	func _init() -> void:
		clip_contents = true
		mouse_filter = Control.MOUSE_FILTER_STOP
		size_flags_horizontal = Control.SIZE_EXPAND_FILL
		size_flags_vertical = Control.SIZE_EXPAND_FILL

	func _process(delta: float) -> void:
		if not is_visible_in_tree():
			return
		anim_t += delta
		var k := 1.0 - exp(-13.0 * delta)
		if absf(zoom_scale - target_zoom) > 0.001:
			zoom_scale = lerpf(zoom_scale, target_zoom, k)
			if owner_panel != null:
				owner_panel.update_zoom_label()
		else:
			zoom_scale = target_zoom
		if _gliding:
			pan = pan.lerp(target_pan, k)
			if pan.distance_to(target_pan) < 0.8:
				pan = target_pan
				_gliding = false
		queue_redraw()

	func reset_view() -> void:
		target_zoom = 0.88
		target_pan = Vector2(32.0, maxf(46.0, (size.y - 360.0) * 0.42))
		_gliding = true
		queue_redraw()

	func jump_to_col(col: int) -> void:
		target_zoom = 0.88
		target_pan = Vector2(32.0 - float(col) * TechTreePanel.COL_STEP * target_zoom, maxf(46.0, (size.y - 360.0) * 0.42))
		_gliding = true
		if owner_panel != null:
			owner_panel.update_zoom_label()
		queue_redraw()

	func _world_to_screen(wp: Vector2) -> Vector2:
		return wp * zoom_scale + pan

	func _screen_to_world(sp: Vector2) -> Vector2:
		return (sp - pan) / zoom_scale

	func _node_world_pos(col: float, row: float) -> Vector2:
		return Vector2(col * TechTreePanel.COL_STEP, 96.0 + row * TechTreePanel.ROW_STEP)

	func _all_graph_nodes() -> Array:
		var out: Array = []
		out.append({
			"id": "__start__",
			"name": "我的世界 · 原版开局",
			"tierLabel": "原版 START",
			"tier": 0,
			"col": 0, "row": 1,
			"requires": [],
			"icon": "res://assets/icons/machines/mc_crafting_table.png",
			"virtual": "start",
		})
		for t in GTData.techs:
			out.append(t)
		return out

	func _hit_node(screen_pos: Vector2) -> String:
		var wp := _screen_to_world(screen_pos)
		for n in _all_graph_nodes():
			var p := _node_world_pos(float(n.get("col", 0)), float(n.get("row", 1)))
			if Rect2(p, Vector2(TechTreePanel.NODE_W, TechTreePanel.NODE_H)).has_point(wp):
				return str(n["id"])
		return ""

	func _gui_input(event: InputEvent) -> void:
		if event is InputEventMouseMotion:
			var mm := event as InputEventMouseMotion
			if _panning:
				var d := mm.position - _pan_last
				_pan_dist += d.length()
				pan += d
				target_pan = pan
				_gliding = false
				_pan_last = mm.position
				queue_redraw()
			else:
				_hover_id = _hit_node(mm.position)
		elif event is InputEventMouseButton:
			var mb := event as InputEventMouseButton
			if mb.button_index == MOUSE_BUTTON_WHEEL_UP and mb.pressed:
				_zoom_at(mb.position, 1.12)
			elif mb.button_index == MOUSE_BUTTON_WHEEL_DOWN and mb.pressed:
				_zoom_at(mb.position, 1.0 / 1.12)
			elif mb.button_index == MOUSE_BUTTON_LEFT or mb.button_index == MOUSE_BUTTON_RIGHT or mb.button_index == MOUSE_BUTTON_MIDDLE:
				if mb.pressed:
					_panning = true
					_pan_dist = 0.0
					_pan_last = mb.position
				else:
					var short_click := _pan_dist < 7.0
					_panning = false
					if short_click and mb.button_index == MOUSE_BUTTON_LEFT:
						var hit := _hit_node(mb.position)
						if hit != "" and owner_panel != null:
							owner_panel.select_tech(hit)

	func _zoom_at(mouse_pos: Vector2, factor: float) -> void:
		var before := (mouse_pos - target_pan) / target_zoom
		target_zoom = clampf(target_zoom * factor, 0.50, 1.45)
		target_pan = mouse_pos - before * target_zoom
		_gliding = true
		if owner_panel != null:
			owner_panel.update_zoom_label()
		queue_redraw()

	func _tech_state(n: Dictionary) -> String:
		var virt: String = str(n.get("virtual", ""))
		if virt == "start":
			return "done"
		if virt == "preview":
			return "preview"
		var tid: String = str(n["id"])
		if GTSim.unlocked_techs.has(tid):
			return "done"
		if GTSim.active_research_id == tid:
			return "researching"
		if GTSim.can_research(tid):
			return "ready"
		var reqs_ok := true
		for req in n.get("requires", []):
			if not GTSim.unlocked_techs.has(req):
				reqs_ok = false
				break
		return "available" if reqs_ok else "locked"

	func _cost_progress(n: Dictionary) -> float:
		var virt: String = str(n.get("virtual", ""))
		if virt == "start":
			return 1.0
		if virt == "preview":
			return 0.0
		var tid: String = str(n["id"])
		if GTSim.unlocked_techs.has(tid):
			return 1.0
		var cost: Dictionary = n.get("cost", {})
		if cost.is_empty():
			return 1.0
		var total := 0.0
		for k in cost.keys():
			var need: float = maxf(1.0, float(cost[k]))
			total += clampf(float(GTSim.qty(str(k))) / need, 0.0, 1.0)
		return total / float(cost.size())

	func _draw() -> void:
		var font := GTTheme.get_ui_font()
		var bg_c: Color = GTTheme.get_canvas_bg()
		draw_rect(Rect2(Vector2.ZERO, size), bg_c, true)

		var step := 48.0 * zoom_scale
		if step >= 12.0:
			var g_col: Color = GTTheme.get_grid_color(bg_c, 0.45)
			var ox := fmod(pan.x, step)
			var oy := fmod(pan.y, step)
			var x := ox
			while x < size.x:
				draw_line(Vector2(x, 0), Vector2(x, size.y), g_col, 1.0)
				x += step
			var y := oy
			while y < size.y:
				draw_line(Vector2(0, y), Vector2(size.x, y), g_col, 1.0)
				y += step

		# 2. Era Column Guides & Headers
		for col in range(TechTreePanel.ERA_HEADERS.size()):
			var col_x := _world_to_screen(Vector2(float(col) * TechTreePanel.COL_STEP, 0.0)).x
			var col_w := TechTreePanel.NODE_W * zoom_scale
			if col_x + col_w < -60.0 or col_x > size.x + 60.0:
				continue
			var is_ext := col >= 19
			var band_col := Color(0.93, 0.90, 0.98, 0.55 if col % 2 == 0 else 0.25) if is_ext else Color(0.90, 0.93, 0.98, 0.52 if col % 2 == 0 else 0.20)
			draw_rect(Rect2(col_x - 8.0 * zoom_scale, 0.0, col_w + 16.0 * zoom_scale, size.y), band_col, true)
			var hdr_pos := _world_to_screen(Vector2(float(col) * TechTreePanel.COL_STEP, 12.0))
			var hdr_col := Color(0.46, 0.26, 0.68, 0.95) if is_ext else (GTTheme.TEXT_AMBER if col == 18 else GTTheme.TEXT_SECONDARY)
			draw_string(font, Vector2(hdr_pos.x, maxf(18.0, hdr_pos.y)), GTData.tr_ui(TechTreePanel.ERA_HEADERS[col]), HORIZONTAL_ALIGNMENT_LEFT, col_w + 16.0, clampi(int(11.0 * zoom_scale), 9, 13), hdr_col)
			if col == 19:
				var div_x := col_x - 30.0 * zoom_scale
				draw_line(Vector2(div_x, 0.0), Vector2(div_x, size.y), GTTheme.ACCENT_AMBER_DIM, 2.0)
				var div_txt := "左：GT 15 段階メイン (ULV→MAX)  |  右：任意超限拡張 (MAX+1~+16)" if GTData.lang == "ja" else "左侧：GT 15 阶主线 (ULV→MAX)  |  右侧：可选超限扩展 (MAX+1~+16)"
				draw_string(font, Vector2(div_x + 8.0, size.y - 12.0), div_txt, HORIZONTAL_ALIGNMENT_LEFT, 560.0, clampi(int(10.0 * zoom_scale), 9, 12), GTTheme.TEXT_AMBER)

		var all_nodes := _all_graph_nodes()
		var by_id: Dictionary = {}
		for n in all_nodes:
			by_id[str(n["id"])] = n

		# 3. Orthogonal Dependency Traces
		for n in all_nodes:
			var nid: String = str(n["id"])
			var reqs: Array = n.get("requires", [])
			if nid == "steam":
				reqs = ["__start__"]
			var dst_pos := _node_world_pos(float(n.get("col", 0)), float(n.get("row", 1)))
			var p_end := _world_to_screen(dst_pos + Vector2(0.0, TechTreePanel.NODE_H * 0.5))
			var dst_st := _tech_state(n)

			for r_id in reqs:
				var rid_str: String = str(r_id)
				if not by_id.has(rid_str):
					continue
				var src_n: Dictionary = by_id[rid_str]
				var src_col_v: float = float(src_n.get("col", 0))
				var dst_col_v: float = float(n.get("col", 0))
				var src_row_v: float = float(src_n.get("row", 1))
				var dst_row_v: float = float(n.get("row", 1))
				var src_pos := _node_world_pos(src_col_v, src_row_v)
				var src_st := _tech_state(src_n)
				var pts: PackedVector2Array
				if absf(src_col_v - dst_col_v) < 0.05:
					# Same-column vertical branch connector (clean top/bottom stem!)
					var x_mid := _world_to_screen(src_pos + Vector2(TechTreePanel.NODE_W * 0.5, 0.0)).x
					var y_a := _world_to_screen(src_pos + Vector2(0.0, 0.0 if dst_row_v < src_row_v else TechTreePanel.NODE_H)).y
					var y_b := _world_to_screen(dst_pos + Vector2(0.0, TechTreePanel.NODE_H if dst_row_v < src_row_v else 0.0)).y
					pts = PackedVector2Array([Vector2(x_mid, y_a), Vector2(x_mid, y_b)])
				else:
					var p_start := _world_to_screen(src_pos + Vector2(TechTreePanel.NODE_W, TechTreePanel.NODE_H * 0.5))
					var mid_x := (p_start.x + p_end.x) * 0.5
					pts = PackedVector2Array([
						p_start,
						Vector2(mid_x, p_start.y),
						Vector2(mid_x, p_end.y),
						p_end,
					])

				var line_col := Color(0.76, 0.81, 0.88, 0.88)
				var lw := 2.0 * zoom_scale
				if src_st == "done" and dst_st == "done":
					line_col = GTTheme.ACCENT_AMBER
					lw = 2.6 * zoom_scale
				elif src_st == "done" and dst_st == "researching":
					line_col = Color(0.52, 0.30, 0.86, 1.0)
					lw = 2.8 * zoom_scale
				elif src_st == "done" and dst_st == "ready":
					line_col = GTTheme.ACCENT_OK
					lw = 2.4 * zoom_scale
				elif src_st == "done" and dst_st == "available":
					line_col = GTTheme.ACCENT_STEEL
					lw = 2.0 * zoom_scale

				draw_polyline(pts, line_col, lw, true)

				if src_st == "done" and (dst_st == "ready" or dst_st == "researching"):
					var t_p := fmod(anim_t * (1.15 if dst_st == "researching" else 0.65), 1.0)
					var dot_p := _sample_ortho(pts, t_p)
					draw_circle(dot_p, 4.0 * zoom_scale, Color(0.56, 0.34, 0.90, 1.0) if dst_st == "researching" else GTTheme.ACCENT_OK)

		# 4. Tech Cards
		for n in all_nodes:
			_draw_tech_card(n, font)

	func _sample_ortho(pts: PackedVector2Array, t: float) -> Vector2:
		var segs: Array[float] = []
		var total := 0.0
		for i in range(pts.size() - 1):
			var d := pts[i].distance_to(pts[i + 1])
			segs.append(d)
			total += d
		if total <= 0.001:
			return pts[0]
		var target := t * total
		for i in range(segs.size()):
			if target <= segs[i] or i == segs.size() - 1:
				var f := clampf(target / maxf(0.001, segs[i]), 0.0, 1.0)
				return pts[i].lerp(pts[i + 1], f)
			target -= segs[i]
		return pts[pts.size() - 1]

	func _draw_tech_card(n: Dictionary, font: Font) -> void:
		var nid: String = str(n["id"])
		var wp := _node_world_pos(float(n.get("col", 0)), float(n.get("row", 1)))
		var sp := _world_to_screen(wp)
		var sz := Vector2(TechTreePanel.NODE_W, TechTreePanel.NODE_H) * zoom_scale
		var rect := Rect2(sp, sz)
		if rect.end.x < -20.0 or rect.position.x > size.x + 20.0:
			return

		var st := _tech_state(n)
		var selected := (owner_panel != null and owner_panel.selected_tech_id == nid)
		var hovered := (_hover_id == nid)
		var tracked := (owner_panel != null and owner_panel.tracked_tech_id == nid)

		var bg := Color(1.0, 1.0, 1.0, 0.97)
		var border := GTTheme.BORDER_NORMAL
		var status_txt := "前置未解锁"
		var status_col := GTTheme.TEXT_MUTED

		var need_rp: float = float(n.get("cwu_cost", 0.0))
		if st == "done":
			bg = Color(1.0, 0.976, 0.918, 0.99)
			border = GTTheme.ACCENT_AMBER
			status_txt = "已掌握"
			status_col = GTTheme.TEXT_AMBER
		elif st == "researching":
			bg = Color(0.955, 0.925, 1.0, 0.99)
			border = Color(0.52, 0.30, 0.86, 1.0)
			var rp_pct: int = int(round(GTSim.get_tech_rp_progress(nid) * 100.0))
			var eta_s: float = GTSim.get_tech_eta_seconds(nid)
			status_txt = ("算力研究中 %d%% (%ds)" % [rp_pct, maxi(1, int(ceil(eta_s)))]) if eta_s >= 0.0 else ("等待算力 %d%% (需研究站)" % rp_pct)
			status_col = Color(0.42, 0.20, 0.76, 1.0)
		elif st == "ready":
			bg = Color(0.918, 0.988, 0.945, 0.99)
			border = GTTheme.ACCENT_OK
			status_txt = ("可开始算力研究 (%d RP)" % int(need_rp)) if need_rp > 0.0 else "材料齐备 · 可解锁"
			status_col = GTTheme.ACCENT_OK
		elif st == "available":
			bg = Color(0.945, 0.975, 1.0, 0.99)
			border = GTTheme.ACCENT_STEEL
			status_txt = ("需 %d RP · 收集中" % int(need_rp)) if need_rp > 0.0 else "收集中"
			status_col = GTTheme.ACCENT_STEEL
		elif st == "preview":
			bg = Color(0.96, 0.97, 0.985, 0.90)
			border = GTTheme.BORDER_SUBTLE
			status_txt = "后续时代"
			status_col = GTTheme.TEXT_MUTED

		var card_sb := StyleBoxFlat.new()
		card_sb.bg_color = bg
		card_sb.border_color = GTTheme.TEXT_PRIMARY if selected else (border.darkened(0.12) if hovered else border)
		card_sb.set_border_width_all(3 if selected else 2)
		card_sb.set_corner_radius_all(int(maxf(6.0, 11.0 * zoom_scale)))
		card_sb.shadow_color = Color(0.12, 0.18, 0.28, 0.12)
		card_sb.shadow_size = int(maxf(3.0, 6.0 * zoom_scale))
		card_sb.shadow_offset = Vector2(0, 2)
		draw_style_box(card_sb, rect)

		# Left icon box
		var icon_sz := 44.0 * zoom_scale
		var icon_rect := Rect2(sp + Vector2(10.0, 11.0) * zoom_scale, Vector2(icon_sz, icon_sz))
		draw_rect(icon_rect.grow(2.0 * zoom_scale), GTTheme.BG_RECESSED, true)
		draw_rect(icon_rect.grow(2.0 * zoom_scale), GTTheme.BORDER_SUBTLE, false, 1.0 * zoom_scale)
		var tex := GTData.get_texture(str(n.get("icon", "")))
		if tex != null:
			var mod := Color(1, 1, 1, 0.42) if (st == "locked" or st == "preview") else Color.WHITE
			draw_texture_rect(tex, icon_rect, false, mod)

		var tier_lbl: String = str(n.get("tierLabel", ""))
		var t_col: Color = GTData.tier_color(int(n.get("tier", 0)))
		var f_small := clampi(int(10.0 * zoom_scale), 8, 12)
		var f_title := clampi(int(11.5 * zoom_scale), 9, 14)
		draw_string(font, sp + Vector2(6.0, 70.0) * zoom_scale, tier_lbl, HORIZONTAL_ALIGNMENT_CENTER, icon_sz + 8.0 * zoom_scale, f_small, t_col)

		var tx := sp.x + 64.0 * zoom_scale
		var tw := sz.x - 72.0 * zoom_scale
		var title_txt: String = GTData.tr_ui(str(n.get("name", nid)))
		draw_string(font, Vector2(tx, sp.y + 24.0 * zoom_scale), title_txt, HORIZONTAL_ALIGNMENT_LEFT, tw, f_title, GTTheme.TEXT_PRIMARY)
		draw_string(font, Vector2(tx, sp.y + 42.0 * zoom_scale), GTData.tr_ui(status_txt), HORIZONTAL_ALIGNMENT_LEFT, tw, f_small, status_col)
		if tracked:
			draw_string(font, Vector2(tx, sp.y + 56.0 * zoom_scale), GTData.tr_ui("HUD 追踪中"), HORIZONTAL_ALIGNMENT_LEFT, tw, f_small, GTTheme.TEXT_AMBER)

		var pct: float = GTSim.get_tech_rp_progress(nid) if (st == "researching" or (need_rp > 0.0 and GTSim.research_paid.has(nid))) else _cost_progress(n)
		var bar_r := Rect2(Vector2(tx, sp.y + sz.y - 13.0 * zoom_scale), Vector2(tw, 5.0 * zoom_scale))
		draw_rect(bar_r, GTTheme.BG_RECESSED, true)
		var fill_c := GTTheme.ACCENT_AMBER if st == "done" else (Color(0.54, 0.32, 0.88, 1.0) if st == "researching" else (GTTheme.ACCENT_OK if st == "ready" else GTTheme.ACCENT_STEEL))
		draw_rect(Rect2(bar_r.position, Vector2(bar_r.size.x * pct, bar_r.size.y)), fill_c, true)


func _ready() -> void:
	visible = false
	clip_contents = true
	anchor_left = 0.0
	anchor_top = 0.0
	anchor_right = 1.0
	anchor_bottom = 1.0
	offset_left = 16
	offset_top = 16
	offset_right = -16
	offset_bottom = -16
	add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_PANEL, GTTheme.BORDER_STRONG, 1, 10, 10))
	_build_ui()
	apply_language()


func apply_language() -> void:
	var is_ja := (GTData.lang == "ja")
	if _title_lbl != null:
		if panel_mode == "quest":
			_title_lbl.text = "FTB クエスト帳 (Q)" if is_ja else "FTB 任务书 (Q)"
		elif panel_mode == "milestone":
			_title_lbl.text = "工業マイルストーン (K)" if is_ja else "工业里程碑 (K)"
		else:
			_title_lbl.text = "技術研究開発ツリー (T)" if is_ja else "科技研发树 (T)"
	if _hdr_icon != null:
		if panel_mode == "quest":
			_hdr_icon.texture = GTData.get_ui_icon("ui_quest")
		elif panel_mode == "milestone":
			_hdr_icon.texture = GTData.get_ui_icon("ui_demo")
		else:
			_hdr_icon.texture = GTData.get_ui_icon("ui_tech")
	if _btn_rst != null:
		_btn_rst.text = GTData.tr_ui("重置视角")
	if _btn_close != null:
		_btn_close.text = GTData.tr_ui("关闭")
	if _jump_lbl != null:
		_jump_lbl.text = GTData.tr_ui("定位：")
	if _hint_lbl != null:
		if panel_mode == "quest":
			_hint_lbl.text = "左の章を選択し、目標を達成して報酬を受け取ってください（クリックで JEI 検索）" if is_ja else "点击左侧章节浏览任务，达成目标即可领取材料奖励（点击图标可直达 JEI）"
		elif panel_mode == "milestone":
			_hint_lbl.text = "各時代の目標アイテムを生産してマイルストーンを達成しましょう（クリックで JEI 検索）" if is_ja else "生产各阶段标志性工业产物即可点亮里程碑（点击任意卡片可直达 JEI 查配方）"
		else:
			_hint_lbl.text = GTData.tr_ui("拖曳空白区域平移 · 滚轮缩放 · 点击节点查看所需材料与解锁内容 · 点击材料图标查 JEI")
	refresh()


func _build_ui() -> void:
	var root := VBoxContainer.new()
	root.add_theme_constant_override("separation", 8)
	add_child(root)

	# Row 1: Compact Header (Title + 3 Tabs + Zoom + Close — fits cleanly under 800px!)
	var hdr := HBoxContainer.new()
	hdr.add_theme_constant_override("separation", 6)
	root.add_child(hdr)

	_hdr_icon = TextureRect.new()
	_hdr_icon.texture = GTData.get_ui_icon("ui_tech")
	_hdr_icon.custom_minimum_size = Vector2(24, 24)
	_hdr_icon.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_hdr_icon.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	hdr.add_child(_hdr_icon)

	_title_lbl = Label.new()
	_title_lbl.text = "科技研发树 (T)"
	_title_lbl.add_theme_font_size_override("font_size", 15)
	_title_lbl.add_theme_color_override("font_color", GTTheme.TEXT_PRIMARY)
	hdr.add_child(_title_lbl)

	var spacer := Control.new()
	spacer.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	hdr.add_child(spacer)

	_zoom_controls = HBoxContainer.new()
	_zoom_controls.add_theme_constant_override("separation", 4)
	hdr.add_child(_zoom_controls)

	var btn_zm := Button.new()
	btn_zm.text = "-"
	btn_zm.custom_minimum_size = Vector2(26, 0)
	btn_zm.pressed.connect(func():
		_graph_canvas.target_zoom = clampf(_graph_canvas.target_zoom / 1.15, 0.50, 1.45)
		update_zoom_label()
		_graph_canvas.queue_redraw()
	)
	_zoom_controls.add_child(btn_zm)

	_zoom_lbl = Label.new()
	_zoom_lbl.text = "90%"
	_zoom_lbl.custom_minimum_size = Vector2(40, 0)
	_zoom_lbl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_zoom_lbl.add_theme_font_size_override("font_size", 13)
	_zoom_controls.add_child(_zoom_lbl)

	var btn_zp := Button.new()
	btn_zp.text = "+"
	btn_zp.custom_minimum_size = Vector2(26, 0)
	btn_zp.pressed.connect(func():
		_graph_canvas.target_zoom = clampf(_graph_canvas.target_zoom * 1.15, 0.50, 1.45)
		update_zoom_label()
		_graph_canvas.queue_redraw()
	)
	_zoom_controls.add_child(btn_zp)

	_btn_rst = Button.new()
	_btn_rst.text = "重置视角"
	_btn_rst.add_theme_font_size_override("font_size", 13)
	_btn_rst.pressed.connect(func():
		_graph_canvas.reset_view()
		update_zoom_label()
	)
	_zoom_controls.add_child(_btn_rst)

	_btn_close = Button.new()
	_btn_close.text = "关闭"
	_btn_close.add_theme_font_size_override("font_size", 13)
	_btn_close.pressed.connect(func(): visible = false)
	hdr.add_child(_btn_close)

	# Row 2: Era Quick-Jump Strip + Progress Summary (never overflows!)
	_jump_bar = HBoxContainer.new()
	_jump_bar.add_theme_constant_override("separation", 5)
	root.add_child(_jump_bar)

	_jump_lbl = Label.new()
	_jump_lbl.text = "定位："
	_jump_lbl.add_theme_font_size_override("font_size", 13)
	_jump_lbl.add_theme_color_override("font_color", GTTheme.TEXT_MUTED)
	_jump_bar.add_child(_jump_lbl)

	for jdef in [
		["ULV–LV", 0],
		["MV–IV", 6],
		["LuV–UV", 10],
		["UHV–MAX", 13],
		["MAX+1~8", 19],
		["MAX+9~16", 27],
	]:
		var jb := Button.new()
		jb.text = str(jdef[0])
		jb.add_theme_font_size_override("font_size", 12)
		var target_col: int = int(jdef[1])
		jb.pressed.connect(func():
			_switch_tab("tech")
			_graph_canvas.jump_to_col(target_col)
		)
		_jump_bar.add_child(jb)

	_summary_lbl = Label.new()
	_summary_lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_summary_lbl.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	_summary_lbl.add_theme_font_size_override("font_size", 13)
	_summary_lbl.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
	GTTheme.apply_clip(_summary_lbl)
	_jump_bar.add_child(_summary_lbl)

	# Tab 1: Interactive Tech Graph + Right Inspector
	_tech_split = HBoxContainer.new()
	_tech_split.size_flags_vertical = Control.SIZE_EXPAND_FILL
	_tech_split.add_theme_constant_override("separation", 8)
	root.add_child(_tech_split)

	var graph_frame := PanelContainer.new()
	graph_frame.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	graph_frame.size_flags_vertical = Control.SIZE_EXPAND_FILL
	graph_frame.add_theme_stylebox_override("panel", GTTheme.recessed_box(1, 1, GTTheme.BORDER_NORMAL))
	_tech_split.add_child(graph_frame)

	_graph_canvas = _TechGraphCanvas.new()
	_graph_canvas.owner_panel = self
	graph_frame.add_child(_graph_canvas)

	var insp_panel := PanelContainer.new()
	insp_panel.custom_minimum_size = Vector2(316, 0)
	insp_panel.size_flags_vertical = Control.SIZE_EXPAND_FILL
	insp_panel.clip_contents = true
	insp_panel.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_PANEL_ALT, GTTheme.BORDER_NORMAL, 1, 10, 10))
	_tech_split.add_child(insp_panel)

	var insp_sc := ScrollContainer.new()
	insp_sc.size_flags_vertical = Control.SIZE_EXPAND_FILL
	insp_sc.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	insp_panel.add_child(insp_sc)

	_inspector_body = VBoxContainer.new()
	_inspector_body.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_inspector_body.add_theme_constant_override("separation", 8)
	insp_sc.add_child(_inspector_body)

	# Tab 2: Quest Book
	_quest_split = HBoxContainer.new()
	_quest_split.size_flags_vertical = Control.SIZE_EXPAND_FILL
	_quest_split.add_theme_constant_override("separation", 8)
	_quest_split.visible = false
	root.add_child(_quest_split)

	var ch_panel := PanelContainer.new()
	ch_panel.custom_minimum_size = Vector2(224, 0)
	ch_panel.size_flags_vertical = Control.SIZE_EXPAND_FILL
	ch_panel.clip_contents = true
	ch_panel.add_theme_stylebox_override("panel", GTTheme.recessed_box(6, 6, GTTheme.BORDER_NORMAL))
	_quest_split.add_child(ch_panel)

	var ch_sc := ScrollContainer.new()
	ch_sc.size_flags_vertical = Control.SIZE_EXPAND_FILL
	ch_sc.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	ch_panel.add_child(ch_sc)

	_chapter_list_box = VBoxContainer.new()
	_chapter_list_box.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_chapter_list_box.add_theme_constant_override("separation", 4)
	ch_sc.add_child(_chapter_list_box)

	var q_right := VBoxContainer.new()
	q_right.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	q_right.size_flags_vertical = Control.SIZE_EXPAND_FILL
	q_right.add_theme_constant_override("separation", 8)
	_quest_split.add_child(q_right)

	var q_banner := PanelContainer.new()
	q_banner.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_CARD, GTTheme.BORDER_NORMAL, 1, 10, 8))
	q_right.add_child(q_banner)
	var qb_vb := VBoxContainer.new()
	qb_vb.add_theme_constant_override("separation", 4)
	q_banner.add_child(qb_vb)
	var qb_top := HBoxContainer.new()
	qb_top.add_theme_constant_override("separation", 8)
	qb_vb.add_child(qb_top)
	_quest_hdr_lbl = Label.new()
	_quest_hdr_lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_quest_hdr_lbl.add_theme_font_size_override("font_size", 14)
	_quest_hdr_lbl.add_theme_color_override("font_color", GTTheme.TEXT_AMBER)
	GTTheme.apply_clip(_quest_hdr_lbl)
	qb_top.add_child(_quest_hdr_lbl)
	_btn_claim_all_quests = Button.new()
	_btn_claim_all_quests.text = "一键领取全部"
	_btn_claim_all_quests.add_theme_font_size_override("font_size", 13)
	GTTheme.apply_button_variant(_btn_claim_all_quests, "primary")
	_btn_claim_all_quests.pressed.connect(func():
		if GTSim.claim_all_quest_rewards("") > 0:
			refresh()
	)
	qb_top.add_child(_btn_claim_all_quests)
	_quest_desc_lbl = Label.new()
	_quest_desc_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_quest_desc_lbl.add_theme_font_size_override("font_size", 13)
	_quest_desc_lbl.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
	qb_vb.add_child(_quest_desc_lbl)

	var q_sc := ScrollContainer.new()
	q_sc.size_flags_vertical = Control.SIZE_EXPAND_FILL
	q_sc.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	q_right.add_child(q_sc)

	_quest_grid = GridContainer.new()
	_quest_grid.columns = 2
	_quest_grid.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_quest_grid.add_theme_constant_override("h_separation", 8)
	_quest_grid.add_theme_constant_override("v_separation", 8)
	q_sc.add_child(_quest_grid)

	# Tab 3: Milestones Grid View
	_ms_scroll = ScrollContainer.new()
	_ms_scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
	_ms_scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	_ms_scroll.visible = false
	root.add_child(_ms_scroll)

	_ms_grid = GridContainer.new()
	_ms_grid.columns = 2
	_ms_grid.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_ms_grid.add_theme_constant_override("h_separation", 8)
	_ms_grid.add_theme_constant_override("v_separation", 8)
	_ms_scroll.add_child(_ms_grid)

	# Footer Hint
	_hint_lbl = Label.new()
	_hint_lbl.text = "拖曳空白区域平移 · 滚轮缩放 · 点击节点查看所需材料与解锁内容 · 点击材料图标查 JEI"
	_hint_lbl.add_theme_font_size_override("font_size", 12)
	_hint_lbl.add_theme_color_override("font_color", GTTheme.TEXT_MUTED)
	GTTheme.apply_clip(_hint_lbl)
	root.add_child(_hint_lbl)


func open_panel(initial_tech_id: String = "") -> void:
	panel_mode = "tech"
	visible = true
	_switch_tab("tech")
	if initial_tech_id != "":
		selected_tech_id = initial_tech_id
	elif selected_tech_id == "" or (not GTData.techs_by_id.has(selected_tech_id) and selected_tech_id != "__start__"):
		selected_tech_id = get_next_recommended_tech()
	_graph_canvas.call_deferred("reset_view")
	apply_language()


func open_quest_book(chapter_id: String = "") -> void:
	panel_mode = "quest"
	visible = true
	if chapter_id != "":
		_active_chapter_id = chapter_id
	_switch_tab("quest")
	apply_language()


func open_milestones() -> void:
	panel_mode = "milestone"
	visible = true
	_switch_tab("milestone")
	apply_language()


func get_next_recommended_tech() -> String:
	if tracked_tech_id != "" and GTData.techs_by_id.has(tracked_tech_id) and not GTSim.unlocked_techs.has(tracked_tech_id):
		return tracked_tech_id
	for t in GTData.techs:
		var tid: String = str(t["id"])
		if GTSim.can_research(tid):
			return tid
	for t in GTData.techs:
		var tid: String = str(t["id"])
		if not GTSim.unlocked_techs.has(tid):
			return tid
	return "t_maxp16"


func select_tech(tech_id: String) -> void:
	selected_tech_id = tech_id
	_refresh_inspector()
	_graph_canvas.queue_redraw()


func update_zoom_label() -> void:
	if _zoom_lbl != null:
		_zoom_lbl.text = "%d%%" % int(round(_graph_canvas.zoom_scale * 100.0))


func _switch_tab(tab_name: String) -> void:
	_active_tab = tab_name
	_tech_split.visible = (tab_name == "tech")
	_quest_split.visible = (tab_name == "quest")
	_ms_scroll.visible = (tab_name == "milestone")
	_zoom_controls.visible = (tab_name == "tech")
	if _jump_bar != null:
		_jump_bar.visible = (tab_name == "tech")
	refresh()


func refresh() -> void:
	var done_ms := 0
	for ms in GTData.milestones:
		if GTSim.qty(str(ms["target"])) >= int(ms.get("count", 1)):
			done_ms += 1
	var main_done := 0
	var main_total := 0
	var ext_done := 0
	var ext_total := 0
	for t in GTData.techs:
		var t_tier: int = int(t.get("tier", 0))
		var is_u := GTSim.unlocked_techs.has(str(t["id"]))
		if t_tier <= 14:
			main_total += 1
			if is_u:
				main_done += 1
		else:
			ext_total += 1
			if is_u:
				ext_done += 1
	var is_ja := (GTData.lang == "ja")
	var claimable: int = GTSim.count_claimable_quests()
	var sum_fmt := "メイン %d/%d · 拡張 %d/%d · 受取可 %d · マイルストーン %d/%d" if is_ja else "主线 %d/%d · 扩展 %d/%d · 可领任务 %d · 里程碑 %d/%d"
	_summary_lbl.text = sum_fmt % [
		main_done, main_total, ext_done, ext_total,
		claimable, done_ms, GTData.milestones.size(),
	]
	update_zoom_label()
	if _active_tab == "tech":
		_refresh_inspector()
		_graph_canvas.queue_redraw()
	elif _active_tab == "quest":
		_refresh_quest_book()
	else:
		_refresh_milestones_grid()


func _refresh_inspector() -> void:
	for c in _inspector_body.get_children():
		c.queue_free()

	var is_ja := (GTData.lang == "ja")
	if selected_tech_id == "__start__":
		_build_virtual_inspector(
			GTData.tr_ui("我的世界 · 原版开局"), GTData.tr_ui("START · 原版 → 青铜启蒙"),
			"res://assets/icons/machines/mc_crafting_table.png",
			"青銅・蒸気時代より前の「Minecraft バニラ」段階です。作業台・丸石製造機・農場・モブトラップ・石の製錬炉を自由に配置し、銅と錫から青銅インゴットを精錬して ULV 蒸気時代へ進みましょう。" if is_ja else "位于青铜与蒸汽时代之前的「我的世界原版」开局阶段！可直接部署工作台、刷石机、农牧林场、刷怪塔、原版高炉与基础熔炉；用铜锭和锡锭土法熔炼首批青铜锭后，即可迈入 ULV 青铜蒸汽时代。",
			true
		)
		return

	if not GTData.techs_by_id.has(selected_tech_id):
		return

	var t: Dictionary = GTData.techs_by_id[selected_tech_id]
	var tid: String = str(t["id"])
	var done := GTSim.unlocked_techs.has(tid)
	var can := GTSim.can_research(tid)

	var top := HBoxContainer.new()
	top.add_theme_constant_override("separation", 8)
	_inspector_body.add_child(top)

	var icon_box := PanelContainer.new()
	icon_box.add_theme_stylebox_override("panel", GTTheme.recessed_box(4, 4))
	top.add_child(icon_box)
	var icon_tr := TextureRect.new()
	icon_tr.texture = GTData.get_tech_icon(tid)
	icon_tr.custom_minimum_size = Vector2(44, 44)
	icon_tr.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	icon_tr.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	icon_box.add_child(icon_tr)

	var tvb := VBoxContainer.new()
	tvb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	top.add_child(tvb)
	var name_l := Label.new()
	name_l.text = GTData.tr_ui(str(t["name"]))
	name_l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	name_l.add_theme_font_size_override("font_size", 14)
	name_l.add_theme_color_override("font_color", GTTheme.TEXT_PRIMARY)
	tvb.add_child(name_l)

	var t_idx: int = int(t.get("tier", 0))
	var era_l := Label.new()
	era_l.text = "[%s · %s EU/t] %s" % [str(t.get("tierLabel", "")), GTData.format_eu(GTData.tier_voltage(t_idx)), GTData.tr_ui(str(t.get("era", "")))]
	era_l.add_theme_font_size_override("font_size", 13)
	era_l.add_theme_color_override("font_color", GTData.tier_color(t_idx))
	GTTheme.apply_clip(era_l)
	tvb.add_child(era_l)

	var desc := Label.new()
	desc.text = GTData.tr_ui(str(t.get("desc", "")))
	desc.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	desc.add_theme_font_size_override("font_size", 13)
	desc.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
	_inspector_body.add_child(desc)

	var reqs: Array = t.get("requires", [])
	if not reqs.is_empty():
		var rh := Label.new()
		rh.text = GTData.tr_ui("前置科技")
		rh.add_theme_font_size_override("font_size", 13)
		rh.add_theme_color_override("font_color", GTTheme.TEXT_MUTED)
		_inspector_body.add_child(rh)
		var rflow := HFlowContainer.new()
		rflow.add_theme_constant_override("h_separation", 4)
		rflow.add_theme_constant_override("v_separation", 4)
		_inspector_body.add_child(rflow)
		for req in reqs:
			var r_str: String = str(req)
			var r_done := GTSim.unlocked_techs.has(r_str)
			var rb := Button.new()
			rb.text = GTData.tr_ui(str(GTData.techs_by_id.get(r_str, {}).get("name", r_str)))
			rb.add_theme_font_size_override("font_size", 12)
			GTTheme.apply_button_variant(rb, "success" if r_done else "danger")
			rb.pressed.connect(func(): select_tech(r_str))
			rflow.add_child(rb)

	var ch := Label.new()
	ch.text = GTData.tr_ui("所需材料（点击查 JEI）")
	ch.add_theme_font_size_override("font_size", 13)
	ch.add_theme_color_override("font_color", GTTheme.TEXT_AMBER)
	_inspector_body.add_child(ch)

	var cost: Dictionary = t.get("cost", {})
	for k in cost.keys():
		var iid: String = str(k)
		var need: int = int(cost[k])
		var have: int = GTSim.qty(iid)
		var ok := done or have >= need

		var row_btn := Button.new()
		row_btn.alignment = HORIZONTAL_ALIGNMENT_LEFT
		GTData.apply_item_icon_to_button(row_btn, iid)
		row_btn.expand_icon = true
		row_btn.custom_minimum_size = Vector2(0, 30)
		row_btn.add_theme_font_size_override("font_size", 13)
		GTTheme.apply_clip(row_btn)
		row_btn.text = "%s  %d / %d" % [GTData.item_name(iid), have, need]
		row_btn.add_theme_color_override("font_color", GTTheme.ACCENT_OK if ok else GTTheme.ACCENT_DANGER)
		row_btn.pressed.connect(func():
			visible = false
			inspect_item_requested.emit(iid)
		)
		_inspector_body.add_child(row_btn)

	var ub := GTData.get_buildings_unlocked_by_tech(tid)
	var ur := GTData.get_recipes_unlocked_by_tech(tid)
	if not ub.is_empty() or not ur.is_empty():
		var uh := Label.new()
		uh.text = ("解放内容（%d 設備 · %d レシピ）" if is_ja else "解锁内容（%d 设备 · %d 配方）") % [ub.size(), ur.size()]
		uh.add_theme_font_size_override("font_size", 13)
		uh.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		_inspector_body.add_child(uh)

		var uflow := HFlowContainer.new()
		uflow.add_theme_constant_override("h_separation", 4)
		uflow.add_theme_constant_override("v_separation", 4)
		_inspector_body.add_child(uflow)

		for b in ub:
			var bid: String = str(b["id"])
			var bchip := PanelContainer.new()
			bchip.add_theme_stylebox_override("panel", GTTheme.recessed_box(5, 3))
			bchip.tooltip_text = "%s\n%s" % [GTData.building_name(bid), GTData.tr_ui(str(b.get("desc", "")))]
			var bh := HBoxContainer.new()
			bh.add_theme_constant_override("separation", 4)
			bchip.add_child(bh)
			var bi := TextureRect.new()
			bi.texture = GTData.get_building_icon(bid)
			bi.custom_minimum_size = Vector2(18, 18)
			bi.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
			bi.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
			bh.add_child(bi)
			var bl := Label.new()
			var bnm: String = GTData.building_name(bid)
			bl.text = bnm.substr(0, 12) + "…" if bnm.length() > 12 else bnm
			bl.add_theme_font_size_override("font_size", 12)
			bh.add_child(bl)
			uflow.add_child(bchip)

	var need_rp: float = GTSim.get_tech_cwu_cost(tid)
	if need_rp > 0.0:
		var cwu_card := PanelContainer.new()
		cwu_card.add_theme_stylebox_override("panel", GTTheme.panel_box(Color(0.96, 0.94, 1.0, 0.98), Color(0.56, 0.34, 0.88, 0.85), 1, 10, 8, 10))
		_inspector_body.add_child(cwu_card)
		var cvb := VBoxContainer.new()
		cvb.add_theme_constant_override("separation", 4)
		cwu_card.add_child(cvb)
		var cur_rp: float = GTSim.active_research_rp if GTSim.active_research_id == tid else float(GTSim.research_progress.get(tid, 0.0))
		if done:
			cur_rp = need_rp
		var cl1 := Label.new()
		cl1.text = ("算力研究ポイント：%d / %d RP" if is_ja else "算力研究点数：%d / %d RP") % [int(cur_rp), int(need_rp)]
		cl1.add_theme_font_size_override("font_size", 13)
		cl1.add_theme_color_override("font_color", Color(0.42, 0.22, 0.74, 1.0))
		cvb.add_child(cl1)
		var eta_s: float = GTSim.get_tech_eta_seconds(tid)
		var cl2 := Label.new()
		if done:
			cl2.text = "研究完了済" if is_ja else "已完成算力演算解锁"
			cl2.add_theme_color_override("font_color", GTTheme.ACCENT_OK)
		elif GTSim.cwu_gen <= 0:
			cl2.text = "現在の算力：0 CWU/s（先に「MV 算力研究站」を建設してください）" if is_ja else "当前算力：0 CWU/s（请先建造「MV 算力研究站」或更高级计算机）"
			cl2.add_theme_color_override("font_color", GTTheme.ACCENT_DANGER)
		else:
			cl2.text = ("現在の算力：%d CWU/s · 予想時間：約 %d 秒（算力が増えるほど高速化！）" if is_ja else "当前算力：%d CWU/s · 预计耗时：约 %d 秒（算力越多研究越快！）") % [GTSim.cwu_gen, maxi(1, int(ceil(eta_s)))]
			cl2.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		cl2.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		cl2.add_theme_font_size_override("font_size", 12)
		cvb.add_child(cl2)
		var rbar := ProgressBar.new()
		rbar.max_value = 100.0
		rbar.value = GTSim.get_tech_rp_progress(tid) * 100.0
		rbar.show_percentage = false
		rbar.custom_minimum_size = Vector2(0, 8)
		cvb.add_child(rbar)

	var act := HBoxContainer.new()
	act.add_theme_constant_override("separation", 6)
	_inspector_body.add_child(act)

	if not done:
		var btn_track := Button.new()
		btn_track.text = GTData.tr_ui("取消追踪" if tracked_tech_id == tid else "追踪目标")
		btn_track.add_theme_font_size_override("font_size", 13)
		GTTheme.apply_button_variant(btn_track, "active" if tracked_tech_id == tid else "neutral")
		btn_track.pressed.connect(func():
			tracked_tech_id = "" if tracked_tech_id == tid else tid
			track_tech_requested.emit(tracked_tech_id)
			refresh()
		)
		act.add_child(btn_track)

	var is_active_res: bool = (GTSim.active_research_id == tid)
	var btn_res := Button.new()
	btn_res.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	btn_res.custom_minimum_size = Vector2(0, 34)
	btn_res.add_theme_font_size_override("font_size", 13)
	if done:
		btn_res.text = GTData.tr_ui("已解锁")
		btn_res.disabled = true
	elif is_active_res:
		btn_res.text = ("研究を一時停止 (%d%%)" if is_ja else "暂停算力研究 (%d%%)") % int(round(GTSim.get_tech_rp_progress(tid) * 100.0))
		GTTheme.apply_button_variant(btn_res, "active")
		btn_res.pressed.connect(func():
			GTSim.pause_active_research()
			refresh()
		)
	elif can:
		if need_rp > 0.0:
			btn_res.text = ("算力研究を再開" if is_ja else "继续算力研究") if GTSim.research_paid.has(tid) else ("算力研究を開始 (%d RP)" if is_ja else "开始算力研究 (%d RP)") % int(need_rp)
		else:
			btn_res.text = GTData.tr_ui("消耗材料并解锁")
		GTTheme.apply_button_variant(btn_res, "success")
		btn_res.pressed.connect(func():
			if GTSim.research_tech(tid):
				if GTSim.unlocked_techs.has(tid) and tracked_tech_id == tid:
					tracked_tech_id = ""
					track_tech_requested.emit("")
				refresh()
		)
	else:
		btn_res.text = GTData.tr_ui("前置或材料不足")
		btn_res.disabled = true
	act.add_child(btn_res)


func _build_virtual_inspector(title_txt: String, sub_txt: String, icon_path: String, desc_txt: String, unlocked: bool) -> void:
	var top := HBoxContainer.new()
	top.add_theme_constant_override("separation", 8)
	_inspector_body.add_child(top)
	var icon_tr := TextureRect.new()
	icon_tr.texture = GTData.get_texture(icon_path)
	icon_tr.custom_minimum_size = Vector2(44, 44)
	icon_tr.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	icon_tr.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	top.add_child(icon_tr)
	var vb := VBoxContainer.new()
	vb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	top.add_child(vb)
	var l1 := Label.new()
	l1.text = title_txt
	l1.add_theme_font_size_override("font_size", 14)
	vb.add_child(l1)
	var l2 := Label.new()
	l2.text = sub_txt
	l2.add_theme_font_size_override("font_size", 13)
	l2.add_theme_color_override("font_color", GTTheme.TEXT_AMBER if unlocked else GTTheme.TEXT_MUTED)
	vb.add_child(l2)
	var dl := Label.new()
	dl.text = desc_txt
	dl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	dl.add_theme_font_size_override("font_size", 13)
	dl.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
	_inspector_body.add_child(dl)


func _refresh_milestones_grid() -> void:
	for c in _ms_grid.get_children():
		c.queue_free()
	for ms in GTData.milestones:
		var target: String = str(ms["target"])
		var need: int = int(ms.get("count", 1))
		var have: int = GTSim.qty(target)
		var done := have >= need

		var card := PanelContainer.new()
		card.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		card.add_theme_stylebox_override("panel", GTTheme.panel_box(
			GTTheme.ACCENT_OK_BG if done else GTTheme.BG_CARD,
			GTTheme.ACCENT_OK if done else GTTheme.BORDER_NORMAL,
			1, 10, 8
		))
		_ms_grid.add_child(card)

		var hb := HBoxContainer.new()
		hb.add_theme_constant_override("separation", 8)
		card.add_child(hb)

		var ic := TextureRect.new()
		ic.texture = GTData.get_item_icon(target)
		ic.custom_minimum_size = Vector2(40, 40)
		ic.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		ic.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		hb.add_child(ic)

		var vb := VBoxContainer.new()
		vb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		vb.add_theme_constant_override("separation", 4)
		hb.add_child(vb)

		var is_ja := (GTData.lang == "ja")
		var tl := Label.new()
		tl.text = "[%s] %s%s" % [str(ms["tier"]), GTData.tr_ui(str(ms["title"])), (" (達成)" if is_ja else " (已完成)") if done else ""]
		tl.add_theme_font_size_override("font_size", 12)
		tl.add_theme_color_override("font_color", GTTheme.ACCENT_OK if done else GTTheme.TEXT_PRIMARY)
		GTTheme.apply_clip(tl)
		vb.add_child(tl)

		var dl := Label.new()
		dl.text = GTData.tr_ui(str(ms.get("desc", "")))
		dl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		dl.add_theme_font_size_override("font_size", 13)
		dl.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		vb.add_child(dl)

		var pb := ProgressBar.new()
		pb.max_value = float(need)
		pb.value = float(mini(have, need))
		pb.show_percentage = false
		pb.custom_minimum_size = Vector2(0, 7)
		vb.add_child(pb)

		var foot := HBoxContainer.new()
		vb.add_child(foot)
		var cnt := Label.new()
		cnt.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		cnt.text = "%s  %d / %d" % [GTData.item_name(target), mini(have, need), need]
		cnt.add_theme_font_size_override("font_size", 12)
		cnt.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		GTTheme.apply_clip(cnt)
		foot.add_child(cnt)

		var jb := Button.new()
		jb.text = "JEI"
		jb.add_theme_font_size_override("font_size", 12)
		jb.pressed.connect(func():
			visible = false
			inspect_item_requested.emit(target)
		)
		foot.add_child(jb)


func _refresh_quest_book() -> void:
	for c in _chapter_list_box.get_children():
		c.queue_free()
	for c in _quest_grid.get_children():
		c.queue_free()
	if GTData.chapters.is_empty():
		return

	var active_ch: Dictionary = GTData.chapters[0]
	for ch in GTData.chapters:
		if str(ch["id"]) == _active_chapter_id:
			active_ch = ch
			break

	var is_ja := (GTData.lang == "ja")
	for ch in GTData.chapters:
		var cid: String = str(ch["id"])
		var qs: Array = ch.get("quests", [])
		var done_n := 0
		var claim_n := 0
		for q in qs:
			if GTSim.claimed_quests.has(str(q["id"])):
				done_n += 1
			elif GTSim.is_quest_completed(q):
				done_n += 1
				claim_n += 1
		var btn := Button.new()
		btn.alignment = HORIZONTAL_ALIGNMENT_LEFT
		btn.custom_minimum_size = Vector2(0, 44)
		btn.add_theme_font_size_override("font_size", 13)
		GTTheme.apply_clip(btn)
		var claim_s := ((" [受取%d]" if is_ja else " [可领%d]") % claim_n) if claim_n > 0 else ""
		var prog_lbl := "進捗" if is_ja else "进度"
		var ch_title: String = str(ch.get("title", ch.get("name", cid)))
		btn.text = "%s%s\n%s %d/%d" % [GTData.tr_ui(ch_title), claim_s, prog_lbl, done_n, qs.size()]
		var is_sel := (cid == str(active_ch["id"]))
		GTTheme.apply_button_variant(btn, "active" if is_sel else ("primary" if claim_n > 0 else "neutral"))
		btn.pressed.connect(func():
			_active_chapter_id = cid
			_refresh_quest_book()
		)
		_chapter_list_box.add_child(btn)

	_quest_hdr_lbl.text = "%s" % GTData.tr_ui(str(active_ch.get("title", active_ch.get("name", str(active_ch.get("id", ""))))))
	_quest_desc_lbl.text = GTData.tr_ui(str(active_ch.get("desc", "")))
	var total_claimable: int = GTSim.count_claimable_quests()
	if _btn_claim_all_quests != null:
		_btn_claim_all_quests.visible = total_claimable > 0
		_btn_claim_all_quests.text = ("報酬を一括受取 (%d)" if is_ja else "一键领取全部 (%d)") % total_claimable

	for q in active_ch.get("quests", []):
		var qid: String = str(q["id"])
		var claimed := GTSim.claimed_quests.has(qid)
		var completed := GTSim.is_quest_completed(q)
		var can_claim := (not claimed and completed)

		var bg := GTTheme.ACCENT_OK_BG if claimed else (GTTheme.ACCENT_AMBER_BG if can_claim else GTTheme.BG_CARD)
		var bd := GTTheme.ACCENT_OK if claimed else (GTTheme.ACCENT_AMBER if can_claim else GTTheme.BORDER_NORMAL)

		var card := PanelContainer.new()
		card.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		card.add_theme_stylebox_override("panel", GTTheme.panel_box(bg, bd, 1, 10, 8))
		_quest_grid.add_child(card)

		var hb := HBoxContainer.new()
		hb.add_theme_constant_override("separation", 8)
		card.add_child(hb)

		var targets: Array = q.get("targets", [])
		var icon_tex: Texture2D = GTData.get_ui_icon("ui_quest")
		var icon_tint: Color = Color.WHITE
		if not targets.is_empty():
			var t0: Dictionary = targets[0]
			if str(t0["kind"]) == "building":
				icon_tex = GTData.get_building_icon(str(t0["id"]))
			else:
				icon_tex = GTData.get_item_icon(str(t0["id"]))
				icon_tint = GTData.get_item_tint(str(t0["id"]))
		var ic := TextureRect.new()
		ic.texture = icon_tex
		ic.modulate = icon_tint
		ic.custom_minimum_size = Vector2(40, 40)
		ic.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		ic.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		hb.add_child(ic)

		var vb := VBoxContainer.new()
		vb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		vb.add_theme_constant_override("separation", 4)
		hb.add_child(vb)

		var tl := Label.new()
		tl.text = GTData.tr_ui(str(q["title"]))
		tl.add_theme_font_size_override("font_size", 12)
		tl.add_theme_color_override("font_color", GTTheme.ACCENT_OK if claimed else (GTTheme.TEXT_AMBER if can_claim else GTTheme.TEXT_PRIMARY))
		GTTheme.apply_clip(tl)
		vb.add_child(tl)

		var dl := Label.new()
		dl.text = GTData.tr_ui(str(q.get("desc", "")))
		dl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		dl.add_theme_font_size_override("font_size", 13)
		dl.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		vb.add_child(dl)

		var tflow := HFlowContainer.new()
		tflow.add_theme_constant_override("h_separation", 4)
		tflow.add_theme_constant_override("v_separation", 4)
		vb.add_child(tflow)
		for tg in targets:
			var tk: String = str(tg["kind"])
			var tid_str: String = str(tg["id"])
			var need: int = int(tg.get("count", 1))
			var have: int = GTSim.count_placed_building(tid_str) if tk == "building" else GTSim.qty(tid_str)
			var t_ok := have >= need
			var tb := Button.new()
			if tk == "building":
				tb.icon = GTData.get_building_icon(tid_str)
			else:
				GTData.apply_item_icon_to_button(tb, tid_str)
			tb.expand_icon = true
			tb.custom_minimum_size = Vector2(0, 24)
			tb.add_theme_font_size_override("font_size", 12)
			var disp_name := GTData.building_name(tid_str) if tk == "building" else GTData.item_name(tid_str)
			if disp_name.length() > 10:
				disp_name = disp_name.substr(0, 10) + "…"
			tb.text = "%s %d/%d" % [disp_name, mini(have, need), need]
			GTTheme.apply_button_variant(tb, "success" if t_ok else "neutral")
			if tk == "item":
				tb.pressed.connect(func():
					visible = false
					inspect_item_requested.emit(tid_str)
				)
			elif tk == "building":
				tb.tooltip_text = "クリックで建設モードへ" if is_ja else "点击直接进入建造模式"
				tb.pressed.connect(func():
					visible = false
					build_machine_requested.emit(tid_str)
				)
			tflow.add_child(tb)

		var foot := HBoxContainer.new()
		foot.add_theme_constant_override("separation", 6)
		vb.add_child(foot)

		var rl := Label.new()
		rl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		rl.text = ("報酬：" if is_ja else "奖励：") + GTData.format_qty(q.get("reward", {}))
		rl.add_theme_font_size_override("font_size", 12)
		rl.add_theme_color_override("font_color", GTTheme.TEXT_AMBER)
		GTTheme.apply_clip(rl)
		foot.add_child(rl)

		var cb := Button.new()
		cb.add_theme_font_size_override("font_size", 13)
		if claimed:
			cb.text = GTData.tr_ui("已领取")
			cb.disabled = true
		elif can_claim:
			cb.text = GTData.tr_ui("领取奖励")
			GTTheme.apply_button_variant(cb, "primary")
			cb.pressed.connect(func():
				if GTSim.claim_quest_reward(qid):
					refresh()
			)
		else:
			cb.text = GTData.tr_ui("未完成")
			cb.disabled = true
		foot.add_child(cb)
