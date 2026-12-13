extends PanelContainer
## Interactive, Q-bouncy 6-Step Beginner Coach for GTL Infinity Industry.
## Guides new players step-by-step from blank canvas -> Stone Furnace -> First Bronze Ingots -> Steam Age.
## Full live zh/ja bilingual support, 1-click quick-arm actions, collapsible anytime.

const GTTheme = preload("res://scripts/ui/gt_theme.gd")

signal arm_building_requested(bid: String)
signal arm_deposit_requested(dep_id: String)
signal open_quest_requested
signal open_tech_requested(tid: String)
signal open_jei_requested(item_id: String)
signal dismiss_requested

var _title_lbl: Label
var _step_pill: Label
var _prog_bar: ProgressBar
var _step_title_lbl: Label
var _step_desc_lbl: Label
var _actions_box: HFlowContainer
var _dots_lbl: Label
var _hide_btn: Button

var _last_done_count: int = -1
var _dismissed: bool = false


func _ready() -> void:
	add_theme_stylebox_override("panel", GTTheme.panel_box(GTTheme.BG_PANEL, GTTheme.ACCENT_AMBER, 2, 10, 8, 12))
	_build_ui()
	refresh()


func set_dismissed(val: bool) -> void:
	_dismissed = val
	visible = not val
	if visible:
		refresh()
		GTTheme.pop_in(self, 0.22)


func is_dismissed() -> bool:
	return _dismissed


func _build_ui() -> void:
	var vb := VBoxContainer.new()
	vb.add_theme_constant_override("separation", 6)
	add_child(vb)

	# Header Row
	var hdr := HBoxContainer.new()
	hdr.add_theme_constant_override("separation", 5)
	vb.add_child(hdr)

	_title_lbl = Label.new()
	_title_lbl.text = "新手引导"
	_title_lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_title_lbl.add_theme_font_size_override("font_size", 14)
	_title_lbl.add_theme_color_override("font_color", GTTheme.TEXT_AMBER)
	hdr.add_child(_title_lbl)

	_step_pill = Label.new()
	_step_pill.text = "1 / 6"
	_step_pill.add_theme_font_size_override("font_size", 12)
	_step_pill.add_theme_color_override("font_color", GTTheme.ACCENT_STEEL)
	hdr.add_child(_step_pill)

	_hide_btn = Button.new()
	_hide_btn.text = "隐藏"
	_hide_btn.add_theme_font_size_override("font_size", 12)
	GTTheme.apply_button_variant(_hide_btn, "ghost")
	_hide_btn.pressed.connect(func():
		GTSfx.play_sfx("click")
		_dismissed = true
		visible = false
		dismiss_requested.emit()
	)
	hdr.add_child(_hide_btn)

	_prog_bar = ProgressBar.new()
	_prog_bar.max_value = 6.0
	_prog_bar.value = 0.0
	_prog_bar.show_percentage = false
	_prog_bar.custom_minimum_size = Vector2(0, 7)
	vb.add_child(_prog_bar)

	# Step body inside soft recessed cushion
	var body_box := PanelContainer.new()
	body_box.add_theme_stylebox_override("panel", GTTheme.recessed_box(8, 7, GTTheme.BORDER_SUBTLE))
	vb.add_child(body_box)

	var bvb := VBoxContainer.new()
	bvb.add_theme_constant_override("separation", 4)
	body_box.add_child(bvb)

	_step_title_lbl = Label.new()
	_step_title_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_step_title_lbl.add_theme_font_size_override("font_size", 14)
	_step_title_lbl.add_theme_color_override("font_color", GTTheme.TEXT_PRIMARY)
	bvb.add_child(_step_title_lbl)

	_step_desc_lbl = Label.new()
	_step_desc_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_step_desc_lbl.add_theme_font_size_override("font_size", 12)
	_step_desc_lbl.add_theme_color_override("font_color", GTTheme.TEXT_SECONDARY)
	bvb.add_child(_step_desc_lbl)

	_actions_box = HFlowContainer.new()
	_actions_box.add_theme_constant_override("h_separation", 5)
	_actions_box.add_theme_constant_override("v_separation", 4)
	vb.add_child(_actions_box)

	_dots_lbl = Label.new()
	_dots_lbl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_dots_lbl.add_theme_font_size_override("font_size", 10)
	_dots_lbl.add_theme_color_override("font_color", GTTheme.TEXT_MUTED)
	vb.add_child(_dots_lbl)


func _count_deposits() -> int:
	var n := 0
	for nd in GTSim.nodes.values():
		if str(nd.get("kind", "")) == "deposit":
			n += 1
	return n


func _step_states() -> Array:
	var has_furnace := GTSim.count_placed_building("stone_furnace") >= 1
	var has_dep := _count_deposits() >= 1
	var has_wires := GTSim.wires.size() >= 2
	var has_steam := GTSim.unlocked_techs.has("steam")
	var bronze_claimed := GTSim.claimed_quests.has("q0_bronze")
	var bronze_ok := (GTSim.qty("bronze_ingot") >= 8) or has_steam or bronze_claimed
	var has_pump := GTSim.count_placed_building("water_pump") >= 1
	var has_boiler := GTSim.count_placed_building("coal_boiler") >= 1

	var s1 := has_furnace and has_dep
	var s2 := s1 and has_wires
	var s3 := bronze_ok
	var s4 := bronze_claimed
	var s5 := has_steam
	var s6 := has_steam and has_pump and has_boiler
	return [s1, s2, s3, s4, s5, s6]


func apply_language() -> void:
	refresh()


func refresh() -> void:
	if _title_lbl == null:
		return
	var is_ja := (GTData.lang == "ja")
	_title_lbl.text = "初心者ガイド（青銅→蒸気）" if is_ja else "新手引导（青铜 → 蒸汽）"
	_hide_btn.text = "隠す" if is_ja else "隐藏"

	var states := _step_states()
	var done_cnt := 0
	var active_idx := -1
	for i in range(states.size()):
		if bool(states[i]):
			done_cnt += 1
		elif active_idx == -1:
			active_idx = i

	if _last_done_count >= 0 and done_cnt > _last_done_count and visible:
		GTTheme.bounce_click(self)
	_last_done_count = done_cnt

	_prog_bar.value = float(done_cnt)
	_step_pill.text = ("%d / 6 達成" if is_ja else "%d / 6 完成") % done_cnt

	# Step progress dots
	var dots := ""
	for i in range(6):
		if bool(states[i]):
			dots += "● "
		elif i == active_idx:
			dots += "◉ "
		else:
			dots += "○ "
	_dots_lbl.text = dots.strip_edges()

	for c in _actions_box.get_children():
		c.queue_free()

	if active_idx == -1:
		_step_title_lbl.text = "🎉 蒸気時代へ到達しました！" if is_ja else "入门完成 · 已迈入蒸汽时代！"
		_step_title_lbl.add_theme_color_override("font_color", GTTheme.ACCENT_OK)
		_step_desc_lbl.text = "基礎製錬→青銅インゴット→蒸気ボイラーの構築を完了しました。クエスト帳 (Q) と技術ツリー (T) に沿って LV 電気時代を目指しましょう！" if is_ja else "你已掌握采矿、炼青铜、领任务、解科技与建锅炉的完整闭环！接下来按任务书 (Q) 与科技树 (T) 迈向 LV 电气时代吧。"
		_add_action_btn("クエスト帳 (Q)" if is_ja else "打开任务书 (Q)", "primary", func(): open_quest_requested.emit())
		_add_action_btn("ガイドを閉じる" if is_ja else "完成并收起", "success", func():
			_dismissed = true
			visible = false
			dismiss_requested.emit()
		)
		return

	_step_title_lbl.add_theme_color_override("font_color", GTTheme.TEXT_PRIMARY)

	if active_idx == 0:
		_step_title_lbl.text = "手順 1：石の製錬炉と鉱脈を配置" if is_ja else "第 1 步：放置基础熔炉与矿脉"
		_step_desc_lbl.text = "下のボタンまたは F1/F4 から「石の製錬炉」と鉱脈（銅・錫・石炭）を空白キャンバスへ左クリック配置しましょう。" if is_ja else "点击下方快捷按钮（或底部 F1 矿脉 / F4 蒸汽），在画布上左键放置 1 台基础熔炉与至少 1 处矿脉。"
		_add_action_btn("石の製錬炉を選択" if is_ja else "选基础熔炉", "primary", func(): arm_building_requested.emit("stone_furnace"))
		_add_action_btn("銅鉱脈" if is_ja else "选铜矿脉", "steel", func(): arm_deposit_requested.emit("copper_ore"))
		_add_action_btn("錫鉱脈" if is_ja else "选锡矿脉", "steel", func(): arm_deposit_requested.emit("tin_ore"))
	elif active_idx == 1:
		_step_title_lbl.text = "手順 2：ドラッグ配線で資材と倉庫を接続" if is_ja else "第 2 步：拖拽连线接通原料与仓库"
		_step_desc_lbl.text = "ノード右側の出力丸口から左ドラッグし、下流の左側入力丸口へ繋ぎます（計 2 本以上配線）。倉庫搬入口も置くと自動保管されます。" if is_ja else "按住节点右侧圆口拖到下游左侧圆口松手完成连线（连满 2 条）。把成品连入「中央仓库输入口」可自动入库。"
		_add_action_btn("中央倉庫搬入口" if is_ja else "选仓库入库口", "primary", func(): arm_building_requested.emit("hub"))
		_add_action_btn("石炭鉱脈" if is_ja else "选煤矿脉", "steel", func(): arm_deposit_requested.emit("coal"))
	elif active_idx == 2:
		var have_b := GTSim.qty("bronze_ingot")
		_step_title_lbl.text = ("手順 3：最初の目標・青銅インゴット (%d/8)" if is_ja else "第 3 步：首要目标 · 炼制青铜锭 (%d/8)") % mini(have_b, 8)
		_step_desc_lbl.text = "石の製錬炉をクリックし、右パネルでレシピを「原始製錬 · 青銅インゴット」（銅3+錫1+石炭1）へ切替えて 8 個生産しましょう！" if is_ja else "点击基础熔炉，在右侧把配方切为【土法熔炼青铜锭】（3 铜锭 + 1 锡锭 + 煤炭），炼出 8 块青铜锭（可点「手动投料 ×4」加速）。"
		_add_action_btn("青銅レシピ確認 (JEI)" if is_ja else "查青铜配方 (JEI)", "primary", func(): open_jei_requested.emit("bronze_ingot"))
	elif active_idx == 3:
		_step_title_lbl.text = "手順 4：クエスト帳で青銅報酬を受取" if is_ja else "第 4 步：领取青铜启蒙任务奖励"
		_step_desc_lbl.text = "青銅インゴット達成！クエスト帳 (Q) を開いて段階 2 報酬を受け取ると、青銅プレート・青銅パイプが一気に揃います。" if is_ja else "青铜锭已达成！打开任务书 (Q) 领取「首批青铜锭」奖励，立刻获得青铜板与青铜管启动物资。"
		_add_action_btn("クエスト帳を開く (Q)" if is_ja else "打开任务书 (Q)", "success", func(): open_quest_requested.emit())
	elif active_idx == 4:
		_step_title_lbl.text = "手順 5：技術ツリーで蒸気時代を解放" if is_ja else "第 5 步：解锁蒸汽时代科技"
		_step_desc_lbl.text = "青銅インゴット×8＋鉄インゴット×8 を消費して【蒸気動力と青銅機械】を解放しましょう！" if is_ja else "消耗 8 青铜锭 + 8 铁锭，研究解锁【蒸汽动力与青铜机器】科技，开启蒸汽工业！"
		if GTSim.can_research("steam"):
			_add_action_btn("蒸気技術を今すぐ解放" if is_ja else "一键解锁蒸汽科技", "success", func(): GTSim.research_tech("steam"))
		else:
			_add_action_btn("技術ツリーを開く (T)" if is_ja else "打开科技树 (T)", "primary", func(): open_tech_requested.emit("steam"))
	else:
		_step_title_lbl.text = "手順 6：揚水ポンプ＆青銅ボイラー建設" if is_ja else "第 6 步：建造取水泵与青铜燃煤锅炉"
		_step_desc_lbl.text = "揚水ポンプ（水）と石炭鉱脈を青銅燃煤ボイラーへ繋ぐと蒸気が発生し、蒸気鍛造ハンマーや蒸気機械が稼働します！" if is_ja else "部署「河岸取水泵」与「青铜燃煤锅炉」，把水（蓝管）与煤炭（橙线）连入锅炉即可源源不断产出蒸汽！"
		_add_action_btn("揚水ポンプ" if is_ja else "选取水泵", "steel", func(): arm_building_requested.emit("water_pump"))
		_add_action_btn("青銅ボイラー" if is_ja else "选燃煤锅炉", "primary", func(): arm_building_requested.emit("coal_boiler"))


func _add_action_btn(txt: String, variant: String, cb: Callable) -> void:
	var b := Button.new()
	b.text = txt
	b.add_theme_font_size_override("font_size", 12)
	GTTheme.apply_button_variant(b, variant)
	b.pressed.connect(func():
		GTSfx.play_sfx("click")
		GTTheme.bounce_click(b)
		cb.call()
	)
	_actions_box.add_child(b)
