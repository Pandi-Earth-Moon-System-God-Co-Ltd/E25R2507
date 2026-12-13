extends PanelContainer
class_name GtMachineGui
## Industrial GregTech Machine Inspector Panel (embedded inside the unified Right Dock).
## Strict horizontal clipping & flexible widths ensure content never overflows the dock.

const GTTheme = preload("res://scripts/ui/gt_theme.gd")

signal inspect_item_requested(item_id: String)
signal close_requested

var _node_id: String = ""
var _root_vb: VBoxContainer
var _status_lbl: Label
var _prog_bar: ProgressBar
var _arrow_lbl: Label
var _energy_bar: ProgressBar
var _energy_lbl: Label
var _in_slot_labels: Dictionary = {}
var _out_slot_labels: Dictionary = {}
var _gui_anim_t: float = 0.0
var _smooth_prog: float = 0.0


func _ready() -> void:
	size_flags_horizontal = Control.SIZE_EXPAND_FILL
	size_flags_vertical = Control.SIZE_EXPAND_FILL
	clip_contents = true
	add_theme_stylebox_override("panel", GTTheme.panel_box(Color(0, 0, 0, 0), Color(0, 0, 0, 0), 0, 0, 0, 0))

	var scroll := ScrollContainer.new()
	scroll.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
	scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	add_child(scroll)

	_root_vb = VBoxContainer.new()
	_root_vb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_root_vb.add_theme_constant_override("separation", 7)
	scroll.add_child(_root_vb)


func show_empty_hint() -> void:
	_node_id = ""
	_in_slot_labels.clear()
	_out_slot_labels.clear()
	_status_lbl = null
	_prog_bar = null
	_arrow_lbl = null
	_energy_bar = null
	_energy_lbl = null
	_smooth_prog = 0.0
	for c in _root_vb.get_children():
		c.queue_free()
	var l := Label.new()
	l.text = GTData.tr_ui("点击画布中的任意机器、矿脉或仓库节点，即可在此查看运行状态与配方配置。")
	l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	l.add_theme_font_size_override("font_size", 12)
	l.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
	_root_vb.add_child(l)


func show_node(node_id: String) -> void:
	_node_id = node_id
	_in_slot_labels.clear()
	_out_slot_labels.clear()
	_status_lbl = null
	_prog_bar = null
	_arrow_lbl = null
	_energy_bar = null
	_energy_lbl = null
	_smooth_prog = 0.0

	if node_id == "" or not GTSim.nodes.has(node_id):
		show_empty_hint()
		return
	for c in _root_vb.get_children():
		c.queue_free()

	var nd: Dictionary = GTSim.nodes[node_id]
	var kind: String = str(nd["kind"])
	var ref_id: String = str(nd["ref_id"])

	# 1. Header Bar
	var hdr := HBoxContainer.new()
	hdr.add_theme_constant_override("separation", 8)
	_root_vb.add_child(hdr)

	var icon_box := PanelContainer.new()
	icon_box.add_theme_stylebox_override("panel", GTTheme.recessed_box(4, 4))
	hdr.add_child(icon_box)

	var icon := TextureRect.new()
	icon.custom_minimum_size = Vector2(36, 36)
	icon.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	icon.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	if kind == "building":
		icon.texture = GTData.get_building_icon(ref_id)
	elif kind == "hub_in":
		icon.texture = GTData.get_item_icon("f_water") if ref_id == "fluid" else GTData.get_ui_icon("cat_logistics")
	elif kind == "circuit_ctrl":
		icon.texture = GTData.get_item_icon("lv_circuit")
	elif kind == "splitter" or kind == "merger":
		icon.texture = GTData.get_item_icon("f_water") if ref_id == "fluid" else GTData.get_ui_icon("cat_logistics")
	else:
		icon.texture = GTData.get_item_icon(ref_id)
	icon_box.add_child(icon)

	var title_vb := VBoxContainer.new()
	title_vb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	title_vb.add_theme_constant_override("separation", 2)
	hdr.add_child(title_vb)

	var is_ja := (GTData.lang == "ja")
	var name_lbl := Label.new()
	if kind == "deposit":
		name_lbl.text = ("鉱脈 · " if is_ja else "矿脉 · ") + GTData.tr_ui(str(GTData.deposits_by_id.get(ref_id, {}).get("name", ref_id)))
	elif kind == "hub_out":
		name_lbl.text = "物品専用搬出口" if is_ja else "仓库物品出库口"
	elif kind == "hub_out_fluid":
		name_lbl.text = "流体専用搬出口" if is_ja else "仓库流体出库口"
	elif kind == "hub_in":
		name_lbl.text = ("流体専用入庫口 (×3)" if is_ja else "流体专用入库口 (×3)") if ref_id == "fluid" else ("物品専用入庫口 (×3)" if is_ja else "物品专用入库口 (×3)")
	elif kind == "circuit_ctrl":
		name_lbl.text = ("プログラム回路コントローラ (#%s)" if is_ja else "编程电路控制器 (#%s)") % ref_id
	elif kind == "splitter":
		name_lbl.text = ("流体スプリッター (1→3)" if is_ja else "流体分流器 (1→3 均分)") if ref_id == "fluid" else ("物品スプリッター (1→3)" if is_ja else "物品分流器 (1→3 均分)")
	elif kind == "merger":
		name_lbl.text = ("流体マージャー (3→1)" if is_ja else "流体合并器 (3→1 汇合)") if ref_id == "fluid" else ("物品マージャー (3→1)" if is_ja else "物品合并器 (3→1 汇合)")
	else:
		name_lbl.text = GTData.building_name(ref_id)
	name_lbl.add_theme_font_size_override("font_size", 14)
	name_lbl.add_theme_color_override("font_color", GTTheme.TEXT_PRIMARY)
	GTTheme.apply_clip(name_lbl)
	title_vb.add_child(name_lbl)

	_status_lbl = Label.new()
	_status_lbl.text = ("状態：" if is_ja else "状态：") + GTData.tr_ui(str(nd.get("status", "")))
	_status_lbl.add_theme_font_size_override("font_size", 13)
	_status_lbl.add_theme_color_override("font_color", GTTheme.ACCENT_OK if bool(nd.get("active", false)) else GTTheme.TEXT_SECONDARY)
	GTTheme.apply_clip(_status_lbl)
	title_vb.add_child(_status_lbl)

	# 2. Programmable Circuit Controller (1~32)
	if kind == "circuit_ctrl":
		var cur_num: int = clampi(int(ref_id), 1, 32)
		var cl := Label.new()
		cl.text = ("現在のプログラム回路番号：#%d\nカード右上のステッカー、または下の 1〜32 ボタンで切替できます。右側紫ポートを機械の紫ポートへ配線してください（+10%% 精密制御速度ボーナス）。" if is_ja else "当前编程电路编号：#%d\n可直接点击节点卡片右上角小贴纸，或点击下方 1~32 号按钮切换。将右侧紫色端口用线连到任意机器即可生效（附带 +10%% 精准调优速度加成）。") % cur_num
		cl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		cl.add_theme_font_size_override("font_size", 13)
		cl.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		_root_vb.add_child(cl)

		var cgrid := GridContainer.new()
		cgrid.columns = 4
		cgrid.add_theme_constant_override("h_separation", 5)
		cgrid.add_theme_constant_override("v_separation", 5)
		_root_vb.add_child(cgrid)

		for n_idx in range(1, 33):
			var nb := Button.new()
			nb.text = "#%d" % n_idx
			nb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
			nb.custom_minimum_size = Vector2(0, 28)
			nb.add_theme_font_size_override("font_size", 13)
			GTTheme.apply_button_variant(nb, "active" if n_idx == cur_num else "neutral")
			var cap_n: int = n_idx
			nb.pressed.connect(func():
				GTSim.set_circuit_num(node_id, cap_n)
				show_node(node_id)
			)
			cgrid.add_child(nb)

		_add_footer_actions(node_id, false)
		return

	# 2b. Dedicated 3-Port Warehouse Intake (Item / Fluid)
	if kind == "hub_in":
		var il := Label.new()
		if ref_id == "fluid":
			il.text = "3 つの流体専用入庫ポートを備え、水・蒸気・化学流体などを中央倉庫へ高スループット搬入します。" if is_ja else "配备 3 个独立流体专用入库口，可将水、原油、化学流体等同时接入中央仓库，彻底与固体物品分流。"
		else:
			il.text = "3 つの物品専用入庫ポートを備え、鉱石・インゴット・基板などの固体アイテムを中央倉庫へ高スループット搬入します。" if is_ja else "配备 3 个独立物品专用入库口，可将矿石、金属锭、电路等固体物品同时接入中央仓库，互不拥堵。"
		il.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		il.add_theme_font_size_override("font_size", 13)
		il.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		_root_vb.add_child(il)
		_add_footer_actions(node_id, false)
		return

	# 2b2. Splitter (1->3) & Merger (3->1) info
	if kind == "splitter" or kind == "merger":
		var sml := Label.new()
		if kind == "splitter":
			sml.text = ("1 つの入力から最大 3 方向へ自動で均等分配（ラウンドロビン）します。複数台の機械へ同時に安定供給したいときに最適です。" if is_ja else "将 1 路输入自动均分/轮询输送到最多 3 个下游端口，保证每台已连接的机器都能稳定分到物料，绝不偏科卡顿。")
		else:
			sml.text = ("最大 3 系統の入力を 1 つの出力ポートへ合流させます。複数の鉱脈や機械の産出をまとめて次工程・倉庫へ送るのに便利です。" if is_ja else "将最多 3 路输入汇合到 1 个总输出口，方便把多座矿脉或多台机器的产出合并送入下一工序或中央仓库。")
		sml.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		sml.add_theme_font_size_override("font_size", 13)
		sml.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		_root_vb.add_child(sml)
		_add_footer_actions(node_id, false)
		return

	# 2c. Warehouse Output Port selector (Item vs Fluid separated!)
	if kind == "hub_out" or kind == "hub_out_fluid":
		var fluid_only: bool = (kind == "hub_out_fluid")
		var hl := Label.new()
		hl.text = (("現在の流体搬出：%s" if fluid_only else "現在の物品搬出：%s") if is_ja else ("当前输出流体：%s" if fluid_only else "当前输出物品：%s")) % GTData.item_name(ref_id)
		hl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		hl.add_theme_font_size_override("font_size", 13)
		hl.add_theme_color_override("font_color", GTTheme.ACCENT_STEEL if fluid_only else GTTheme.TEXT_AMBER)
		_root_vb.add_child(hl)

		var search_out := LineEdit.new()
		search_out.placeholder_text = ("搬出する流体を検索..." if fluid_only else "搬出する物品を検索...") if is_ja else ("搜索要输出的流体/液体..." if fluid_only else "搜索要输出的固体物品...")
		search_out.clear_button_enabled = true
		search_out.add_theme_font_size_override("font_size", 13)
		_root_vb.add_child(search_out)

		var list_sc := ScrollContainer.new()
		list_sc.custom_minimum_size = Vector2(0, 180)
		list_sc.size_flags_vertical = Control.SIZE_EXPAND_FILL
		list_sc.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
		_root_vb.add_child(list_sc)
		var list_vb := VBoxContainer.new()
		list_vb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		list_vb.add_theme_constant_override("separation", 3)
		list_sc.add_child(list_vb)

		var populate_out := func(q_raw: String) -> void:
			for ch_node in list_vb.get_children():
				ch_node.queue_free()
			var qq: String = q_raw.strip_edges().to_lower()
			var picks: Array = []
			for it_raw in GTData.items:
				var it: Dictionary = it_raw
				var iid: String = str(it["id"])
				var is_fl: bool = GTData.is_fluid(iid)
				if fluid_only and not is_fl:
					continue
				if (not fluid_only) and is_fl and iid != ref_id:
					continue
				var qn: int = GTSim.qty(iid)
				if qq == "":
					if qn <= 0 and iid != ref_id:
						continue
				else:
					var hay: String = (str(it["name"]) + " " + GTData.item_name(iid) + " " + iid).to_lower()
					if not hay.contains(qq):
						continue
				picks.append({"id": iid, "name": GTData.item_name(iid), "qty": qn})
			picks.sort_custom(func(a: Dictionary, b: Dictionary) -> bool: return int(a["qty"]) > int(b["qty"]))
			var lim: int = mini(picks.size(), 45)
			for i in range(lim):
				var pk: Dictionary = picks[i]
				var pid: String = str(pk["id"])
				var ob := Button.new()
				ob.alignment = HORIZONTAL_ALIGNMENT_LEFT
				GTData.apply_item_icon_to_button(ob, pid)
				ob.expand_icon = true
				ob.custom_minimum_size = Vector2(0, 26)
				ob.add_theme_font_size_override("font_size", 13)
				GTTheme.apply_clip(ob)
				if pid == ref_id:
					GTTheme.apply_button_variant(ob, "active")
				ob.text = ("%s  (在庫 %d)" if GTData.lang == "ja" else "%s  (库存 %d)") % [str(pk["name"]), int(pk["qty"])]
				ob.pressed.connect(func():
					GTSim.set_hub_out_item(node_id, pid)
					show_node(node_id)
				)
				list_vb.add_child(ob)
			if picks.size() > lim:
				var ml := Label.new()
				ml.text = ("他に %d 件一致、キーワードを細分化してください" if GTData.lang == "ja" else "还有 %d 项匹配，请细化关键词") % (picks.size() - lim)
				ml.add_theme_font_size_override("font_size", 12)
				ml.add_theme_color_override("font_color", GTTheme.TEXT_MUTED)
				list_vb.add_child(ml)

		search_out.text_changed.connect(populate_out)
		populate_out.call("")
		_add_footer_actions(node_id, false)
		return

	# 3. Deposit Node info
	if kind == "deposit":
		var dl := Label.new()
		dl.text = ("%s を連続採掘して右側出力ポートへ送り出します。右側から下流の機械や倉庫へ配線してください。" if is_ja else "持续开采 %s 并推入右侧输出端口。从画布节点右侧拖出连线，接入下游机器或仓库。") % GTData.item_name(ref_id)
		dl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		dl.add_theme_font_size_override("font_size", 13)
		dl.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		_root_vb.add_child(dl)
		_add_footer_actions(node_id, true)
		return

	# 4. Building Node
	var b: Dictionary = GTData.buildings_by_id.get(ref_id, {})
	var desc_txt: String = GTData.tr_ui(str(b.get("desc", "")))
	if desc_txt != "":
		var desc := Label.new()
		desc.text = desc_txt
		desc.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		desc.add_theme_font_size_override("font_size", 13)
		desc.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
		_root_vb.add_child(desc)

	var bkind: String = str(b.get("kind", ""))
	if bkind == "machine":
		var conn_c: int = GTSim.get_connected_circuit(node_id)
		if conn_c > 0:
			var cb_lbl := Label.new()
			cb_lbl.text = ("接続中プログラム回路：#%d（加工速度 +10%%）" if is_ja else "已接入编程电路：#%d（精准调优 +10%% 速度）") % conn_c
			cb_lbl.add_theme_font_size_override("font_size", 13)
			cb_lbl.add_theme_color_override("font_color", Color(0.46, 0.26, 0.78, 1.0))
			_root_vb.add_child(cb_lbl)

	# Energy / Steam tank bar
	if bkind == "boiler" or bkind == "generator" or bkind == "machine":
		var has_steam := (bkind == "boiler" or bkind == "generator" or str(b.get("group", "")) == "ulv")
		var grp: String = str(b.get("group", ""))
		var has_eu := (bkind == "generator" or grp == "lv" or grp == "multiblock" or grp == "endgame")
		if has_steam or has_eu:
			_energy_lbl = Label.new()
			_energy_lbl.add_theme_font_size_override("font_size", 13)
			_energy_lbl.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
			GTTheme.apply_clip(_energy_lbl)
			_root_vb.add_child(_energy_lbl)
			_energy_bar = ProgressBar.new()
			_energy_bar.custom_minimum_size = Vector2(0, 10)
			_energy_bar.show_percentage = false
			_root_vb.add_child(_energy_bar)

	# GT Multi-Recipe Selector
	var pool := GTData.get_machine_recipes(ref_id)
	if pool.size() > 0:
		_root_vb.add_child(HSeparator.new())
		var rl := Label.new()
		rl.text = ("レシピ設定（%d 件利用可能）" if is_ja else "配方配置（%d 条可用）") % pool.size()
		rl.add_theme_font_size_override("font_size", 13)
		rl.add_theme_color_override("font_color", GTTheme.TEXT_AMBER)
		_root_vb.add_child(rl)

		var cur_rid: String = str(nd.get("recipe_id", ""))
		var opt := OptionButton.new()
		opt.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		opt.add_theme_font_size_override("font_size", 13)
		GTTheme.apply_clip(opt)
		var shown_pool: Array = []

		var rebuild_opt := func(q_rec: String) -> void:
			opt.clear()
			shown_pool.clear()
			var qq: String = q_rec.strip_edges().to_lower()
			var cur_added: bool = false
			for r_raw in pool:
				var r: Dictionary = r_raw
				var rid_str: String = str(r["id"])
				if rid_str == cur_rid:
					shown_pool.append(r)
					cur_added = true
					break
			for r_raw in pool:
				var r: Dictionary = r_raw
				var rid_str: String = str(r["id"])
				if cur_added and rid_str == cur_rid:
					continue
				if qq != "":
					var c_tag: String = ("#%d %d号电路" % [int(r["circuit"]), int(r["circuit"])]) if r.get("circuit", null) != null else ""
					var hay: String = (str(r["name"]) + " " + rid_str + " " + c_tag).to_lower()
					if not hay.contains(qq):
						continue
				shown_pool.append(r)
				if shown_pool.size() >= 60:
					break
			var sel_idx: int = 0
			for i in range(shown_pool.size()):
				var r: Dictionary = shown_pool[i]
				var unlocked: bool = GTSim.is_tech_unlocked(str(r.get("gate", "")))
				var circ: String = (" [#%d]" % int(r["circuit"])) if r.get("circuit", null) != null else ""
				var lock_t: String = "" if unlocked else (" (未解放)" if GTData.lang == "ja" else " (未解锁)")
				opt.add_item("%s%s%s" % [GTData.tr_ui(str(r["name"])), circ, lock_t], i)
				opt.set_item_disabled(i, not unlocked)
				if str(r["id"]) == cur_rid:
					sel_idx = i
			if shown_pool.size() > 0:
				opt.select(sel_idx)

		if pool.size() > 20:
			var rec_search := LineEdit.new()
			rec_search.placeholder_text = GTData.tr_ui("搜索配方名或 #电路号...")
			rec_search.clear_button_enabled = true
			rec_search.add_theme_font_size_override("font_size", 13)
			rec_search.text_changed.connect(rebuild_opt)
			_root_vb.add_child(rec_search)

		rebuild_opt.call("")
		opt.item_selected.connect(func(idx: int):
			if idx >= 0 and idx < shown_pool.size():
				GTSim.set_node_recipe(node_id, str(shown_pool[idx]["id"]))
				show_node(node_id)
		)
		_root_vb.add_child(opt)

		if GTData.recipes_by_id.has(cur_rid):
			_build_gt_slot_diagram(nd, GTData.recipes_by_id[cur_rid])

	# EBF 3x3 Structure Grid + Heating Coils
	if b.has("structure"):
		_root_vb.add_child(HSeparator.new())
		var ebf_ready := GTSim.is_ebf_ready(nd)
		var cur_k := GTSim.get_ebf_coil_temp(nd)
		var eh := Label.new()
		var st_ebf := (("成型済 %dK" if is_ja else "已成型 %dK") % cur_k) if ebf_ready else GTData.tr_ui("待装配")
		eh.text = ("電気高炉 3×3 構造（%s）" if is_ja else "电力高炉 3×3 结构（%s）") % st_ebf
		eh.add_theme_font_size_override("font_size", 13)
		eh.add_theme_color_override("font_color", GTTheme.ACCENT_OK if ebf_ready else GTTheme.ACCENT_DANGER)
		_root_vb.add_child(eh)

		var g3 := GridContainer.new()
		g3.columns = 3
		g3.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		g3.add_theme_constant_override("h_separation", 4)
		g3.add_theme_constant_override("v_separation", 4)
		_root_vb.add_child(g3)

		var expected: Array = b["structure"]
		var slots: Array = nd.get("ebf_slots", [])
		for i in range(9):
			var need: String = str(expected[i])
			var cur_s: String = str(slots[i]) if i < slots.size() else ""
			var is_coil_slot := (need == "cupronickel_coil")
			var ok := (GTData.get_coil_temp(cur_s) > 0) if is_coil_slot else (cur_s == need)
			var disp_id: String = cur_s if (ok and cur_s != "") else need
			var sb := Button.new()
			sb.size_flags_horizontal = Control.SIZE_EXPAND_FILL
			sb.custom_minimum_size = Vector2(0, 36)
			sb.icon = GTData.get_item_icon(disp_id)
			sb.expand_icon = true
			sb.add_theme_font_size_override("font_size", 12)
			GTTheme.apply_clip(sb)
			if ok:
				GTTheme.apply_button_variant(sb, "success")
			sb.text = GTData.item_name(disp_id).left(5)
			var si := i
			sb.pressed.connect(func():
				GTSim.assemble_ebf_slot(node_id, si)
				show_node(node_id)
			)
			g3.add_child(sb)

		var all_b := Button.new()
		all_b.text = GTData.tr_ui("一键装配全部 9 格结构件")
		all_b.disabled = ebf_ready
		all_b.add_theme_font_size_override("font_size", 13)
		all_b.pressed.connect(func():
			GTSim.assemble_ebf_all(node_id)
			show_node(node_id)
		)
		_root_vb.add_child(all_b)

		var up_hb := HBoxContainer.new()
		up_hb.add_theme_constant_override("separation", 5)
		_root_vb.add_child(up_hb)
		var coil_opt := OptionButton.new()
		coil_opt.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		coil_opt.add_theme_font_size_override("font_size", 13)
		GTTheme.apply_clip(coil_opt)
		for ci in range(GTData.coils.size()):
			var cdef: Dictionary = GTData.coils[ci]
			var cid: String = str(cdef["id"])
			coil_opt.add_item("%s (%dK) [%d]" % [GTData.tr_ui(str(cdef["name"])), int(cdef["temp"]), GTSim.qty(cid)], ci)
		up_hb.add_child(coil_opt)
		var up_btn := Button.new()
		up_btn.text = GTData.tr_ui("升级线圈")
		up_btn.add_theme_font_size_override("font_size", 13)
		up_btn.pressed.connect(func():
			var idx := coil_opt.selected
			if idx >= 0 and idx < GTData.coils.size():
				GTSim.upgrade_ebf_coils(node_id, str(GTData.coils[idx]["id"]))
				show_node(node_id)
		)
		up_hb.add_child(up_btn)

	# GTL10 Advanced Hatches & Networks
	if GTSim.supports_wireless_eu(nd) or GTSim.supports_parallel_hatch(nd):
		_root_vb.add_child(HSeparator.new())
		var adv_hdr := Label.new()
		adv_hdr.text = GTData.tr_ui("高级仓室与网络")
		adv_hdr.add_theme_font_size_override("font_size", 13)
		adv_hdr.add_theme_color_override("font_color", GTTheme.TEXT_AMBER)
		_root_vb.add_child(adv_hdr)

		if GTSim.supports_wireless_eu(nd):
			var w_on: bool = bool(nd.get("wireless_eu", false))
			var w_btn := Button.new()
			w_btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
			var w_on_fmt := "無線電力網：接続中 (%s EU)" if is_ja else "无线电网：已接入 (%s EU)"
			var w_off_fmt := "グローバル無線電力網へ接続 (%s EU)" if is_ja else "接入全局无线电网 (%s EU)"
			w_btn.text = (w_on_fmt % GTData.format_eu(GTSim.wireless_eu_pool)) if w_on else (w_off_fmt % GTData.format_eu(GTSim.wireless_eu_pool))
			w_btn.tooltip_text = "グローバル無線電力網の給電を切替（配線不要）" if is_ja else "切换全局无线电网供电（免拉电线）"
			w_btn.add_theme_font_size_override("font_size", 13)
			GTTheme.apply_clip(w_btn)
			GTTheme.apply_button_variant(w_btn, "success" if w_on else "neutral")
			w_btn.pressed.connect(func():
				GTSim.toggle_node_wireless_eu(node_id)
				show_node(node_id)
			)
			_root_vb.add_child(w_btn)

		if GTSim.supports_data_hatch(nd):
			var cur_dt: int = GTSim.get_node_data_tier(nd)
			var cur_r_id: String = str(nd.get("recipe_id", ""))
			var req_dt: int = GTSim.get_required_data_tier(nd, GTData.recipes_by_id.get(cur_r_id, {})) if GTData.recipes_by_id.has(cur_r_id) else 0
			var data_ok: bool = (cur_dt >= req_dt)

			var dh_lbl := Label.new()
			var req_txt: String = (("（要 Lv%d）" if is_ja else "（需 Lv%d）") % req_dt) if req_dt > 0 else ("（研究不要）" if is_ja else "（免研究）")
			dh_lbl.text = ("データハッチ：%s %s" if is_ja else "数据靶仓：%s %s") % [GTData.tr_ui(str(GTSim.DATA_HATCH_NAMES[cur_dt])), req_txt]
			dh_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
			dh_lbl.add_theme_font_size_override("font_size", 13)
			dh_lbl.add_theme_color_override("font_color", GTTheme.ACCENT_OK if data_ok else GTTheme.ACCENT_DANGER)
			_root_vb.add_child(dh_lbl)

			var dh_hb := HBoxContainer.new()
			dh_hb.add_theme_constant_override("separation", 4)
			_root_vb.add_child(dh_hb)
			var dh_opt := OptionButton.new()
			dh_opt.size_flags_horizontal = Control.SIZE_EXPAND_FILL
			dh_opt.add_theme_font_size_override("font_size", 13)
			GTTheme.apply_clip(dh_opt)
			for di in range(1, GTSim.DATA_HATCH_ITEMS.size()):
				var d_iid: String = str(GTSim.DATA_HATCH_ITEMS[di])
				dh_opt.add_item("Lv%d %s [%d]" % [di, GTData.item_name(d_iid).left(7), GTSim.qty(d_iid)], di)
			dh_opt.select(maxi(0, mini(GTSim.DATA_HATCH_ITEMS.size() - 2, maxi(req_dt, cur_dt) - 1)))
			dh_hb.add_child(dh_opt)

			var dh_btn := Button.new()
			dh_btn.text = GTData.tr_ui("插入")
			dh_btn.add_theme_font_size_override("font_size", 13)
			dh_btn.pressed.connect(func():
				var pick_id: int = dh_opt.get_selected_id()
				if pick_id > 0:
					GTSim.install_node_data_hatch(node_id, pick_id)
					show_node(node_id)
			)
			dh_hb.add_child(dh_btn)

			var jei_d_btn := Button.new()
			jei_d_btn.text = GTData.tr_ui("查配方")
			jei_d_btn.add_theme_font_size_override("font_size", 12)
			jei_d_btn.pressed.connect(func():
				var pick_id: int = dh_opt.get_selected_id()
				if pick_id > 0 and pick_id < GTSim.DATA_HATCH_ITEMS.size():
					inspect_item_requested.emit(str(GTSim.DATA_HATCH_ITEMS[pick_id]))
			)
			dh_hb.add_child(jei_d_btn)

		if GTSim.supports_parallel_hatch(nd):
			var cur_pt: int = int(nd.get("parallel_tier", 0))
			var par_hb := HBoxContainer.new()
			par_hb.add_theme_constant_override("separation", 5)
			_root_vb.add_child(par_hb)
			var par_opt := OptionButton.new()
			par_opt.size_flags_horizontal = Control.SIZE_EXPAND_FILL
			par_opt.add_theme_font_size_override("font_size", 13)
			GTTheme.apply_clip(par_opt)
			for pi in range(GTSim.PARALLEL_NAMES.size()):
				var pname: String = GTData.tr_ui(str(GTSim.PARALLEL_NAMES[pi]))
				var pmark: String = (" [現在]" if is_ja else " [当前]") if pi == cur_pt else ""
				par_opt.add_item("%s%s" % [pname, pmark], pi)
			par_opt.select(cur_pt)
			par_hb.add_child(par_opt)
			var par_btn := Button.new()
			par_btn.text = GTData.tr_ui("安装")
			par_btn.add_theme_font_size_override("font_size", 13)
			par_btn.pressed.connect(func():
				var sel_p: int = par_opt.selected
				if sel_p >= 0:
					GTSim.upgrade_node_parallel(node_id, sel_p)
					show_node(node_id)
			)
			par_hb.add_child(par_btn)

			var m_hb := HBoxContainer.new()
			m_hb.add_theme_constant_override("separation", 5)
			_root_vb.add_child(m_hb)
			var mhp: int = int(round(float(nd.get("maint_hp", 100.0))))
			var m_lbl := Label.new()
			var cl_txt: String = GTData.tr_ui("无菌" if GTSim.cleanroom_level >= 2 else ("超净" if GTSim.cleanroom_level == 1 else "常规"))
			var m_txt: String = GTData.tr_ui("免维护") if GTSim.auto_maint_global else (("保守 %d%%" if is_ja else "维护 %d%%") % mhp)
			m_lbl.text = ("%s · %s · 演算 %d/%d CWU/t" if is_ja else "%s · %s · 算力 %d/%d CWU/t") % [m_txt, cl_txt, GTSim.cwu_gen, GTSim.cwu_use]
			m_lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
			m_lbl.add_theme_font_size_override("font_size", 12)
			m_lbl.add_theme_color_override("font_color", GTTheme.ACCENT_OK if (GTSim.auto_maint_global or mhp >= 80) else GTTheme.ACCENT_WARN)
			GTTheme.apply_clip(m_lbl)
			m_hb.add_child(m_lbl)
			if not GTSim.auto_maint_global and mhp < 100:
				var rep_b := Button.new()
				rep_b.text = GTData.tr_ui("修复")
				rep_b.add_theme_font_size_override("font_size", 12)
				rep_b.pressed.connect(func():
					GTSim.repair_node_maintenance(node_id)
					show_node(node_id)
				)
				m_hb.add_child(rep_b)

	_add_footer_actions(node_id, bkind != "hub")
	refresh_live()


func _build_gt_slot_diagram(nd: Dictionary, r: Dictionary) -> void:
	var panel := PanelContainer.new()
	panel.add_theme_stylebox_override("panel", GTTheme.recessed_box(6, 6))
	_root_vb.add_child(panel)

	var vb := VBoxContainer.new()
	vb.add_theme_constant_override("separation", 6)
	panel.add_child(vb)

	var row := HBoxContainer.new()
	row.add_theme_constant_override("separation", 6)
	vb.add_child(row)

	# Left: Input Slots
	var in_col := VBoxContainer.new()
	in_col.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	in_col.add_theme_constant_override("separation", 4)
	row.add_child(in_col)
	for k in r.get("input", {}).keys():
		var iid := str(k)
		var req: int = int(r["input"][k])
		in_col.add_child(_make_gt_slot(iid, req, int(nd["in_buf"].get(iid, 0)), true))

	if r.get("circuit", null) != null:
		var c_box := PanelContainer.new()
		c_box.add_theme_stylebox_override("panel", GTTheme.panel_box(Color(0.915, 0.955, 1.0, 1.0), GTTheme.ACCENT_STEEL, 1, 6, 4, 8))
		var chb := HBoxContainer.new()
		chb.add_theme_constant_override("separation", 4)
		c_box.add_child(chb)
		var c_icon := TextureRect.new()
		c_icon.texture = GTData.get_texture("res://assets/icons/templates/tpl_circuit.png")
		c_icon.modulate = GTTheme.ACCENT_STEEL
		c_icon.custom_minimum_size = Vector2(16, 16)
		c_icon.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		c_icon.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		chb.add_child(c_icon)
		var c_lbl := Label.new()
		c_lbl.text = ("回路 #%d" if GTData.lang == "ja" else "电路 #%d") % int(r["circuit"])
		c_lbl.add_theme_font_size_override("font_size", 12)
		c_lbl.add_theme_color_override("font_color", GTTheme.TEXT_PRIMARY)
		chb.add_child(c_lbl)
		in_col.add_child(c_box)

	# Center: Progress + Meta
	var mid := VBoxContainer.new()
	mid.alignment = BoxContainer.ALIGNMENT_CENTER
	mid.custom_minimum_size = Vector2(72, 0)
	row.add_child(mid)

	var arr := Label.new()
	arr.text = "──▶"
	arr.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	arr.add_theme_font_size_override("font_size", 14)
	arr.add_theme_color_override("font_color", GTTheme.ACCENT_AMBER)
	_arrow_lbl = arr
	mid.add_child(arr)

	_prog_bar = ProgressBar.new()
	_prog_bar.custom_minimum_size = Vector2(68, 10)
	_prog_bar.show_percentage = false
	mid.add_child(_prog_bar)

	var meta := Label.new()
	var rec_eut: float = float(r.get("eut", 0.0))
	var energy := ("%s EU/t" % GTData.format_eu(rec_eut)) if rec_eut > 0.0 else ((("%d mB蒸気" if GTData.lang == "ja" else "%d mB汽") % int(r["steam"])) if int(r.get("steam", 0)) > 0 else GTData.tr_ui("燃料"))
	var oc: float = GTSim.get_machine_overclock(nd, r)
	var eff_s: float = maxf(0.25, float(r.get("seconds", 1.0)) / oc)
	var oc_txt := (" ×%d" % int(oc)) if oc > 1.0 else ""
	var bt := ("\n%dK" % int(r["blastTemp"])) if r.get("blastTemp", null) != null else ""
	meta.text = "%s\n%.2fs%s%s" % [energy, eff_s, oc_txt, bt]
	meta.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	meta.add_theme_font_size_override("font_size", 12)
	meta.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
	mid.add_child(meta)

	# Right: Output + Chance Slots
	var out_col := VBoxContainer.new()
	out_col.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	out_col.add_theme_constant_override("separation", 4)
	row.add_child(out_col)
	for k in r.get("output", {}).keys():
		var oid := str(k)
		var cnt: int = int(r["output"][k])
		out_col.add_child(_make_gt_slot(oid, cnt, int(nd["out_buf"].get(oid, 0)), false))
	for ch in r.get("chance", []):
		var cid := str(ch["id"])
		out_col.add_child(_make_gt_slot(cid, int(ch.get("count", 1)), int(nd["out_buf"].get(cid, 0)), false, " %d%%" % int(float(ch.get("bp", 0)) / 100.0)))


func _make_gt_slot(item_id: String, recipe_n: int, buf_n: int, is_input: bool, extra: String = "") -> Button:
	var btn := Button.new()
	btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	btn.alignment = HORIZONTAL_ALIGNMENT_LEFT
	GTData.apply_item_icon_to_button(btn, item_id)
	btn.expand_icon = true
	btn.custom_minimum_size = Vector2(0, 34)
	btn.add_theme_font_size_override("font_size", 12)
	GTTheme.apply_clip(btn)
	btn.tooltip_text = GTData.item_name(item_id) + ("（クリックでJEI）" if GTData.lang == "ja" else "（点击查 JEI）")
	if is_input:
		btn.text = "%s\n%d / %d" % [GTData.item_name(item_id).left(6), buf_n, recipe_n]
		_in_slot_labels[item_id] = [btn, recipe_n]
	else:
		var buf_p := "控:" if GTData.lang == "ja" else "缓:"
		btn.text = "%s×%d%s\n%s%d" % [GTData.item_name(item_id).left(5), recipe_n, extra, buf_p, buf_n]
		_out_slot_labels[item_id] = [btn, recipe_n, extra]
	btn.pressed.connect(func(): inspect_item_requested.emit(item_id))
	return btn


func _add_footer_actions(node_id: String, allow_manual: bool) -> void:
	_root_vb.add_child(HSeparator.new())
	var act := HFlowContainer.new()
	act.add_theme_constant_override("h_separation", 6)
	act.add_theme_constant_override("v_separation", 6)
	_root_vb.add_child(act)

	if allow_manual:
		var feed := Button.new()
		feed.text = GTData.tr_ui("手动投料 ×4")
		feed.add_theme_font_size_override("font_size", 13)
		feed.pressed.connect(func():
			GTSim.manual_feed_node(node_id, 4)
			refresh_live()
		)
		act.add_child(feed)

		var col := Button.new()
		col.text = GTData.tr_ui("收取产出")
		col.add_theme_font_size_override("font_size", 13)
		col.pressed.connect(func():
			GTSim.manual_collect_node(node_id)
			refresh_live()
		)
		act.add_child(col)

	var del := Button.new()
	del.text = GTData.tr_ui("拆除 (Del)")
	del.add_theme_font_size_override("font_size", 13)
	GTTheme.apply_button_variant(del, "danger")
	del.pressed.connect(func():
		GTSim.delete_node(node_id)
		close_requested.emit()
	)
	act.add_child(del)


func _process(delta: float) -> void:
	if not visible or _node_id == "" or not GTSim.nodes.has(_node_id):
		return
	var nd: Dictionary = GTSim.nodes[_node_id]
	var active: bool = bool(nd.get("active", false)) and not GTSim.paused
	if _prog_bar != null:
		var rid: String = str(nd.get("recipe_id", ""))
		var rec_d: Dictionary = GTData.recipes_by_id.get(rid, {})
		var oc: float = GTSim.get_machine_overclock(nd, rec_d)
		var dur := maxf(0.25, float(rec_d.get("seconds", 2.0)) / oc)
		var sim_p: float = float(nd.get("progress", 0.0))
		if active:
			if sim_p < _smooth_prog - dur * 0.35:
				_smooth_prog = sim_p
			else:
				_smooth_prog = lerpf(minf(dur, _smooth_prog + delta), sim_p, 0.20)
		else:
			_smooth_prog = lerpf(_smooth_prog, sim_p, 0.25)
		_prog_bar.max_value = dur
		_prog_bar.value = clampf(_smooth_prog, 0.0, dur)
	if _arrow_lbl != null:
		if active:
			_gui_anim_t += delta * 5.0
			var frames := ["▶──", "─▶─", "──▶"]
			_arrow_lbl.text = frames[int(_gui_anim_t) % 3]
			_arrow_lbl.add_theme_color_override("font_color", GTTheme.ACCENT_AMBER)
		else:
			_arrow_lbl.text = "──▶"
			_arrow_lbl.add_theme_color_override("font_color", GTTheme.TEXT_MUTED)


func refresh_live() -> void:
	if not visible or _node_id == "" or not GTSim.nodes.has(_node_id):
		return
	var nd: Dictionary = GTSim.nodes[_node_id]
	var is_ja := (GTData.lang == "ja")
	if _status_lbl != null:
		_status_lbl.text = ("状態：" if is_ja else "状态：") + GTData.tr_ui(str(nd.get("status", "")))
		_status_lbl.add_theme_color_override("font_color", GTTheme.ACCENT_OK if bool(nd.get("active", false)) else GTTheme.TEXT_SECONDARY)
	if _prog_bar != null:
		var rid: String = str(nd.get("recipe_id", ""))
		var rec_d: Dictionary = GTData.recipes_by_id.get(rid, {})
		var oc: float = GTSim.get_machine_overclock(nd, rec_d)
		var dur := maxf(0.25, float(rec_d.get("seconds", 2.0)) / oc)
		_prog_bar.max_value = dur
		_prog_bar.value = float(nd.get("progress", 0.0))
	if _energy_bar != null and _energy_lbl != null:
		var eu: float = float(nd.get("eu_buf", 0.0))
		var st: int = int(nd.get("steam_buf", 0))
		var b: Dictionary = GTData.buildings_by_id.get(nd["ref_id"], {})
		var grp: String = str(b.get("group", ""))
		if grp == "lv" or grp == "multiblock" or grp == "endgame" or b.get("kind", "") == "generator":
			var cap: float = GTSim.get_node_eu_cap(nd)
			var t_lbl: String = GTData.tier_name(int(b.get("maxTier", 1)))
			_energy_lbl.text = ("%s 電力バッファ：%s / %s EU" if is_ja else "%s 电力缓冲：%s / %s EU") % [t_lbl, GTData.format_eu(eu), GTData.format_eu(cap)]
			_energy_bar.max_value = 1000.0
			_energy_bar.value = clampf(eu / maxf(1.0, cap) * 1000.0, 0.0, 1000.0)
		else:
			var s_cap: int = maxi(4000, int(b.get("boilerSteam", 240)) * 12) if b.get("kind", "") == "boiler" else 8000
			_energy_lbl.text = ("蒸気バッファ：%d / %d mB" if is_ja else "蒸汽缓冲：%d / %d mB") % [st, s_cap]
			_energy_bar.max_value = float(s_cap)
			_energy_bar.value = float(st)
	for iid in _in_slot_labels.keys():
		var pair: Array = _in_slot_labels[iid]
		var btn: Button = pair[0]
		var req: int = pair[1]
		var have: int = int(nd["in_buf"].get(iid, 0))
		btn.text = "%s\n%d / %d" % [GTData.item_name(iid).left(6), have, req]
	var out_p := "控:" if is_ja else "缓:"
	for oid in _out_slot_labels.keys():
		var trip: Array = _out_slot_labels[oid]
		var btn: Button = trip[0]
		var cnt: int = trip[1]
		var extra: String = trip[2]
		var have: int = int(nd["out_buf"].get(oid, 0))
		btn.text = "%s×%d%s\n%s%d" % [GTData.item_name(oid).left(5), cnt, extra, out_p, have]
