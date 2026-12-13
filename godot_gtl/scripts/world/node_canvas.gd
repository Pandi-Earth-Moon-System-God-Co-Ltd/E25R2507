extends Node2D
## Industrial Schematic Node-Wiring Canvas with Tactile Rendering & Motion.
## - Smooth damped zoom-to-cursor & camera glide
## - Physical dual-pass typed conduits (moving item icons, fluid slugs, steam puffs, EU dashes)
## - 60 FPS interpolated progress bars, rotating mechanical gears, craft popups & spark/steam VFX
## - Smooth topological layout glide on auto-layout (L)

signal tool_mode_changed(mode: String, kind: String, ref_id: String)
signal empty_right_click

const GTTheme = preload("res://scripts/ui/gt_theme.gd")

const NODE_W := 264.0
const HEADER_H := 38.0
const PORT_ROW_H := 28.0
const FOOTER_H := 36.0
const SOCKET_R := 7.5
const SNAP := 16.0

const CHANNEL_COLORS := {
	"item": Color(0.93, 0.57, 0.14, 1.0),
	"fluid": Color(0.22, 0.56, 0.88, 1.0),
	"steam": Color(0.46, 0.56, 0.68, 1.0),
	"eu": Color(0.92, 0.68, 0.08, 1.0),
	"circuit": Color(0.56, 0.34, 0.88, 1.0),
}

var _sb_card: StyleBoxFlat
var _sb_hdr: StyleBoxFlat
var _sb_icon_bay: StyleBoxFlat
var _sb_bar_bg: StyleBoxFlat
var _sb_bar_fill: StyleBoxFlat
var _sb_pill: StyleBoxFlat

@onready var cam: Camera2D = $Camera2D

var _anim_t: float = 0.0
var _panning: bool = false
var _pan_last: Vector2 = Vector2.ZERO
var _pan_dist: float = 0.0

# Smooth camera targets
var _target_cam_pos: Vector2 = Vector2(540, 340)
var _target_zoom: float = 1.0
var _cam_gliding: bool = false

var _dragging_node: String = ""
var _drag_offset: Vector2 = Vector2.ZERO
var _selected_nodes: Array = []
var _drag_offsets: Dictionary = {}
var _box_selecting: bool = false
var _box_start: Vector2 = Vector2.ZERO
var _box_end: Vector2 = Vector2.ZERO

# Wiring drag state
var _wiring: bool = false
var _wire_src_node: String = ""
var _wire_src_port: String = ""
var _wire_src_is_out: bool = true
var _wire_src_channel: String = "item"
var _wire_src_resource: String = ""
var _mouse_world: Vector2 = Vector2.ZERO
var _hover_wire_id: String = ""
var _hover_node_id: String = ""

# Placement / dismantle cursor mode & menu input guard
var input_enabled: bool = true
var tool_mode: String = "normal" # "normal" | "place" | "dismantle"
var place_kind: String = ""      # "building" | "deposit" | "hub_out"
var place_ref_id: String = ""

# 60 FPS animation & VFX state
var _vis_pos: Dictionary = {}          # nid -> Vector2 (smooth layout glide)
var _vis_progress: Dictionary = {}     # nid -> float (0..1 smooth fill)
var _spawn_anims: Dictionary = {}      # nid -> float (0..1 pop-in progress)
var _craft_flash: Dictionary = {}      # nid -> float (1..0 decay on craft)
var _last_popup_t: Dictionary = {}     # nid -> float (throttle floating popups)
var _particles: Array = []             # Array[Dictionary]
var _popups: Array = []                # Array[Dictionary]
var _ambient_accum: float = 0.0
var _wire_phase: float = 0.0
var _circuit_sticker_rects: Dictionary = {} # nid -> Rect2 (clickable 1~12 sticker on circuit_ctrl cards)


func arm_place(kind: String, ref_id: String) -> void:
	if tool_mode == "place" and place_kind == kind and place_ref_id == ref_id:
		clear_tool_mode()
		return
	tool_mode = "place"
	place_kind = kind
	place_ref_id = ref_id
	_wiring = false
	_dragging_node = ""
	tool_mode_changed.emit(tool_mode, place_kind, place_ref_id)
	queue_redraw()


func toggle_dismantle() -> void:
	if tool_mode == "dismantle":
		clear_tool_mode()
		return
	tool_mode = "dismantle"
	place_kind = ""
	place_ref_id = ""
	_wiring = false
	_dragging_node = ""
	tool_mode_changed.emit(tool_mode, "", "")
	GTSim.toast_message.emit("拆除模式：左键点击节点或连线即可拆除 · 右键/Esc 退出")
	queue_redraw()


func clear_tool_mode() -> void:
	if tool_mode == "normal":
		return
	tool_mode = "normal"
	place_kind = ""
	place_ref_id = ""
	tool_mode_changed.emit(tool_mode, "", "")
	queue_redraw()


func _ready() -> void:
	_init_card_styles()
	cam.position = Vector2(540, 340)
	cam.zoom = Vector2(1.0, 1.0)
	_target_cam_pos = cam.position
	_target_zoom = 1.0
	GTSim.graph_changed.connect(_on_graph_changed)
	GTSim.state_changed.connect(queue_redraw)
	GTSim.node_spawned.connect(_on_node_spawned)
	GTSim.node_deleted.connect(_on_node_deleted)
	GTSim.node_crafted.connect(_on_node_crafted)
	GTSim.wire_connected.connect(_on_wire_connected)
	GTSim.layout_animated.connect(_on_layout_animated)
	GTData.theme_changed.connect(queue_redraw)
	_sync_vis_positions_immediate()


func _sync_vis_positions_immediate() -> void:
	_vis_pos.clear()
	for nid in GTSim.nodes.keys():
		_vis_pos[str(nid)] = Vector2(GTSim.nodes[nid]["pos"])


func _on_graph_changed() -> void:
	# Clean stale visual caches and initialize newly appearing nodes
	var stale: Array = []
	for k in _vis_pos.keys():
		if not GTSim.nodes.has(k):
			stale.append(k)
	for k in stale:
		_vis_pos.erase(k)
		_vis_progress.erase(k)
		_spawn_anims.erase(k)
		_craft_flash.erase(k)
	for nid in GTSim.nodes.keys():
		var s: String = str(nid)
		if not _vis_pos.has(s):
			_vis_pos[s] = Vector2(GTSim.nodes[s]["pos"])
	queue_redraw()


func _on_node_spawned(nid: String) -> void:
	_spawn_anims[nid] = 0.0
	if GTSim.nodes.has(nid):
		var r := _node_rect(GTSim.nodes[nid])
		_vis_pos[nid] = r.position
		_spawn_ring(r.get_center(), GTTheme.ACCENT_AMBER, 16.0, 68.0, 0.28)
		_spawn_sparks(r.get_center(), GTTheme.ACCENT_AMBER, 8, 90.0)


func _on_node_deleted(pos: Vector2, height: float) -> void:
	var c := pos + Vector2(NODE_W * 0.5, height * 0.5)
	_spawn_ring(c, GTTheme.ACCENT_DANGER, 14.0, 74.0, 0.30)
	_spawn_debris(c, 14)


func _on_wire_connected(from_node: String, from_port: String, to_node: String, to_port: String, channel: String) -> void:
	var col: Color = CHANNEL_COLORS.get(channel, GTTheme.ACCENT_AMBER)
	var p0 := _find_socket_world_pos(from_node, from_port, true)
	var p1 := _find_socket_world_pos(to_node, to_port, false)
	_spawn_ring(p0, col, 4.0, 22.0, 0.24)
	_spawn_ring(p1, col, 4.0, 22.0, 0.24)
	_spawn_sparks(p1, col, 5, 65.0)


func _on_layout_animated(prev_positions: Dictionary) -> void:
	for nid in prev_positions.keys():
		var s: String = str(nid)
		if GTSim.nodes.has(s):
			_vis_pos[s] = Vector2(prev_positions[s])


func _on_node_crafted(nid: String, outputs: Dictionary) -> void:
	if not GTSim.nodes.has(nid):
		return
	_craft_flash[nid] = 1.0
	_vis_progress[nid] = 0.0
	var nd: Dictionary = GTSim.nodes[nid]
	var r := _node_rect(nd)
	if not _is_rect_in_view(r):
		return

	# Subtle spark burst near output edge
	var out_anchor := Vector2(r.end.x - 18.0, r.position.y + HEADER_H * 0.5)
	_spawn_sparks(out_anchor, GTTheme.ACCENT_AMBER, 4, 52.0)

	# Throttled crisp production readout popup (+count item)
	var last_t: float = float(_last_popup_t.get(nid, -10.0))
	if _anim_t - last_t < 0.65 or _popups.size() >= 24:
		return
	_last_popup_t[nid] = _anim_t
	var first_id: String = ""
	var first_cnt: int = 0
	for k in outputs.keys():
		first_id = str(k)
		first_cnt = int(outputs[k])
		break
	if first_id != "" and first_cnt > 0:
		var extra: String = " 等" if outputs.size() > 1 else ""
		_popups.append({
			"pos": Vector2(r.position.x + NODE_W * 0.5, r.position.y - 4.0),
			"item_id": first_id,
			"text": "+%d %s%s" % [first_cnt, GTData.item_name(first_id).left(7), extra],
			"age": 0.0,
			"life": 0.95,
		})


func _is_rect_in_view(r: Rect2) -> bool:
	var vp := get_viewport_rect().size / cam.zoom
	var view_rect := Rect2(cam.position - vp * 0.6, vp * 1.2)
	return view_rect.intersects(r)


func _spawn_ring(pos: Vector2, col: Color, r0: float, r1: float, life: float) -> void:
	if _particles.size() >= 180:
		return
	_particles.append({
		"kind": "ring",
		"pos": pos,
		"col": col,
		"r0": r0,
		"r1": r1,
		"age": 0.0,
		"life": life,
	})


func _spawn_sparks(pos: Vector2, col: Color, count: int, speed: float) -> void:
	for _i in range(count):
		if _particles.size() >= 180:
			break
		var ang := randf() * TAU
		var spd := randf_range(speed * 0.45, speed)
		_particles.append({
			"kind": "spark",
			"pos": pos,
			"vel": Vector2(cos(ang), sin(ang)) * spd,
			"col": col,
			"age": 0.0,
			"life": randf_range(0.22, 0.42),
		})


func _spawn_steam_puff(pos: Vector2) -> void:
	if _particles.size() >= 180:
		return
	_particles.append({
		"kind": "steam",
		"pos": pos + Vector2(randf_range(-8.0, 8.0), 0.0),
		"vel": Vector2(randf_range(-10.0, 10.0), randf_range(-26.0, -16.0)),
		"r0": randf_range(3.0, 5.0),
		"r1": randf_range(11.0, 16.0),
		"age": 0.0,
		"life": randf_range(0.65, 1.05),
	})


func _spawn_debris(pos: Vector2, count: int) -> void:
	for _i in range(count):
		if _particles.size() >= 180:
			break
		var ang := randf() * TAU
		var spd := randf_range(50.0, 160.0)
		_particles.append({
			"kind": "debris",
			"pos": pos + Vector2(randf_range(-24.0, 24.0), randf_range(-14.0, 14.0)),
			"vel": Vector2(cos(ang), sin(ang)) * spd,
			"sz": randf_range(3.0, 5.5),
			"col": GTTheme.ACCENT_AMBER if randf() < 0.35 else GTTheme.BORDER_STRONG,
			"age": 0.0,
			"life": randf_range(0.30, 0.55),
		})


func get_view_center_world() -> Vector2:
	return cam.position


func get_selected_node_ids() -> Array:
	if not _selected_nodes.is_empty():
		return _selected_nodes.duplicate()
	if GTSim.selected_node_id != "" and GTSim.nodes.has(GTSim.selected_node_id):
		return [GTSim.selected_node_id]
	return []


func select_nodes(ids: Array) -> void:
	_selected_nodes = ids.duplicate()
	queue_redraw()


func focus_world(pos: Vector2) -> void:
	_target_cam_pos = pos
	_cam_gliding = true


func fit_all_nodes() -> void:
	if GTSim.nodes.is_empty():
		_target_cam_pos = Vector2(540, 340)
		_target_zoom = 1.0
		_cam_gliding = true
		return
	var min_x := INF
	var min_y := INF
	var max_x := -INF
	var max_y := -INF
	for nid in GTSim.nodes.keys():
		var r := _node_rect_logical(GTSim.nodes[nid])
		min_x = minf(min_x, r.position.x)
		min_y = minf(min_y, r.position.y)
		max_x = maxf(max_x, r.end.x)
		max_y = maxf(max_y, r.end.y)
	_target_cam_pos = Vector2((min_x + max_x) * 0.5, (min_y + max_y) * 0.5)
	var vp := get_viewport_rect().size
	var zx: float = (vp.x * 0.72) / maxf(400.0, max_x - min_x + 120.0)
	var zy: float = (vp.y * 0.68) / maxf(300.0, max_y - min_y + 120.0)
	_target_zoom = clampf(minf(zx, zy), 0.35, 1.15)
	_cam_gliding = true
	GTSfx.play_sfx("click")
	queue_redraw()


func _process(delta: float) -> void:
	_anim_t += delta
	if not GTSim.paused:
		_wire_phase += delta

	# 1. Keyboard WASD pan
	if input_enabled:
		var focus_owner := get_viewport().gui_get_focus_owner()
		if not (focus_owner is LineEdit or focus_owner is TextEdit):
			var move := Vector2.ZERO
			if Input.is_key_pressed(KEY_W) or Input.is_key_pressed(KEY_UP):
				move.y -= 1.0
			if Input.is_key_pressed(KEY_S) or Input.is_key_pressed(KEY_DOWN):
				move.y += 1.0
			if Input.is_key_pressed(KEY_A) or Input.is_key_pressed(KEY_LEFT):
				move.x -= 1.0
			if Input.is_key_pressed(KEY_D) or Input.is_key_pressed(KEY_RIGHT):
				move.x += 1.0
			if move != Vector2.ZERO:
				var shift := move.normalized() * (620.0 / cam.zoom.x) * delta
				cam.position += shift
				_target_cam_pos = cam.position
				_cam_gliding = false

	# 2. Smooth camera glide & zoom damping
	var cam_k := 1.0 - exp(-14.0 * delta)
	if absf(cam.zoom.x - _target_zoom) > 0.0008:
		var nz := lerpf(cam.zoom.x, _target_zoom, cam_k)
		cam.zoom = Vector2(nz, nz)
	else:
		cam.zoom = Vector2(_target_zoom, _target_zoom)
	if _cam_gliding:
		cam.position = cam.position.lerp(_target_cam_pos, cam_k)
		if cam.position.distance_to(_target_cam_pos) < 0.6:
			cam.position = _target_cam_pos
			_cam_gliding = false

	# 3. Smooth node layout glide + 60 FPS progress bar interpolation + spawn/craft animations
	var pos_k := 1.0 - exp(-15.0 * delta)
	for nid_raw in GTSim.nodes.keys():
		var nid: String = str(nid_raw)
		var nd: Dictionary = GTSim.nodes[nid]
		var goal_p: Vector2 = nd["pos"]
		if not _vis_pos.has(nid) or _dragging_node == nid or (_dragging_node != "" and _selected_nodes.has(nid)):
			_vis_pos[nid] = goal_p
		else:
			var cur_p: Vector2 = _vis_pos[nid]
			if cur_p.distance_squared_to(goal_p) > 0.25:
				_vis_pos[nid] = cur_p.lerp(goal_p, pos_k)
			else:
				_vis_pos[nid] = goal_p

		# Smooth progress interpolation between 5Hz ticks
		var dur := _node_cycle_duration(nd)
		var sim_pct := clampf(float(nd.get("progress", 0.0)) / maxf(0.15, dur), 0.0, 1.0)
		var cur_pct: float = float(_vis_progress.get(nid, sim_pct))
		if bool(nd.get("active", false)) and not GTSim.paused:
			if sim_pct < cur_pct - 0.35:
				cur_pct = sim_pct
			else:
				var predicted := minf(1.0, cur_pct + delta / maxf(0.15, dur))
				cur_pct = lerpf(predicted, sim_pct, 0.22)
		else:
			cur_pct = lerpf(cur_pct, sim_pct, 0.25)
		_vis_progress[nid] = clampf(cur_pct, 0.0, 1.0)

	var done_spawns: Array = []
	for k in _spawn_anims.keys():
		var v: float = float(_spawn_anims[k]) + delta / 0.20
		if v >= 1.0:
			done_spawns.append(k)
		else:
			_spawn_anims[k] = v
	for k in done_spawns:
		_spawn_anims.erase(k)

	var done_flashes: Array = []
	for k in _craft_flash.keys():
		var v: float = float(_craft_flash[k]) - delta / 0.34
		if v <= 0.0:
			done_flashes.append(k)
		else:
			_craft_flash[k] = v
	for k in done_flashes:
		_craft_flash.erase(k)

	# 4. Ambient steam puffs on active boilers / steam machines
	if not GTSim.paused:
		_ambient_accum += delta
		if _ambient_accum >= 0.28:
			_ambient_accum = 0.0
			for nid_raw in GTSim.nodes.keys():
				var nd: Dictionary = GTSim.nodes[nid_raw]
				if not bool(nd.get("active", false)) or str(nd["kind"]) != "building":
					continue
				var b: Dictionary = GTData.buildings_by_id.get(nd["ref_id"], {})
				var bkind: String = str(b.get("kind", ""))
				var grp: String = str(b.get("group", ""))
				if bkind == "boiler" or grp == "ulv":
					var r := _node_rect(nd)
					if _is_rect_in_view(r) and randf() < 0.45:
						_spawn_steam_puff(Vector2(r.position.x + 22.0, r.position.y + 4.0))

	# 5. Update particles & floating production popups
	_update_vfx(delta)
	queue_redraw()


func _update_vfx(delta: float) -> void:
	var kept_p: Array = []
	for p_raw in _particles:
		var p: Dictionary = p_raw
		p["age"] = float(p["age"]) + delta
		if float(p["age"]) >= float(p["life"]):
			continue
		var kind: String = str(p["kind"])
		if kind == "spark" or kind == "debris":
			var vel: Vector2 = p["vel"]
			vel.y += (160.0 if kind == "debris" else 85.0) * delta
			vel *= (1.0 - minf(0.9, 2.4 * delta))
			p["vel"] = vel
			p["pos"] = Vector2(p["pos"]) + vel * delta
		elif kind == "steam":
			p["pos"] = Vector2(p["pos"]) + Vector2(p["vel"]) * delta
		kept_p.append(p)
	_particles = kept_p

	var kept_pop: Array = []
	for pop_raw in _popups:
		var pop: Dictionary = pop_raw
		pop["age"] = float(pop["age"]) + delta
		if float(pop["age"]) >= float(pop["life"]):
			continue
		pop["pos"] = Vector2(pop["pos"]) + Vector2(0.0, -24.0 * delta)
		kept_pop.append(pop)
	_popups = kept_pop


func _node_cycle_duration(nd: Dictionary) -> float:
	if str(nd["kind"]) == "deposit":
		return 1.2
	var rid: String = str(nd.get("recipe_id", ""))
	if rid != "" and GTData.recipes_by_id.has(rid):
		var rec_d: Dictionary = GTData.recipes_by_id[rid]
		var oc: float = GTSim.get_machine_overclock(nd, rec_d)
		return maxf(0.25, float(rec_d.get("seconds", 2.0)) / oc)
	return 1.5


func _node_display_pos(nd: Dictionary) -> Vector2:
	var nid: String = str(nd["id"])
	var base_p: Vector2 = _vis_pos.get(nid, Vector2(nd["pos"]))
	if _spawn_anims.has(nid):
		var t: float = float(_spawn_anims[nid])
		var ease_out: float = 1.0 - pow(1.0 - t, 3.0)
		base_p.y -= (1.0 - ease_out) * 8.0
	return base_p


func _node_rect_logical(nd: Dictionary) -> Rect2:
	var ports := GTSim.get_node_ports(nd)
	var rows: int = maxi(1, maxi(ports["inputs"].size(), ports["outputs"].size()))
	var h := HEADER_H + rows * PORT_ROW_H + FOOTER_H
	var p: Vector2 = nd["pos"]
	return Rect2(p.x, p.y, NODE_W, h)


func _node_rect(nd: Dictionary) -> Rect2:
	var ports := GTSim.get_node_ports(nd)
	var rows: int = maxi(1, maxi(ports["inputs"].size(), ports["outputs"].size()))
	var h := HEADER_H + rows * PORT_ROW_H + FOOTER_H
	var p := _node_display_pos(nd)
	return Rect2(p.x, p.y, NODE_W, h)


func _socket_pos(nd: Dictionary, port_idx: int, is_output: bool) -> Vector2:
	var p := _node_display_pos(nd)
	var x := (p.x + NODE_W) if is_output else p.x
	var y := p.y + HEADER_H + (port_idx + 0.5) * PORT_ROW_H
	return Vector2(x, y)


func _find_socket_world_pos(node_id: String, port_id: String, is_output: bool) -> Vector2:
	if not GTSim.nodes.has(node_id):
		return Vector2.ZERO
	var nd: Dictionary = GTSim.nodes[node_id]
	var ports := GTSim.get_node_ports(nd)
	var list: Array = ports["outputs"] if is_output else ports["inputs"]
	for i in range(list.size()):
		if list[i]["id"] == port_id:
			return _socket_pos(nd, i, is_output)
	return _node_rect(nd).get_center()


func _hit_socket(wpos: Vector2) -> Dictionary:
	var nids: Array = GTSim.nodes.keys()
	for idx in range(nids.size() - 1, -1, -1):
		var nid: String = str(nids[idx])
		var nd: Dictionary = GTSim.nodes[nid]
		var ports := GTSim.get_node_ports(nd)
		for i in range(ports["outputs"].size()):
			if wpos.distance_to(_socket_pos(nd, i, true)) <= SOCKET_R + 7.0:
				return {"node_id": nid, "port": ports["outputs"][i], "is_output": true}
		for i in range(ports["inputs"].size()):
			if wpos.distance_to(_socket_pos(nd, i, false)) <= SOCKET_R + 7.0:
				return {"node_id": nid, "port": ports["inputs"][i], "is_output": false}
	return {}


func _hit_node(wpos: Vector2) -> String:
	var nids: Array = GTSim.nodes.keys()
	for idx in range(nids.size() - 1, -1, -1):
		var nid: String = str(nids[idx])
		if _node_rect(GTSim.nodes[nid]).has_point(wpos):
			return nid
	return ""


func _sample_bezier(p0: Vector2, p3: Vector2, t: float) -> Vector2:
	var span := maxf(65.0, absf(p3.x - p0.x) * 0.48)
	var p1 := p0 + Vector2(span, 0.0)
	var p2 := p3 - Vector2(span, 0.0)
	var u := 1.0 - t
	return u * u * u * p0 + 3.0 * u * u * t * p1 + 3.0 * u * t * t * p2 + t * t * t * p3


func _sample_bezier_tangent(p0: Vector2, p3: Vector2, t: float) -> Vector2:
	var span := maxf(65.0, absf(p3.x - p0.x) * 0.48)
	var p1 := p0 + Vector2(span, 0.0)
	var p2 := p3 - Vector2(span, 0.0)
	var u := 1.0 - t
	var d := 3.0 * u * u * (p1 - p0) + 6.0 * u * t * (p2 - p1) + 3.0 * t * t * (p3 - p2)
	return d.normalized() if d.length_squared() > 0.0001 else Vector2.RIGHT


func _hit_wire(wpos: Vector2) -> String:
	var best_id := ""
	var best_d := 11.0
	for w in GTSim.wires:
		var p0 := _find_socket_world_pos(w["from_node"], w["from_port"], true)
		var p3 := _find_socket_world_pos(w["to_node"], w["to_port"], false)
		for i in range(1, 20):
			var pt := _sample_bezier(p0, p3, float(i) / 20.0)
			var d := wpos.distance_to(pt)
			if d < best_d:
				best_d = d
				best_id = str(w["id"])
	return best_id


func _zoom_toward_mouse(factor: float, mouse_screen: Vector2) -> void:
	var vp_half := get_viewport_rect().size * 0.5
	var world_before := _target_cam_pos + (mouse_screen - vp_half) / _target_zoom
	_target_zoom = clampf(_target_zoom * factor, 0.32, 2.10)
	_target_cam_pos = world_before - (mouse_screen - vp_half) / _target_zoom
	_cam_gliding = true


func _unhandled_input(event: InputEvent) -> void:
	if not input_enabled:
		return
	if event is InputEventMouseMotion:
		var mm := event as InputEventMouseMotion
		_mouse_world = get_global_mouse_position()
		if _panning:
			var delta := mm.position - _pan_last
			_pan_dist += delta.length()
			cam.position -= delta / cam.zoom
			_target_cam_pos = cam.position
			_cam_gliding = false
			_pan_last = mm.position
			get_viewport().set_input_as_handled()
			return
		if _dragging_node != "" and GTSim.nodes.has(_dragging_node):
			if _selected_nodes.size() > 1 and _selected_nodes.has(_dragging_node):
				for snid in _selected_nodes:
					var sid: String = str(snid)
					if GTSim.nodes.has(sid) and _drag_offsets.has(sid):
						var off: Vector2 = _drag_offsets[sid]
						var tpos := _mouse_world - off
						tpos.x = snappedf(tpos.x, SNAP)
						tpos.y = snappedf(tpos.y, SNAP)
						GTSim.nodes[sid]["pos"] = tpos
						_vis_pos[sid] = tpos
			else:
				var target := _mouse_world - _drag_offset
				target.x = snappedf(target.x, SNAP)
				target.y = snappedf(target.y, SNAP)
				GTSim.nodes[_dragging_node]["pos"] = target
				_vis_pos[_dragging_node] = target
			get_viewport().set_input_as_handled()
			return
		if _box_selecting:
			_box_end = _mouse_world
			get_viewport().set_input_as_handled()
			return
		_hover_wire_id = "" if _wiring else _hit_wire(_mouse_world)
		_hover_node_id = "" if _wiring else _hit_node(_mouse_world)

	elif event is InputEventMouseButton:
		var mb := event as InputEventMouseButton
		_mouse_world = get_global_mouse_position()
		if mb.button_index == MOUSE_BUTTON_WHEEL_UP and mb.pressed:
			_zoom_toward_mouse(1.14, mb.position)
			get_viewport().set_input_as_handled()
		elif mb.button_index == MOUSE_BUTTON_WHEEL_DOWN and mb.pressed:
			_zoom_toward_mouse(1.0 / 1.14, mb.position)
			get_viewport().set_input_as_handled()
		elif mb.button_index == MOUSE_BUTTON_MIDDLE or mb.button_index == MOUSE_BUTTON_RIGHT:
			if mb.pressed:
				_panning = true
				_pan_dist = 0.0
				_pan_last = mb.position
			else:
				var short_click := _pan_dist < 8.0
				_panning = false
				if short_click and mb.button_index == MOUSE_BUTTON_RIGHT:
					if tool_mode != "normal":
						clear_tool_mode()
						return
					if _wiring:
						_wiring = false
						return
					var sock := _hit_socket(_mouse_world)
					if not sock.is_empty():
						var n := GTSim.disconnect_port_wires(sock["node_id"], sock["port"]["id"], sock["is_output"])
						if n > 0:
							GTSim.toast_message.emit("已断开端口上的 %d 条连线" % n)
						return
					var wid := _hit_wire(_mouse_world)
					if wid != "":
						GTSim.disconnect_wire(wid)
						GTSim.toast_message.emit("已切断连线")
						return
					empty_right_click.emit()
		elif mb.button_index == MOUSE_BUTTON_LEFT:
			if mb.pressed:
				if tool_mode == "place":
					var ppos := Vector2(snappedf(_mouse_world.x - NODE_W * 0.5, SNAP), snappedf(_mouse_world.y - HEADER_H * 0.5, SNAP))
					var spawned_id := ""
					if place_kind == "building":
						spawned_id = GTSim.spawn_building_node(place_ref_id, ppos)
					elif place_kind == "deposit":
						spawned_id = GTSim.spawn_deposit_node(place_ref_id, ppos)
					elif place_kind == "hub_out":
						spawned_id = GTSim.spawn_hub_out_node(place_ref_id, ppos)
					elif place_kind == "hub_out_fluid":
						spawned_id = GTSim.spawn_hub_out_fluid_node(place_ref_id, ppos)
					elif place_kind == "hub_in":
						spawned_id = GTSim.spawn_hub_in_node(place_ref_id, ppos)
					elif place_kind == "circuit_ctrl":
						spawned_id = GTSim.spawn_circuit_ctrl_node(int(place_ref_id), ppos)
					elif place_kind == "splitter":
						spawned_id = GTSim.spawn_splitter_node(place_ref_id, ppos)
					elif place_kind == "merger":
						spawned_id = GTSim.spawn_merger_node(place_ref_id, ppos)
					if spawned_id != "" and not Input.is_key_pressed(KEY_SHIFT):
						if not _can_afford_armed():
							clear_tool_mode()
					get_viewport().set_input_as_handled()
					return

				if tool_mode == "dismantle":
					var d_nid := _hit_node(_mouse_world)
					if d_nid != "":
						GTSim.delete_node(d_nid)
						get_viewport().set_input_as_handled()
						return
					var d_wid := _hit_wire(_mouse_world)
					if d_wid != "":
						GTSim.disconnect_wire(d_wid)
						GTSim.toast_message.emit("已切断连线")
						get_viewport().set_input_as_handled()
						return
					return

				var sock := _hit_socket(_mouse_world)
				if not sock.is_empty():
					_wiring = true
					_wire_src_node = sock["node_id"]
					_wire_src_port = sock["port"]["id"]
					_wire_src_is_out = sock["is_output"]
					_wire_src_channel = sock["port"]["channel"]
					_wire_src_resource = sock["port"]["resource"]
					get_viewport().set_input_as_handled()
					return

				# Check clickable 1~12 sticker on circuit_ctrl cards before starting drag
				for c_nid_raw in _circuit_sticker_rects.keys():
					var c_nid: String = str(c_nid_raw)
					var sr: Rect2 = _circuit_sticker_rects[c_nid]
					if sr.has_point(_mouse_world) and GTSim.nodes.has(c_nid):
						var rel_x: float = (_mouse_world.x - sr.position.x) / maxf(1.0, sr.size.x)
						GTSim.cycle_circuit_num(c_nid, -1 if rel_x < 0.35 else 1)
						GTSim.selected_node_id = c_nid
						GTSim.node_selected.emit(c_nid)
						get_viewport().set_input_as_handled()
						return

				var hit_id := _hit_node(_mouse_world)
				if hit_id != "":
					GTSim.selected_node_id = hit_id
					GTSim.node_selected.emit(hit_id)
					_dragging_node = hit_id
					_drag_offset = _mouse_world - Vector2(GTSim.nodes[hit_id]["pos"])
					if not _selected_nodes.has(hit_id):
						_selected_nodes = [hit_id]
					_drag_offsets.clear()
					for snid in _selected_nodes:
						var sid: String = str(snid)
						if GTSim.nodes.has(sid):
							_drag_offsets[sid] = _mouse_world - Vector2(GTSim.nodes[sid]["pos"])
					get_viewport().set_input_as_handled()
				else:
					GTSim.selected_node_id = ""
					GTSim.node_selected.emit("")
					_selected_nodes.clear()
					_box_selecting = true
					_box_start = _mouse_world
					_box_end = _mouse_world
			else:
				if _wiring:
					var target := _hit_socket(_mouse_world)
					if not target.is_empty() and target["is_output"] != _wire_src_is_out:
						if _wire_src_is_out:
							GTSim.connect_wire(_wire_src_node, _wire_src_port, target["node_id"], target["port"]["id"])
						else:
							GTSim.connect_wire(target["node_id"], target["port"]["id"], _wire_src_node, _wire_src_port)
					_wiring = false
				if _box_selecting:
					_box_selecting = false
					var sel_rect := Rect2(_box_start, _box_end - _box_start).abs()
					if sel_rect.size.x > 10.0 and sel_rect.size.y > 10.0:
						_selected_nodes.clear()
						for nid in GTSim.nodes.keys():
							if sel_rect.intersects(_node_rect(GTSim.nodes[nid])):
								_selected_nodes.append(str(nid))
						if not _selected_nodes.is_empty():
							GTSim.selected_node_id = str(_selected_nodes[0])
							GTSim.node_selected.emit(GTSim.selected_node_id)
							GTSim.toast_message.emit("已框选 %d 个节点（可整体拖拽或按 Del 批量拆除）" % _selected_nodes.size())
				_dragging_node = ""

	elif event is InputEventKey and event.pressed and not event.echo:
		var focus_owner := get_viewport().gui_get_focus_owner()
		if focus_owner is LineEdit or focus_owner is TextEdit:
			return
		var kc := (event as InputEventKey).keycode
		if kc == KEY_ESCAPE:
			if tool_mode != "normal":
				clear_tool_mode()
			_wiring = false
			_dragging_node = ""
		elif kc == KEY_X:
			toggle_dismantle()
		elif kc == KEY_F:
			fit_all_nodes()
		elif kc == KEY_C and (event as InputEventKey).ctrl_pressed:
			var ids: Array = _selected_nodes.duplicate()
			if ids.is_empty() and GTSim.selected_node_id != "":
				ids = [GTSim.selected_node_id]
			var bp: String = GTSim.export_blueprint_string(ids)
			if bp != "":
				DisplayServer.clipboard_set(bp)
				GTSfx.play_sfx("click")
				GTSim.toast_message.emit("已复制 %d 个节点蓝图至剪贴板（按 Ctrl+V 粘贴）" % ids.size())
			else:
				GTSim.toast_message.emit("请先选中或框选节点，再按 Ctrl+C 复制蓝图")
			get_viewport().set_input_as_handled()
		elif kc == KEY_V and (event as InputEventKey).ctrl_pressed:
			var clip: String = DisplayServer.clipboard_get()
			var spawned: Array = GTSim.paste_blueprint_string(clip, get_global_mouse_position())
			if not spawned.is_empty():
				_selected_nodes = spawned
			get_viewport().set_input_as_handled()
		elif kc == KEY_DELETE:
			if _selected_nodes.size() > 1:
				var to_del: Array = _selected_nodes.duplicate()
				_selected_nodes.clear()
				var cnt := 0
				for snid in to_del:
					if GTSim.delete_node(str(snid)):
						cnt += 1
				if cnt > 0:
					GTSim.toast_message.emit("已批量拆除 %d 个节点并全额返还材料" % cnt)
			elif GTSim.selected_node_id != "":
				GTSim.delete_node(GTSim.selected_node_id)
				_selected_nodes.clear()


func _draw() -> void:
	var font := GTTheme.get_ui_font()
	_draw_blueprint_bg(font)

	# 1. Physical dual-pass typed conduits
	for w in GTSim.wires:
		_draw_wire(w)

	# 2. Live wire drag preview with marching chevrons
	if _wiring:
		var start_p := _find_socket_world_pos(_wire_src_node, _wire_src_port, _wire_src_is_out)
		var col: Color = CHANNEL_COLORS.get(_wire_src_channel, Color.WHITE)
		var pa := start_p if _wire_src_is_out else _mouse_world
		var pb := _mouse_world if _wire_src_is_out else start_p
		_draw_conduit_curve(pa, pb, col, 3.0, true)
		_draw_flow_chevrons(pa, pb, col, 4, _anim_t * 1.1)

	# 3. Machined node cards + typed sockets
	_circuit_sticker_rects.clear()
	for nid in GTSim.nodes.keys():
		_draw_node_card(GTSim.nodes[nid], font)

	# 4. Placement Ghost Preview
	if tool_mode == "place" and place_ref_id != "":
		_draw_placement_ghost(font)

	# 5. Multi-Select Marquee Box
	if _box_selecting:
		var sel_rect := Rect2(_box_start, _box_end - _box_start).abs()
		draw_rect(sel_rect, Color(0.86, 0.62, 0.22, 0.14), true)
		draw_rect(sel_rect, GTTheme.ACCENT_AMBER, false, 1.8)

	# 6. Procedural VFX particles & floating production popups
	_draw_vfx(font)


func _can_afford_armed() -> bool:
	if place_kind == "building":
		var b: Dictionary = GTData.buildings_by_id.get(place_ref_id, {})
		return GTSim.has_cost(b.get("cost", {}))
	if place_kind == "deposit":
		return GTSim.has_cost({"iron_ingot": 4, "wood": 4})
	if place_kind == "hub_out" or place_kind == "hub_out_fluid":
		return GTSim.has_cost({"iron_ingot": 2, "wood": 2})
	if place_kind == "hub_in":
		return GTSim.has_cost({"iron_ingot": 3, "wood": 3})
	if place_kind == "circuit_ctrl":
		return GTSim.has_cost({"iron_ingot": 2, "copper_ingot": 2})
	if place_kind == "splitter" or place_kind == "merger":
		return GTSim.has_cost({"iron_ingot": 3, "wood": 2})
	return false


func _init_card_styles() -> void:
	_sb_card = StyleBoxFlat.new()
	_sb_card.bg_color = Color(1.0, 1.0, 1.0, 0.99)
	_sb_card.set_corner_radius_all(12)
	_sb_card.corner_detail = 8
	_sb_card.anti_aliasing = true
	_sb_card.shadow_color = Color(0.14, 0.20, 0.30, 0.13)
	_sb_card.shadow_size = 9
	_sb_card.shadow_offset = Vector2(0, 4)

	_sb_hdr = StyleBoxFlat.new()
	_sb_hdr.corner_radius_top_left = 11
	_sb_hdr.corner_radius_top_right = 11
	_sb_hdr.corner_radius_bottom_left = 0
	_sb_hdr.corner_radius_bottom_right = 0
	_sb_hdr.corner_detail = 8
	_sb_hdr.anti_aliasing = true

	_sb_icon_bay = StyleBoxFlat.new()
	_sb_icon_bay.bg_color = Color(1.0, 1.0, 1.0, 0.88)
	_sb_icon_bay.set_corner_radius_all(7)
	_sb_icon_bay.corner_detail = 6
	_sb_icon_bay.anti_aliasing = true

	_sb_bar_bg = StyleBoxFlat.new()
	_sb_bar_bg.bg_color = Color(0.90, 0.93, 0.96, 1.0)
	_sb_bar_bg.border_color = Color(0.80, 0.85, 0.91, 1.0)
	_sb_bar_bg.set_border_width_all(1)
	_sb_bar_bg.set_corner_radius_all(4)
	_sb_bar_bg.anti_aliasing = true

	_sb_bar_fill = StyleBoxFlat.new()
	_sb_bar_fill.set_corner_radius_all(4)
	_sb_bar_fill.anti_aliasing = true

	_sb_pill = StyleBoxFlat.new()
	_sb_pill.set_corner_radius_all(10)
	_sb_pill.corner_detail = 8
	_sb_pill.anti_aliasing = true


func _node_bounce_scale(nid: String, dragging: bool) -> Vector2:
	var sx := 1.0
	var sy := 1.0
	if _spawn_anims.has(nid):
		var t: float = clampf(float(_spawn_anims[nid]), 0.0, 1.0)
		var damp := exp(-4.8 * t)
		var osc := cos(t * PI * 2.4) * damp
		sx *= 1.0 - osc * 0.24
		sy *= 1.0 + osc * 0.18
	var flash: float = float(_craft_flash.get(nid, 0.0))
	if flash > 0.01:
		var pulse := sin(flash * PI)
		sx *= 1.0 + pulse * 0.048
		sy *= 1.0 - pulse * 0.032
	if dragging:
		sx *= 1.028
		sy *= 1.028
	return Vector2(sx, sy)


func _draw_crisp_text(font: Font, pos: Vector2, text: String, align: HorizontalAlignment, max_w: float, base_size: int, col: Color) -> void:
	if text == "":
		return
	var z: float = maxf(0.35, cam.zoom.x)
	var inv_z: float = 1.0 / z
	var fs: int = clampi(int(round(float(base_size) * z)), 10, 42)
	var snapped_p := Vector2(round(pos.x * z) * inv_z, round(pos.y * z) * inv_z)
	draw_set_transform(snapped_p, 0.0, Vector2(inv_z, inv_z))
	draw_string(font, Vector2.ZERO, text, align, max_w * z, fs, col)
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)


func _draw_placement_ghost(font: Font) -> void:
	var ppos := Vector2(snappedf(_mouse_world.x - NODE_W * 0.5, SNAP), snappedf(_mouse_world.y - HEADER_H * 0.5, SNAP))
	var rect := Rect2(ppos, Vector2(NODE_W, HEADER_H + PORT_ROW_H + FOOTER_H))
	var ok := _can_afford_armed()
	var pulse := 0.88 + 0.12 * sin(_anim_t * 6.5)
	var accent := GTTheme.ACCENT_AMBER if ok else GTTheme.ACCENT_DANGER
	var ghost_sb := StyleBoxFlat.new()
	ghost_sb.bg_color = Color(1.0, 0.97, 0.90, 0.88 * pulse) if ok else Color(1.0, 0.92, 0.92, 0.88 * pulse)
	ghost_sb.border_color = accent
	ghost_sb.set_border_width_all(2)
	ghost_sb.set_corner_radius_all(12)
	ghost_sb.shadow_color = Color(accent.r, accent.g, accent.b, 0.18)
	ghost_sb.shadow_size = 8
	draw_style_box(ghost_sb, rect)

	var icon_tex: Texture2D = null
	var title_txt := ""
	var is_ja := (GTData.lang == "ja")
	if place_kind == "deposit":
		icon_tex = GTData.get_item_icon(place_ref_id)
		var dep: Dictionary = GTData.deposits_by_id.get(place_ref_id, {})
		title_txt = ("鉱脈 · " if is_ja else "矿脉 · ") + GTData.tr_ui(str(dep.get("name", place_ref_id)))
	elif place_kind == "hub_out":
		icon_tex = GTData.get_item_icon(place_ref_id)
		title_txt = ("物品搬出 · " if is_ja else "物品出库 · ") + GTData.item_name(place_ref_id)
	elif place_kind == "hub_out_fluid":
		icon_tex = GTData.get_item_icon(place_ref_id)
		title_txt = ("流体搬出 · " if is_ja else "流体出库 · ") + GTData.item_name(place_ref_id)
	elif place_kind == "hub_in":
		icon_tex = GTData.get_ui_icon("cat_logistics")
		title_txt = ("流体専用搬入口 (×3)" if is_ja else "流体专用入库口 (×3)") if place_ref_id == "fluid" else ("物品専用搬入口 (×3)" if is_ja else "物品专用入库口 (×3)")
	elif place_kind == "circuit_ctrl":
		icon_tex = GTData.get_item_icon("lv_circuit")
		title_txt = ("プログラム回路 #%s" if is_ja else "编程电路控制器 #%s") % place_ref_id
	elif place_kind == "splitter":
		icon_tex = GTData.get_item_icon("f_water") if place_ref_id == "fluid" else GTData.get_ui_icon("cat_logistics")
		title_txt = ("流体スプリッター (1→3)" if is_ja else "流体分流器 (1→3 均分)") if place_ref_id == "fluid" else ("物品スプリッター (1→3)" if is_ja else "物品分流器 (1→3 均分)")
	elif place_kind == "merger":
		icon_tex = GTData.get_item_icon("f_water") if place_ref_id == "fluid" else GTData.get_ui_icon("cat_logistics")
		title_txt = ("流体マージャー (3→1)" if is_ja else "流体合并器 (3→1 汇合)") if place_ref_id == "fluid" else ("物品マージャー (3→1)" if is_ja else "物品合并器 (3→1 汇合)")
	else:
		icon_tex = GTData.get_building_icon(place_ref_id)
		title_txt = GTData.building_name(place_ref_id)

	if icon_tex != null:
		draw_texture_rect(icon_tex, Rect2(rect.position + Vector2(9, 7), Vector2(28, 28)), false, Color(1, 1, 1, 0.95))
	_draw_crisp_text(font, rect.position + Vector2(44, 25), title_txt, HORIZONTAL_ALIGNMENT_LEFT, NODE_W - 52, 13, GTTheme.TEXT_PRIMARY)
	var hint := GTData.tr_ui("左键放置 · Shift 连续 · 右键取消" if ok else "材料不足，无法建造（右键取消）")
	_draw_crisp_text(font, Vector2(rect.position.x + 10, rect.end.y - 11), hint, HORIZONTAL_ALIGNMENT_LEFT, NODE_W - 20, 11, accent)


func _draw_blueprint_bg(font: Font) -> void:
	var vp := get_viewport_rect().size / cam.zoom
	var tl := cam.position - vp * 0.65
	var br := cam.position + vp * 0.65
	var bg: Color = GTTheme.get_canvas_bg()
	draw_rect(Rect2(tl, br - tl), bg, true)

	var step := 64.0
	var minor_alpha: float = clampf((cam.zoom.x - 0.42) * 0.40, 0.0, 0.30)
	var major_alpha: float = 0.62
	var col_major: Color = GTTheme.get_grid_color(bg, major_alpha)
	var col_minor: Color = GTTheme.get_grid_color(bg, minor_alpha)
	var sx := floorf(tl.x / step) * step
	var sy := floorf(tl.y / step) * step

	var x := sx
	while x <= br.x:
		var ix := int(round(x / step))
		var major := (ix % 4 == 0)
		if major or minor_alpha > 0.015:
			draw_line(Vector2(x, tl.y), Vector2(x, br.y), col_major if major else col_minor, 1.0)
		x += step

	var y := sy
	while y <= br.y:
		var iy := int(round(y / step))
		var major := (iy % 4 == 0)
		if major or minor_alpha > 0.015:
			draw_line(Vector2(tl.x, y), Vector2(br.x, y), col_major if major else col_minor, 1.0)
		y += step

	# Soft drafting dots at major 256px intersections when zoomed in
	if cam.zoom.x >= 0.65:
		var mstep := 256.0
		var msx := floorf(tl.x / mstep) * mstep
		var msy := floorf(tl.y / mstep) * mstep
		var dot_col: Color = GTTheme.get_grid_color(bg, clampf((cam.zoom.x - 0.58) * 0.72, 0.0, 0.60))
		var mx := msx
		while mx <= br.x:
			var my := msy
			while my <= br.y:
				draw_circle(Vector2(mx, my), 2.2, dot_col)
				my += mstep
			mx += mstep


func _draw_wire(w: Dictionary) -> void:
	var p0 := _find_socket_world_pos(w["from_node"], w["from_port"], true)
	var p3 := _find_socket_world_pos(w["to_node"], w["to_port"], false)
	var ch: String = str(w.get("channel", "item"))
	var res: String = str(w.get("resource", ""))
	if res == "":
		res = str(w.get("vis_res", ""))
	var col: Color = CHANNEL_COLORS.get(ch, Color(0.50, 0.58, 0.68))
	var active: bool = float(w.get("last_flow", 0.0)) > 0.0
	var hovered: bool = (str(w["id"]) == _hover_wire_id)

	var draw_col := GTTheme.ACCENT_DANGER if hovered else (col if active else Color(col.r, col.g, col.b, 0.45))
	var width := 3.8 if (active or hovered) else 2.8
	_draw_conduit_curve(p0, p3, draw_col, width, active)

	if not active:
		return

	var dist := p0.distance_to(p3)
	var count := clampi(int(dist / 130.0) + 1, 2, 5)
	var phase_off: float = float(w.get("pulse_t", 0.0))

	if ch == "item":
		var speed := 0.42
		var base_t := fmod(_wire_phase * speed + phase_off * 0.25, 1.0)
		var show_icon := cam.zoom.x >= 0.52 and res != ""
		var itex: Texture2D = GTData.get_item_icon(res) if show_icon else null
		var itint: Color = GTData.get_item_tint(res) if show_icon else Color.WHITE
		for k in range(count):
			var t := fmod(base_t + float(k) / float(count), 1.0)
			var pt := _sample_bezier(p0, p3, t)
			if itex != null:
				draw_circle(pt, 10.5, Color(1.0, 1.0, 1.0, 0.96))
				draw_arc(pt, 10.5, 0.0, TAU, 20, col, 1.8, true)
				draw_texture_rect(itex, Rect2(pt - Vector2(6.5, 6.5), Vector2(13.0, 13.0)), false, itint)
			else:
				draw_circle(pt, 4.8, col)
				draw_circle(pt, 2.2, Color.WHITE)
	elif ch == "fluid":
		var base_t := fmod(_wire_phase * 0.62 + phase_off * 0.3, 1.0)
		for k in range(count):
			var t := fmod(base_t + float(k) / float(count), 1.0)
			var pt := _sample_bezier(p0, p3, t)
			var tan_v := _sample_bezier_tangent(p0, p3, t)
			draw_line(pt - tan_v * 6.5, pt + tan_v * 6.5, Color(0.55, 0.84, 1.0, 0.95), 4.5, true)
			draw_circle(pt + tan_v * 4.0, 2.4, Color.WHITE)
	elif ch == "steam":
		var base_t := fmod(_wire_phase * 0.72 + phase_off * 0.3, 1.0)
		for k in range(count):
			var t := fmod(base_t + float(k) / float(count), 1.0)
			var pt := _sample_bezier(p0, p3, t)
			var rad := 4.8 + 1.3 * sin(_anim_t * 5.0 + float(k) * 1.7)
			draw_circle(pt, rad, Color(1.0, 1.0, 1.0, 0.88))
			draw_arc(pt, rad, 0.0, TAU, 14, Color(0.46, 0.56, 0.68, 0.75), 1.4, true)
	elif ch == "eu":
		var base_t := fmod(_wire_phase * 1.15 + phase_off * 0.4, 1.0)
		for k in range(count + 1):
			var t := fmod(base_t + float(k) / float(count + 1), 1.0)
			var pt := _sample_bezier(p0, p3, t)
			var tan_v := _sample_bezier_tangent(p0, p3, t)
			draw_line(pt - tan_v * 8.0, pt + tan_v * 8.0, Color(1.0, 0.96, 0.65, 1.0), 3.0, true)
	elif ch == "circuit":
		var base_t := fmod(_wire_phase * 0.85 + phase_off * 0.35, 1.0)
		for k in range(count):
			var t := fmod(base_t + float(k) / float(count), 1.0)
			var pt := _sample_bezier(p0, p3, t)
			draw_circle(pt, 5.2, Color(0.95, 0.90, 1.0, 0.96))
			draw_arc(pt, 5.2, 0.0, TAU, 14, col, 1.8, true)
			draw_circle(pt, 2.2, col)


func _draw_conduit_curve(p0: Vector2, p3: Vector2, color: Color, width: float, active: bool) -> void:
	var pts := PackedVector2Array()
	var segs := 24
	for i in range(segs + 1):
		pts.append(_sample_bezier(p0, p3, float(i) / float(segs)))
	var bg_c: Color = GTTheme.get_canvas_bg()
	var casing_col: Color = Color(0.08, 0.12, 0.18, 0.82) if GTTheme.is_dark_bg(bg_c) else Color(1.0, 1.0, 1.0, 0.92)
	draw_polyline(pts, casing_col, width + 3.6, true)
	if active:
		draw_polyline(pts, Color(color.r, color.g, color.b, 0.22), width + 6.5, true)
	draw_polyline(pts, color, width, true)


func _draw_flow_chevrons(p0: Vector2, p3: Vector2, col: Color, count: int, phase: float) -> void:
	for k in range(count):
		var t := fmod(phase + float(k) / float(count), 1.0)
		var pt := _sample_bezier(p0, p3, t)
		var tan_v := _sample_bezier_tangent(p0, p3, t)
		var nrm := Vector2(-tan_v.y, tan_v.x)
		var tip := pt + tan_v * 5.0
		var wing_a := pt - tan_v * 4.0 + nrm * 4.5
		var wing_b := pt - tan_v * 4.0 - nrm * 4.5
		draw_line(wing_a, tip, col.darkened(0.1), 2.0, true)
		draw_line(wing_b, tip, col.darkened(0.1), 2.0, true)


func _draw_mini_gear(center: Vector2, radius: float, angle: float, col: Color) -> void:
	var teeth := 6
	for i in range(teeth):
		var a := angle + TAU * float(i) / float(teeth)
		var dir := Vector2(cos(a), sin(a))
		draw_line(center + dir * (radius * 0.55), center + dir * (radius * 1.15), col, 1.8, true)
	draw_arc(center, radius * 0.65, 0.0, TAU, 12, col, 1.6, true)
	draw_circle(center, radius * 0.28, Color(1.0, 1.0, 1.0, 0.35))


func _header_color(nd: Dictionary) -> Color:
	var kind: String = str(nd["kind"])
	if kind == "deposit":
		return Color(0.20, 0.66, 0.44, 1.0)
	if kind == "hub_out":
		return Color(0.86, 0.52, 0.16, 1.0)
	if kind == "hub_out_fluid":
		return Color(0.18, 0.56, 0.88, 1.0)
	if kind == "hub_in":
		return Color(0.16, 0.54, 0.84, 1.0) if str(nd.get("ref_id", "")) == "fluid" else Color(0.84, 0.50, 0.16, 1.0)
	if kind == "circuit_ctrl":
		return Color(0.50, 0.32, 0.82, 1.0)
	if kind == "splitter":
		return Color(0.14, 0.62, 0.82, 1.0) if str(nd.get("ref_id", "")) == "fluid" else Color(0.20, 0.66, 0.56, 1.0)
	if kind == "merger":
		return Color(0.20, 0.52, 0.84, 1.0) if str(nd.get("ref_id", "")) == "fluid" else Color(0.76, 0.50, 0.18, 1.0)
	var b: Dictionary = GTData.buildings_by_id.get(nd["ref_id"], {})
	var mt: int = int(b.get("maxTier", 0))
	if mt >= 2:
		var tc := GTData.tier_color(mt)
		return tc.lerp(Color(0.22, 0.28, 0.38, 1.0), 0.20)
	var grp: String = str(b.get("group", ""))
	if grp == "ulv":
		return Color(0.88, 0.53, 0.20, 1.0)
	if grp == "lv":
		return Color(0.24, 0.55, 0.85, 1.0)
	if grp == "power":
		return Color(0.90, 0.65, 0.14, 1.0)
	if grp == "multiblock":
		return Color(0.84, 0.36, 0.30, 1.0)
	if grp == "endgame":
		return Color(0.58, 0.34, 0.78, 1.0)
	return Color(0.26, 0.56, 0.78, 1.0)


func _draw_node_card(nd: Dictionary, font: Font) -> void:
	var nid: String = str(nd["id"])
	var raw_rect := _node_rect(nd)
	var selected := (nid == GTSim.selected_node_id) or _selected_nodes.has(nid)
	var hovered := (nid == _hover_node_id)
	var dragging := (nid == _dragging_node) or (_dragging_node != "" and _selected_nodes.has(nid))
	var bscale := _node_bounce_scale(nid, dragging)
	var ctr := raw_rect.get_center()
	var sz_b := Vector2(raw_rect.size.x * bscale.x, raw_rect.size.y * bscale.y)
	var rect := Rect2(ctr - sz_b * 0.5, sz_b)
	var cur_w := rect.size.x

	var hcol := _header_color(nd)
	var active: bool = bool(nd.get("active", false))
	var st_txt: String = str(nd.get("status", ""))
	var is_bottleneck := (not active) and (st_txt.contains("缺") or st_txt.contains("不足") or st_txt.contains("满") or st_txt.contains("炉温") or st_txt.contains("装配"))
	var flash: float = float(_craft_flash.get(nid, 0.0))
	var dismantle_hover := (tool_mode == "dismantle" and hovered)

	# 1. Soft rounded milky-white Q-cushion card body with adaptive lift shadow
	var border_col := GTTheme.ACCENT_DANGER if dismantle_hover else (GTTheme.ACCENT_AMBER if selected else (GTTheme.ACCENT_DANGER if is_bottleneck else (GTTheme.BORDER_STRONG if hovered else GTTheme.BORDER_NORMAL)))
	_sb_card.bg_color = Color(1.0, 0.91, 0.91, 0.98) if dismantle_hover else Color(1.0, 1.0, 1.0, 0.99)
	_sb_card.border_color = border_col
	_sb_card.set_border_width_all(3 if (selected or dismantle_hover) else 2)
	_sb_card.shadow_size = 15 if dragging else (11 if hovered else 8)
	_sb_card.shadow_offset = Vector2(0, 7) if dragging else Vector2(0, 3)
	_sb_card.shadow_color = Color(0.14, 0.22, 0.34, 0.20 if dragging else 0.11)
	draw_style_box(_sb_card, rect)

	# Bottleneck pulse ring (rounded)
	if is_bottleneck and not dismantle_hover:
		var pulse := 0.25 + 0.30 * sin(_anim_t * 4.5)
		var ring_sb := StyleBoxFlat.new()
		ring_sb.bg_color = Color(0, 0, 0, 0)
		ring_sb.border_color = Color(GTTheme.ACCENT_DANGER.r, GTTheme.ACCENT_DANGER.g, GTTheme.ACCENT_DANGER.b, pulse)
		ring_sb.set_border_width_all(3)
		ring_sb.set_corner_radius_all(14)
		draw_style_box(ring_sb, rect.grow(3.5))

	# 2. Rounded cheerful header bar
	_sb_hdr.bg_color = GTTheme.ACCENT_DANGER if dismantle_hover else hcol
	draw_style_box(_sb_hdr, Rect2(rect.position + Vector2(1, 1), Vector2(cur_w - 2.0, HEADER_H)))

	# Craft completion soft amber halo
	if flash > 0.01:
		var fl_sb := StyleBoxFlat.new()
		fl_sb.bg_color = Color(0, 0, 0, 0)
		fl_sb.border_color = Color(GTTheme.ACCENT_AMBER.r, GTTheme.ACCENT_AMBER.g, GTTheme.ACCENT_AMBER.b, flash * 0.72)
		fl_sb.set_border_width_all(3)
		fl_sb.set_corner_radius_all(14)
		draw_style_box(fl_sb, rect.grow(2.5))

	# 3. Header Icon Bay + Title + Rotating Gear & Status LED
	var is_ja := (GTData.lang == "ja")
	var title_txt := ""
	var icon_tex: Texture2D = null
	var icon_tint: Color = Color.WHITE
	if nd["kind"] == "deposit":
		var dep: Dictionary = GTData.deposits_by_id.get(nd["ref_id"], {})
		title_txt = ("鉱脈 · " if is_ja else "矿脉 · ") + GTData.tr_ui(str(dep.get("name", nd["ref_id"])))
		icon_tex = GTData.get_item_icon(nd["ref_id"])
		icon_tint = GTData.get_item_tint(nd["ref_id"])
	elif nd["kind"] == "hub_out":
		title_txt = ("物品搬出 · " if is_ja else "物品出库 · ") + GTData.item_name(nd["ref_id"])
		icon_tex = GTData.get_item_icon(nd["ref_id"])
		icon_tint = GTData.get_item_tint(nd["ref_id"])
	elif nd["kind"] == "hub_out_fluid":
		title_txt = ("流体搬出 · " if is_ja else "流体出库 · ") + GTData.item_name(nd["ref_id"])
		icon_tex = GTData.get_item_icon(nd["ref_id"])
		icon_tint = GTData.get_item_tint(nd["ref_id"])
	elif nd["kind"] == "hub_in":
		if str(nd["ref_id"]) == "fluid":
			title_txt = "流体専用入庫口 (×3)" if is_ja else "流体专用入库口 (×3)"
			icon_tex = GTData.get_item_icon("f_water")
		else:
			title_txt = "物品専用入庫口 (×3)" if is_ja else "物品专用入库口 (×3)"
			icon_tex = GTData.get_ui_icon("cat_logistics")
	elif nd["kind"] == "circuit_ctrl":
		title_txt = "プログラム回路" if is_ja else "编程电路控制器"
		icon_tex = GTData.get_item_icon("lv_circuit")
	elif nd["kind"] == "splitter":
		if str(nd["ref_id"]) == "fluid":
			title_txt = "流体スプリッター (1→3)" if is_ja else "流体分流器 (1→3)"
			icon_tex = GTData.get_item_icon("f_water")
		else:
			title_txt = "物品スプリッター (1→3)" if is_ja else "物品分流器 (1→3)"
			icon_tex = GTData.get_ui_icon("cat_logistics")
	elif nd["kind"] == "merger":
		if str(nd["ref_id"]) == "fluid":
			title_txt = "流体マージャー (3→1)" if is_ja else "流体合并器 (3→1)"
			icon_tex = GTData.get_item_icon("f_water")
		else:
			title_txt = "物品マージャー (3→1)" if is_ja else "物品合并器 (3→1)"
			icon_tex = GTData.get_ui_icon("cat_logistics")
	else:
		title_txt = GTData.building_name(nd["ref_id"])
		icon_tex = GTData.get_building_icon(nd["ref_id"])

	var icon_bg_r := Rect2(rect.position + Vector2(6, 5), Vector2(28, 28))
	draw_style_box(_sb_icon_bay, icon_bg_r)
	if icon_tex != null:
		draw_texture_rect(icon_tex, Rect2(rect.position + Vector2(7, 6), Vector2(26, 26)), false, icon_tint)

	# Status LED + Rotating Mechanical Gear
	var led_pos := rect.position + Vector2(cur_w - 14.0, 19.0)
	var led := Color(0.52, 0.98, 0.65) if active else (Color(1.0, 0.62, 0.60) if is_bottleneck else Color(1.0, 0.92, 0.62))
	if active and not GTSim.paused:
		var pulse_r := 6.8 + 1.5 * sin(_anim_t * 4.5)
		draw_circle(led_pos, pulse_r, Color(1.0, 1.0, 1.0, 0.28))
		_draw_mini_gear(rect.position + Vector2(cur_w - 29.0, 19.0), 5.2, _anim_t * 2.6, Color(1.0, 1.0, 1.0, 0.88))
	draw_circle(led_pos, 4.5, led)
	draw_circle(led_pos + Vector2(-1.2, -1.2), 1.5, Color(1, 1, 1, 0.78))

	# Mini pill badges on node header
	var badge_x: float = rect.position.x + cur_w - (40.0 if (active and not GTSim.paused) else 26.0)
	if str(nd["kind"]) == "circuit_ctrl":
		var cnum_b: int = clampi(int(str(nd.get("ref_id", "1"))), 1, 32)
		var stxt: String = "◀ #%d ▶" % cnum_b
		var sw: float = 68.0
		badge_x -= sw + 4.0
		var srect := Rect2(Vector2(badge_x, rect.position.y + 8.0), Vector2(sw, 22.0))
		_sb_pill.bg_color = Color(1.0, 1.0, 1.0, 0.96)
		_sb_pill.border_color = Color(0.46, 0.28, 0.78, 0.85)
		_sb_pill.set_border_width_all(1)
		draw_style_box(_sb_pill, srect)
		_draw_crisp_text(font, Vector2(srect.position.x, srect.position.y + 16.0), stxt, HORIZONTAL_ALIGNMENT_CENTER, sw, 12, Color(0.38, 0.20, 0.68, 1.0))
		_circuit_sticker_rects[nid] = srect
	elif str(nd["kind"]) == "building":
		var conn_c: int = GTSim.get_connected_circuit(nid)
		if conn_c > 0:
			var ctxt: String = "#%d" % conn_c
			var cw: float = 30.0
			badge_x -= cw + 3.0
			_sb_pill.bg_color = Color(0.95, 0.91, 1.0, 0.96)
			_sb_pill.border_color = Color(0.56, 0.34, 0.88, 0.85)
			_sb_pill.set_border_width_all(1)
			draw_style_box(_sb_pill, Rect2(Vector2(badge_x, rect.position.y + 10.0), Vector2(cw, 17.0)))
			_draw_crisp_text(font, Vector2(badge_x, rect.position.y + 22.0), ctxt, HORIZONTAL_ALIGNMENT_CENTER, cw, 11, Color(0.42, 0.22, 0.74, 1.0))
	var par_mult: int = GTSim.get_node_parallel(nd)
	if par_mult > 1:
		var ptxt: String = "×%d" % par_mult
		var pw: float = float(ptxt.length()) * 7.0 + 10.0
		badge_x -= pw + 3.0
		_sb_pill.bg_color = Color(1.0, 1.0, 1.0, 0.92)
		_sb_pill.set_border_width_all(0)
		draw_style_box(_sb_pill, Rect2(Vector2(badge_x, rect.position.y + 10.0), Vector2(pw, 17.0)))
		draw_string(font, Vector2(badge_x + 5.0, rect.position.y + 22.0), ptxt, HORIZONTAL_ALIGNMENT_LEFT, pw, 10, GTTheme.TEXT_AMBER)
	if bool(nd.get("wireless_eu", false)):
		badge_x -= 28.0
		_sb_pill.bg_color = Color(1.0, 1.0, 1.0, 0.92)
		_sb_pill.set_border_width_all(0)
		draw_style_box(_sb_pill, Rect2(Vector2(badge_x, rect.position.y + 10.0), Vector2(26.0, 17.0)))
		draw_string(font, Vector2(badge_x + 4.0, rect.position.y + 22.0), GTData.tr_ui("无线"), HORIZONTAL_ALIGNMENT_LEFT, 22.0, 9, GTTheme.ACCENT_STEEL)
	if GTSim.supports_data_hatch(nd):
		var dt_lv: int = GTSim.get_node_data_tier(nd)
		var r_id_d: String = str(nd.get("recipe_id", ""))
		var req_lv: int = GTSim.get_required_data_tier(nd, GTData.recipes_by_id.get(r_id_d, {})) if GTData.recipes_by_id.has(r_id_d) else 0
		var need_warn: bool = (req_lv > dt_lv)
		var dtxt: String = GTData.tr_ui("缺数据") if need_warn else (GTData.tr_ui("全数据") if dt_lv >= 4 else ((("データ%d" if is_ja else "数据%d") % dt_lv) if dt_lv > 0 else ""))
		if dtxt != "":
			var dw: float = 36.0
			badge_x -= dw + 3.0
			_sb_pill.bg_color = Color(1.0, 0.90, 0.90, 0.95) if need_warn else Color(1.0, 1.0, 1.0, 0.92)
			_sb_pill.set_border_width_all(0)
			draw_style_box(_sb_pill, Rect2(Vector2(badge_x, rect.position.y + 10.0), Vector2(dw, 17.0)))
			_draw_crisp_text(font, Vector2(badge_x + 4.0, rect.position.y + 22.0), dtxt, HORIZONTAL_ALIGNMENT_LEFT, dw - 6.0, 11, GTTheme.ACCENT_DANGER if need_warn else GTTheme.TEXT_PRIMARY)

	var title_max_w: float = maxf(64.0, (badge_x - (rect.position.x + 40.0)) - 4.0)
	_draw_crisp_text(font, rect.position + Vector2(40, 25), title_txt, HORIZONTAL_ALIGNMENT_LEFT, title_max_w, 14, Color.WHITE)

	# 4. Typed Sockets (Left = Inputs, Right = Outputs)
	var ports := GTSim.get_node_ports(nd)
	for i in range(ports["inputs"].size()):
		var p: Dictionary = ports["inputs"][i]
		var sp := _socket_pos(nd, i, false)
		var pcol: Color = CHANNEL_COLORS.get(p["channel"], Color(0.4, 0.5, 0.6))
		var compat := _wiring and _wire_src_is_out and GTSim.can_connect_wire(_wire_src_node, _wire_src_port, nid, p["id"]) == ""
		if compat:
			var cp := 0.5 + 0.5 * sin(_anim_t * 8.0)
			draw_circle(sp, SOCKET_R + 4.5 + cp * 2.5, Color(GTTheme.ACCENT_OK.r, GTTheme.ACCENT_OK.g, GTTheme.ACCENT_OK.b, 0.30))
		draw_circle(sp, SOCKET_R, Color.WHITE)
		draw_arc(sp, SOCKET_R, 0.0, TAU, 18, GTTheme.ACCENT_OK if compat else pcol, 2.5, true)
		draw_circle(sp, 3.2, pcol)

		var buf_str := ""
		if p["channel"] == "steam":
			var sn: int = int(nd.get("steam_buf", 0))
			if sn > 0:
				buf_str = " [%d]" % sn
		elif p["channel"] == "eu":
			var en: float = float(nd.get("eu_buf", 0.0))
			if en > 0.0:
				buf_str = " [%s]" % GTData.format_eu(en)
		elif p["resource"] != "":
			var bn: int = int(nd["in_buf"].get(p["resource"], 0))
			if bn > 0:
				buf_str = " [%d]" % bn
		var lbl := GTData.tr_ui(str(p["label"])) + buf_str
		_draw_crisp_text(font, sp + Vector2(12, 4), lbl, HORIZONTAL_ALIGNMENT_LEFT, NODE_W * 0.52, 13, GTTheme.TEXT_PRIMARY)

	for i in range(ports["outputs"].size()):
		var p: Dictionary = ports["outputs"][i]
		var sp := _socket_pos(nd, i, true)
		var pcol: Color = CHANNEL_COLORS.get(p["channel"], Color(0.4, 0.5, 0.6))
		var compat := _wiring and (not _wire_src_is_out) and GTSim.can_connect_wire(nid, p["id"], _wire_src_node, _wire_src_port) == ""
		if compat:
			var cp := 0.5 + 0.5 * sin(_anim_t * 8.0)
			draw_circle(sp, SOCKET_R + 4.5 + cp * 2.5, Color(GTTheme.ACCENT_OK.r, GTTheme.ACCENT_OK.g, GTTheme.ACCENT_OK.b, 0.30))
		draw_circle(sp, SOCKET_R, Color.WHITE)
		draw_arc(sp, SOCKET_R, 0.0, TAU, 18, GTTheme.ACCENT_OK if compat else pcol, 2.5, true)
		draw_circle(sp, 3.2, pcol)

		var buf_str := ""
		if p["channel"] == "steam":
			var sn: int = int(nd.get("steam_buf", 0))
			if sn > 0:
				buf_str = "[%d] " % sn
		elif p["channel"] == "eu":
			var en: float = float(nd.get("eu_buf", 0.0))
			if en > 0.0:
				buf_str = "[%s] " % GTData.format_eu(en)
		elif p["resource"] != "":
			var bn: int = int(nd["out_buf"].get(p["resource"], 0))
			if bn > 0:
				buf_str = "[%d] " % bn
		var lbl := buf_str + GTData.tr_ui(str(p["label"]))
		_draw_crisp_text(font, sp + Vector2(-NODE_W * 0.54, 4), lbl, HORIZONTAL_ALIGNMENT_RIGHT, NODE_W * 0.54 - 12, 13, GTTheme.TEXT_PRIMARY)

	# 5. Footer: Rounded 60 FPS Smooth Pill Progress Bar + Live Status
	var f_y := rect.end.y - FOOTER_H
	draw_line(Vector2(rect.position.x + 10, f_y), Vector2(rect.end.x - 10, f_y), GTTheme.BORDER_SUBTLE, 1.0)
	var pct: float = float(_vis_progress.get(nid, 0.0))
	var bar_x := rect.position.x + 10.0
	var bar_y := f_y + 6.0
	var bar_w := cur_w - 20.0
	var bar_h := 8.0
	draw_style_box(_sb_bar_bg, Rect2(bar_x, bar_y, bar_w, bar_h))
	var fill_w := bar_w * pct
	if fill_w > 2.0:
		_sb_bar_fill.bg_color = GTTheme.ACCENT_AMBER if active else Color(0.68, 0.74, 0.82)
		draw_style_box(_sb_bar_fill, Rect2(bar_x, bar_y, fill_w, bar_h))
		if active and not GTSim.paused and fill_w > 12.0:
			var stride := 12.0
			var shift := fmod(_anim_t * 28.0, stride)
			var sx := bar_x + shift
			var stripe_col := Color(1.0, 1.0, 1.0, 0.42)
			while sx < bar_x + fill_w - 2.0:
				var x0 := maxf(bar_x + 2.0, sx - 3.0)
				var x1 := minf(bar_x + fill_w - 2.0, sx + 1.0)
				if x1 > x0:
					draw_line(Vector2(x0, bar_y + bar_h - 1.5), Vector2(x1, bar_y + 1.5), stripe_col, 1.6)
				sx += stride
	_draw_crisp_text(font, Vector2(rect.position.x + 10, rect.end.y - 6), GTData.tr_ui(st_txt), HORIZONTAL_ALIGNMENT_LEFT, cur_w - 20.0, 13, GTTheme.TEXT_SECONDARY)


func _draw_vfx(font: Font) -> void:
	for p_raw in _particles:
		var p: Dictionary = p_raw
		var t: float = clampf(float(p["age"]) / maxf(0.01, float(p["life"])), 0.0, 1.0)
		var inv := 1.0 - t
		var kind: String = str(p["kind"])
		var pos: Vector2 = p["pos"]
		if kind == "ring":
			var rad: float = lerpf(float(p["r0"]), float(p["r1"]), 1.0 - pow(inv, 2.0))
			var c: Color = p["col"]
			draw_arc(pos, rad, 0.0, TAU, 24, Color(c.r, c.g, c.b, inv * 0.75), 2.2 * inv + 0.6, true)
		elif kind == "spark":
			var c: Color = p["col"]
			var vel: Vector2 = p["vel"]
			var tail := pos - vel * 0.045
			draw_line(tail, pos, Color(c.r, c.g, c.b, inv * 0.95), 2.0, true)
			draw_circle(pos, 1.8, Color(1.0, 0.90, 0.55, inv))
		elif kind == "steam":
			var rad: float = lerpf(float(p["r0"]), float(p["r1"]), t)
			var a := sin(t * PI) * 0.45
			draw_circle(pos, rad, Color(1.0, 1.0, 1.0, a))
			draw_arc(pos, rad, 0.0, TAU, 16, Color(0.68, 0.76, 0.85, a * 0.7), 1.0, true)
		elif kind == "debris":
			var c: Color = p["col"]
			var sz: float = float(p["sz"]) * (0.4 + 0.6 * inv)
			draw_circle(pos, sz * 0.6, Color(c.r, c.g, c.b, inv * 0.90))

	# Floating rounded milky-white production popups
	if cam.zoom.x >= 0.48:
		for pop_raw in _popups:
			var pop: Dictionary = pop_raw
			var t: float = clampf(float(pop["age"]) / maxf(0.01, float(pop["life"])), 0.0, 1.0)
			var alpha: float = clampf(t * 6.0, 0.0, 1.0) * (1.0 - smoothstep(0.55, 1.0, t))
			var pos: Vector2 = pop["pos"]
			var iid: String = str(pop["item_id"])
			var txt: String = str(pop["text"])
			var pill_w := maxf(72.0, float(txt.length()) * 8.5 + 26.0)
			var pill_r := Rect2(pos.x - pill_w * 0.5, pos.y - 11.0, pill_w, 22.0)
			_sb_pill.bg_color = Color(1.0, 1.0, 1.0, 0.95 * alpha)
			_sb_pill.border_color = Color(GTTheme.ACCENT_AMBER.r, GTTheme.ACCENT_AMBER.g, GTTheme.ACCENT_AMBER.b, 0.85 * alpha)
			_sb_pill.set_border_width_all(1)
			draw_style_box(_sb_pill, pill_r)
			var tex := GTData.get_item_icon(iid)
			if tex != null:
				var itint := GTData.get_item_tint(iid)
				draw_texture_rect(tex, Rect2(pill_r.position + Vector2(5, 4), Vector2(14, 14)), false, Color(itint.r, itint.g, itint.b, alpha))
			_draw_crisp_text(font, pill_r.position + Vector2(22, 15), txt, HORIZONTAL_ALIGNMENT_LEFT, pill_w - 26.0, 11, Color(GTTheme.TEXT_PRIMARY.r, GTTheme.TEXT_PRIMARY.g, GTTheme.TEXT_PRIMARY.b, alpha))
