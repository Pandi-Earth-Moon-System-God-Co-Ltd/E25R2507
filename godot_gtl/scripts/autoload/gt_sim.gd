extends Node
## GTSim: Earth ReGen-inspired Schematic Node-Graph Factory Simulator for GregTech (ULV -> LV).
## Every machine, resource deposit, boiler, turbine, and warehouse port is a node with typed sockets
## (item, fluid, steam, eu). Nothing transfers unless physically wired (or manually fed in GT GUI).

signal state_changed
signal graph_changed
signal toast_message(text: String)
signal node_selected(node_id: String)
signal node_crafted(node_id: String, outputs: Dictionary)
signal node_spawned(node_id: String)
signal node_deleted(pos: Vector2, height: float)
signal wire_connected(from_node: String, from_port: String, to_node: String, to_port: String, channel: String)
signal layout_animated(prev_positions: Dictionary)

const SAVE_PATH := "user://gtl_nodes_save.json"
const TICK_DT := 0.2 # 5 Hz deterministic simulation
var active_slot: int = 1

var nodes: Dictionary = {}        # node_id -> NodeDict
var wires: Array = []             # Array[WireDict]
var stock: Dictionary = {}        # item_id -> int (Global Warehouse)
var rates: Dictionary = {}        # item_id -> float (net/sec)
var unlocked_techs: Array = []    # Array[String]
var claimed_quests: Array = []    # Array[String] (GTL10 FTB Quest rewards claimed)

var next_node_seq: int = 1
var next_wire_seq: int = 1

var sim_seconds: float = 0.0
var paused: bool = false
var selected_node_id: String = ""

# Live network telemetry (aggregated across all 31 voltage tiers: ULV .. MAX+16)
var steam_gen_s: float = 0.0
var steam_use_s: float = 0.0
var lv_eu_gen_s: float = 0.0
var lv_eu_use_s: float = 0.0
var peak_tier: int = 0
var history_eu_gen: Array = []
var history_eu_use: Array = []
var history_steam_gen: Array = []
var history_steam_use: Array = []

# GTL10 Advanced Networks: Wireless EU, Wireless Honkai Dual-Energy, CWU/t Computation, Cleanroom & Maintenance
var wireless_eu_pool: float = 0.0
var wireless_honkai_pool: float = 0.0
var cwu_gen: int = 0
var cwu_use: int = 0
var cleanroom_level: int = 0 # 0=常规, 1=超净室, 2=无菌/律法超净室
var auto_maint_global: bool = false
var active_research_id: String = ""
var active_research_rp: float = 0.0
var research_paid: Dictionary = {}     # tech_id -> true (materials already paid)
var research_progress: Dictionary = {} # tech_id -> float (accumulated RP)

const PARALLEL_MULTS: Array = [1, 4, 16, 64, 256, 1024]
const PARALLEL_NAMES: Array = [
	"无并行仓 (1×)",
	"IV 并行控制仓 (4×)",
	"LuV 并行控制仓 (16×)",
	"ZPM 并行控制仓 (64×)",
	"UV 并行控制仓 (256×)",
	"超级并行控制仓 (1024×)",
]
const PARALLEL_COSTS: Array = [
	{},
	{"iv_parallel_hatch": 1},
	{"iv_parallel_hatch": 1, "luv_circuit": 2},
	{"iv_parallel_hatch": 2, "zpm_circuit": 2},
	{"iv_parallel_hatch": 4, "uv_circuit": 2},
	{"suprachronal_data_module": 2, "max_circuit": 2},
]
const DATA_HATCH_NAMES: Array = [
	"未插研究数据 (仅限 ≤IV)",
	"Lv1 研究数据棒 (LuV 装配线)",
	"Lv2 高级数据球 (ZPM–UIV 装配线)",
	"Lv3 超时空数据模块 (UXV–MAX+16)",
	"Lv4 创造数据靶仓 (全研究解锁)",
]
const DATA_HATCH_ITEMS: Array = [
	"",
	"research_data_stick",
	"research_data_orb",
	"suprachronal_data_module",
	"creative_data_hatch",
]

var _tick_accum: float = 0.0
var _rate_accum: float = 0.0
var _autosave_accum: float = 0.0
var _port_rr: Dictionary = {}
var _prev_stock: Dictionary = {}


func _ready() -> void:
	paused = true
	if FileAccess.file_exists(SAVE_PATH):
		if not load_game():
			new_game()
	else:
		new_game()


func has_any_save() -> bool:
	for s_idx: int in [1, 2, 3]:
		if FileAccess.file_exists(slot_path(s_idx)):
			return true
	return false


func find_latest_save_slot() -> int:
	if FileAccess.file_exists(slot_path(active_slot)):
		return active_slot
	for s_idx: int in [1, 2, 3]:
		if FileAccess.file_exists(slot_path(s_idx)):
			return s_idx
	return 1


func _process(delta: float) -> void:
	if paused:
		return
	_tick_accum += minf(delta, 0.5)
	while _tick_accum >= TICK_DT:
		_tick_accum -= TICK_DT
		_step(TICK_DT)
	_autosave_accum += delta
	if _autosave_accum >= 30.0:
		_autosave_accum = 0.0
		save_game(true)


func new_game() -> void:
	nodes.clear()
	wires.clear()
	history_eu_gen.clear()
	history_eu_use.clear()
	history_steam_gen.clear()
	history_steam_use.clear()
	stock.clear()
	rates.clear()
	unlocked_techs.clear()
	claimed_quests.clear()
	next_node_seq = 1
	next_wire_seq = 1
	sim_seconds = 0.0
	selected_node_id = ""
	wireless_eu_pool = 0.0
	wireless_honkai_pool = 0.0
	cwu_gen = 0
	cwu_use = 0
	cleanroom_level = 0
	auto_maint_global = false
	active_research_id = ""
	active_research_rp = 0.0
	research_paid = {}
	research_progress = {}

	# Starter warehouse stock (primitive stone/smelting era — earn Bronze first, then unlock Steam!)
	var starter := {
		"wood": 48,
		"coal": 48,
		"iron_ingot": 24,
		"copper_ingot": 12,
		"tin_ingot": 4,
		"iron_plate": 16,
		"firebrick": 12,
	}
	for k in starter.keys():
		stock[k] = starter[k]

	selected_node_id = ""
	_prev_stock = stock.duplicate()
	graph_changed.emit()
	state_changed.emit()
	node_selected.emit("")
	toast_message.emit("空白画布已就绪，从底部建造栏 (F1–F7) 开始自由规划产线")


func _create_node_free(kind: String, ref_id: String, pos: Vector2) -> Dictionary:
	var nid := "n_%d" % next_node_seq
	next_node_seq += 1
	var default_rec := ""
	if kind == "building" and GTData.buildings_by_id.has(ref_id):
		default_rec = str(GTData.buildings_by_id[ref_id].get("defaultRecipe", ""))
	var nd := {
		"id": nid,
		"kind": kind,         # "deposit" | "building" | "hub_out"
		"ref_id": ref_id,     # deposit_id OR building_id OR item_id (for hub_out)
		"pos": pos,
		"recipe_id": default_rec,
		"progress": 0.0,
		"active": false,
		"status": "待机",
		"in_buf": {},
		"out_buf": {},
		"steam_buf": 0,
		"eu_buf": 0.0,
		"ebf_slots": ["", "", "", "", "", "", "", "", ""],
	}
	nodes[nid] = nd
	return nd


func qty(id: String) -> int:
	return int(stock.get(id, 0))


func add_stock(id: String, delta: int) -> void:
	var next: int = maxi(0, qty(id) + delta)
	if next == 0:
		stock.erase(id)
	else:
		stock[id] = next


func has_cost(cost: Dictionary) -> bool:
	for k in cost.keys():
		if qty(str(k)) < int(cost[k]):
			return false
	return true


func pay_cost(cost: Dictionary) -> void:
	for k in cost.keys():
		add_stock(str(k), -int(cost[k]))


func is_tech_unlocked(gate: String) -> bool:
	return gate == "" or unlocked_techs.has(gate)


func get_tech_cwu_cost(tech_id: String) -> float:
	if not GTData.techs_by_id.has(tech_id):
		return 0.0
	return float(GTData.techs_by_id[tech_id].get("cwu_cost", 0.0))


func is_tech_prereqs_met(tech_id: String) -> bool:
	if not GTData.techs_by_id.has(tech_id):
		return false
	var t: Dictionary = GTData.techs_by_id[tech_id]
	for req in t.get("requires", []):
		if not unlocked_techs.has(req):
			return false
	return true


func get_tech_rp_progress(tech_id: String) -> float:
	if unlocked_techs.has(tech_id):
		return 1.0
	var need: float = get_tech_cwu_cost(tech_id)
	if need <= 0.0:
		return 0.0
	var cur: float = active_research_rp if active_research_id == tech_id else float(research_progress.get(tech_id, 0.0))
	return clampf(cur / need, 0.0, 1.0)


func get_tech_eta_seconds(tech_id: String) -> float:
	var need: float = get_tech_cwu_cost(tech_id)
	if need <= 0.0 or unlocked_techs.has(tech_id):
		return 0.0
	if cwu_gen <= 0:
		return -1.0
	var cur: float = active_research_rp if active_research_id == tech_id else float(research_progress.get(tech_id, 0.0))
	return maxf(0.0, (need - cur) / float(cwu_gen))


func can_research(tech_id: String) -> bool:
	if unlocked_techs.has(tech_id) or not GTData.techs_by_id.has(tech_id):
		return false
	if not is_tech_prereqs_met(tech_id):
		return false
	if research_paid.has(tech_id):
		return true
	var t: Dictionary = GTData.techs_by_id[tech_id]
	return has_cost(t.get("cost", {}))


func pause_active_research() -> void:
	if active_research_id == "":
		return
	research_progress[active_research_id] = active_research_rp
	active_research_id = ""
	active_research_rp = 0.0
	GTSfx.play_sfx("click")
	state_changed.emit()


func research_tech(tech_id: String) -> bool:
	if not can_research(tech_id):
		toast_message.emit("前置科技或研究材料不足")
		return false
	var t: Dictionary = GTData.techs_by_id[tech_id]
	var need_rp: float = get_tech_cwu_cost(tech_id)
	if not research_paid.has(tech_id):
		pay_cost(t.get("cost", {}))
		if need_rp > 0.0:
			research_paid[tech_id] = true

	if need_rp <= 0.0:
		unlocked_techs.append(tech_id)
		GTSfx.play_sfx("research")
		toast_message.emit("科技研究完成：" + str(t["name"]))
		state_changed.emit()
		return true

	# Start / switch to CWU-powered real-time research!
	if active_research_id != "" and active_research_id != tech_id:
		research_progress[active_research_id] = active_research_rp
	active_research_id = tech_id
	active_research_rp = float(research_progress.get(tech_id, 0.0))
	GTSfx.play_sfx("click")
	if cwu_gen > 0:
		var eta: int = maxi(1, int(ceil((need_rp - active_research_rp) / float(cwu_gen))))
		toast_message.emit("开始算力研究：%s（需 %d RP · 当前 %d CWU/s · 约 %ds）" % [str(t["name"]), int(need_rp), cwu_gen, eta])
	else:
		toast_message.emit("已加入研究队列：%s — 当前算力 0 CWU/s，请先建造「MV 算力研究站」提供算力！" % str(t["name"]))
	state_changed.emit()
	return true


func current_era() -> String:
	var era := "青铜启蒙 · 原始冶炼"
	for t in GTData.techs:
		if unlocked_techs.has(t["id"]):
			era = str(t.get("era", era))
	return era


func count_placed_building(building_id: String) -> int:
	var n := 0
	for nd in nodes.values():
		if str(nd["kind"]) == "building" and str(nd["ref_id"]) == building_id:
			n += 1
	return n


func is_quest_completed(q: Dictionary) -> bool:
	var targets: Array = q.get("targets", [])
	if targets.is_empty():
		return false
	for tg in targets:
		var t_kind: String = str(tg.get("kind", "item"))
		var t_id: String = str(tg.get("id", ""))
		var need: int = int(tg.get("count", 1))
		if t_kind == "building":
			if count_placed_building(t_id) < need:
				return false
		else:
			if qty(t_id) < need:
				return false
	return true


func can_claim_quest(quest_id: String) -> bool:
	if claimed_quests.has(quest_id) or not GTData.quests_by_id.has(quest_id):
		return false
	return is_quest_completed(GTData.quests_by_id[quest_id])


func claim_quest_reward(quest_id: String) -> bool:
	if not can_claim_quest(quest_id):
		return false
	var q: Dictionary = GTData.quests_by_id[quest_id]
	var rew: Dictionary = q.get("reward", {})
	for k in rew.keys():
		add_stock(str(k), int(rew[k]))
	claimed_quests.append(quest_id)
	GTSfx.play_sfx("quest")
	toast_message.emit("任务完成并领取奖励：%s（%s）" % [str(q["title"]), GTData.format_qty(rew)])
	state_changed.emit()
	return true


func count_claimable_quests() -> int:
	var n := 0
	for qid in GTData.quests_by_id.keys():
		if can_claim_quest(str(qid)):
			n += 1
	return n


func claim_all_quest_rewards(chapter_id: String = "") -> int:
	var claimed_now := 0
	for ch in GTData.chapters:
		if chapter_id != "" and str(ch.get("id", "")) != chapter_id:
			continue
		for q in ch.get("quests", []):
			var qid: String = str(q["id"])
			if can_claim_quest(qid):
				var rew: Dictionary = q.get("reward", {})
				for k in rew.keys():
					add_stock(str(k), int(rew[k]))
				claimed_quests.append(qid)
				claimed_now += 1
	if claimed_now > 0:
		GTSfx.play_sfx("quest")
		toast_message.emit("已一键领取 %d 项任务奖励！" % claimed_now)
		state_changed.emit()
	return claimed_now


func spawn_building_node(building_id: String, pos: Vector2) -> String:
	if not GTData.buildings_by_id.has(building_id):
		toast_message.emit("未知设备：" + building_id)
		return ""
	var b: Dictionary = GTData.buildings_by_id[building_id]
	var gate: String = str(b.get("gate", ""))
	if not is_tech_unlocked(gate):
		var tname: String = str(GTData.techs_by_id.get(gate, {}).get("name", gate))
		toast_message.emit("需先研究科技：" + tname)
		return ""
	var cost: Dictionary = b.get("cost", {})
	if not has_cost(cost):
		toast_message.emit("建造材料不足：" + GTData.format_qty(cost))
		return ""
	pay_cost(cost)
	var nd := _create_node_free("building", building_id, pos)
	selected_node_id = nd["id"]
	GTSfx.play_sfx("place")
	graph_changed.emit()
	state_changed.emit()
	node_spawned.emit(nd["id"])
	node_selected.emit(selected_node_id)
	toast_message.emit("已放置节点：" + str(b["name"]))
	return nd["id"]


func spawn_deposit_node(deposit_id: String, pos: Vector2) -> String:
	if not GTData.deposits_by_id.has(deposit_id):
		return ""
	var cost := {"iron_ingot": 4, "wood": 4}
	if not has_cost(cost):
		toast_message.emit("部署采掘源需要：铁锭 ×4 + 原木 ×4")
		return ""
	pay_cost(cost)
	var nd := _create_node_free("deposit", deposit_id, pos)
	selected_node_id = nd["id"]
	GTSfx.play_sfx("place")
	graph_changed.emit()
	state_changed.emit()
	node_spawned.emit(nd["id"])
	node_selected.emit(selected_node_id)
	toast_message.emit("已部署采掘节点：" + str(GTData.deposits_by_id[deposit_id]["name"]))
	return nd["id"]


func spawn_hub_out_node(item_id: String, pos: Vector2) -> String:
	var cost := {"iron_ingot": 2, "wood": 2}
	if not has_cost(cost):
		toast_message.emit("放置仓库物品出库口需要：铁锭 ×2 + 原木 ×2")
		return ""
	pay_cost(cost)
	var nd := _create_node_free("hub_out", item_id, pos)
	selected_node_id = nd["id"]
	GTSfx.play_sfx("place")
	graph_changed.emit()
	state_changed.emit()
	node_spawned.emit(nd["id"])
	node_selected.emit(selected_node_id)
	toast_message.emit("已放置物品出库口：" + GTData.item_name(item_id))
	return nd["id"]


func spawn_hub_out_fluid_node(fluid_id: String, pos: Vector2) -> String:
	var cost := {"iron_ingot": 2, "wood": 2}
	if not has_cost(cost):
		toast_message.emit("放置仓库流体出库口需要：铁锭 ×2 + 原木 ×2")
		return ""
	pay_cost(cost)
	var nd := _create_node_free("hub_out_fluid", fluid_id, pos)
	selected_node_id = nd["id"]
	GTSfx.play_sfx("place")
	graph_changed.emit()
	state_changed.emit()
	node_spawned.emit(nd["id"])
	node_selected.emit(selected_node_id)
	toast_message.emit("已放置流体出库口：" + GTData.item_name(fluid_id))
	return nd["id"]


func spawn_hub_in_node(mode: String, pos: Vector2) -> String:
	var cost := {"iron_ingot": 3, "wood": 3}
	if not has_cost(cost):
		toast_message.emit("放置仓库专用入库口需要：铁锭 ×3 + 原木 ×3")
		return ""
	pay_cost(cost)
	var clean_mode: String = "fluid" if mode == "fluid" else "item"
	var nd := _create_node_free("hub_in", clean_mode, pos)
	selected_node_id = nd["id"]
	GTSfx.play_sfx("place")
	graph_changed.emit()
	state_changed.emit()
	node_spawned.emit(nd["id"])
	node_selected.emit(selected_node_id)
	toast_message.emit("已放置" + ("流体专用入库口 (×3)" if clean_mode == "fluid" else "物品专用入库口 (×3)"))
	return nd["id"]


func spawn_circuit_ctrl_node(circuit_num: int, pos: Vector2) -> String:
	var cost := {"iron_ingot": 2, "copper_ingot": 2}
	if not has_cost(cost):
		toast_message.emit("放置编程电路控制器需要：铁锭 ×2 + 铜锭 ×2")
		return ""
	pay_cost(cost)
	var num: int = clampi(circuit_num, 1, 32)
	var nd := _create_node_free("circuit_ctrl", str(num), pos)
	selected_node_id = nd["id"]
	GTSfx.play_sfx("place")
	graph_changed.emit()
	state_changed.emit()
	node_spawned.emit(nd["id"])
	node_selected.emit(selected_node_id)
	toast_message.emit("已放置编程电路控制器 (#%d) — 可直接在节点贴纸或右侧面板切换 1~32 号并用线连接机器" % num)
	return nd["id"]


func spawn_splitter_node(mode: String, pos: Vector2) -> String:
	var cost := {"iron_ingot": 3, "wood": 2}
	if not has_cost(cost):
		toast_message.emit("放置分流器需要：铁锭 ×3 + 原木 ×2")
		return ""
	pay_cost(cost)
	var clean_mode: String = "fluid" if mode == "fluid" else "item"
	var nd := _create_node_free("splitter", clean_mode, pos)
	selected_node_id = nd["id"]
	GTSfx.play_sfx("place")
	graph_changed.emit()
	state_changed.emit()
	node_spawned.emit(nd["id"])
	node_selected.emit(selected_node_id)
	toast_message.emit("已放置" + ("流体分流器 (1→3 均分)" if clean_mode == "fluid" else "物品分流器 (1→3 均分)"))
	return nd["id"]


func spawn_merger_node(mode: String, pos: Vector2) -> String:
	var cost := {"iron_ingot": 3, "wood": 2}
	if not has_cost(cost):
		toast_message.emit("放置合并器需要：铁锭 ×3 + 原木 ×2")
		return ""
	pay_cost(cost)
	var clean_mode: String = "fluid" if mode == "fluid" else "item"
	var nd := _create_node_free("merger", clean_mode, pos)
	selected_node_id = nd["id"]
	GTSfx.play_sfx("place")
	graph_changed.emit()
	state_changed.emit()
	node_spawned.emit(nd["id"])
	node_selected.emit(selected_node_id)
	toast_message.emit("已放置" + ("流体合并器 (3→1 汇合)" if clean_mode == "fluid" else "物品合并器 (3→1 汇合)"))
	return nd["id"]


func set_circuit_num(node_id: String, num: int) -> void:
	if not nodes.has(node_id):
		return
	var nd: Dictionary = nodes[node_id]
	if str(nd["kind"]) != "circuit_ctrl":
		return
	var clamped: int = clampi(num, 1, 32)
	nd["ref_id"] = str(clamped)
	GTSfx.play_sfx("click")
	graph_changed.emit()
	state_changed.emit()


func cycle_circuit_num(node_id: String, delta: int) -> void:
	if not nodes.has(node_id):
		return
	var nd: Dictionary = nodes[node_id]
	if str(nd["kind"]) != "circuit_ctrl":
		return
	var cur: int = clampi(int(str(nd.get("ref_id", "1"))), 1, 32)
	var nxt: int = ((cur - 1 + delta) % 32 + 32) % 32 + 1
	set_circuit_num(node_id, nxt)


func get_connected_circuit(node_id: String) -> int:
	for w in wires:
		if str(w.get("to_node", "")) == node_id and str(w.get("channel", "")) == "circuit":
			var src_id: String = str(w.get("from_node", ""))
			if nodes.has(src_id) and str(nodes[src_id].get("kind", "")) == "circuit_ctrl":
				return clampi(int(str(nodes[src_id].get("ref_id", "1"))), 1, 32)
	return 0


func delete_node(node_id: String) -> bool:
	if not nodes.has(node_id):
		return false
	var nd: Dictionary = nodes[node_id]
	var del_pos: Vector2 = nd["pos"]
	var del_ports := get_node_ports(nd)
	var del_rows: int = maxi(1, maxi(del_ports["inputs"].size(), del_ports["outputs"].size()))
	var del_h: float = 36.0 + float(del_rows) * 26.0 + 34.0
	var kind: String = str(nd["kind"])
	var ref_id: String = str(nd["ref_id"])
	if kind == "building" and GTData.buildings_by_id.has(ref_id):
		var b: Dictionary = GTData.buildings_by_id[ref_id]
		for k in b.get("cost", {}).keys():
			add_stock(str(k), int(b["cost"][k]))
	elif kind == "deposit":
		add_stock("iron_ingot", 4)
		add_stock("wood", 4)
	elif kind == "hub_out" or kind == "hub_out_fluid":
		add_stock("iron_ingot", 2)
		add_stock("wood", 2)
	elif kind == "hub_in":
		add_stock("iron_ingot", 3)
		add_stock("wood", 3)
	elif kind == "circuit_ctrl":
		add_stock("iron_ingot", 2)
		add_stock("copper_ingot", 2)
	elif kind == "splitter" or kind == "merger":
		add_stock("iron_ingot", 3)
		add_stock("wood", 2)

	for k in nd.get("in_buf", {}).keys():
		add_stock(str(k), int(nd["in_buf"][k]))
	for k in nd.get("out_buf", {}).keys():
		add_stock(str(k), int(nd["out_buf"][k]))
	for part in nd.get("ebf_slots", []):
		if str(part) != "":
			add_stock(str(part), 1)

	# Remove connected wires
	var kept: Array = []
	for w in wires:
		if w["from_node"] != node_id and w["to_node"] != node_id:
			kept.append(w)
	wires = kept
	nodes.erase(node_id)
	if selected_node_id == node_id:
		selected_node_id = ""
	graph_changed.emit()
	state_changed.emit()
	node_deleted.emit(del_pos, del_h)
	node_selected.emit(selected_node_id)
	GTSfx.play_sfx("dismantle")
	toast_message.emit("已拆除节点并全额返还材料与缓存")
	return true


func get_node_ports(nd: Dictionary) -> Dictionary:
	## Returns {"inputs": Array[PortDict], "outputs": Array[PortDict]}
	## PortDict: {"id": String, "label": String, "channel": "item"|"fluid"|"steam"|"eu", "resource": String}
	var ins: Array = []
	var outs: Array = []
	var kind: String = str(nd["kind"])
	var ref_id: String = str(nd["ref_id"])

	if kind == "deposit":
		var ch := "fluid" if GTData.is_fluid(ref_id) else "item"
		outs.append({"id": "out_item", "label": GTData.item_name(ref_id), "channel": ch, "resource": ref_id})
		return {"inputs": ins, "outputs": outs}

	if kind == "hub_out" or kind == "hub_out_fluid":
		var ch := "fluid" if (kind == "hub_out_fluid" or GTData.is_fluid(ref_id)) else "item"
		outs.append({"id": "out_hub", "label": GTData.item_name(ref_id), "channel": ch, "resource": ref_id})
		return {"inputs": ins, "outputs": outs}

	if kind == "hub_in":
		if ref_id == "fluid":
			ins.append({"id": "in_fluid_1", "label": "流体入库口 #1", "channel": "fluid", "resource": ""})
			ins.append({"id": "in_fluid_2", "label": "流体入库口 #2", "channel": "fluid", "resource": ""})
			ins.append({"id": "in_fluid_3", "label": "流体入库口 #3", "channel": "fluid", "resource": ""})
		else:
			ins.append({"id": "in_item_1", "label": "物品入库口 #1", "channel": "item", "resource": ""})
			ins.append({"id": "in_item_2", "label": "物品入库口 #2", "channel": "item", "resource": ""})
			ins.append({"id": "in_item_3", "label": "物品入库口 #3", "channel": "item", "resource": ""})
		return {"inputs": ins, "outputs": outs}

	if kind == "circuit_ctrl":
		var cnum: int = clampi(int(ref_id), 1, 32)
		outs.append({"id": "out_circuit", "label": "编程电路 #%d" % cnum, "channel": "circuit", "resource": ""})
		return {"inputs": ins, "outputs": outs}

	if kind == "splitter":
		var ch_s: String = "fluid" if ref_id == "fluid" else "item"
		var unit_s: String = "流体" if ch_s == "fluid" else "物品"
		ins.append({"id": "in_1", "label": unit_s + "总输入", "channel": ch_s, "resource": ""})
		outs.append({"id": "out_1", "label": unit_s + "分流 #1", "channel": ch_s, "resource": ""})
		outs.append({"id": "out_2", "label": unit_s + "分流 #2", "channel": ch_s, "resource": ""})
		outs.append({"id": "out_3", "label": unit_s + "分流 #3", "channel": ch_s, "resource": ""})
		return {"inputs": ins, "outputs": outs}

	if kind == "merger":
		var ch_m: String = "fluid" if ref_id == "fluid" else "item"
		var unit_m: String = "流体" if ch_m == "fluid" else "物品"
		ins.append({"id": "in_1", "label": unit_m + "汇入 #1", "channel": ch_m, "resource": ""})
		ins.append({"id": "in_2", "label": unit_m + "汇入 #2", "channel": ch_m, "resource": ""})
		ins.append({"id": "in_3", "label": unit_m + "汇入 #3", "channel": ch_m, "resource": ""})
		outs.append({"id": "out_1", "label": unit_m + "总输出", "channel": ch_m, "resource": ""})
		return {"inputs": ins, "outputs": outs}

	# Building nodes
	var b: Dictionary = GTData.buildings_by_id.get(ref_id, {})
	var bkind: String = str(b.get("kind", ""))

	if bkind == "hub":
		ins.append({"id": "in_item", "label": "物品入库口 A", "channel": "item", "resource": ""})
		ins.append({"id": "in_item_2", "label": "物品入库口 B", "channel": "item", "resource": ""})
		ins.append({"id": "in_fluid", "label": "流体入库口 A", "channel": "fluid", "resource": ""})
		ins.append({"id": "in_fluid_2", "label": "流体入库口 B", "channel": "fluid", "resource": ""})
	elif bkind == "water_pump":
		outs.append({"id": "out:f_water", "label": "水 (mB)", "channel": "fluid", "resource": "f_water"})
	elif bkind == "air_collector":
		outs.append({"id": "out:f_air", "label": "空气 (mB)", "channel": "fluid", "resource": "f_air"})
	elif bkind == "boiler":
		var bs: int = int(b.get("boilerSteam", 240))
		var liq_f: String = str(b.get("liquidFuel", ""))
		if liq_f != "":
			ins.append({"id": "in:" + liq_f, "label": GTData.item_name(liq_f), "channel": "fluid", "resource": liq_f})
		elif not bool(b.get("solar", false)):
			ins.append({"id": "in:coal", "label": "煤炭", "channel": "item", "resource": "coal"})
		ins.append({"id": "in:f_water", "label": "水 (mB)", "channel": "fluid", "resource": "f_water"})
		outs.append({"id": "out_steam", "label": "蒸汽 (%d mB/s)" % bs, "channel": "steam", "resource": "f_steam"})
	elif bkind == "generator":
		var gen: Dictionary = b.get("gen", {"eu_per_tick": 32.0, "tier": 1, "fuel_steam": 64})
		var fs: int = int(gen.get("fuel_steam", 0))
		if fs > 0:
			ins.append({"id": "in_steam", "label": "蒸汽 (%d mB/s)" % fs, "channel": "steam", "resource": "f_steam"})
		var fuel: Dictionary = gen.get("fuel", {})
		for fk in fuel.keys():
			var fid: String = str(fk)
			var ch := "fluid" if GTData.is_fluid(fid) else "item"
			ins.append({"id": "in:" + fid, "label": "%s (%d/s)" % [GTData.item_name(fid), int(fuel[fk])], "channel": ch, "resource": fid})
		var gt: int = int(gen.get("tier", b.get("maxTier", 1)))
		var eut: float = float(gen.get("eu_per_tick", GTData.tier_voltage(gt)))
		outs.append({"id": "out_eu", "label": "%s 电力 (%s EU/t)" % [GTData.tier_name(gt), GTData.format_eu(eut)], "channel": "eu", "resource": "eu"})
	elif bkind == "machine":
		var rid: String = str(nd.get("recipe_id", ""))
		if GTData.recipes_by_id.has(rid):
			var r: Dictionary = GTData.recipes_by_id[rid]
			for k in r.get("input", {}).keys():
				var iid := str(k)
				var ch := "fluid" if GTData.is_fluid(iid) else "item"
				ins.append({"id": "in:" + iid, "label": "%s ×%d" % [GTData.item_name(iid), int(r["input"][k])], "channel": ch, "resource": iid})
			if int(r.get("steam", 0)) > 0:
				ins.append({"id": "in_steam", "label": "蒸汽 (%d mB)" % int(r["steam"]), "channel": "steam", "resource": "f_steam"})
			var rec_eut: float = float(r.get("eut", 0.0))
			if rec_eut > 0.0:
				var rt: int = int(r.get("tier", 1))
				ins.append({"id": "in_eu", "label": "%s 电力 (%s EU/t)" % [GTData.tier_name(rt), GTData.format_eu(rec_eut)], "channel": "eu", "resource": "eu"})
			for k in r.get("output", {}).keys():
				var oid := str(k)
				var ch := "fluid" if GTData.is_fluid(oid) else "item"
				outs.append({"id": "out:" + oid, "label": "%s ×%d" % [GTData.item_name(oid), int(r["output"][k])], "channel": ch, "resource": oid})
			for ch_item in r.get("chance", []):
				var cid := str(ch_item["id"])
				if not outs.any(func(p): return p["resource"] == cid):
					var ch := "fluid" if GTData.is_fluid(cid) else "item"
					outs.append({"id": "out:" + cid, "label": "%s (%d%%)" % [GTData.item_name(cid), int(float(ch_item.get("bp", 0)) / 100.0)], "channel": ch, "resource": cid})
		ins.append({"id": "in_circuit", "label": "编程电路信号", "channel": "circuit", "resource": ""})

	return {"inputs": ins, "outputs": outs}


func find_port(node_id: String, port_id: String, is_output: bool) -> Dictionary:
	if not nodes.has(node_id):
		return {}
	var ports := get_node_ports(nodes[node_id])
	var list: Array = ports["outputs"] if is_output else ports["inputs"]
	for p in list:
		if p["id"] == port_id:
			return p
	return {}


func can_connect_wire(from_node: String, from_port: String, to_node: String, to_port: String) -> String:
	if from_node == to_node:
		return "不能将节点连回自身"
	var pout := find_port(from_node, from_port, true)
	var pin := find_port(to_node, to_port, false)
	if pout.is_empty() or pin.is_empty():
		return "端口无效"
	if pout["channel"] != pin["channel"]:
		return "端口类型不匹配（%s ≠ %s）" % [pout["channel"], pin["channel"]]
	if pin["resource"] != "" and pout["resource"] != "" and pin["resource"] != pout["resource"]:
		return "物料不匹配（输出 %s ≠ 需要 %s）" % [GTData.item_name(pout["resource"]), GTData.item_name(pin["resource"])]
	for w in wires:
		if w["from_node"] == from_node and w["from_port"] == from_port and w["to_node"] == to_node and w["to_port"] == to_port:
			return "该连线已存在"
	return ""


func connect_wire(from_node: String, from_port: String, to_node: String, to_port: String) -> bool:
	var err := can_connect_wire(from_node, from_port, to_node, to_port)
	if err != "":
		toast_message.emit(err)
		return false
	var pout := find_port(from_node, from_port, true)
	var wid := "w_%d" % next_wire_seq
	next_wire_seq += 1
	wires.append({
		"id": wid,
		"from_node": from_node,
		"from_port": from_port,
		"to_node": to_node,
		"to_port": to_port,
		"channel": pout["channel"],
		"resource": pout["resource"],
		"last_flow": 0.0,
		"pulse_t": 0.0,
	})
	graph_changed.emit()
	state_changed.emit()
	wire_connected.emit(from_node, from_port, to_node, to_port, str(pout["channel"]))
	GTSfx.play_sfx("wire")
	return true


func disconnect_wire(wire_id: String) -> void:
	var kept: Array = []
	for w in wires:
		if w["id"] != wire_id:
			kept.append(w)
	wires = kept
	graph_changed.emit()
	state_changed.emit()


func disconnect_port_wires(node_id: String, port_id: String, is_output: bool) -> int:
	var kept: Array = []
	var removed := 0
	for w in wires:
		var match_it: bool = (w["from_node"] == node_id and w["from_port"] == port_id) if is_output else (w["to_node"] == node_id and w["to_port"] == port_id)
		if match_it:
			removed += 1
		else:
			kept.append(w)
	if removed > 0:
		wires = kept
		graph_changed.emit()
		state_changed.emit()
	return removed


func _prune_invalid_wires_for(node_id: String) -> void:
	var kept: Array = []
	for w in wires:
		if w["from_node"] == node_id or w["to_node"] == node_id:
			var pout := find_port(w["from_node"], w["from_port"], true)
			var pin := find_port(w["to_node"], w["to_port"], false)
			if pout.is_empty() or pin.is_empty():
				continue
			if pout["channel"] != pin["channel"]:
				continue
			if pin["resource"] != "" and pout["resource"] != "" and pin["resource"] != pout["resource"]:
				continue
			w["resource"] = pout["resource"]
		kept.append(w)
	wires = kept


func set_node_recipe(node_id: String, recipe_id: String) -> bool:
	if not nodes.has(node_id):
		return false
	var nd: Dictionary = nodes[node_id]
	if nd["kind"] != "building":
		return false
	var valid := GTData.get_machine_recipes(nd["ref_id"])
	var found: Dictionary = {}
	for r in valid:
		if r["id"] == recipe_id:
			found = r
			break
	if found.is_empty() or not is_tech_unlocked(str(found.get("gate", ""))):
		toast_message.emit("配方不可用或科技未解锁")
		return false
	nd["recipe_id"] = recipe_id
	nd["progress"] = 0.0
	nd["status"] = "已切换配方"
	_prune_invalid_wires_for(node_id)
	graph_changed.emit()
	state_changed.emit()
	GTSfx.play_sfx("click")
	return true


func set_hub_out_item(node_id: String, item_id: String) -> void:
	if not nodes.has(node_id):
		return
	var nd: Dictionary = nodes[node_id]
	var knd: String = str(nd["kind"])
	if (knd != "hub_out" and knd != "hub_out_fluid") or not GTData.items_by_id.has(item_id):
		return
	# Return buffered old item to global warehouse
	for k in nd.get("out_buf", {}).keys():
		add_stock(str(k), int(nd["out_buf"][k]))
	nd["out_buf"] = {}
	nd["ref_id"] = item_id
	_prune_invalid_wires_for(node_id)
	graph_changed.emit()
	state_changed.emit()


func manual_feed_node(node_id: String, batches: int = 4) -> void:
	## Convenience action inside GT GUI: load required inputs from global warehouse into machine local buffer.
	if not nodes.has(node_id):
		return
	var nd: Dictionary = nodes[node_id]
	var reqs: Dictionary = {}
	if nd["kind"] == "building":
		var b: Dictionary = GTData.buildings_by_id.get(nd["ref_id"], {})
		var bk: String = str(b.get("kind", ""))
		if bk == "boiler":
			reqs = {"coal": 1, "f_water": 200}
		elif bk == "generator":
			reqs = b.get("gen", {}).get("fuel", {})
		elif GTData.recipes_by_id.has(str(nd.get("recipe_id", ""))):
			reqs = GTData.recipes_by_id[nd["recipe_id"]].get("input", {})
	var moved := 0
	for k in reqs.keys():
		var iid := str(k)
		var want: int = int(reqs[k]) * batches
		var take: int = mini(want, qty(iid))
		if take > 0:
			add_stock(iid, -take)
			nd["in_buf"][iid] = int(nd["in_buf"].get(iid, 0)) + take
			moved += 1
	if moved > 0:
		state_changed.emit()
		toast_message.emit("已从公共仓库手动投料")
	else:
		toast_message.emit("公共仓库缺少该配方所需原料")


func manual_collect_node(node_id: String) -> void:
	if not nodes.has(node_id):
		return
	var nd: Dictionary = nodes[node_id]
	var ob: Dictionary = nd["out_buf"]
	if ob.is_empty():
		return
	for k in ob.keys():
		add_stock(str(k), int(ob[k]))
	ob.clear()
	state_changed.emit()
	toast_message.emit("已收取机器产出至公共仓库")


func is_ebf_ready(nd: Dictionary) -> bool:
	if nd["kind"] != "building":
		return true
	var b: Dictionary = GTData.buildings_by_id.get(nd["ref_id"], {})
	if not b.has("structure"):
		return true
	var expected: Array = b["structure"]
	var slots: Array = nd.get("ebf_slots", [])
	if slots.size() != 9:
		return false
	for i in range(9):
		var exp_item: String = str(expected[i])
		var cur_item: String = str(slots[i])
		if exp_item == "cupronickel_coil":
			# Any valid heating coil tier (1800K .. 360,000K) satisfies the coil slot!
			if GTData.get_coil_temp(cur_item) <= 0:
				return false
		elif cur_item != exp_item:
			return false
	return true


func get_ebf_coil_temp(nd: Dictionary) -> int:
	if nd["kind"] != "building":
		return 0
	var ref_id: String = str(nd["ref_id"])
	if ref_id == "mega_blast_furnace" or ref_id == "dtpf_forge" or ref_id == "space_elevator" or ref_id == "hypercube_core_tower":
		return 360000
	var b: Dictionary = GTData.buildings_by_id.get(ref_id, {})
	if not b.has("structure"):
		return 360000
	if not is_ebf_ready(nd):
		return 0
	var slots: Array = nd.get("ebf_slots", [])
	var min_t: int = 999999
	for idx: int in [1, 3, 5, 7]:
		var ct: int = GTData.get_coil_temp(str(slots[idx]))
		if ct < min_t:
			min_t = ct
	return 0 if min_t == 999999 else min_t


func upgrade_ebf_coils(node_id: String, coil_id: String) -> bool:
	if not nodes.has(node_id) or GTData.get_coil_temp(coil_id) <= 0:
		return false
	var nd: Dictionary = nodes[node_id]
	var slots: Array = nd.get("ebf_slots", [])
	if slots.size() != 9:
		return false
	var needed := 0
	for idx in [1, 3, 5, 7]:
		if str(slots[idx]) != coil_id:
			needed += 1
	if needed == 0:
		toast_message.emit("已装配该等级线圈！")
		return true
	if qty(coil_id) < needed:
		toast_message.emit("仓库缺少 %s ×%d（当前 %d）" % [GTData.item_name(coil_id), needed, qty(coil_id)])
		return false
	for idx in [1, 3, 5, 7]:
		var old_c: String = str(slots[idx])
		if old_c != coil_id:
			if old_c != "":
				add_stock(old_c, 1)
			add_stock(coil_id, -1)
			slots[idx] = coil_id
	graph_changed.emit()
	state_changed.emit()
	toast_message.emit("已升级 EBF 线圈为 %s (%dK)！" % [GTData.item_name(coil_id), GTData.get_coil_temp(coil_id)])
	return true


func get_node_eu_cap(nd: Dictionary) -> float:
	if nd["kind"] != "building":
		return 16000.0
	var b: Dictionary = GTData.buildings_by_id.get(nd["ref_id"], {})
	var bk: String = str(b.get("kind", ""))
	if bk == "generator":
		var eut: float = float(b.get("gen", {}).get("eu_per_tick", 32.0))
		return maxf(16000.0, eut * 400.0)
	if bk == "machine":
		var rid: String = str(nd.get("recipe_id", ""))
		var r_eut: float = float(GTData.recipes_by_id.get(rid, {}).get("eut", 0.0))
		var t_eut: float = GTData.tier_voltage(int(b.get("maxTier", 1)))
		return maxf(16000.0, maxf(r_eut, t_eut) * 400.0)
	return 16000.0


func get_machine_overclock(nd: Dictionary, r: Dictionary) -> float:
	if nd["kind"] != "building":
		return 1.0
	var b: Dictionary = GTData.buildings_by_id.get(nd["ref_id"], {})
	var m_tier: int = int(b.get("maxTier", 0))
	var r_tier: int = int(r.get("tier", 0))
	if m_tier <= r_tier:
		return 1.0
	return minf(16.0, pow(2.0, float(m_tier - r_tier)))


func get_node_parallel(nd: Dictionary) -> int:
	if str(nd.get("kind", "")) != "building":
		return 1
	var pt: int = clampi(int(nd.get("parallel_tier", 0)), 0, PARALLEL_MULTS.size() - 1)
	return int(PARALLEL_MULTS[pt])


func supports_parallel_hatch(nd: Dictionary) -> bool:
	if str(nd.get("kind", "")) != "building":
		return false
	var b: Dictionary = GTData.buildings_by_id.get(nd["ref_id"], {})
	var grp: String = str(b.get("group", ""))
	return str(b.get("kind", "")) == "machine" and (grp == "multiblock" or grp == "endgame")


func supports_wireless_eu(nd: Dictionary) -> bool:
	if str(nd.get("kind", "")) != "building":
		return false
	var b: Dictionary = GTData.buildings_by_id.get(nd["ref_id"], {})
	var bkind: String = str(b.get("kind", ""))
	if bkind == "generator":
		return true
	if bkind == "machine":
		var grp: String = str(b.get("group", ""))
		return grp == "lv" or grp == "multiblock" or grp == "endgame"
	return false


func toggle_node_wireless_eu(node_id: String) -> bool:
	if not nodes.has(node_id):
		return false
	var nd: Dictionary = nodes[node_id]
	if not supports_wireless_eu(nd):
		return false
	var cur: bool = bool(nd.get("wireless_eu", false))
	nd["wireless_eu"] = not cur
	GTSfx.play_sfx("click")
	graph_changed.emit()
	state_changed.emit()
	toast_message.emit(("已接入全局无线电网" if not cur else "已断开无线电网，切回有线供电"))
	return true


func upgrade_node_parallel(node_id: String, target_tier: int) -> bool:
	if not nodes.has(node_id):
		return false
	var nd: Dictionary = nodes[node_id]
	if not supports_parallel_hatch(nd):
		return false
	var clamped: int = clampi(target_tier, 0, PARALLEL_MULTS.size() - 1)
	var cur: int = int(nd.get("parallel_tier", 0))
	if clamped == cur:
		return true
	if clamped > cur:
		var cost: Dictionary = PARALLEL_COSTS[clamped]
		if not has_cost(cost):
			toast_message.emit("缺少并行控制仓材料：" + GTData.format_qty(cost))
			return false
		pay_cost(cost)
	nd["parallel_tier"] = clamped
	GTSfx.play_sfx("place")
	graph_changed.emit()
	state_changed.emit()
	toast_message.emit("已安装 %s" % str(PARALLEL_NAMES[clamped]))
	return true


func repair_node_maintenance(node_id: String) -> void:
	if not nodes.has(node_id):
		return
	nodes[node_id]["maint_hp"] = 100.0
	GTSfx.play_sfx("click")
	state_changed.emit()
	toast_message.emit("多方块维护状态已修复至 100%")


func supports_data_hatch(nd: Dictionary) -> bool:
	if str(nd.get("kind", "")) != "building":
		return false
	var b: Dictionary = GTData.buildings_by_id.get(nd["ref_id"], {})
	var rt: String = str(b.get("recipeType", ""))
	return rt == "assembly_line" or rt == "suprachronal_assembly" or rt == "component_assembly_line" or rt == "circuit_assembly_line" or rt == "dimensional_engraving"


func get_required_data_tier(nd: Dictionary, r: Dictionary) -> int:
	if not supports_data_hatch(nd):
		return 0
	var rt: int = int(r.get("tier", 0))
	if rt <= 5:
		return 0
	if rt == 6:
		return 1
	if rt <= 11:
		return 2
	return 3


func get_node_data_tier(nd: Dictionary) -> int:
	if qty("creative_data_hatch") > 0:
		return 4
	return clampi(int(nd.get("data_hatch_tier", 0)), 0, DATA_HATCH_ITEMS.size() - 1)


func install_node_data_hatch(node_id: String, target_tier: int) -> bool:
	if not nodes.has(node_id):
		return false
	var nd: Dictionary = nodes[node_id]
	if not supports_data_hatch(nd):
		return false
	var clamped: int = clampi(target_tier, 0, DATA_HATCH_ITEMS.size() - 1)
	var cur: int = int(nd.get("data_hatch_tier", 0))
	if clamped == cur:
		return true
	if clamped > cur:
		var need_item: String = str(DATA_HATCH_ITEMS[clamped])
		if need_item != "" and qty(need_item) < 1:
			toast_message.emit("仓库缺少研究数据：%s（请先在 HPCA / 研究站扫描）" % GTData.item_name(need_item))
			return false
		if need_item != "" and clamped < 4:
			add_stock(need_item, -1)
	nd["data_hatch_tier"] = clamped
	GTSfx.play_sfx("research")
	graph_changed.emit()
	state_changed.emit()
	toast_message.emit("📀 数据靶仓已载入：%s！" % str(DATA_HATCH_NAMES[clamped]))
	return true


func _refresh_advanced_networks() -> void:
	var cg: int = 0
	var cu: int = 0
	var cl: int = 0
	var am: bool = false
	if qty("cleaning_maintenance_hatch") > 0:
		cl = maxi(cl, 1)
		am = true
	if qty("auto_config_maint_hatch") > 0:
		am = true
	if qty("sterile_maint_hatch") > 0 or qty("law_cleaning_gravity_maint") > 0 or qty("cosmic_clean_gravity_hatch") > 0:
		cl = 2
		am = true
	for nd_raw in nodes.values():
		var nd: Dictionary = nd_raw
		if str(nd.get("kind", "")) != "building":
			continue
		var rid: String = str(nd["ref_id"])
		match rid:
			"mv_research_station": cg += 16
			"ae2_controller": cg += 32
			"ev_compute_cluster": cg += 64
			"gt_network_switch": cg += 128
			"hpca_computer": cg += 256
			"hk3_abyss_research_analysis_matrix": cg += 256
			"research_station": cg += 512
			"hk3_matter_recon_institute": cg += 512
			"hk3_research_point_computer": cg += 1024
			"hk3_abyss_particle_research_ring": cg += 1536
			"abyss_research_matrix": cg += 2048
			"hk3_quantum_domain_institute": cg += 2048
			"hk3_world_maint_institute": cg += 4096
			"gtl_super_computation": cg += 4096
			"quantum_entangle_computer": cg += 8192
			"gtla_supratemporal_engine": cg += 8192
			"celestial_secret_deducing_module": cg += 16384
			"hk3_civilization_cognition_dome": cg += 16384
			"hk3_w13_self_computing_research_mother": cg += 32768
			"create_computation": cg += 65536
			"creative_computation_provider": cg += 1048576
			"large_incubator", "huge_incubator", "gtnh_cleanroom":
				cl = maxi(cl, 1)
			"gtnh_sterile_cleanroom":
				cl = 2
		var b: Dictionary = GTData.buildings_by_id.get(rid, {})
		if str(b.get("kind", "")) == "machine":
			var rec_id: String = str(nd.get("recipe_id", ""))
			if GTData.recipes_by_id.has(rec_id):
				var rt: int = int(GTData.recipes_by_id[rec_id].get("tier", 0))
				if rt >= 6:
					cu += mini(4096, int(pow(2.0, float(mini(12, rt - 4)))))
	cwu_gen = cg
	cwu_use = cu
	cleanroom_level = cl
	auto_maint_global = am


func assemble_ebf_slot(node_id: String, idx: int) -> bool:
	if not nodes.has(node_id) or idx < 0 or idx >= 9:
		return false
	var nd: Dictionary = nodes[node_id]
	var b: Dictionary = GTData.buildings_by_id.get(nd["ref_id"], {})
	if not b.has("structure"):
		return false
	var need: String = str(b["structure"][idx])
	var slots: Array = nd["ebf_slots"]
	if str(slots[idx]) == need:
		return true
	if qty(need) < 1:
		toast_message.emit("仓库缺少结构件：" + GTData.item_name(need))
		return false
	if str(slots[idx]) != "":
		add_stock(str(slots[idx]), 1)
	add_stock(need, -1)
	slots[idx] = need
	graph_changed.emit()
	state_changed.emit()
	GTSfx.play_sfx("place")
	return true


func assemble_ebf_all(node_id: String) -> void:
	var n := 0
	for i in range(9):
		if nodes.has(node_id):
			var b: Dictionary = GTData.buildings_by_id.get(nodes[node_id]["ref_id"], {})
			if b.has("structure") and str(nodes[node_id]["ebf_slots"][i]) != str(b["structure"][i]):
				if assemble_ebf_slot(node_id, i):
					n += 1
	if n > 0:
		toast_message.emit("已装配 %d 格 EBF 白铜线圈结构！" % n)


func deploy_demo_schematic() -> void:
	## Drops a clean, completely wired ULV Steam + LV Power + Rubber-Insulated Tin Cable schematic!
	for tid in ["steam", "ulv_rubber", "ulv_steel", "lv_electric"]:
		if not unlocked_techs.has(tid):
			unlocked_techs.append(tid)
	var grant := {
		"coal": 160, "tin_ingot": 48, "rubber_bar": 32,
		"iron_ingot": 48, "copper_ingot": 48, "steel_ingot": 32,
		"bronze_plate": 24, "firebrick": 24, "redstone": 48,
	}
	for k in grant.keys():
		add_stock(k, grant[k])

	var base_y := 540.0
	# Power Row: Coal + Water -> Boiler -> LV Steam Turbine
	var n_w := _create_node_free("building", "water_pump", Vector2(100, base_y))
	var n_c := _create_node_free("deposit", "coal", Vector2(100, base_y + 150))
	var n_boil := _create_node_free("building", "coal_boiler", Vector2(380, base_y + 60))
	var n_turb := _create_node_free("building", "lv_steam_turbine", Vector2(670, base_y + 60))

	# Cable Line: Tin(HubOut) -> LV Wiremill, Rubber(HubOut) -> LV Extractor -> LV Assembler -> Hub!
	var n_tin := _create_node_free("hub_out", "tin_ingot", Vector2(380, base_y + 250))
	var n_rub := _create_node_free("hub_out", "rubber_bar", Vector2(380, base_y + 400))
	var n_wm := _create_node_free("building", "gt_lv_wiremill", Vector2(670, base_y + 240))
	n_wm["recipe_id"] = "wm_tin"
	var n_ex := _create_node_free("building", "gt_lv_extractor", Vector2(670, base_y + 390))
	n_ex["recipe_id"] = "ex_rubber"
	var n_asm := _create_node_free("building", "gt_lv_assembler", Vector2(980, base_y + 290))
	n_asm["recipe_id"] = "asm_tin_cable"
	var n_hub2 := _create_node_free("building", "hub", Vector2(1290, base_y + 290))

	# Wire ALL 4 channel types: Fluid, Item, Steam, LV EU!
	connect_wire(n_w["id"], "out:f_water", n_boil["id"], "in:f_water")
	connect_wire(n_c["id"], "out_item", n_boil["id"], "in:coal")
	connect_wire(n_boil["id"], "out_steam", n_turb["id"], "in_steam")

	connect_wire(n_turb["id"], "out_eu", n_wm["id"], "in_eu")
	connect_wire(n_turb["id"], "out_eu", n_ex["id"], "in_eu")
	connect_wire(n_turb["id"], "out_eu", n_asm["id"], "in_eu")

	connect_wire(n_tin["id"], "out_hub", n_wm["id"], "in:tin_ingot")
	connect_wire(n_rub["id"], "out_hub", n_ex["id"], "in:rubber_bar")
	connect_wire(n_wm["id"], "out:tin_wire", n_asm["id"], "in:tin_wire")
	connect_wire(n_ex["id"], "out:f_rubber", n_asm["id"], "in:f_rubber")
	connect_wire(n_asm["id"], "out:tin_cable", n_hub2["id"], "in_item")

	selected_node_id = n_asm["id"]
	graph_changed.emit()
	state_changed.emit()
	node_selected.emit(selected_node_id)
	toast_message.emit("已部署完整四线演示电路图：流体(水/橡胶) + 物品 + 蒸汽 + LV 电力！")


func deploy_max16_showcase() -> void:
	## Spawns a live, wired MAX+16 (9.22 EEU/t) Omega Genesis showcase schematic!
	for t in GTData.techs:
		var tid: String = str(t["id"])
		if not unlocked_techs.has(tid):
			unlocked_techs.append(tid)
	var grant := {
		"eternity_module_core": 32,
		"two_way_foil": 32,
		"miracle_crystal": 64,
		"hqdm_coil": 8,
		"maxp15_circuit": 32,
		"f_quark_gluon": 50000,
		"f_spatial_fluid": 50000,
		"f_miracle_gas": 50000,
	}
	for k in grant.keys():
		add_stock(k, grant[k])

	var base_y := 1060.0
	var n_gen := _create_node_free("building", "max16_omega_generator", Vector2(100, base_y))
	var n_et := _create_node_free("hub_out", "eternity_module_core", Vector2(100, base_y + 160))
	var n_twf := _create_node_free("hub_out", "two_way_foil", Vector2(100, base_y + 290))
	var n_mc := _create_node_free("hub_out", "miracle_crystal", Vector2(100, base_y + 420))

	var n_eoh := _create_node_free("building", "eye_of_harmony", Vector2(440, base_y + 210))
	n_eoh["recipe_id"] = "r_maxp15_mat"

	var n_coil := _create_node_free("hub_out", "hqdm_coil", Vector2(440, base_y + 400))
	var n_c15 := _create_node_free("hub_out", "maxp15_circuit", Vector2(440, base_y + 530))

	var n_tower := _create_node_free("building", "hypercube_core_tower", Vector2(820, base_y + 230))
	n_tower["recipe_id"] = "r_maxp16_mat"

	var n_sal := _create_node_free("building", "suprachronal_assembly_line", Vector2(1180, base_y + 290))
	n_sal["recipe_id"] = "sal_maxp16_circuit"
	n_sal["data_hatch_tier"] = 4

	var n_hub := _create_node_free("building", "hub", Vector2(1520, base_y + 230))

	connect_wire(n_gen["id"], "out_eu", n_eoh["id"], "in_eu")
	connect_wire(n_gen["id"], "out_eu", n_tower["id"], "in_eu")
	connect_wire(n_gen["id"], "out_eu", n_sal["id"], "in_eu")

	connect_wire(n_et["id"], "out_hub", n_eoh["id"], "in:eternity_module_core")
	connect_wire(n_twf["id"], "out_hub", n_eoh["id"], "in:two_way_foil")
	connect_wire(n_mc["id"], "out_hub", n_eoh["id"], "in:miracle_crystal")

	connect_wire(n_eoh["id"], "out:genesis_singularity", n_tower["id"], "in:genesis_singularity")
	connect_wire(n_et["id"], "out_hub", n_tower["id"], "in:eternity_module_core")
	connect_wire(n_coil["id"], "out_hub", n_tower["id"], "in:hqdm_coil")
	connect_wire(n_c15["id"], "out_hub", n_tower["id"], "in:maxp15_circuit")

	connect_wire(n_tower["id"], "out:max16_omega_crown", n_hub["id"], "in_item")
	connect_wire(n_tower["id"], "out:max16_omega_crown", n_sal["id"], "in:max16_omega_crown")
	connect_wire(n_c15["id"], "out_hub", n_sal["id"], "in:maxp15_circuit")
	connect_wire(n_sal["id"], "out:maxp16_circuit", n_hub["id"], "in_item")

	selected_node_id = n_tower["id"]
	graph_changed.emit()
	state_changed.emit()
	node_selected.emit(selected_node_id)
	toast_message.emit("已部署 MAX+16 (9.22 EEU/t) 终极创世产线示范图！")


func _unlock_tech_with_branches(tid: String) -> void:
	if GTData.techs_by_id.has(tid) and not unlocked_techs.has(tid):
		unlocked_techs.append(tid)
	for suf in ["_b_power", "_b_proc", "_b_multi"]:
		var sub_id: String = tid + suf
		if GTData.techs_by_id.has(sub_id) and not unlocked_techs.has(sub_id):
			unlocked_techs.append(sub_id)


func deploy_mv_petro_showcase() -> void:
	## Spawns a live, wired MV->HV Petrochemical (Crude Oil -> Ethylene -> PE + PTFE) showcase!
	for tid in ["steam", "ulv_rubber", "ulv_steel", "lv_electric", "lv_electronics", "lv_chem", "lv_metallurgy", "lv_ebf", "t_mv", "t_hv"]:
		_unlock_tech_with_branches(tid)
	for k in ["f_crude_oil", "f_oxygen", "f_chlorine"]:
		add_stock(k, 20000)
	add_stock("coal", 128)

	var y0 := 680.0
	var n_oil := _create_node_free("hub_out", "f_crude_oil", Vector2(80, y0))
	var n_coal := _create_node_free("hub_out", "coal", Vector2(80, y0 + 130))
	var n_w := _create_node_free("building", "water_pump", Vector2(80, y0 + 260))
	var n_boil := _create_node_free("building", "coal_boiler", Vector2(380, y0 + 180))

	var n_petro1 := _create_node_free("building", "petrochemical_plant", Vector2(720, y0))
	n_petro1["recipe_id"] = "petro_ethylene"
	var n_gen := _create_node_free("building", "hv_gas_turbine", Vector2(720, y0 + 220))
	var n_o2 := _create_node_free("hub_out", "f_oxygen", Vector2(380, y0 + 340))
	var n_cl := _create_node_free("hub_out", "f_chlorine", Vector2(720, y0 + 390))

	var n_petro2 := _create_node_free("building", "petrochemical_plant", Vector2(1080, y0))
	n_petro2["recipe_id"] = "petro_pe"
	var n_lcr := _create_node_free("building", "large_chemical_reactor", Vector2(1080, y0 + 210))
	n_lcr["recipe_id"] = "lcr_ptfe"
	var n_hub := _create_node_free("building", "hub", Vector2(1420, y0 + 110))

	connect_wire(n_coal["id"], "out_hub", n_boil["id"], "in:coal")
	connect_wire(n_w["id"], "out:f_water", n_boil["id"], "in:f_water")
	connect_wire(n_oil["id"], "out_hub", n_petro1["id"], "in:f_crude_oil")
	connect_wire(n_boil["id"], "out_steam", n_petro1["id"], "in:f_steam")

	connect_wire(n_petro1["id"], "out:f_ethylene", n_gen["id"], "in:f_ethylene")
	connect_wire(n_o2["id"], "out_hub", n_gen["id"], "in:f_oxygen")
	connect_wire(n_gen["id"], "out_eu", n_petro1["id"], "in_eu")
	connect_wire(n_gen["id"], "out_eu", n_petro2["id"], "in_eu")
	connect_wire(n_gen["id"], "out_eu", n_lcr["id"], "in_eu")
	n_petro1["eu_buf"] = 4096.0 # Starter charge to bootstrap ethylene -> turbine

	connect_wire(n_petro1["id"], "out:f_ethylene", n_petro2["id"], "in:f_ethylene")
	connect_wire(n_o2["id"], "out_hub", n_petro2["id"], "in:f_oxygen")
	connect_wire(n_petro1["id"], "out:f_ethylene", n_lcr["id"], "in:f_ethylene")
	connect_wire(n_cl["id"], "out_hub", n_lcr["id"], "in:f_chlorine")
	connect_wire(n_o2["id"], "out_hub", n_lcr["id"], "in:f_oxygen")

	connect_wire(n_petro2["id"], "out:f_polyethylene", n_hub["id"], "in_fluid")
	connect_wire(n_lcr["id"], "out:f_ptfe", n_hub["id"], "in_fluid")

	selected_node_id = n_lcr["id"]
	GTSfx.play_sfx("place")
	graph_changed.emit()
	state_changed.emit()
	node_selected.emit(selected_node_id)
	toast_message.emit("已部署 MV→HV 石化裂解 (乙烯 / 聚乙烯 PE / PTFE) 示范产线！")


func deploy_uv_fusion_showcase() -> void:
	## Spawns a live, wired LuV->UV Nuclear Fusion MK-I/II/III Neutronium showcase!
	for tid in ["steam", "ulv_rubber", "ulv_steel", "lv_electric", "lv_electronics", "lv_chem", "lv_metallurgy", "lv_ebf", "t_mv", "t_hv", "t_ev", "t_iv", "t_luv", "t_zpm", "t_uv"]:
		_unlock_tech_with_branches(tid)
	for k in ["f_hydrogen", "f_oxygen"]:
		add_stock(k, 40000)
	add_stock("naquadah_ingot", 64)
	add_stock("naquadah_alloy", 64)

	var y0 := -420.0
	var n_h2 := _create_node_free("hub_out", "f_hydrogen", Vector2(80, y0))
	var n_o2 := _create_node_free("hub_out", "f_oxygen", Vector2(80, y0 + 130))
	var n_naq := _create_node_free("hub_out", "naquadah_ingot", Vector2(80, y0 + 260))
	var n_naqa := _create_node_free("hub_out", "naquadah_alloy", Vector2(440, y0 + 340))

	var n_f1 := _create_node_free("building", "fusion_reactor_mk1", Vector2(420, y0))
	n_f1["recipe_id"] = "fus_helium_plasma"
	var n_f2 := _create_node_free("building", "fusion_reactor_mk2", Vector2(780, y0 + 110))
	n_f2["recipe_id"] = "fus_neutron_plasma"
	var n_gen := _create_node_free("building", "large_naquadah_reactor", Vector2(780, y0 - 110))
	var n_f3 := _create_node_free("building", "fusion_reactor_mk3", Vector2(1140, y0 + 150))
	n_f3["recipe_id"] = "fus_neutronium"
	var n_hub := _create_node_free("building", "hub", Vector2(1480, y0 + 120))

	connect_wire(n_h2["id"], "out_hub", n_f1["id"], "in:f_hydrogen")
	connect_wire(n_o2["id"], "out_hub", n_f1["id"], "in:f_oxygen")
	connect_wire(n_f1["id"], "out:f_helium_plasma", n_f2["id"], "in:f_helium_plasma")
	connect_wire(n_naq["id"], "out_hub", n_f2["id"], "in:naquadah_ingot")
	connect_wire(n_f2["id"], "out:f_neutron_plasma", n_gen["id"], "in:f_neutron_plasma")
	connect_wire(n_f2["id"], "out:f_neutron_plasma", n_f3["id"], "in:f_neutron_plasma")
	connect_wire(n_naqa["id"], "out_hub", n_f3["id"], "in:naquadah_alloy")
	connect_wire(n_f3["id"], "out:neutronium_ingot", n_hub["id"], "in_item")

	connect_wire(n_gen["id"], "out_eu", n_f1["id"], "in_eu")
	connect_wire(n_gen["id"], "out_eu", n_f2["id"], "in_eu")
	connect_wire(n_gen["id"], "out_eu", n_f3["id"], "in_eu")
	n_f1["eu_buf"] = 655360.0
	n_f2["eu_buf"] = 2621440.0 # Starter plasma ignition charge

	selected_node_id = n_f3["id"]
	GTSfx.play_sfx("place")
	graph_changed.emit()
	state_changed.emit()
	node_selected.emit(selected_node_id)
	toast_message.emit("已部署 LuV→UV 核聚变 MK-I/II/III 中子素全自动产线示范！")


func _step(dt: float, emit_sig: bool = true) -> void:
	sim_seconds += dt
	var s_gen := 0.0
	var s_use := 0.0
	var e_gen := 0.0
	var e_use := 0.0

	# 0. Update Global GTL10 Advanced Networks (CWU/t, Cleanroom, Auto-Maintenance)
	_refresh_advanced_networks()

	# 1. Source nodes & Hub Outputs & Power Generators
	for nd in nodes.values():
		var kind: String = str(nd["kind"])
		var ref_id: String = str(nd["ref_id"])
		if kind == "deposit":
			var cap := 4000 if GTData.is_fluid(ref_id) else 32
			if int(nd["out_buf"].get(ref_id, 0)) < cap:
				nd["active"] = true
				nd["progress"] = float(nd["progress"]) + dt
				nd["status"] = "采掘中"
				if nd["progress"] >= 1.2:
					nd["progress"] = 0.0
					nd["out_buf"][ref_id] = mini(cap, int(nd["out_buf"].get(ref_id, 0)) + 2)
			else:
				nd["active"] = false
				nd["status"] = "输出满（等待连线消耗）"
		elif kind == "hub_out" or kind == "hub_out_fluid":
			var cap := 2000 if GTData.is_fluid(ref_id) else 16
			var cur: int = int(nd["out_buf"].get(ref_id, 0))
			if cur < cap and qty(ref_id) > 0:
				var pull: int = mini(cap - cur, mini(qty(ref_id), 500 if GTData.is_fluid(ref_id) else 4))
				add_stock(ref_id, -pull)
				nd["out_buf"][ref_id] = cur + pull
				nd["active"] = true
				nd["status"] = "供料中"
			else:
				nd["active"] = cur > 0
				nd["status"] = "仓库缺货" if qty(ref_id) == 0 and cur == 0 else "待机"
		elif kind == "hub_in":
			var ib_in: Dictionary = nd["in_buf"]
			if not ib_in.is_empty():
				for k in ib_in.keys():
					add_stock(str(k), int(ib_in[k]))
				ib_in.clear()
				nd["active"] = true
				nd["status"] = "持续入库"
			else:
				nd["active"] = false
				nd["status"] = "等待入库"
		elif kind == "circuit_ctrl":
			var cnum_s: int = clampi(int(ref_id), 1, 32)
			var linked_cnt := 0
			for w_c in wires:
				if str(w_c.get("from_node", "")) == str(nd["id"]):
					linked_cnt += 1
			nd["active"] = linked_cnt > 0
			nd["status"] = ("已连接 %d 台机器 · 电路 #%d" % [linked_cnt, cnum_s]) if linked_cnt > 0 else ("电路 #%d（拖线接入机器）" % cnum_s)
		elif kind == "splitter" or kind == "merger":
			var ib_sm: Dictionary = nd["in_buf"]
			var ob_sm: Dictionary = nd["out_buf"]
			var is_fl_sm: bool = (ref_id == "fluid")
			var cap_sm: int = 16000 if is_fl_sm else 256
			var moved_sm := false
			for k in ib_sm.keys():
				var avail_sm: int = int(ib_sm[k])
				var cur_ob: int = int(ob_sm.get(k, 0))
				var mv_sm: int = mini(avail_sm, maxi(0, cap_sm - cur_ob))
				if mv_sm > 0:
					ob_sm[k] = cur_ob + mv_sm
					_dec_buf(ib_sm, str(k), mv_sm)
					moved_sm = true
			var total_ob := 0
			for v in ob_sm.values():
				total_ob += int(v)
			nd["active"] = moved_sm or total_ob > 0
			if kind == "splitter":
				nd["status"] = ("均分分流中（缓存 %d）" % total_ob) if total_ob > 0 else "等待物料分流"
			else:
				nd["status"] = ("合并输出中（缓存 %d）" % total_ob) if total_ob > 0 else "等待物料汇入"
		elif kind == "building":
			var b: Dictionary = GTData.buildings_by_id.get(ref_id, {})
			var bkind: String = str(b.get("kind", ""))
			if bkind == "water_pump":
				_tick_fluid_gen(nd, dt, "f_water", int(b.get("waterRate", 500)))
			elif bkind == "air_collector":
				_tick_fluid_gen(nd, dt, "f_air", 500)
			elif bkind == "boiler":
				var b_out: float = _tick_boiler(nd, b, dt)
				s_gen += b_out
			elif bkind == "generator":
				var gres := _tick_generator(nd, b, dt)
				s_use += gres.x
				e_gen += gres.y
			elif bkind == "machine":
				var res := _tick_machine(nd, dt, emit_sig)
				s_use += res.x
				e_use += res.y
			elif bkind == "computer":
				var c_out: int = 16
				match ref_id:
					"mv_research_station": c_out = 16
					"ae2_controller": c_out = 32
					"ev_compute_cluster": c_out = 64
					"gt_network_switch": c_out = 128
					"hk3_abyss_research_analysis_matrix": c_out = 256
					"hk3_matter_recon_institute": c_out = 512
					"hk3_research_point_computer": c_out = 1024
					"hk3_abyss_particle_research_ring": c_out = 1536
					"hk3_quantum_domain_institute": c_out = 2048
					"hk3_world_maint_institute": c_out = 4096
					"gtl_super_computation": c_out = 4096
					"gtla_supratemporal_engine": c_out = 8192
					"hk3_civilization_cognition_dome": c_out = 16384
					"hk3_w13_self_computing_research_mother": c_out = 32768
					_: c_out = 256
				nd["active"] = true
				nd["progress"] = fmod(float(nd["progress"]) + dt * 0.8, 1.0)
				if active_research_id != "":
					nd["status"] = "科研运算中 +%d CWU/s" % c_out
				else:
					nd["status"] = "算力在线 +%d CWU/s" % c_out
			elif bkind == "cleanroom":
				nd["active"] = true
				nd["progress"] = fmod(float(nd["progress"]) + dt * 0.5, 1.0)
				if ref_id == "gtnh_sterile_cleanroom":
					nd["status"] = "无菌超净室在线 (Lv.2 +50%)"
				else:
					nd["status"] = "超净室在线 (Lv.1 +25%)"
			elif bkind == "hub":
				# Absorb all incoming buffers into Global Warehouse
				var ib: Dictionary = nd["in_buf"]
				if not ib.is_empty():
					for k in ib.keys():
						add_stock(str(k), int(ib[k]))
					ib.clear()
					nd["active"] = true
					nd["status"] = "持续入库"
				else:
					nd["active"] = false
					nd["status"] = "等待入库"

	# 2. Wire Transfer Pass (True Equal-Split + Round-Robin across Multi-Wire Fan-Out & Splitters!)
	var by_port: Dictionary = {}
	for w in wires:
		var fn_id: String = str(w["from_node"])
		var is_sp: bool = nodes.has(fn_id) and str(nodes[fn_id].get("kind", "")) == "splitter"
		# For splitters, group ALL 3 output ports together so out_1/out_2/out_3 split equally!
		var pk: String = (fn_id + "|splitter") if is_sp else (fn_id + "|" + str(w["from_port"]))
		if not by_port.has(pk):
			by_port[pk] = []
		by_port[pk].append(w)
	for pk in by_port.keys():
		var group: Array = by_port[pk]
		var g_cnt := group.size()
		var rr: int = int(_port_rr.get(pk, 0)) % g_cnt
		var moved_any := false
		for i in range(g_cnt):
			var w: Dictionary = group[(rr + i) % g_cnt]
			var rem_wires: int = g_cnt - i
			var flow: float = _transfer_wire(w, dt, rem_wires)
			w["last_flow"] = flow
			if flow > 0.0:
				moved_any = true
				w["pulse_t"] = fmod(float(w["pulse_t"]) + dt * 1.4, 1.0)
		if moved_any and g_cnt > 1:
			_port_rr[pk] = (rr + 1) % g_cnt

	# 2b. Advance active CWU-powered tech research (more CWU -> faster research!)
	if active_research_id != "":
		if unlocked_techs.has(active_research_id) or not GTData.techs_by_id.has(active_research_id):
			active_research_id = ""
			active_research_rp = 0.0
		elif cwu_gen > 0:
			var need_rp: float = get_tech_cwu_cost(active_research_id)
			active_research_rp += float(cwu_gen) * dt
			research_progress[active_research_id] = active_research_rp
			if active_research_rp >= need_rp:
				var done_id: String = active_research_id
				var done_name: String = str(GTData.techs_by_id[done_id].get("name", done_id))
				unlocked_techs.append(done_id)
				research_progress.erase(done_id)
				research_paid.erase(done_id)
				active_research_id = ""
				active_research_rp = 0.0
				GTSfx.play_sfx("research")
				toast_message.emit("算力科研完成：" + done_name)

	steam_gen_s = s_gen
	steam_use_s = s_use
	lv_eu_gen_s = e_gen
	lv_eu_use_s = e_use
	var pt := 0
	for t in GTData.techs:
		if unlocked_techs.has(t["id"]):
			pt = maxi(pt, int(t.get("tier", 0)))
	peak_tier = pt

	# 3. 1-second rolling net flow rates
	_rate_accum += dt
	if _rate_accum >= 1.0:
		var new_rates: Dictionary = {}
		var keys: Dictionary = {}
		for k in stock.keys():
			keys[k] = true
		for k in _prev_stock.keys():
			keys[k] = true
		for k in keys.keys():
			var d := float(qty(k) - int(_prev_stock.get(k, 0))) / _rate_accum
			if absf(d) > 0.01:
				new_rates[k] = d
		rates = new_rates
		_prev_stock = stock.duplicate()
		_rate_accum = 0.0
		history_eu_gen.append(lv_eu_gen_s)
		history_eu_use.append(lv_eu_use_s)
		history_steam_gen.append(steam_gen_s)
		history_steam_use.append(steam_use_s)
		if history_eu_gen.size() > 60:
			history_eu_gen.pop_front()
			history_eu_use.pop_front()
			history_steam_gen.pop_front()
			history_steam_use.pop_front()

	if emit_sig:
		state_changed.emit()


func _tick_fluid_gen(nd: Dictionary, dt: float, fid: String, per_sec: int) -> void:
	if int(nd["out_buf"].get(fid, 0)) >= 4000:
		nd["active"] = false
		nd["status"] = "缓冲满"
		return
	nd["active"] = true
	nd["progress"] = float(nd["progress"]) + dt
	nd["status"] = "抽取 +%d mB/s" % per_sec
	if nd["progress"] >= 1.0:
		nd["progress"] = 0.0
		nd["out_buf"][fid] = mini(4000, int(nd["out_buf"].get(fid, 0)) + per_sec)


func _tick_boiler(nd: Dictionary, b: Dictionary, dt: float) -> float:
	var rate: int = int(b.get("boilerSteam", 240))
	var cap: int = maxi(4000, rate * 12)
	var is_solar: bool = bool(b.get("solar", false))
	var liq_f: String = str(b.get("liquidFuel", ""))
	if int(nd["steam_buf"]) >= cap:
		nd["active"] = false
		nd["status"] = "蒸汽缓冲满"
		return 0.0
	var mult: int = maxi(1, int(round(float(rate) / 240.0)))
	nd["progress"] = float(nd["progress"]) + dt
	if nd["progress"] >= 2.0:
		if liq_f != "":
			if int(nd["in_buf"].get(liq_f, 0)) < 100 * mult:
				nd["progress"] = 2.0
				nd["active"] = false
				nd["status"] = "缺少" + GTData.item_name(liq_f)
				return 0.0
		elif not is_solar and int(nd["in_buf"].get("coal", 0)) < mult:
			nd["progress"] = 2.0
			nd["active"] = false
			nd["status"] = "缺少煤炭"
			return 0.0
		if int(nd["in_buf"].get("f_water", 0)) < 200 * mult:
			nd["progress"] = 2.0
			nd["active"] = false
			nd["status"] = "缺少水 (mB)"
			return 0.0
		if liq_f != "":
			_dec_buf(nd["in_buf"], liq_f, 100 * mult)
		elif not is_solar:
			_dec_buf(nd["in_buf"], "coal", mult)
		_dec_buf(nd["in_buf"], "f_water", 200 * mult)
		nd["progress"] = 0.0
	nd["steam_buf"] = mini(cap, int(nd["steam_buf"]) + int(round(float(rate) * dt)))
	nd["active"] = true
	nd["status"] = ("太阳能产汽 +%d mB/s" % rate) if is_solar else ("产汽 +%d mB/s" % rate)
	return float(rate)


func _tick_generator(nd: Dictionary, b: Dictionary, dt: float) -> Vector2:
	var gen: Dictionary = b.get("gen", {"eu_per_tick": 32.0, "tier": 1, "fuel_steam": 64})
	var eut: float = float(gen.get("eu_per_tick", 32.0))
	var eu_s: float = eut * 20.0
	var eu_cap: float = get_node_eu_cap(nd)
	var cur_eu: float = float(nd.get("eu_buf", 0.0))
	var is_wireless: bool = bool(nd.get("wireless_eu", false))
	if not is_wireless and cur_eu >= eu_cap * 0.999:
		nd["active"] = false
		nd["status"] = "电力缓冲满 (%s EU)" % GTData.format_eu(eu_cap)
		return Vector2.ZERO

	var s_rate := 0.0
	var fs: int = int(gen.get("fuel_steam", 0))
	if fs > 0:
		var need_s: int = maxi(1, int(round(float(fs) * dt)))
		if int(nd["steam_buf"]) < need_s:
			nd["active"] = false
			nd["status"] = "蒸汽不足"
			return Vector2.ZERO
		nd["steam_buf"] = int(nd["steam_buf"]) - need_s
		s_rate = float(fs)

	var fuel: Dictionary = gen.get("fuel", {})
	if not fuel.is_empty():
		nd["progress"] = float(nd["progress"]) + dt
		if nd["progress"] >= 1.0:
			for fk in fuel.keys():
				var fid: String = str(fk)
				if int(nd["in_buf"].get(fid, 0)) < int(fuel[fk]):
					nd["progress"] = 1.0
					nd["active"] = false
					nd["status"] = "缺燃料：" + GTData.item_name(fid)
					return Vector2.ZERO
			for fk in fuel.keys():
				_dec_buf(nd["in_buf"], str(fk), int(fuel[fk]))
			nd["progress"] = 0.0
	else:
		nd["progress"] = fmod(float(nd["progress"]) + dt, 1.5)

	if is_wireless:
		wireless_eu_pool += eu_s * dt
	else:
		nd["eu_buf"] = minf(eu_cap, cur_eu + eu_s * dt)
	var bid_g: String = str(nd.get("ref_id", ""))
	if bid_g == "large_honkai_reactor" or bid_g == "dual_energy_supply_station" or bid_g == "quantum_honkai_fusion_ring" or bid_g == "honkai_ultimate_fusion_core" or bid_g == "hk3_finality_dual_energy_master_station" or bid_g == "hk3_finality_civilization_power_hub" or bid_g == "hk3_w12_global_energy_constraint_wall":
		wireless_honkai_pool += 500.0 * dt
	nd["active"] = true
	var gt: int = int(gen.get("tier", b.get("maxTier", 1)))
	var gen_label: String = "太阳能发电" if (fs == 0 and fuel.is_empty() and str(nd.get("ref_id", "")).contains("solar")) else "发电"
	nd["status"] = "%s%s %s (%s EU/t)" % ["[无线] " if is_wireless else "", gen_label, GTData.tier_name(gt), GTData.format_eu(eut)]
	return Vector2(s_rate, eu_s)


func _tick_machine(nd: Dictionary, dt: float, emit_sig: bool = true) -> Vector2:
	if not is_ebf_ready(nd):
		nd["active"] = false
		nd["status"] = "需装配 9 格 EBF 线圈结构"
		return Vector2.ZERO
	var rid: String = str(nd.get("recipe_id", ""))
	if not GTData.recipes_by_id.has(rid):
		nd["active"] = false
		nd["status"] = "未选配方"
		return Vector2.ZERO
	var r: Dictionary = GTData.recipes_by_id[rid]
	if not is_tech_unlocked(str(r.get("gate", ""))):
		nd["active"] = false
		nd["status"] = "配方未解锁"
		return Vector2.ZERO

	# Blast Furnace coil temperature check
	var need_k: int = int(r.get("blastTemp", 0)) if r.get("blastTemp") != null else 0
	if need_k > 0:
		var cur_k: int = get_ebf_coil_temp(nd)
		if cur_k < need_k:
			nd["active"] = false
			nd["status"] = "炉温不足：%dK < 需 %dK (升级线圈)" % [cur_k, need_k]
			return Vector2.ZERO

	# Assembly Line / Optical Research Data Access Hatch check!
	var req_dt: int = get_required_data_tier(nd, r)
	if req_dt > 0:
		var have_dt: int = get_node_data_tier(nd)
		if have_dt < req_dt:
			var req_item: String = str(DATA_HATCH_ITEMS[req_dt])
			nd["active"] = false
			nd["status"] = "需插入研究数据：%s" % GTData.item_name(req_item)
			return Vector2.ZERO

	# Parallel Control Hatch batch calculation (1x .. 1024x!)
	var par_max: int = get_node_parallel(nd)
	var batch_p: int = par_max
	for k in r.get("input", {}).keys():
		var req_one: int = maxi(1, int(r["input"][k]))
		var have_in: int = int(nd["in_buf"].get(k, 0))
		if have_in < req_one:
			nd["active"] = false
			nd["status"] = "缺料：" + GTData.item_name(str(k))
			return Vector2.ZERO
		batch_p = mini(batch_p, int(float(have_in) / float(req_one)))
	batch_p = maxi(1, batch_p)

	# Check output cap (scales with parallel tier)
	var total_out := 0
	for v in nd["out_buf"].values():
		total_out += int(v)
	var out_cap: int = 32000 * mini(par_max, 64)
	if total_out >= out_cap:
		nd["active"] = false
		nd["status"] = "输出满（请连线输出）"
		return Vector2.ZERO

	# Speed multipliers: Voltage Overclock + CWU Computation + Cleanroom + Honkai Dual-Energy + Maintenance
	var r_tier: int = int(r.get("tier", 0))
	var oc: float = get_machine_overclock(nd, r)
	var speed_mult: float = oc
	var tags: PackedStringArray = []
	if oc > 1.0:
		tags.append("×%d超频" % int(oc))
	if batch_p > 1:
		tags.append("×%d并行" % batch_p)
	if r_tier >= 6 and cwu_gen > 0 and cwu_gen >= cwu_use:
		speed_mult *= 1.5
		tags.append("CWU")
	if cleanroom_level >= 1:
		var is_clean_rec: bool = false
		for ok in r.get("output", {}).keys():
			var ocat: String = str(GTData.items_by_id.get(str(ok), {}).get("category", ""))
			if ocat == "circuit" or str(ok).contains("wafer") or str(ok).contains("soc"):
				is_clean_rec = true
				break
		if is_clean_rec:
			speed_mult *= (1.25 if cleanroom_level == 1 else 1.5)
			tags.append("超净")
	var honkai_boost: bool = (r_tier >= 15 and wireless_honkai_pool > 0.0)
	if honkai_boost:
		speed_mult *= 1.5
		tags.append("双能")
	var conn_circ: int = get_connected_circuit(str(nd["id"]))
	if conn_circ > 0:
		speed_mult *= 1.10
		tags.append("电路#%d" % conn_circ)

	var maint_hp: float = float(nd.get("maint_hp", 100.0))
	if auto_maint_global:
		maint_hp = 100.0
		nd["maint_hp"] = 100.0
	elif supports_parallel_hatch(nd) and maint_hp < 80.0:
		speed_mult *= 0.75
		tags.append("需维护")

	var dur: float = maxf(0.20, float(r.get("seconds", 2.0)) / speed_mult)
	var s_total: int = int(r.get("steam", 0)) * batch_p
	var eut: float = float(r.get("eut", 0.0)) * float(batch_p)
	var s_rate := 0.0
	var e_rate := 0.0

	if s_total > 0:
		s_rate = float(s_total) / dur
		var need_s: int = maxi(1, int(round(s_rate * dt)))
		if int(nd["steam_buf"]) < need_s:
			nd["active"] = false
			nd["status"] = "蒸汽不足（需连锅炉）"
			return Vector2.ZERO
		nd["steam_buf"] = int(nd["steam_buf"]) - need_s

	if eut > 0.0:
		e_rate = eut * 20.0
		var need_e: float = e_rate * dt
		if bool(nd.get("wireless_eu", false)):
			if wireless_eu_pool < need_e * 0.99:
				nd["active"] = false
				nd["status"] = "无线电网不足（需 %s EU/t）" % GTData.format_eu(eut)
				return Vector2.ZERO
			wireless_eu_pool = maxf(0.0, wireless_eu_pool - need_e)
		else:
			var cur_e: float = float(nd.get("eu_buf", 0.0))
			if cur_e < need_e * 0.99:
				nd["active"] = false
				nd["status"] = "电力不足（需 %s EU/t）" % GTData.format_eu(eut)
				return Vector2.ZERO
			nd["eu_buf"] = maxf(0.0, cur_e - need_e)

	if honkai_boost:
		wireless_honkai_pool = maxf(0.0, wireless_honkai_pool - 10.0 * dt)
	if not auto_maint_global and supports_parallel_hatch(nd):
		nd["maint_hp"] = maxf(70.0, maint_hp - 0.04 * dt)

	nd["active"] = true
	nd["progress"] = float(nd["progress"]) + dt
	var tag_str: String = (" [%s]" % "/".join(tags)) if not tags.is_empty() else ""
	nd["status"] = "加工中 %d%%%s" % [mini(100, int(nd["progress"] / dur * 100.0)), tag_str]

	if nd["progress"] >= dur:
		var crafted_out: Dictionary = {}
		for k in r.get("input", {}).keys():
			_dec_buf(nd["in_buf"], str(k), int(r["input"][k]) * batch_p)
		for k in r.get("output", {}).keys():
			var add_n: int = int(r["output"][k]) * batch_p
			nd["out_buf"][k] = int(nd["out_buf"].get(k, 0)) + add_n
			crafted_out[str(k)] = int(crafted_out.get(str(k), 0)) + add_n
		for ch in r.get("chance", []):
			if randi_range(1, 10000) <= int(ch.get("bp", 0)):
				var cid := str(ch["id"])
				var add_c: int = int(ch.get("count", 1)) * batch_p
				nd["out_buf"][cid] = int(nd["out_buf"].get(cid, 0)) + add_c
				crafted_out[cid] = int(crafted_out.get(cid, 0)) + add_c
		var bid_m: String = str(nd.get("ref_id", ""))
		if bid_m == "honkai_absorption_tower" or bid_m == "honkai_crystal_condenser" or bid_m == "honkai_phase_purification":
			wireless_honkai_pool += 400.0 * float(batch_p)
		nd["progress"] = 0.0
		if emit_sig and not crafted_out.is_empty():
			node_crafted.emit(str(nd["id"]), crafted_out)

	return Vector2(s_rate, e_rate)


func _transfer_wire(w: Dictionary, dt: float, split_div: int = 1) -> float:
	if not nodes.has(w["from_node"]) or not nodes.has(w["to_node"]):
		return 0.0
	var src: Dictionary = nodes[w["from_node"]]
	var dst: Dictionary = nodes[w["to_node"]]
	var ch: String = str(w["channel"])
	var res: String = str(w["resource"])
	var div: int = maxi(1, split_div)

	if ch == "circuit":
		return 1.0

	if ch == "steam":
		var avail_s: int = int(src.get("steam_buf", 0))
		if avail_s <= 0:
			return 0.0
		var share_s: int = maxi(1, int(ceil(float(avail_s) / float(div))))
		var room_s: int = 8000 - int(dst.get("steam_buf", 0))
		var move_s: int = mini(share_s, mini(room_s, int(round(1200.0 * dt))))
		if move_s > 0:
			src["steam_buf"] = avail_s - move_s
			dst["steam_buf"] = int(dst["steam_buf"]) + move_s
		return float(move_s)

	if ch == "eu":
		var avail_e: float = float(src.get("eu_buf", 0.0))
		if avail_e <= 0.0:
			return 0.0
		var share_e: float = avail_e / float(div)
		var src_cap: float = get_node_eu_cap(src)
		var dst_cap: float = get_node_eu_cap(dst)
		var room_e: float = maxf(0.0, dst_cap - float(dst.get("eu_buf", 0.0)))
		var bw: float = maxf(src_cap, dst_cap) * 0.5 * dt
		var move_e: float = minf(share_e, minf(room_e, bw))
		if move_e > 0.0:
			src["eu_buf"] = maxf(0.0, avail_e - move_e)
			dst["eu_buf"] = float(dst.get("eu_buf", 0.0)) + move_e
		return move_e

	# Item or Fluid transfer (with wildcard support for Splitters/Mergers + fair multi-wire equal splitting)
	var ob: Dictionary = src["out_buf"]
	var is_fl: bool = (ch == "fluid")
	if res == "":
		var pin := find_port(str(w["to_node"]), str(w["to_port"]), false)
		var want_res: String = str(pin.get("resource", ""))
		if want_res != "":
			if ob.has(want_res) and int(ob[want_res]) > 0:
				res = want_res
		else:
			for k in ob.keys():
				var ks: String = str(k)
				if int(ob[ks]) > 0 and GTData.is_fluid(ks) == is_fl:
					res = ks
					break
	if res == "" or not ob.has(res):
		return 0.0
	var avail: int = int(ob[res])
	if avail <= 0:
		return 0.0
	w["vis_res"] = res
	var par_scale: int = maxi(1, maxi(get_node_parallel(dst), get_node_parallel(src)))
	var cap: int = (16000 if is_fl else 128) * mini(par_scale, 256)
	var cur_in: int = int(dst["in_buf"].get(res, 0))
	var is_hub: bool = ((dst["kind"] == "building" and dst["ref_id"] == "hub") or dst["kind"] == "hub_in")
	var room: int = (1000000 if is_hub else maxi(0, cap - cur_in))
	var max_step: int = (2500 if is_fl else 16) * mini(par_scale, 256)
	var share: int = maxi(1, int(floor(float(avail) / float(div))))
	var move: int = mini(avail, mini(share, mini(room, max_step)))
	if move > 0:
		_dec_buf(ob, res, move)
		dst["in_buf"][res] = cur_in + move
	return float(move)


func _dec_buf(buf: Dictionary, k: String, n: int) -> void:
	var rem: int = int(buf.get(k, 0)) - n
	if rem <= 0:
		buf.erase(k)
	else:
		buf[k] = rem


func slot_path(slot_idx: int) -> String:
	if slot_idx <= 1:
		return SAVE_PATH
	return "user://gtl_nodes_save_%d.json" % slot_idx


func get_slot_meta(slot_idx: int) -> Dictionary:
	var p := slot_path(slot_idx)
	if not FileAccess.file_exists(p):
		return {"exists": false, "slot": slot_idx}
	var f := FileAccess.open(p, FileAccess.READ)
	if f == null:
		return {"exists": false, "slot": slot_idx}
	var parsed: Variant = JSON.parse_string(f.get_as_text())
	f.close()
	if typeof(parsed) != TYPE_DICTIONARY:
		return {"exists": false, "slot": slot_idx}
	var ut: Array = parsed.get("unlocked_techs", [])
	var max_t := 0
	for tid in ut:
		var td: Dictionary = GTData.techs_by_id.get(str(tid), {})
		max_t = maxi(max_t, int(td.get("tier", 0)))
	var nds: Dictionary = parsed.get("nodes", {})
	var cq: Array = parsed.get("claimed_quests", [])
	return {
		"exists": true,
		"slot": slot_idx,
		"tier_name": GTData.tier_name(max_t),
		"nodes": nds.size(),
		"techs": ut.size(),
		"quests": cq.size(),
		"sim_seconds": int(float(parsed.get("sim_seconds", 0.0))),
	}


func delete_slot(slot_idx: int) -> bool:
	var p := slot_path(slot_idx)
	if not FileAccess.file_exists(p):
		return false
	var err := DirAccess.remove_absolute(ProjectSettings.globalize_path(p))
	if err == OK:
		toast_message.emit("已清空存档槽 #%d" % slot_idx)
		return true
	return false


func save_game(silent: bool = false, slot_idx: int = -1) -> bool:
	var target_slot: int = active_slot if slot_idx < 1 else slot_idx
	active_slot = target_slot
	var ser_nodes: Dictionary = {}
	for nid in nodes.keys():
		var nd: Dictionary = nodes[nid].duplicate(true)
		var p: Vector2 = nd["pos"]
		nd["pos"] = [p.x, p.y]
		ser_nodes[nid] = nd
	var payload := {
		"version": 3,
		"saved_unix": int(Time.get_unix_time_from_system()),
		"sim_seconds": sim_seconds,
		"next_node_seq": next_node_seq,
		"next_wire_seq": next_wire_seq,
		"stock": stock,
		"wireless_eu_pool": wireless_eu_pool,
		"wireless_honkai_pool": wireless_honkai_pool,
		"unlocked_techs": unlocked_techs,
		"active_research_id": active_research_id,
		"active_research_rp": active_research_rp,
		"research_paid": research_paid,
		"research_progress": research_progress,
		"claimed_quests": claimed_quests,
		"nodes": ser_nodes,
		"wires": wires,
	}
	var sp := slot_path(target_slot)
	var f := FileAccess.open(sp, FileAccess.WRITE)
	if f == null:
		if not silent:
			toast_message.emit("存档写入失败！")
		return false
	f.store_string(JSON.stringify(payload, "\t"))
	f.close()
	if not silent:
		GTSfx.play_sfx("click")
		toast_message.emit("已保存至存档槽 #%d！" % target_slot)
	return true


func load_game(slot_idx: int = -1) -> bool:
	var target_slot: int = active_slot if slot_idx < 1 else slot_idx
	var sp := slot_path(target_slot)
	if not FileAccess.file_exists(sp):
		toast_message.emit("存档槽 #%d 为空" % target_slot)
		return false
	active_slot = target_slot
	var f := FileAccess.open(sp, FileAccess.READ)
	if f == null:
		return false
	var parsed: Variant = JSON.parse_string(f.get_as_text())
	f.close()
	var ver: int = int(parsed.get("version", 0))
	if typeof(parsed) != TYPE_DICTIONARY or (ver != 2 and ver != 3):
		return false

	sim_seconds = float(parsed.get("sim_seconds", 0.0))
	wireless_eu_pool = float(parsed.get("wireless_eu_pool", 0.0))
	wireless_honkai_pool = float(parsed.get("wireless_honkai_pool", 0.0))
	next_node_seq = int(parsed.get("next_node_seq", 1))
	next_wire_seq = int(parsed.get("next_wire_seq", 1))
	stock = {}
	for k in parsed.get("stock", {}).keys():
		stock[str(k)] = int(parsed["stock"][k])
	unlocked_techs = []
	for t in parsed.get("unlocked_techs", []):
		unlocked_techs.append(str(t))
	active_research_id = str(parsed.get("active_research_id", ""))
	active_research_rp = float(parsed.get("active_research_rp", 0.0))
	research_paid = {}
	for k in parsed.get("research_paid", {}).keys():
		research_paid[str(k)] = true
	research_progress = {}
	for k in parsed.get("research_progress", {}).keys():
		research_progress[str(k)] = float(parsed["research_progress"][k])
	claimed_quests = []
	for cq in parsed.get("claimed_quests", []):
		claimed_quests.append(str(cq))
	nodes = {}
	for nid in parsed.get("nodes", {}).keys():
		var nd: Dictionary = parsed["nodes"][nid]
		var pa: Array = nd.get("pos", [200, 200])
		nd["pos"] = Vector2(float(pa[0]), float(pa[1]))
		nd["steam_buf"] = int(nd.get("steam_buf", 0))
		nd["eu_buf"] = float(nd.get("eu_buf", 0.0))
		nodes[str(nid)] = nd
	wires = parsed.get("wires", [])
	for w in wires:
		if str(w.get("resource", "")) == "lv_eu":
			w["resource"] = "eu"
	selected_node_id = ""
	_prev_stock = stock.duplicate()
	var saved_unix: int = int(parsed.get("saved_unix", 0))
	var offline_msg := ""
	if saved_unix > 0 and not nodes.is_empty():
		var elapsed: int = int(Time.get_unix_time_from_system()) - saved_unix
		if elapsed >= 15:
			var sim_catchup: int = mini(elapsed, 1800) # Cap at 30 min safe deterministic catch-up
			var steps: int = clampi(int(float(sim_catchup) / 5.0), 1, 360)
			var step_dt: float = float(sim_catchup) / float(steps)
			for _i in range(steps):
				_step(step_dt, false)
			_prev_stock = stock.duplicate()
			offline_msg = "（离线结算 %d 秒产能！）" % sim_catchup
	graph_changed.emit()
	state_changed.emit()
	node_selected.emit("")
	toast_message.emit("已读取本地节点画布存档！" + offline_msg)
	return true


func export_blueprint_string(node_ids: Array) -> String:
	var valid_ids: Array = []
	for raw_id in node_ids:
		var nid: String = str(raw_id)
		if nodes.has(nid) and not valid_ids.has(nid):
			valid_ids.append(nid)
	if valid_ids.is_empty():
		return ""
	var cx := 0.0
	var cy := 0.0
	for nid in valid_ids:
		var p: Vector2 = nodes[nid]["pos"]
		cx += p.x
		cy += p.y
	cx /= float(valid_ids.size())
	cy /= float(valid_ids.size())
	var id_to_idx: Dictionary = {}
	var bp_nodes: Array = []
	for i in range(valid_ids.size()):
		var nid: String = str(valid_ids[i])
		id_to_idx[nid] = i
		var nd: Dictionary = nodes[nid]
		var p: Vector2 = nd["pos"]
		bp_nodes.append({
			"kind": str(nd["kind"]),
			"ref_id": str(nd["ref_id"]),
			"dx": snappedf(p.x - cx, 16.0),
			"dy": snappedf(p.y - cy, 16.0),
			"recipe_id": str(nd.get("recipe_id", "")),
		})
	var bp_wires: Array = []
	for w in wires:
		var fn: String = str(w["from_node"])
		var tn: String = str(w["to_node"])
		if id_to_idx.has(fn) and id_to_idx.has(tn):
			bp_wires.append({
				"fi": int(id_to_idx[fn]),
				"fp": str(w["from_port"]),
				"ti": int(id_to_idx[tn]),
				"tp": str(w["to_port"]),
			})
	return "GTLBP1:" + JSON.stringify({"v": 1, "nodes": bp_nodes, "wires": bp_wires})


func paste_blueprint_string(bp_str: String, anchor_world: Vector2) -> Array:
	var txt := bp_str.strip_edges()
	if not txt.begins_with("GTLBP1:"):
		toast_message.emit("剪贴板中未检测到 GTL 蓝图（请先框选节点按 Ctrl+C 复制）")
		return []
	var parsed: Variant = JSON.parse_string(txt.substr(7))
	if typeof(parsed) != TYPE_DICTIONARY:
		toast_message.emit("蓝图格式损坏，无法粘贴")
		return []
	var bp_nodes: Array = parsed.get("nodes", [])
	if bp_nodes.is_empty():
		return []

	# 1. Verify all tech gates & sum combined material cost
	var total_cost: Dictionary = {}
	for bn_raw in bp_nodes:
		var bn: Dictionary = bn_raw
		var kind: String = str(bn.get("kind", ""))
		var ref_id: String = str(bn.get("ref_id", ""))
		if kind == "building":
			if not GTData.buildings_by_id.has(ref_id):
				toast_message.emit("蓝图包含未知设备：" + ref_id)
				return []
			var b: Dictionary = GTData.buildings_by_id[ref_id]
			var gate: String = str(b.get("gate", ""))
			if not is_tech_unlocked(gate):
				toast_message.emit("蓝图需先解锁科技：" + str(GTData.techs_by_id.get(gate, {}).get("name", gate)))
				return []
			for k in b.get("cost", {}).keys():
				total_cost[str(k)] = int(total_cost.get(str(k), 0)) + int(b["cost"][k])
		elif kind == "deposit":
			total_cost["iron_ingot"] = int(total_cost.get("iron_ingot", 0)) + 4
			total_cost["wood"] = int(total_cost.get("wood", 0)) + 4
		elif kind == "hub_out" or kind == "hub_out_fluid":
			total_cost["iron_ingot"] = int(total_cost.get("iron_ingot", 0)) + 2
			total_cost["wood"] = int(total_cost.get("wood", 0)) + 2
		elif kind == "hub_in":
			total_cost["iron_ingot"] = int(total_cost.get("iron_ingot", 0)) + 3
			total_cost["wood"] = int(total_cost.get("wood", 0)) + 3
		elif kind == "circuit_ctrl":
			total_cost["iron_ingot"] = int(total_cost.get("iron_ingot", 0)) + 2
			total_cost["copper_ingot"] = int(total_cost.get("copper_ingot", 0)) + 2
		elif kind == "splitter" or kind == "merger":
			total_cost["iron_ingot"] = int(total_cost.get("iron_ingot", 0)) + 3
			total_cost["wood"] = int(total_cost.get("wood", 0)) + 2

	if not has_cost(total_cost):
		toast_message.emit("粘贴蓝图材料不足：" + GTData.format_qty(total_cost))
		return []

	# 2. Pay total cost & stamp nodes + recipes + internal wires
	pay_cost(total_cost)
	var spawned_ids: Array = []
	for bn_raw in bp_nodes:
		var bn: Dictionary = bn_raw
		var kind: String = str(bn.get("kind", ""))
		var ref_id: String = str(bn.get("ref_id", ""))
		var pos := Vector2(
			snappedf(anchor_world.x + float(bn.get("dx", 0.0)), 16.0),
			snappedf(anchor_world.y + float(bn.get("dy", 0.0)), 16.0)
		)
		var nd := _create_node_free(kind, ref_id, pos)
		var rid: String = str(bn.get("recipe_id", ""))
		if rid != "" and GTData.recipes_by_id.has(rid):
			var rec_d: Dictionary = GTData.recipes_by_id[rid]
			if is_tech_unlocked(str(rec_d.get("gate", ""))):
				nd["recipe_id"] = rid
		spawned_ids.append(str(nd["id"]))

	var wire_cnt := 0
	for bw_raw in parsed.get("wires", []):
		var bw: Dictionary = bw_raw
		var fi: int = int(bw.get("fi", -1))
		var ti: int = int(bw.get("ti", -1))
		if fi >= 0 and fi < spawned_ids.size() and ti >= 0 and ti < spawned_ids.size():
			if connect_wire(str(spawned_ids[fi]), str(bw.get("fp", "")), str(spawned_ids[ti]), str(bw.get("tp", ""))):
				wire_cnt += 1

	selected_node_id = str(spawned_ids[0])
	GTSfx.play_sfx("place")
	graph_changed.emit()
	state_changed.emit()
	node_selected.emit(selected_node_id)
	toast_message.emit("已粘贴产线蓝图：%d 个节点 + %d 条连线！" % [spawned_ids.size(), wire_cnt])
	return spawned_ids


func auto_layout_graph() -> void:
	## Kahn-style topological left-to-right schematic organizer (zero card overlap, 16px snap).
	if nodes.is_empty():
		return
	var in_deg: Dictionary = {}
	var adj: Dictionary = {}
	for nid in nodes.keys():
		var s: String = str(nid)
		in_deg[s] = 0
		adj[s] = []
	for w in wires:
		var fn: String = str(w["from_node"])
		var tn: String = str(w["to_node"])
		if nodes.has(fn) and nodes.has(tn) and fn != tn:
			var arr: Array = adj[fn]
			if not arr.has(tn):
				arr.append(tn)
				in_deg[tn] = int(in_deg[tn]) + 1

	var layer: Dictionary = {}
	var queue: Array = []
	for nid in nodes.keys():
		var s: String = str(nid)
		if int(in_deg[s]) == 0:
			layer[s] = 0
			queue.append(s)

	var head := 0
	var max_layer := 0
	while head < queue.size():
		var u: String = str(queue[head])
		head += 1
		var lu: int = int(layer[u])
		for v_raw in adj[u]:
			var v: String = str(v_raw)
			var lv: int = maxi(int(layer.get(v, 0)), lu + 1)
			layer[v] = lv
			max_layer = maxi(max_layer, lv)
			in_deg[v] = int(in_deg[v]) - 1
			if int(in_deg[v]) == 0:
				queue.append(v)

	# Any nodes in feedback loops get placed cleanly after visited layers
	for nid in nodes.keys():
		var s: String = str(nid)
		if not layer.has(s):
			layer[s] = max_layer
	# Push warehouse hub sinks to the rightmost column
	for nid in nodes.keys():
		var s: String = str(nid)
		var nd: Dictionary = nodes[s]
		if str(nd["kind"]) == "building" and str(nd["ref_id"]) == "hub":
			layer[s] = maxi(int(layer[s]), max_layer)

	var cols: Dictionary = {}
	for nid in nodes.keys():
		var s: String = str(nid)
		var col: int = int(layer[s])
		if not cols.has(col):
			cols[col] = []
		var clist: Array = cols[col]
		clist.append(s)

	var prev_positions: Dictionary = {}
	for nid in nodes.keys():
		prev_positions[str(nid)] = Vector2(nodes[nid]["pos"])

	var col_keys: Array = cols.keys()
	col_keys.sort()
	for c_raw in col_keys:
		var col: int = int(c_raw)
		var clist: Array = cols[col]
		clist.sort_custom(func(a: String, b: String) -> bool: return Vector2(nodes[a]["pos"]).y < Vector2(nodes[b]["pos"]).y)
		var cur_y := 80.0
		var x_pos := snappedf(80.0 + float(col) * 336.0, 16.0)
		for nid_raw in clist:
			var nid: String = str(nid_raw)
			var nd: Dictionary = nodes[nid]
			nd["pos"] = Vector2(x_pos, snappedf(cur_y, 16.0))
			var ports := get_node_ports(nd)
			var rows: int = maxi(1, maxi(ports["inputs"].size(), ports["outputs"].size()))
			var h: float = 36.0 + float(rows) * 26.0 + 34.0
			cur_y += h + 32.0

	GTSfx.play_sfx("click")
	graph_changed.emit()
	state_changed.emit()
	layout_animated.emit(prev_positions)
	toast_message.emit("已按产线拓扑结构自动整理 %d 个节点" % nodes.size())
