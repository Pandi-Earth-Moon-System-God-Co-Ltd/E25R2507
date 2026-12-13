extends PanelContainer
class_name JeiPanel
## Industrial JEI Item, Fluid & Recipe Lookup (embedded inside the unified Right Dock).
## Compact flexible scroll regions prevent vertical overflow on 720p+ viewports.

const GTTheme = preload("res://scripts/ui/gt_theme.gd")

var _search_edit: LineEdit
var _filter_mode: String = "all" # all | core | mat | fluid | part
var _filter_btns: Dictionary = {}
var _item_list_box: VBoxContainer
var _detail_box: VBoxContainer
var _pager_lbl: Label
var _prev_page_btn: Button
var _next_page_btn: Button
var _page: int = 0
const PAGE_SIZE: int = 50
var _selected_item_id: String = "lv_circuit"
var _calc_qty: int = 1
var _show_emi_tree: bool = false


func _ready() -> void:
	size_flags_horizontal = Control.SIZE_EXPAND_FILL
	size_flags_vertical = Control.SIZE_EXPAND_FILL
	clip_contents = true
	_build_ui()
	apply_language()
	_refresh_list()
	_populate_item_detail(_selected_item_id)


func apply_language() -> void:
	var is_ja := (GTData.lang == "ja")
	if _search_edit != null:
		_search_edit.placeholder_text = ("%d 種のアイテム・流体・素材を検索..." if is_ja else "搜索 %d 种物品/流体/材料...") % GTData.items.size()
	var mode_labels := {"all": "全部", "core": "核心", "mat": "材料", "fluid": "流体", "part": "部件"}
	for k in _filter_btns.keys():
		var b: Button = _filter_btns[k]
		b.text = GTData.tr_ui(str(mode_labels.get(str(k), str(k))))
	if _prev_page_btn != null:
		_prev_page_btn.text = GTData.tr_ui("上页")
	if _next_page_btn != null:
		_next_page_btn.text = GTData.tr_ui("下页")
	_refresh_list()
	_populate_item_detail(_selected_item_id)


func _build_ui() -> void:
	add_theme_stylebox_override("panel", GTTheme.panel_box(Color(0, 0, 0, 0), Color(0, 0, 0, 0), 0, 0, 0, 0))

	var root := VBoxContainer.new()
	root.add_theme_constant_override("separation", 5)
	add_child(root)

	_search_edit = LineEdit.new()
	_search_edit.placeholder_text = "搜索 %d 种物品/流体/材料..." % GTData.items.size()
	_search_edit.clear_button_enabled = true
	_search_edit.add_theme_font_size_override("font_size", 11)
	_search_edit.text_changed.connect(func(_t: String):
		_page = 0
		_refresh_list()
	)
	root.add_child(_search_edit)

	var tabs := HBoxContainer.new()
	tabs.add_theme_constant_override("separation", 3)
	root.add_child(tabs)
	for pair in [["all", "全部"], ["core", "核心"], ["mat", "材料"], ["fluid", "流体"], ["part", "部件"]]:
		var b := Button.new()
		b.text = str(pair[1])
		b.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		b.add_theme_font_size_override("font_size", 10)
		var mode: String = str(pair[0])
		b.pressed.connect(func():
			_filter_mode = mode
			_page = 0
			_refresh_filter_styles()
			_refresh_list()
		)
		tabs.add_child(b)
		_filter_btns[mode] = b
	_refresh_filter_styles()

	# Pagination bar
	var pager := HBoxContainer.new()
	pager.add_theme_constant_override("separation", 4)
	root.add_child(pager)
	_prev_page_btn = Button.new()
	_prev_page_btn.text = "上页"
	_prev_page_btn.add_theme_font_size_override("font_size", 10)
	_prev_page_btn.pressed.connect(func():
		if _page > 0:
			_page -= 1
			_refresh_list()
	)
	pager.add_child(_prev_page_btn)

	_pager_lbl = Label.new()
	_pager_lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_pager_lbl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_pager_lbl.add_theme_font_size_override("font_size", 10)
	_pager_lbl.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
	pager.add_child(_pager_lbl)

	_next_page_btn = Button.new()
	_next_page_btn.text = "下页"
	_next_page_btn.add_theme_font_size_override("font_size", 10)
	_next_page_btn.pressed.connect(func():
		_page += 1
		_refresh_list()
	)
	pager.add_child(_next_page_btn)

	# Upper scroll: item catalog (flexible ratio 0.42 so never overflows vertically!)
	var list_scroll := ScrollContainer.new()
	list_scroll.custom_minimum_size = Vector2(0, 100)
	list_scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
	list_scroll.size_flags_stretch_ratio = 0.42
	list_scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	root.add_child(list_scroll)

	_item_list_box = VBoxContainer.new()
	_item_list_box.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_item_list_box.add_theme_constant_override("separation", 2)
	list_scroll.add_child(_item_list_box)

	root.add_child(HSeparator.new())

	# Lower scroll: Producers & Usages recipe inspector (flexible ratio 0.58)
	var detail_scroll := ScrollContainer.new()
	detail_scroll.custom_minimum_size = Vector2(0, 120)
	detail_scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
	detail_scroll.size_flags_stretch_ratio = 0.58
	detail_scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	root.add_child(detail_scroll)

	_detail_box = VBoxContainer.new()
	_detail_box.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_detail_box.add_theme_constant_override("separation", 6)
	detail_scroll.add_child(_detail_box)


func _refresh_filter_styles() -> void:
	for k in _filter_btns.keys():
		var b: Button = _filter_btns[k]
		GTTheme.apply_button_variant(b, "active" if str(k) == _filter_mode else "neutral")


func refresh_stock() -> void:
	_refresh_list()
	_populate_item_detail(_selected_item_id)


func _refresh_list() -> void:
	if _item_list_box == null:
		return
	for c in _item_list_box.get_children():
		c.queue_free()

	var q: String = _search_edit.text.strip_edges().to_lower()
	var matched: Array = []
	for it_raw in GTData.items:
		var it: Dictionary = it_raw
		var iid: String = str(it["id"])
		var is_fl: bool = bool(it.get("fluid", false))
		var cat: String = str(it.get("category", ""))
		var is_derived: bool = iid.begins_with("m_")
		if _filter_mode == "core" and (is_derived or (is_fl and str(it.get("tint", "")) != "")):
			continue
		elif _filter_mode == "mat" and (is_fl or (cat != "ingot" and cat != "dust" and cat != "plate" and cat != "ore" and cat != "wire" and cat != "raw")):
			continue
		elif _filter_mode == "fluid" and not is_fl:
			continue
		elif _filter_mode == "part" and (cat != "component" and cat != "circuit"):
			continue
		if q != "":
			var hay: String = "%s %s %s %s" % [str(it["name"]), GTData.item_name(iid), iid, str(it.get("sourceId", ""))]
			if not hay.to_lower().contains(q):
				continue
		matched.append(it)

	var total: int = matched.size()
	var total_pages: int = maxi(1, int(ceil(float(total) / float(PAGE_SIZE))))
	_page = clampi(_page, 0, total_pages - 1)
	if _pager_lbl != null:
		_pager_lbl.text = ("%d / %d 頁 (%d)" if GTData.lang == "ja" else "%d / %d 页 (%d)") % [_page + 1, total_pages, total]
	if _prev_page_btn != null:
		_prev_page_btn.disabled = (_page <= 0)
	if _next_page_btn != null:
		_next_page_btn.disabled = (_page >= total_pages - 1)

	var start_idx: int = _page * PAGE_SIZE
	var end_idx: int = mini(total, start_idx + PAGE_SIZE)
	for idx in range(start_idx, end_idx):
		var it: Dictionary = matched[idx]
		var iid: String = str(it["id"])
		var btn := Button.new()
		btn.alignment = HORIZONTAL_ALIGNMENT_LEFT
		GTData.apply_item_icon_to_button(btn, iid)
		btn.expand_icon = true
		btn.custom_minimum_size = Vector2(0, 26)
		btn.add_theme_font_size_override("font_size", 11)
		GTTheme.apply_clip(btn)
		if iid == _selected_item_id:
			GTTheme.apply_button_variant(btn, "active")
		var count: int = GTSim.qty(iid)
		btn.text = "%s  [%d]" % [GTData.item_name(iid), count]
		btn.pressed.connect(func(): show_item(iid))
		_item_list_box.add_child(btn)


func show_item(item_id: String) -> void:
	_selected_item_id = item_id
	_populate_item_detail(item_id)


func _populate_item_detail(item_id: String) -> void:
	if _detail_box == null:
		return
	for c in _detail_box.get_children():
		c.queue_free()

	var it: Dictionary = GTData.items_by_id.get(item_id, {})
	if it.is_empty():
		return

	var top := HBoxContainer.new()
	top.add_theme_constant_override("separation", 8)
	_detail_box.add_child(top)

	var icon_box := PanelContainer.new()
	icon_box.add_theme_stylebox_override("panel", GTTheme.recessed_box(3, 3))
	top.add_child(icon_box)

	var icon_rect := TextureRect.new()
	GTData.apply_item_icon_to_rect(icon_rect, item_id)
	icon_rect.custom_minimum_size = Vector2(34, 34)
	icon_rect.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	icon_rect.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	icon_box.add_child(icon_rect)

	var meta := VBoxContainer.new()
	meta.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	top.add_child(meta)

	var is_ja := (GTData.lang == "ja")
	var name_lbl := Label.new()
	name_lbl.text = ("%s（在庫 %d）" if is_ja else "%s（库存 %d）") % [GTData.item_name(item_id), GTSim.qty(item_id)]
	name_lbl.add_theme_font_size_override("font_size", 13)
	name_lbl.add_theme_color_override("font_color", GTTheme.TEXT_PRIMARY)
	GTTheme.apply_clip(name_lbl)
	meta.add_child(name_lbl)

	var src_lbl := Label.new()
	src_lbl.text = str(it.get("sourceId", item_id))
	src_lbl.add_theme_font_size_override("font_size", 10)
	src_lbl.add_theme_color_override("font_color", GTTheme.TEXT_MUTED)
	GTTheme.apply_clip(src_lbl)
	meta.add_child(src_lbl)

	# EMI Recursive Recipe Calculator Bar
	var emi_bar := HBoxContainer.new()
	emi_bar.add_theme_constant_override("separation", 4)
	_detail_box.add_child(emi_bar)

	var emi_btn := Button.new()
	emi_btn.text = GTData.tr_ui("收起原料计算器" if _show_emi_tree else "递归原料计算器")
	emi_btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	emi_btn.add_theme_font_size_override("font_size", 11)
	GTTheme.apply_button_variant(emi_btn, "steel" if _show_emi_tree else "neutral")
	emi_btn.pressed.connect(func():
		_show_emi_tree = not _show_emi_tree
		_populate_item_detail(_selected_item_id)
	)
	emi_bar.add_child(emi_btn)

	if _show_emi_tree:
		for qn: int in [1, 4, 16, 64]:
			var qb := Button.new()
			qb.text = "×%d" % qn
			qb.add_theme_font_size_override("font_size", 10)
			GTTheme.apply_button_variant(qb, "active" if _calc_qty == qn else "neutral")
			var cap_q: int = qn
			qb.pressed.connect(func():
				_calc_qty = cap_q
				_populate_item_detail(_selected_item_id)
			)
			emi_bar.add_child(qb)
		_build_emi_calculator_ui(item_id, _calc_qty)

	# Producers
	var prods: Array = GTData.producers_by_item.get(item_id, [])
	var ph := Label.new()
	ph.text = ("生産レシピ（%d 件）" if is_ja else "产出配方（%d 条）") % prods.size()
	ph.add_theme_font_size_override("font_size", 11)
	ph.add_theme_color_override("font_color", GTTheme.ACCENT_OK)
	_detail_box.add_child(ph)
	if prods.is_empty():
		var dep_note := Label.new()
		dep_note.text = GTData.tr_ui("基础资源：在底部 F1 矿脉栏部署对应采掘源 / 取水泵 / 空气收集器。")
		dep_note.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		dep_note.add_theme_font_size_override("font_size", 11)
		dep_note.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		_detail_box.add_child(dep_note)
	else:
		for i in range(mini(prods.size(), 16)):
			_detail_box.add_child(_make_recipe_card(prods[i]))

	# Usages
	var uses: Array = GTData.usages_by_item.get(item_id, [])
	var uh := Label.new()
	uh.text = ("用途レシピ（%d 件）" if is_ja else "用途配方（%d 条）") % uses.size()
	uh.add_theme_font_size_override("font_size", 11)
	uh.add_theme_color_override("font_color", GTTheme.ACCENT_STEEL)
	_detail_box.add_child(uh)
	for i in range(mini(uses.size(), 10)):
		_detail_box.add_child(_make_recipe_card(uses[i]))


func _make_recipe_card(r: Dictionary) -> PanelContainer:
	var card := PanelContainer.new()
	card.add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_CARD, GTTheme.BORDER_SUBTLE, 1, 7, 6))

	var vb := VBoxContainer.new()
	vb.add_theme_constant_override("separation", 4)
	card.add_child(vb)

	var is_ja := (GTData.lang == "ja")
	var head := Label.new()
	var energy := ""
	var r_eut: float = float(r.get("eut", 0.0))
	if r_eut > 0.0:
		energy = "%s · %s EU/t" % [GTData.tier_name(int(r.get("tier", 1))), GTData.format_eu(r_eut)]
	elif int(r.get("steam", 0)) > 0:
		energy = ("%d mB 蒸気" if is_ja else "%d mB 蒸汽") % int(r["steam"])
	else:
		energy = GTData.tr_ui("燃料/无电")
	var circ := ((" · 回路#%d" if is_ja else " · 电路#%d") % int(r["circuit"])) if r.get("circuit", null) != null else ""
	var bt := (" · %dK" % int(r["blastTemp"])) if r.get("blastTemp", null) != null else ""
	head.text = "%s\n[%s · %s · %.1fs%s%s]" % [GTData.tr_ui(str(r["name"])), str(r["machineType"]), energy, float(r.get("seconds", 1.0)), circ, bt]
	head.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	head.add_theme_font_size_override("font_size", 10)
	head.add_theme_color_override("font_color", GTTheme.TEXT_AMBER)
	vb.add_child(head)

	var in_flow := HFlowContainer.new()
	in_flow.add_theme_constant_override("h_separation", 4)
	in_flow.add_theme_constant_override("v_separation", 3)
	vb.add_child(in_flow)
	var in_lbl := Label.new()
	in_lbl.text = "入"
	in_lbl.add_theme_font_size_override("font_size", 10)
	in_lbl.add_theme_color_override("font_color", GTTheme.TEXT_MUTED)
	in_flow.add_child(in_lbl)
	for k in r.get("input", {}).keys():
		in_flow.add_child(_make_item_chip(str(k), int(r["input"][k])))

	var out_flow := HFlowContainer.new()
	out_flow.add_theme_constant_override("h_separation", 4)
	out_flow.add_theme_constant_override("v_separation", 3)
	vb.add_child(out_flow)
	var out_lbl := Label.new()
	out_lbl.text = "出"
	out_lbl.add_theme_font_size_override("font_size", 10)
	out_lbl.add_theme_color_override("font_color", GTTheme.TEXT_MUTED)
	out_flow.add_child(out_lbl)
	for k in r.get("output", {}).keys():
		out_flow.add_child(_make_item_chip(str(k), int(r["output"][k])))
	for ch in r.get("chance", []):
		out_flow.add_child(_make_item_chip(str(ch["id"]), int(ch.get("count", 1)), " %d%%" % int(float(ch.get("bp", 0)) / 100.0)))

	return card


func _make_item_chip(item_id: String, count: int, suffix: String = "") -> Button:
	var b := Button.new()
	GTData.apply_item_icon_to_button(b, item_id)
	b.expand_icon = true
	b.custom_minimum_size = Vector2(0, 22)
	b.add_theme_font_size_override("font_size", 10)
	var nm := GTData.item_name(item_id)
	if nm.length() > 10:
		nm = nm.substr(0, 10) + "…"
	b.text = "%s×%d%s" % [nm, count, suffix]
	b.tooltip_text = "%s ×%d%s" % [GTData.item_name(item_id), count, suffix]
	b.pressed.connect(func(): show_item(item_id))
	return b


func _pick_best_recipe(item_id: String, visited: Dictionary) -> Dictionary:
	var prods: Array = GTData.producers_by_item.get(item_id, [])
	var best: Dictionary = {}
	var best_score := 999999
	for r_raw in prods:
		var r: Dictionary = r_raw
		var inp: Dictionary = r.get("input", {})
		if inp.has(item_id):
			continue
		var cyclic := false
		for k in inp.keys():
			if visited.has(str(k)):
				cyclic = true
				break
		if cyclic:
			continue
		var score: int = int(r.get("tier", 0)) * 10 + inp.size()
		if not GTSim.is_tech_unlocked(str(r.get("gate", ""))):
			score += 500
		if score < best_score:
			best_score = score
			best = r
	return best


func _solve_emi_tree(item_id: String, need_qty: float, depth: int, visited: Dictionary, raw_totals: Dictionary, steps: Array) -> void:
	var is_base := GTData.deposits_by_id.has(item_id) or item_id == "f_water" or item_id == "f_air" or item_id == "f_steam"
	if is_base or depth >= 6 or steps.size() >= 48:
		raw_totals[item_id] = float(raw_totals.get(item_id, 0.0)) + need_qty
		return
	var r := _pick_best_recipe(item_id, visited)
	if r.is_empty():
		raw_totals[item_id] = float(raw_totals.get(item_id, 0.0)) + need_qty
		return
	var out_map: Dictionary = r.get("output", {})
	var per_batch: float = maxf(1.0, float(out_map.get(item_id, 1)))
	var batches: float = need_qty / per_batch
	steps.append({
		"depth": depth,
		"item_id": item_id,
		"qty": int(ceil(need_qty)),
		"mtype": str(r.get("machineType", "")),
		"tier": int(r.get("tier", 0)),
		"rname": str(r.get("name", "")),
	})
	var next_v: Dictionary = visited.duplicate()
	next_v[item_id] = true
	var inp: Dictionary = r.get("input", {})
	for k in inp.keys():
		_solve_emi_tree(str(k), float(inp[k]) * batches, depth + 1, next_v, raw_totals, steps)


func _build_emi_calculator_ui(item_id: String, target_qty: int) -> void:
	var raw_totals: Dictionary = {}
	var steps: Array = []
	_solve_emi_tree(item_id, float(target_qty), 0, {}, raw_totals, steps)

	var box := PanelContainer.new()
	box.add_theme_stylebox_override("panel", GTTheme.recessed_box(8, 6, GTTheme.ACCENT_STEEL))
	_detail_box.add_child(box)

	var vb := VBoxContainer.new()
	vb.add_theme_constant_override("separation", 5)
	box.add_child(vb)

	var is_ja := (GTData.lang == "ja")
	var rh := Label.new()
	rh.text = ("基礎原料合計（%s ×%d）" if is_ja else "底层原料汇总（%s ×%d）") % [GTData.item_name(item_id), target_qty]
	rh.add_theme_font_size_override("font_size", 11)
	rh.add_theme_color_override("font_color", GTTheme.TEXT_AMBER)
	GTTheme.apply_clip(rh)
	vb.add_child(rh)

	var flow := HFlowContainer.new()
	flow.add_theme_constant_override("h_separation", 4)
	flow.add_theme_constant_override("v_separation", 3)
	vb.add_child(flow)
	for k in raw_totals.keys():
		var rid_str: String = str(k)
		var req: int = maxi(1, int(ceil(float(raw_totals[k]))))
		var have: int = GTSim.qty(rid_str)
		var chip := _make_item_chip(rid_str, req)
		GTTheme.apply_button_variant(chip, "success" if have >= req else "danger")
		chip.tooltip_text = ("%s  在庫 %d / 必要 %d" if is_ja else "%s  库存 %d / 需求 %d") % [GTData.item_name(rid_str), have, req]
		flow.add_child(chip)

	if not steps.is_empty():
		var sh := Label.new()
		sh.text = ("加工ステップ（全 %d 工程）" if is_ja else "合成步骤（共 %d 步）") % steps.size()
		sh.add_theme_font_size_override("font_size", 10)
		sh.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		vb.add_child(sh)
		var cap: int = mini(steps.size(), 20)
		for i in range(cap):
			var sp: Dictionary = steps[i]
			var indent := ""
			for _d in range(int(sp["depth"])):
				indent += "  "
			var sb := Button.new()
			sb.alignment = HORIZONTAL_ALIGNMENT_LEFT
			GTData.apply_item_icon_to_button(sb, str(sp["item_id"]))
			sb.expand_icon = true
			sb.custom_minimum_size = Vector2(0, 22)
			sb.add_theme_font_size_override("font_size", 10)
			GTTheme.apply_button_variant(sb, "ghost")
			GTTheme.apply_clip(sb)
			sb.text = "%s- %s×%d [%s · %s]" % [
				indent,
				GTData.item_name(str(sp["item_id"])),
				int(sp["qty"]),
				GTData.tier_name(int(sp["tier"])),
				str(sp["mtype"]),
			]
			var cap_id: String = str(sp["item_id"])
			sb.pressed.connect(func(): show_item(cap_id))
			vb.add_child(sb)
